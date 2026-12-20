from __future__ import annotations

import os
import secrets
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Literal, Optional

from fastapi import Depends, FastAPI, File, Form, Header, HTTPException, Response, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .auth import (
    OTP_TTL_SECONDS,
    AuthUser,
    generate_otp_for_email,
    get_auth_public_config,
    get_current_user,
    hash_otp_code,
    is_local_static_otp_mode,
    issue_organizer_otp_jwt,
    normalize_email,
    verify_otp_hash,
)
from .constraints import evaluate_seating_plan, validate_manual_move
from .csv_io import (
    export_guests_csv,
    generate_csv_template,
    parse_and_validate_guests_file,
)
from .demo_data import build_demo_state
from .env_classifier import compute_venue_thermodynamics
from .mailer import is_email_test_mode, send_invitations, send_organizer_otp_email
from .models import (
    AgentChatRequest,
    AgentChatResponse,
    CreateWeddingRequest,
    CsvImportResponse,
    EnvThresholds,
    Guest,
    GuestMoveDiff,
    GuestPassRecord,
    InvitationSendRequest,
    InvitationSendResponse,
    LateRsvpRequest,
    ManualMoveRequest,
    ManualMoveResult,
    Opening,
    OptimiseRequest,
    OtpRequestPayload,
    OtpRequestResponse,
    OtpVerifyPayload,
    OtpVerifyResponse,
    ProposalDiff,
    PublicRsvpInfoResponse,
    PublicRsvpRespondRequest,
    QrVerifyRequest,
    QrVerifyResponse,
    RollbackRequest,
    SeatingPlan,
    SolverWeights,
    StateDeltaEvent,
    StateHistorySummary,
    TableConfig,
    VenueConfig,
    WeddingMetadataUpdate,
    WeddingState,
)
from .persistence import get_persistence
from .qr_passes import (
    decode_guest_auth_token,
    generate_qr_data_url,
    get_public_rsvp_info,
    issue_or_refresh_pass,
    resolve_guest_from_token,
    revoke_passes_for_guests,
    verify_qr_at_admin_scanner,
)
from .solver import solve_seating
from .strands_agent import run_agent_turn
from .token_registry import generate_guest_auth_token


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


app = FastAPI(
    title="Shaadi Seating Solver API",
    description="Constraint-based seating optimiser, Strands AI operations agent & winter wedding venue planner",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

store = get_persistence()


def _default_state_factory() -> WeddingState:
    return build_demo_state(solve_initial_plan=True)


def _get_state(owner_sub: str = "local-user") -> WeddingState:
    return store.load_state(default_factory=_default_state_factory, owner_sub=owner_sub)


def _save_state(
    state: WeddingState,
    action: str,
    summary: str,
    owner_sub: str = "local-user",
    actor: str = "user",
) -> WeddingState:
    return store.save_state(
        state,
        action=action,
        actor=actor,
        summary=summary,
        owner_sub=owner_sub,
    )


def _refresh_plan_evaluation(state: WeddingState) -> None:
    """Re-evaluate existing plans whenever venue/tables/guests change without silently discarding constraints."""
    classified, thermal_field = compute_venue_thermodynamics(state.venue)
    state.classified_tables = classified
    state.thermal_field = thermal_field

    if state.approved_plan is not None and state.approved_plan.solve_status != "INFEASIBLE":
        hard_valid, violations, summaries, sat, unsat, metrics = evaluate_seating_plan(
            guests=state.guests,
            classified_tables=classified,
            assignments=state.approved_plan.assignments,
            weights=state.solver_weights,
        )
        confirmed_count = sum(1 for g in state.guests if g.rsvp_status == "confirmed")
        total_cap = sum(t.capacity for t in classified)
        state.approved_plan.table_summaries = summaries
        state.approved_plan.total_confirmed_guests = confirmed_count
        state.approved_plan.total_capacity = total_cap
        state.approved_plan.unoccupied_seats_total = sum(s.unoccupied_seats for s in summaries)
        state.approved_plan.hard_valid = hard_valid
        state.approved_plan.hard_violations = violations
        state.approved_plan.satisfied_preferences = sat
        state.approved_plan.unsatisfied_preferences = unsat
        state.approved_plan.metrics = metrics
        state.approved_plan.updated_at = _now_iso()


def _build_proposal_diff(
    guests: list[Guest],
    classified_tables,
    previous_plan: Optional[SeatingPlan],
    proposed_plan: SeatingPlan,
) -> ProposalDiff:
    prev_map = previous_plan.assignments if previous_plan else {}
    new_map = proposed_plan.assignments
    table_num_by_id = {t.table_id: t.table_number for t in classified_tables}
    guest_by_id = {g.guest_id: g for g in guests}

    all_ids = sorted(set(prev_map.keys()) | set(new_map.keys()))
    diffs: list[GuestMoveDiff] = []
    added = moved = removed = unchanged = 0

    for gid in all_ids:
        g = guest_by_id.get(gid)
        gname = g.name if g else gid
        grp = g.group if g else None
        prev_tid = prev_map.get(gid)
        new_tid = new_map.get(gid)

        if prev_tid is None and new_tid is not None:
            change_type = "added"
            added += 1
        elif prev_tid is not None and new_tid is None:
            change_type = "removed"
            removed += 1
        elif prev_tid != new_tid:
            change_type = "moved"
            moved += 1
        else:
            change_type = "unchanged"
            unchanged += 1

        diffs.append(
            GuestMoveDiff(
                guest_id=gid,
                guest_name=gname,
                group=grp,
                from_table_id=prev_tid,
                from_table_number=table_num_by_id.get(prev_tid) if prev_tid else None,
                to_table_id=new_tid,
                to_table_number=table_num_by_id.get(new_tid) if new_tid else None,
                change_type=change_type,  # type: ignore[arg-type]
            )
        )

    # Sort changed items first for clear review
    order = {"added": 0, "moved": 1, "removed": 2, "unchanged": 3}
    diffs.sort(key=lambda d: (order[d.change_type], d.guest_id))

    return ProposalDiff(
        previous_plan_id=previous_plan.plan_id if previous_plan else None,
        proposed_plan=proposed_plan,
        added_count=added,
        moved_count=moved,
        removed_count=removed,
        unchanged_count=unchanged,
        diffs=diffs,
    )


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/auth/config")
def auth_config() -> dict[str, Any]:
    return {
        **get_auth_public_config(),
        "email_test_mode": is_email_test_mode(),
        "otp_test_mode": is_local_static_otp_mode(),
        "test_recipient_filter": "@gmail.com only" if is_email_test_mode() else None,
    }


@app.post("/api/auth/otp/request", response_model=OtpRequestResponse)
def request_organizer_otp(req: OtpRequestPayload) -> OtpRequestResponse:
    norm_email = normalize_email(req.email)
    if "@" not in norm_email or "." not in norm_email.split("@", 1)[-1]:
        raise HTTPException(status_code=400, detail="Enter a valid email address.")

    code, is_static = generate_otp_for_email()
    salt = secrets.token_hex(16)
    code_hash = hash_otp_code(code, salt)
    expires_at_ts = int(time.time()) + OTP_TTL_SECONDS
    store.save_login_otp(norm_email, code_hash, salt, expires_at_ts)

    transport = send_organizer_otp_email(norm_email, code)
    hint = (
        f"Local testing mode: enter static OTP {code}"
        if is_static or transport == "local_test"
        else None
    )
    return OtpRequestResponse(
        sent=True,
        email=norm_email,
        delivery_transport=transport,
        expires_in_seconds=OTP_TTL_SECONDS,
        test_mode_hint=hint,
    )


@app.post("/api/auth/otp/verify", response_model=OtpVerifyResponse)
def verify_organizer_otp(req: OtpVerifyPayload) -> OtpVerifyResponse:
    norm_email = normalize_email(req.email)
    clean_code = req.code.strip()
    rec = store.get_login_otp(norm_email)
    if rec is None:
        raise HTTPException(
            status_code=401,
            detail="No verification code requested for this email. Request a new OTP.",
        )

    expected_hash, salt, expires_at_ts = rec
    if int(time.time()) > expires_at_ts:
        store.delete_login_otp(norm_email)
        raise HTTPException(
            status_code=401,
            detail="Verification code expired. Please request a new code.",
        )

    if not verify_otp_hash(clean_code, salt, expected_hash):
        raise HTTPException(status_code=401, detail="Invalid verification code.")

    store.delete_login_otp(norm_email)
    token, expires_in = issue_organizer_otp_jwt(norm_email)
    return OtpVerifyResponse(
        authenticated=True,
        access_token=token,
        expires_in_seconds=expires_in,
        user={"email": norm_email, "auth_mode": "email_otp"},
    )


@app.get("/api/auth/me")
def auth_me(user: AuthUser = Depends(get_current_user)) -> dict[str, Any]:
    return {
        "user": user.model_dump(),
        "has_wedding": store.has_state(owner_sub=user.sub),
        "email_test_mode": is_email_test_mode(),
        "test_recipient_filter": "@gmail.com only" if is_email_test_mode() else None,
    }


@app.post("/api/user/clear-data")
def clear_logged_in_user_data(
    user: AuthUser = Depends(get_current_user),
) -> dict[str, Any]:
    """Delete all database state, delta history, and pass records owned by the logged-in user."""
    deleted_items = store.clear_user_data(owner_sub=user.sub)
    return {
        "cleared": True,
        "owner_sub": user.sub,
        "deleted_items": deleted_items,
    }


@app.get("/api/state", response_model=WeddingState)
def get_state(user: AuthUser = Depends(get_current_user)) -> WeddingState:
    return _get_state(owner_sub=user.sub)


@app.get("/api/state/history", response_model=list[StateHistorySummary])
def get_state_history(
    limit: int = 50,
    user: AuthUser = Depends(get_current_user),
) -> list[StateHistorySummary]:
    return store.list_history(limit=limit, owner_sub=user.sub)


@app.get("/api/state/events/{version}", response_model=StateDeltaEvent)
def get_state_event(
    version: int,
    user: AuthUser = Depends(get_current_user),
) -> StateDeltaEvent:
    ev = store.get_event(version=version, owner_sub=user.sub)
    if ev is None:
        raise HTTPException(status_code=404, detail=f"Delta event v{version} not found.")
    return ev


@app.post("/api/state/rollback", response_model=WeddingState)
def rollback_state(
    req: RollbackRequest,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    before = _get_state(owner_sub=user.sub)
    prev_confirmed = {
        g.guest_id for g in before.guests if g.rsvp_status == "confirmed"
    }
    try:
        restored = store.rollback_to_version(
            target_version=req.target_version,
            actor="user",
            reason=req.reason,
            owner_sub=user.sub,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    now_confirmed = {
        g.guest_id for g in restored.guests if g.rsvp_status == "confirmed"
    }
    reverted_ids = sorted(prev_confirmed - now_confirmed)
    if reverted_ids:
        revoke_passes_for_guests(store, restored.wedding_id, reverted_ids)
    return restored


def _is_table_position_clear(
    x: float,
    y: float,
    width: float,
    height: float,
    table_radius: float,
    placed: list[tuple[float, float]],
    wall_pad: float,
    min_spacing: float,
) -> bool:
    """Ensure every generated table clears walls, entrance porch, central carpet, fixtures, and other tables."""
    if x < wall_pad or x > width - wall_pad or y < wall_pad or y > height - wall_pad:
        return False

    for px, py in placed:
        if ((x - px) ** 2 + (y - py) ** 2) ** 0.5 < min_spacing:
            return False

    # Keep-out rectangles scaled proportionally for compact vs estate halls
    aisle_half = min(2.6, width * 0.11)
    keep_outs = [
        # Central Royal Carpet Aisle
        (width / 2 - aisle_half, min(2.5, height * 0.16), width / 2 + aisle_half, height - 0.15, table_radius + 0.45),
        # South Entrance Porch / Foyer
        (width / 2 - min(5.5, width * 0.2), height - min(4.0, height * 0.22), width / 2 + min(5.5, width * 0.2), height, table_radius + 0.6),
        # North Mandap Stage
        (width / 2 - min(4.0, width * 0.18), 0.2, width / 2 + min(4.0, width * 0.18), min(2.35, height * 0.16), max(0.85, table_radius + 0.2)),
        # DJ Booth & Buffet
        (width * 0.2, 0.2, width * 0.35, min(1.35, height * 0.1), table_radius + 0.35),
        (width * 0.65, 0.25, width * 0.77, min(1.15, height * 0.1), table_radius + 0.35),
        # West Chai Bar & East Photo Booth
        (0.25, height * 0.36, min(1.15, width * 0.06), height * 0.5, table_radius + 0.35),
        (width - min(1.25, width * 0.06), height * 0.44, width - 0.25, height * 0.56, table_radius + 0.35),
        # Four corner trees
        (0.3, 0.3, min(2.3, width * 0.1), min(2.3, height * 0.14), max(0.8, table_radius + 0.1)),
        (width - min(2.3, width * 0.1), 0.3, width - 0.3, min(2.3, height * 0.14), max(0.8, table_radius + 0.1)),
        (0.3, height - min(2.4, height * 0.14), min(2.3, width * 0.1), height - 0.3, max(0.8, table_radius + 0.1)),
        (width - min(2.3, width * 0.1), height - min(2.4, height * 0.14), width - 0.3, height - 0.3, max(0.8, table_radius + 0.1)),
    ]
    for x1, y1, x2, y2, clearance in keep_outs:
        dx = max(x1 - x, 0.0, x - x2)
        dy = max(y1 - y, 0.0, y - y2)
        if (dx * dx + dy * dy) ** 0.5 < clearance:
            return False
    return True


def _generate_clean_table_positions(
    width: float,
    height: float,
    table_count: int,
    table_radius: float,
) -> list[tuple[float, float]]:
    """
    Place tables symmetrically across the West & East banquet wings with generous
    wall, porch, aisle, and inter-table clearance (never on walls, carpet, or porch).
    """
    wall_pad = min(max(3.6, table_radius + 2.4), width * 0.12, height * 0.15)
    min_spacing = min(2.0 * table_radius + 2.0, max(2.0 * table_radius + 0.6, min(width, height) * 0.22))
    aisle_half = min(3.8 + table_radius, width * 0.14 + table_radius)

    west_min_x = wall_pad
    west_max_x = max(west_min_x + 0.5, width / 2 - aisle_half)
    east_min_x = min(width - wall_pad - 0.5, width / 2 + aisle_half)
    east_max_x = width - wall_pad

    min_y = wall_pad
    max_y = max(min_y + 0.5, height - wall_pad)

    wing_cols = max(1, min(4, int(round((table_count / 2) ** 0.5))))
    rows = max(1, (table_count + (2 * wing_cols) - 1) // (2 * wing_cols))

    def linspace(a: float, b: float, count: int) -> list[float]:
        if count <= 1:
            return [(a + b) / 2.0]
        return [a + (b - a) * i / (count - 1) for i in range(count)]

    xs = linspace(west_min_x, west_max_x, wing_cols) + linspace(
        east_min_x, east_max_x, wing_cols
    )
    ys = linspace(min_y, max_y, rows)

    placed: list[tuple[float, float]] = []
    for y in ys:
        for x in xs:
            if len(placed) >= table_count:
                break
            rx, ry = round(x, 2), round(y, 2)
            if _is_table_position_clear(
                rx, ry, width, height, table_radius, placed, wall_pad, min_spacing
            ):
                placed.append((rx, ry))

    # Fallback dense scan with gradual spacing relaxation only for ultra-dense custom halls
    for factor in (1.0, 0.85, 0.7):
        if len(placed) >= table_count:
            break
        cur_spacing = max(2.0 * table_radius + 0.35, min_spacing * factor)
        cur_pad = max(table_radius + 0.4, wall_pad * factor)
        step = max(0.75, table_radius * 0.75)
        y = cur_pad
        while y <= height - cur_pad and len(placed) < table_count:
            x = cur_pad
            while x <= width - cur_pad and len(placed) < table_count:
                rx, ry = round(x, 2), round(y, 2)
                if _is_table_position_clear(
                    rx, ry, width, height, table_radius, placed, cur_pad, cur_spacing
                ):
                    placed.append((rx, ry))
                x += step
            y += step

    return placed


@app.post("/api/wedding/create", response_model=WeddingState)
def create_custom_wedding(
    req: CreateWeddingRequest,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    """Create a new custom wedding reception (distinct from sample demo data)."""
    table_radius = round(min(1.15, max(0.65, min(req.width, req.height) * 0.045)), 2)
    positions = _generate_clean_table_positions(
        width=req.width,
        height=req.height,
        table_count=req.table_count,
        table_radius=table_radius,
    )

    tables: list[TableConfig] = []
    for idx, (x, y) in enumerate(positions):
        acc = (
            req.accessible_seats_per_table
            if idx < req.accessible_table_count
            else 0
        )
        acc = min(acc, req.default_capacity)
        tables.append(
            TableConfig(
                table_id=f"T-{idx + 1:02d}",
                table_number=idx + 1,
                x=x,
                y=y,
                capacity=req.default_capacity,
                accessible_seats=acc,
            )
        )

    ent_length = round(min(11.0, max(4.5, req.width * 0.22)), 2)
    openings = [
        Opening(
            opening_id="OP-ENT-1",
            label="Main Entrance",
            kind="entrance",
            wall="south",
            offset=round(max(0.0, req.width / 2 - ent_length / 2), 2),
            length=ent_length,
        ),
        Opening(
            opening_id="OP-WIN-1",
            label="West Winter Window",
            kind="window",
            wall="west",
            offset=round(req.height * 0.25, 2),
            length=round(req.height * 0.4, 2),
        ),
        Opening(
            opening_id="OP-WIN-2",
            label="East Winter Window",
            kind="window",
            wall="east",
            offset=round(req.height * 0.25, 2),
            length=round(req.height * 0.4, 2),
        ),
    ]

    venue = VenueConfig(
        width=req.width,
        height=req.height,
        table_radius=table_radius,
        mandap_wall="north",
        thresholds=EnvThresholds(),
        openings=openings,
        tables=tables,
    )
    classified, thermal_field = compute_venue_thermodynamics(venue)
    now = _now_iso()
    state = WeddingState(
        wedding_id=f"wedding-{int(datetime.now(timezone.utc).timestamp())}",
        wedding_name=req.wedding_name.strip(),
        couple_names=req.couple_names.strip(),
        event_date=req.event_date.strip(),
        is_demo=False,
        updated_at=now,
        venue=venue,
        classified_tables=classified,
        thermal_field=thermal_field,
        guests=[],
        approved_plan=None,
        draft_proposal=None,
        solver_weights=SolverWeights(),
    )
    store.clear_history(owner_sub=user.sub)
    return _save_state(
        state,
        action="create_wedding",
        summary=f"Created reception '{state.wedding_name}' ({len(tables)} tables)",
        owner_sub=user.sub,
    )


@app.patch("/api/wedding/metadata", response_model=WeddingState)
def update_metadata(
    req: WeddingMetadataUpdate,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    state.wedding_name = req.wedding_name.strip()
    state.couple_names = req.couple_names.strip()
    state.event_date = req.event_date.strip()
    state.is_demo = False
    return _save_state(
        state,
        action="update_metadata",
        summary=f"Updated reception metadata for '{state.wedding_name}'",
        owner_sub=user.sub,
    )


@app.post("/api/wedding/reset-demo", response_model=WeddingState)
def reset_demo(user: AuthUser = Depends(get_current_user)) -> WeddingState:
    store.clear_history(owner_sub=user.sub)
    demo_state = build_demo_state(solve_initial_plan=True)
    return _save_state(
        demo_state,
        action="reset_demo",
        summary="Reset workspace to 400-guest demo reception",
        owner_sub=user.sub,
    )


@app.put("/api/venue", response_model=WeddingState)
def update_venue(
    venue: VenueConfig,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    state.venue = venue
    _refresh_plan_evaluation(state)
    return _save_state(
        state,
        action="update_venue",
        summary="Updated venue configuration",
        owner_sub=user.sub,
    )


@app.post("/api/venue/tables", response_model=WeddingState)
def add_table(
    table: TableConfig,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    if any(t.table_id == table.table_id for t in state.venue.tables):
        raise HTTPException(status_code=400, detail=f"Table ID '{table.table_id}' already exists.")
    state.venue.tables.append(table)
    _refresh_plan_evaluation(state)
    return _save_state(
        state,
        action="add_table",
        summary=f"Added Table #{table.table_number}",
        owner_sub=user.sub,
    )


@app.patch("/api/venue/tables/{table_id}", response_model=WeddingState)
def update_table(
    table_id: str,
    updated: TableConfig,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    for idx, t in enumerate(state.venue.tables):
        if t.table_id == table_id:
            state.venue.tables[idx] = updated
            _refresh_plan_evaluation(state)
            return _save_state(
                state,
                action="update_table",
                summary=f"Updated Table #{updated.table_number}",
                owner_sub=user.sub,
            )
    raise HTTPException(status_code=404, detail=f"Table '{table_id}' not found.")


@app.delete("/api/venue/tables/{table_id}", response_model=WeddingState)
def delete_table(
    table_id: str,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    before = len(state.venue.tables)
    state.venue.tables = [t for t in state.venue.tables if t.table_id != table_id]
    if len(state.venue.tables) == before:
        raise HTTPException(status_code=404, detail=f"Table '{table_id}' not found.")
    if state.approved_plan is not None:
        state.approved_plan.assignments = {
            gid: tid
            for gid, tid in state.approved_plan.assignments.items()
            if tid != table_id
        }
    _refresh_plan_evaluation(state)
    return _save_state(
        state,
        action="delete_table",
        summary=f"Deleted table {table_id}",
        owner_sub=user.sub,
    )


@app.post("/api/venue/openings", response_model=WeddingState)
def add_opening(
    opening: Opening,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    if any(o.opening_id == opening.opening_id for o in state.venue.openings):
        raise HTTPException(status_code=400, detail=f"Opening ID '{opening.opening_id}' already exists.")
    state.venue.openings.append(opening)
    _refresh_plan_evaluation(state)
    return _save_state(
        state,
        action="add_opening",
        summary=f"Added {opening.kind} '{opening.label}'",
        owner_sub=user.sub,
    )


@app.delete("/api/venue/openings/{opening_id}", response_model=WeddingState)
def delete_opening(
    opening_id: str,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    before = len(state.venue.openings)
    state.venue.openings = [o for o in state.venue.openings if o.opening_id != opening_id]
    if len(state.venue.openings) == before:
        raise HTTPException(status_code=404, detail=f"Opening '{opening_id}' not found.")
    _refresh_plan_evaluation(state)
    return _save_state(
        state,
        action="delete_opening",
        summary=f"Removed opening {opening_id}",
        owner_sub=user.sub,
    )


@app.get("/api/guests", response_model=list[Guest])
def list_guests(user: AuthUser = Depends(get_current_user)) -> list[Guest]:
    return _get_state(owner_sub=user.sub).guests


@app.post("/api/guests", response_model=WeddingState)
def create_guest(
    guest: Guest,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    if any(g.guest_id == guest.guest_id for g in state.guests):
        raise HTTPException(status_code=400, detail=f"Guest ID '{guest.guest_id}' already exists.")
    known_ids = {g.guest_id for g in state.guests} | {guest.guest_id}
    for ref in guest.must_not_sit_with:
        if ref not in known_ids:
            raise HTTPException(status_code=400, detail=f"Referenced guest_id '{ref}' does not exist.")

    if not guest.auth_token:
        guest.auth_token = generate_guest_auth_token(state.wedding_id, guest.guest_id)
    state.guests.append(guest)
    _refresh_plan_evaluation(state)
    return _save_state(
        state,
        action="create_guest",
        summary=f"Added guest {guest.name} ({guest.guest_id})",
        owner_sub=user.sub,
    )


@app.put("/api/guests/{guest_id}", response_model=WeddingState)
def update_guest(
    guest_id: str,
    guest: Guest,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    if guest.guest_id != guest_id:
        raise HTTPException(status_code=400, detail="guest_id mismatch.")
    known_ids = {g.guest_id for g in state.guests}
    for ref in guest.must_not_sit_with:
        if ref not in known_ids:
            raise HTTPException(status_code=400, detail=f"Referenced guest_id '{ref}' does not exist.")

    for idx, existing in enumerate(state.guests):
        if existing.guest_id == guest_id:
            if not guest.auth_token:
                guest.auth_token = existing.auth_token or generate_guest_auth_token(
                    state.wedding_id, guest_id
                )
            state.guests[idx] = guest
            if guest.rsvp_status != "confirmed":
                if state.approved_plan is not None:
                    state.approved_plan.assignments.pop(guest_id, None)
                if guest.rsvp_status == "declined":
                    revoke_passes_for_guests(store, state.wedding_id, [guest_id])
            _refresh_plan_evaluation(state)
            return _save_state(
                state,
                action="update_guest",
                summary=f"Updated guest {guest.name} ({guest.guest_id})",
                owner_sub=user.sub,
            )
    raise HTTPException(status_code=404, detail=f"Guest '{guest_id}' not found.")


@app.delete("/api/guests/{guest_id}", response_model=WeddingState)
def delete_guest(
    guest_id: str,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    before = len(state.guests)
    state.guests = [g for g in state.guests if g.guest_id != guest_id]
    if len(state.guests) == before:
        raise HTTPException(status_code=404, detail=f"Guest '{guest_id}' not found.")
    for g in state.guests:
        g.must_not_sit_with = [x for x in g.must_not_sit_with if x != guest_id]
    if state.approved_plan is not None:
        state.approved_plan.assignments.pop(guest_id, None)
    revoke_passes_for_guests(store, state.wedding_id, [guest_id])
    _refresh_plan_evaluation(state)
    return _save_state(
        state,
        action="delete_guest",
        summary=f"Removed guest {guest_id}",
        owner_sub=user.sub,
    )


@app.get("/api/guests/template.csv")
def download_template() -> Response:
    csv_text = generate_csv_template()
    return Response(
        content=csv_text,
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="shaadi_guests_template.csv"'},
    )


@app.get("/api/guests/export.csv")
def export_guests(user: AuthUser = Depends(get_current_user)) -> Response:
    state = _get_state(owner_sub=user.sub)
    csv_text = export_guests_csv(state.guests)
    return Response(
        content=csv_text,
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="shaadi_guests_export.csv"'},
    )


@app.post("/api/guests/import", response_model=CsvImportResponse)
async def import_guests(
    file: UploadFile = File(...),
    mode: Literal["replace", "merge"] = Form("replace"),
    user: AuthUser = Depends(get_current_user),
) -> CsvImportResponse:
    state = _get_state(owner_sub=user.sub)
    content = await file.read()
    resp, new_guests = parse_and_validate_guests_file(
        filename=file.filename or "guests.csv",
        content=content,
        existing_guests=state.guests,
        mode=mode,
    )
    if resp.success:
        state.guests = new_guests
        state.is_demo = False
        if mode == "replace":
            state.approved_plan = None
            state.draft_proposal = None
        else:
            _refresh_plan_evaluation(state)
        _save_state(
            state,
            action="import_guests",
            summary=f"CSV {mode}: {resp.imported_count} imported, {resp.updated_count} updated",
            owner_sub=user.sub,
        )
    return resp


@app.post("/api/solve", response_model=WeddingState)
def run_solver(
    req: OptimiseRequest,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    weights = req.weights or state.solver_weights
    state.solver_weights = weights
    classified, thermal_field = compute_venue_thermodynamics(state.venue)
    state.classified_tables = classified
    state.thermal_field = thermal_field

    prev_assignments = (
        state.approved_plan.assignments
        if (req.preserve_existing and state.approved_plan is not None)
        else None
    )

    plan = solve_seating(
        guests=state.guests,
        classified_tables=classified,
        weights=weights,
        previous_assignments=prev_assignments,
        status="draft" if req.as_proposal else "approved",
    )

    if plan.solve_status == "INFEASIBLE":
        # Store as a draft proposal with infeasibility report, never clobbering an approved plan
        state.draft_proposal = ProposalDiff(
            previous_plan_id=state.approved_plan.plan_id if state.approved_plan else None,
            proposed_plan=plan,
            added_count=0,
            moved_count=0,
            removed_count=0,
            unchanged_count=len(prev_assignments) if prev_assignments else 0,
            diffs=[],
        )
        return _save_state(
            state,
            action="solve_infeasible",
            summary="Optimisation infeasible; draft report stored",
            owner_sub=user.sub,
        )

    if req.as_proposal and state.approved_plan is not None:
        state.draft_proposal = _build_proposal_diff(
            guests=state.guests,
            classified_tables=classified,
            previous_plan=state.approved_plan,
            proposed_plan=plan,
        )
        summary = f"Generated seating proposal ({plan.metrics.overall_satisfaction_pct}%)"
    else:
        plan.status = "approved"
        state.approved_plan = plan
        state.draft_proposal = None
        summary = f"Solved seating plan ({plan.solve_status}, {plan.metrics.overall_satisfaction_pct}%)"

    return _save_state(state, action="solve", summary=summary, owner_sub=user.sub)


@app.post("/api/rsvp/late", response_model=WeddingState)
def handle_late_rsvp(
    req: LateRsvpRequest,
    user: AuthUser = Depends(get_current_user),
) -> WeddingState:
    """
    Apply late RSVP additions/status updates and generate a reviewable re-optimisation
    proposal preserving existing approved seats wherever possible.
    """
    state = _get_state(owner_sub=user.sub)
    weights = req.weights or state.solver_weights
    state.solver_weights = weights

    prev_draft = state.draft_proposal
    added_guest_ids = list(prev_draft.added_guest_ids) if prev_draft else []
    previous_rsvp_statuses = dict(prev_draft.previous_rsvp_statuses) if prev_draft else {}

    guest_map = {g.guest_id: g for g in state.guests}

    for ng in req.new_guests:
        if ng.guest_id in guest_map:
            raise HTTPException(
                status_code=400, detail=f"Guest ID '{ng.guest_id}' already exists."
            )
        if not ng.auth_token:
            ng.auth_token = generate_guest_auth_token(state.wedding_id, ng.guest_id)
        guest_map[ng.guest_id] = ng
        state.guests.append(ng)
        added_guest_ids.append(ng.guest_id)

    for gid, new_status in req.status_updates.items():
        if gid not in guest_map:
            raise HTTPException(status_code=404, detail=f"Guest '{gid}' not found.")
        if gid not in added_guest_ids and gid not in previous_rsvp_statuses:
            previous_rsvp_statuses[gid] = guest_map[gid].rsvp_status
        guest_map[gid].rsvp_status = new_status

    classified, thermal_field = compute_venue_thermodynamics(state.venue)
    state.classified_tables = classified
    state.thermal_field = thermal_field
    prev_plan = state.approved_plan
    prev_assignments = prev_plan.assignments if prev_plan is not None else None

    proposed = solve_seating(
        guests=state.guests,
        classified_tables=classified,
        weights=weights,
        previous_assignments=prev_assignments,
        status="draft",
    )

    if prev_plan is not None:
        # Leave approved_plan completely untouched until the organiser approves the proposal
        proposal = _build_proposal_diff(
            guests=state.guests,
            classified_tables=classified,
            previous_plan=prev_plan,
            proposed_plan=proposed,
        )
        proposal.added_guest_ids = added_guest_ids
        proposal.previous_rsvp_statuses = previous_rsvp_statuses
        state.draft_proposal = proposal
    else:
        if proposed.solve_status == "INFEASIBLE":
            proposal = _build_proposal_diff(
                guests=state.guests,
                classified_tables=classified,
                previous_plan=None,
                proposed_plan=proposed,
            )
            proposal.added_guest_ids = added_guest_ids
            proposal.previous_rsvp_statuses = previous_rsvp_statuses
            state.draft_proposal = proposal
        else:
            proposed.status = "approved"
            state.approved_plan = proposed
            state.draft_proposal = None

    return _save_state(
        state,
        action="late_rsvp",
        summary=f"Late RSVP update ({len(req.new_guests)} new, {len(req.status_updates)} status updates)",
        owner_sub=user.sub,
    )


@app.post("/api/proposal/approve", response_model=WeddingState)
def approve_proposal(user: AuthUser = Depends(get_current_user)) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    if state.draft_proposal is None:
        raise HTTPException(status_code=400, detail="No draft proposal to approve.")
    proposed = state.draft_proposal.proposed_plan
    if proposed.solve_status == "INFEASIBLE" or not proposed.hard_valid:
        raise HTTPException(
            status_code=400,
            detail="Cannot approve an infeasible or invalid seating proposal.",
        )
    proposed.status = "approved"
    proposed.updated_at = _now_iso()
    state.approved_plan = proposed
    state.draft_proposal = None
    non_confirmed = [g.guest_id for g in state.guests if g.rsvp_status != "confirmed"]
    if non_confirmed:
        revoke_passes_for_guests(store, state.wedding_id, non_confirmed)
    return _save_state(
        state,
        action="approve_proposal",
        summary="Approved draft seating proposal",
        owner_sub=user.sub,
    )


@app.post("/api/proposal/discard", response_model=WeddingState)
def discard_proposal(user: AuthUser = Depends(get_current_user)) -> WeddingState:
    state = _get_state(owner_sub=user.sub)
    if state.draft_proposal is not None:
        added_ids = set(state.draft_proposal.added_guest_ids)
        prev_rsvp = state.draft_proposal.previous_rsvp_statuses
        if added_ids:
            state.guests = [g for g in state.guests if g.guest_id not in added_ids]
            for g in state.guests:
                g.must_not_sit_with = [x for x in g.must_not_sit_with if x not in added_ids]
        if prev_rsvp:
            for g in state.guests:
                if g.guest_id in prev_rsvp:
                    g.rsvp_status = prev_rsvp[g.guest_id]
        state.draft_proposal = None
        _refresh_plan_evaluation(state)
    return _save_state(
        state,
        action="discard_proposal",
        summary="Discarded draft seating proposal",
        owner_sub=user.sub,
    )


@app.post("/api/plan/manual-move", response_model=ManualMoveResult)
def manual_move(
    req: ManualMoveRequest,
    user: AuthUser = Depends(get_current_user),
) -> ManualMoveResult:
    state = _get_state(owner_sub=user.sub)
    classified, thermal_field = compute_venue_thermodynamics(state.venue)
    state.classified_tables = classified
    state.thermal_field = thermal_field

    target_plan = (
        state.draft_proposal.proposed_plan
        if (req.apply_to == "draft" and state.draft_proposal is not None)
        else state.approved_plan
    )
    if target_plan is None:
        raise HTTPException(status_code=400, detail="No active seating plan to modify.")

    allowed, violations, new_assignments = validate_manual_move(
        guests=state.guests,
        classified_tables=classified,
        current_assignments=target_plan.assignments,
        guest_id=req.guest_id,
        target_table_id=req.target_table_id,
        swap_with_guest_id=req.swap_with_guest_id,
    )

    if not allowed:
        return ManualMoveResult(
            allowed=False,
            message="Manual move blocked because it violates one or more hard seating constraints.",
            violations=violations,
            updated_plan=None,
        )

    hard_valid, val_violations, summaries, sat, unsat, metrics = evaluate_seating_plan(
        guests=state.guests,
        classified_tables=classified,
        assignments=new_assignments,
        weights=state.solver_weights,
    )
    target_plan.assignments = new_assignments
    target_plan.table_summaries = summaries
    target_plan.unoccupied_seats_total = sum(s.unoccupied_seats for s in summaries)
    target_plan.hard_valid = hard_valid
    target_plan.hard_violations = val_violations
    target_plan.satisfied_preferences = sat
    target_plan.unsatisfied_preferences = unsat
    target_plan.metrics = metrics
    target_plan.solve_status = "MANUAL"
    target_plan.updated_at = _now_iso()

    _save_state(
        state,
        action="manual_move",
        summary=f"Manually moved {req.guest_id} to {req.target_table_id}",
        owner_sub=user.sub,
    )
    return ManualMoveResult(
        allowed=True,
        message=(
            "Guest seating updated."
            if hard_valid
            else "Guest seating updated (constraint warning recorded on plan)."
        ),
        violations=val_violations,
        updated_plan=target_plan,
    )


@app.get("/api/passes", response_model=list[GuestPassRecord])
def list_guest_passes(user: AuthUser = Depends(get_current_user)) -> list[GuestPassRecord]:
    state = _get_state(owner_sub=user.sub)
    return store.list_passes(state.wedding_id)


@app.get("/api/passes/{guest_id}/qr")
def get_guest_qr_pass(
    guest_id: str,
    rotate: bool = False,
    user: AuthUser = Depends(get_current_user),
) -> dict[str, Any]:
    state = _get_state(owner_sub=user.sub)
    guest = next((g for g in state.guests if g.guest_id == guest_id), None)
    if guest is None:
        raise HTTPException(status_code=404, detail=f"Guest '{guest_id}' not found.")
    rec, token = issue_or_refresh_pass(
        store,
        state.wedding_id,
        guest,
        rotate=rotate,
        owner_sub=user.sub,
    )
    return {
        "guest_id": guest.guest_id,
        "guest_name": guest.name,
        "group": guest.group,
        "rsvp_status": guest.rsvp_status,
        "token": token,
        "qr_data_url": generate_qr_data_url(token),
        "pass_record": rec.model_dump(),
    }


@app.post("/api/passes/verify", response_model=QrVerifyResponse)
def verify_guest_qr_pass(
    req: QrVerifyRequest,
    user: AuthUser = Depends(get_current_user),
) -> QrVerifyResponse:
    state = _get_state(owner_sub=user.sub)
    result, needs_reseat = verify_qr_at_admin_scanner(
        store, state, req.token, mark_checked_in=req.mark_checked_in
    )
    if result.authorized and needs_reseat:
        classified, thermal_field = compute_venue_thermodynamics(state.venue)
        state.classified_tables = classified
        state.thermal_field = thermal_field
        prev_assign = state.approved_plan.assignments if state.approved_plan else None
        plan = solve_seating(
            guests=state.guests,
            classified_tables=classified,
            weights=state.solver_weights,
            previous_assignments=prev_assign,
            status="approved",
        )
        if plan.solve_status != "INFEASIBLE":
            state.approved_plan = plan
            state.draft_proposal = None
        _save_state(
            state,
            action="qr_checkin_confirm",
            summary=f"QR scan confirmed & seated {result.guest_name} ({result.guest_id})",
            owner_sub=user.sub,
        )
    return result


def _extract_owner_sub_from_token(token: str) -> str:
    try:
        claims = decode_guest_auth_token(token)
        return str(claims.get("osub") or "local-user")
    except Exception:
        return "local-user"


@app.get("/api/rsvp/public", response_model=PublicRsvpInfoResponse)
def public_rsvp_info(token: str) -> PublicRsvpInfoResponse:
    """Public guest invitation lookup using their signed DB token (no admin auth required)."""
    owner_sub = _extract_owner_sub_from_token(token)
    try:
        state = _get_state(owner_sub=owner_sub)
    except Exception:
        return PublicRsvpInfoResponse(valid=False, reason="Wedding workspace not found.")
    return get_public_rsvp_info(store, state, token)


@app.post("/api/rsvp/public/respond", response_model=PublicRsvpInfoResponse)
def public_rsvp_respond(req: PublicRsvpRespondRequest) -> PublicRsvpInfoResponse:
    """
    Public guest self-service RSVP endpoint (Accept -> 'confirmed', Decline -> 'declined').
    Requires valid guest DB token; auto-seats immediately when confirmed or frees seat when declined.
    """
    owner_sub = _extract_owner_sub_from_token(req.token)
    try:
        state = _get_state(owner_sub=owner_sub)
    except Exception:
        return PublicRsvpInfoResponse(valid=False, reason="Wedding workspace not found.")

    guest, pass_rec, err = resolve_guest_from_token(store, state, req.token)
    if err or guest is None or pass_rec is None:
        return PublicRsvpInfoResponse(valid=False, reason=err or "Invalid RSVP token.")

    guest.rsvp_status = req.response
    if req.response == "declined" and state.approved_plan is not None:
        state.approved_plan.assignments.pop(guest.guest_id, None)

    classified, thermal_field = compute_venue_thermodynamics(state.venue)
    state.classified_tables = classified
    state.thermal_field = thermal_field
    prev_assign = state.approved_plan.assignments if state.approved_plan else None
    plan = solve_seating(
        guests=state.guests,
        classified_tables=classified,
        weights=state.solver_weights,
        previous_assignments=prev_assign,
        status="approved",
    )
    if plan.solve_status != "INFEASIBLE":
        state.approved_plan = plan
        state.draft_proposal = None

    _save_state(
        state,
        action="guest_email_rsvp",
        summary=f"Guest {guest.name} ({guest.guest_id}) responded '{req.response}' via email link",
        owner_sub=owner_sub,
        actor="guest_rsvp",
    )
    return get_public_rsvp_info(store, state, req.token)


@app.post("/api/invitations/send", response_model=InvitationSendResponse)
def send_guest_invitations(
    req: InvitationSendRequest,
    user: AuthUser = Depends(get_current_user),
) -> InvitationSendResponse:
    state = _get_state(owner_sub=user.sub)
    resp = send_invitations(store, state, req, owner_sub=user.sub)
    if resp.tokens_generated > 0:
        _save_state(
            state,
            action="issue_invite_tokens",
            summary=f"Issued {resp.tokens_generated} guest invitation token(s)",
            owner_sub=user.sub,
        )
    return resp


@app.post("/api/agent/chat", response_model=AgentChatResponse)
def agent_chat(
    req: AgentChatRequest,
    user: AuthUser = Depends(get_current_user),
) -> AgentChatResponse:
    return run_agent_turn(
        store=store,
        owner_sub=user.sub,
        default_state_factory=_default_state_factory,
        message=req.message,
        history=req.history,
    )


# Optionally serve built frontend static assets if present
FRONTEND_DIST = Path(__file__).resolve().parents[2] / "frontend" / "dist"
if FRONTEND_DIST.exists() and (FRONTEND_DIST / "index.html").exists():
    app.mount("/", StaticFiles(directory=str(FRONTEND_DIST), html=True), name="static")
