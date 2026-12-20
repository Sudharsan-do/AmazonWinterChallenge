from __future__ import annotations

from collections.abc import AsyncIterator
import difflib
import logging
import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

from strands import Agent, tool
from strands.models.bedrock import BedrockModel

from .constraints import evaluate_seating_plan, validate_manual_move
from .env_classifier import compute_venue_thermodynamics
from .mailer import send_invitations
from .models import (
    AgentChatResponse,
    AgentSeatDiff,
    EnvZone,
    Guest,
    GuestMoveDiff,
    InvitationSendRequest,
    RsvpStatus,
    WeddingState,
)
from .persistence import StateStoreProtocol
from .qr_passes import revoke_passes_for_guests
from .solver import solve_seating
from .token_registry import generate_guest_auth_token


DEFAULT_BEDROCK_MODEL_ID = "in.anthropic.claude-haiku-4-5-20251001-v1:0"
DEFAULT_GEMINI_MODEL_ID = "gemini-3.5-flash-lite"

logger = logging.getLogger(__name__)
_CACHED_GEMINI_API_KEY: Optional[str] = None


def _resolve_gemini_api_key() -> str:
    """
    Resolve the Gemini API key:
    1) GEMINI_API_KEY env var (local dev / explicit override)
    2) AWS Secrets Manager via GEMINI_SECRET_ARN (cached per warm container)
    """
    global _CACHED_GEMINI_API_KEY
    env_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if env_key:
        return env_key
    if _CACHED_GEMINI_API_KEY:
        return _CACHED_GEMINI_API_KEY

    secret_arn = os.environ.get("GEMINI_SECRET_ARN", "").strip()
    if secret_arn:
        try:
            import boto3

            region = (
                os.environ.get("AWS_REGION")
                or os.environ.get("AWS_DEFAULT_REGION")
                or "ap-south-1"
            )
            client = boto3.client("secretsmanager", region_name=region)
            resp = client.get_secret_value(SecretId=secret_arn)
            val = (resp.get("SecretString") or "").strip()
            if val:
                _CACHED_GEMINI_API_KEY = val
                return val
        except Exception as exc:
            logger.warning("Unable to read GEMINI_SECRET_ARN from Secrets Manager (%s).", exc)
    return ""


def _load_local_env() -> None:
    """Load local backend/.env when running outside pytest so secrets stay untracked."""
    if os.environ.get("PYTEST_CURRENT_TEST"):
        return
    env_path = Path(__file__).resolve().parents[1] / ".env"
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))


@dataclass
class AgentExecutionContext:
    store: StateStoreProtocol
    owner_sub: str
    default_state_factory: Any
    actions_taken: list[dict[str, Any]] = field(default_factory=list)

    def load(self) -> WeddingState:
        return self.store.load_state(
            default_factory=self.default_state_factory,
            owner_sub=self.owner_sub,
        )

    def save(
        self,
        state: WeddingState,
        action: str,
        summary: str,
        reverted_version: Optional[int] = None,
    ) -> WeddingState:
        return self.store.save_state(
            state,
            action=action,
            actor="strands_agent",
            summary=summary,
            owner_sub=self.owner_sub,
            reverted_version=reverted_version,
        )

    def record(self, tool_name: str, detail: dict[str, Any]) -> None:
        self.actions_taken.append({"tool": tool_name, **detail})


def _clean_group_query(text: str) -> str:
    return re.sub(r"\b(the|family|group)\b", "", text.lower()).strip()


def _match_group_name(state: WeddingState, query: str) -> tuple[Optional[str], list[str]]:
    """
    Resolve a family/friend group name.
    Returns (exact_or_unambiguous_match, fuzzy_suggestions).
    Exact/substring matches resolve immediately; near-misses (e.g. 'srivastva')
    return fuzzy candidates so the copilot asks the user to confirm first.
    """
    raw = query.strip().lower()
    q = _clean_group_query(query)
    groups = sorted({g.group for g in state.guests if g.group})
    if not groups or not (q or raw):
        return None, []

    for grp in groups:
        if grp.lower() == raw or (q and _clean_group_query(grp) == q):
            return grp, []
    for grp in groups:
        if q and q in grp.lower():
            return grp, []

    q_tokens = [tok for tok in q.split() if len(tok) >= 3]
    for grp in groups:
        grp_low = grp.lower()
        if any(tok in grp_low for tok in q_tokens):
            return grp, []

    # Fuzzy similarity pass (handles typos like 'srivastva' / 'srivatsva' -> 'Srivastava Family')
    scored: list[tuple[float, str]] = []
    target_q = q or raw
    for grp in groups:
        clean_grp = _clean_group_query(grp) or grp.lower()
        ratio_clean = difflib.SequenceMatcher(None, target_q, clean_grp).ratio()
        ratio_full = difflib.SequenceMatcher(None, raw, grp.lower()).ratio()
        best_tok = max(
            (difflib.SequenceMatcher(None, target_q, tok).ratio() for tok in clean_grp.split()),
            default=0.0,
        )
        score = max(ratio_clean, ratio_full, best_tok)
        if score >= 0.64:
            scored.append((score, grp))

    scored.sort(key=lambda item: item[0], reverse=True)
    return None, [grp for _, grp in scored[:3]]


def _resolve_group_name(state: WeddingState, query: str) -> Optional[str]:
    """Match a family/friend group name strictly (without guessing typos)."""
    exact, _ = _match_group_name(state, query)
    return exact


def _match_guest_candidates(state: WeddingState, query: str) -> tuple[list[Guest], list[str]]:
    """Find exact/substring guest matches, or return fuzzy name suggestions on typos."""
    ql = query.strip().lower()
    if not ql:
        return [], []
    exact = [
        g
        for g in state.guests
        if ql == g.guest_id.lower()
        or ql in g.name.lower()
        or (g.email and ql == g.email.lower())
    ]
    if exact:
        return exact, []

    scored: list[tuple[float, str]] = []
    for g in state.guests:
        name_low = g.name.lower()
        ratio_full = difflib.SequenceMatcher(None, ql, name_low).ratio()
        best_tok = max(
            (difflib.SequenceMatcher(None, ql, tok).ratio() for tok in name_low.split()),
            default=0.0,
        )
        score = max(ratio_full, best_tok)
        if score >= 0.72:
            scored.append((score, g.name))

    scored.sort(key=lambda item: item[0], reverse=True)
    seen: list[str] = []
    for _, name in scored:
        if name not in seen:
            seen.append(name)
        if len(seen) >= 3:
            break
    return [], seen


def _compute_agent_seat_diff(
    before: WeddingState,
    after: WeddingState,
) -> Optional[AgentSeatDiff]:
    """Compare before/after approved seating plans to show exact additions, moves, and removals."""
    prev_map = before.approved_plan.assignments if before.approved_plan else {}
    new_map = after.approved_plan.assignments if after.approved_plan else {}

    tnum_by_id = {t.table_id: t.table_number for t in before.classified_tables}
    for t in after.classified_tables:
        tnum_by_id[t.table_id] = t.table_number

    guest_by_id = {g.guest_id: g for g in before.guests}
    for g in after.guests:
        guest_by_id[g.guest_id] = g

    all_ids = sorted(set(prev_map.keys()) | set(new_map.keys()))
    diffs: list[GuestMoveDiff] = []
    added = moved = removed = unchanged = 0

    for gid in all_ids:
        prev_tid = prev_map.get(gid)
        new_tid = new_map.get(gid)
        if prev_tid == new_tid:
            unchanged += 1
            continue
        g = guest_by_id.get(gid)
        gname = g.name if g else gid
        grp = g.group if g else None
        if prev_tid is None and new_tid is not None:
            change_type = "added"
            added += 1
        elif prev_tid is not None and new_tid is None:
            change_type = "removed"
            removed += 1
        else:
            change_type = "moved"
            moved += 1
        diffs.append(
            GuestMoveDiff(
                guest_id=gid,
                guest_name=gname,
                group=grp,
                from_table_id=prev_tid,
                from_table_number=tnum_by_id.get(prev_tid) if prev_tid else None,
                to_table_id=new_tid,
                to_table_number=tnum_by_id.get(new_tid) if new_tid else None,
                change_type=change_type,  # type: ignore[arg-type]
            )
        )

    if added == 0 and moved == 0 and removed == 0:
        return None

    order = {"added": 0, "moved": 1, "removed": 2, "unchanged": 3}
    diffs.sort(key=lambda d: (order[d.change_type], d.group or "", d.guest_name))
    return AgentSeatDiff(
        added_count=added,
        moved_count=moved,
        removed_count=removed,
        unchanged_count=unchanged,
        diffs=diffs,
    )


def _build_tools(ctx: AgentExecutionContext) -> list[Any]:
    @tool
    def get_wedding_overview() -> dict[str, Any]:
        """Get current wedding summary, guest RSVP counts, seat capacity, and state version."""
        state = ctx.load()
        confirmed = sum(1 for g in state.guests if g.rsvp_status == "confirmed")
        pending = sum(1 for g in state.guests if g.rsvp_status == "pending")
        declined = sum(1 for g in state.guests if g.rsvp_status == "declined")
        total_cap = sum(t.capacity for t in state.classified_tables)
        overview = {
            "version": state.version,
            "wedding_id": state.wedding_id,
            "wedding_name": state.wedding_name,
            "confirmed_guests": confirmed,
            "pending_guests": pending,
            "declined_guests": declined,
            "total_tables": len(state.classified_tables),
            "total_capacity": total_cap,
            "has_approved_plan": state.approved_plan is not None,
            "has_draft_proposal": state.draft_proposal is not None,
            "satisfaction_pct": (
                state.approved_plan.metrics.overall_satisfaction_pct
                if state.approved_plan
                else None
            ),
        }
        ctx.record("get_wedding_overview", {"version": state.version})
        return overview

    @tool
    def search_guests(
        query: str = "",
        group: str = "",
        rsvp_status: str = "",
    ) -> dict[str, Any]:
        """Search guests by name, ID, group, or RSVP status and show their current table (with fuzzy typo suggestions)."""
        state = ctx.load()
        assignments = state.approved_plan.assignments if state.approved_plan else {}
        tnum_by_id = {t.table_id: t.table_number for t in state.classified_tables}
        q = query.strip().lower()
        gq = group.strip().lower()
        rq = rsvp_status.strip().lower()

        results: list[dict[str, Any]] = []
        for g in state.guests:
            if rq and g.rsvp_status != rq:
                continue
            if gq and (not g.group or gq not in g.group.lower()):
                continue
            if q and not (
                q in g.name.lower()
                or q in g.guest_id.lower()
                or (g.group and q in g.group.lower())
                or (g.role_note and q in g.role_note.lower())
            ):
                continue
            tid = assignments.get(g.guest_id)
            results.append(
                {
                    "guest_id": g.guest_id,
                    "name": g.name,
                    "group": g.group,
                    "rsvp_status": g.rsvp_status,
                    "wheelchair_required": g.wheelchair_required,
                    "draught_free_required": g.draught_free_required,
                    "table_id": tid,
                    "table_number": tnum_by_id.get(tid) if tid else None,
                }
            )
        ctx.record("search_guests", {"count": len(results), "query": query, "group": group})
        if results:
            return {"matches": results[:30], "total_matches": len(results)}

        suggestions: list[str] = []
        if query.strip():
            _, grp_sugg = _match_group_name(state, query)
            _, guest_sugg = _match_guest_candidates(state, query)
            suggestions = list(dict.fromkeys(grp_sugg + guest_sugg))
        elif group.strip():
            _, suggestions = _match_group_name(state, group)

        return {
            "matches": [],
            "total_matches": 0,
            "needs_confirmation": bool(suggestions),
            "did_you_mean": suggestions,
        }

    @tool
    def get_table_details(table_number: int) -> dict[str, Any]:
        """Inspect a specific table's thermal zone, wheelchair capacity, and seated guests."""
        state = ctx.load()
        table = next(
            (t for t in state.classified_tables if t.table_number == table_number),
            None,
        )
        if table is None:
            return {"error": f"Table #{table_number} not found."}
        assignments = state.approved_plan.assignments if state.approved_plan else {}
        guest_by_id = {g.guest_id: g for g in state.guests}
        seated = [
            {
                "guest_id": gid,
                "name": guest_by_id[gid].name,
                "group": guest_by_id[gid].group,
                "wheelchair_required": guest_by_id[gid].wheelchair_required,
            }
            for gid, tid in assignments.items()
            if tid == table.table_id and gid in guest_by_id
        ]
        ctx.record("get_table_details", {"table_number": table_number})
        return {
            "table_id": table.table_id,
            "table_number": table.table_number,
            "capacity": table.capacity,
            "accessible_seats": table.accessible_seats,
            "effective_env": table.effective_env,
            "effective_temp_c": table.effective_temp_c,
            "seated_guests": seated,
        }

    @tool
    def mark_family_arrived_and_seat(
        group_query: str,
        auto_approve: bool = True,
    ) -> dict[str, Any]:
        """
        Mark a family or social group as confirmed (if pending/unseated) and find seats
        for them using incremental OR-Tools solving while preserving existing guests' seats.
        """
        state = ctx.load()
        resolved, suggestions = _match_group_name(state, group_query)
        if not resolved:
            if suggestions:
                return {
                    "success": False,
                    "needs_confirmation": True,
                    "query": group_query,
                    "suggestions": suggestions,
                    "error": (
                        f"No exact group matching '{group_query}' found. "
                        f"Did you mean {suggestions[0]}? Ask the user to confirm before seating."
                    ),
                }
            return {"success": False, "error": f"No group matching '{group_query}' found."}

        members = [g for g in state.guests if g.group == resolved]
        newly_confirmed: list[str] = []
        for g in members:
            if g.rsvp_status != "confirmed":
                g.rsvp_status = "confirmed"
                newly_confirmed.append(g.guest_id)

        classified, thermal_field = compute_venue_thermodynamics(state.venue)
        state.classified_tables = classified
        state.thermal_field = thermal_field
        prev_assignments = (
            state.approved_plan.assignments if state.approved_plan else None
        )
        plan = solve_seating(
            guests=state.guests,
            classified_tables=classified,
            weights=state.solver_weights,
            previous_assignments=prev_assignments,
            status="approved" if auto_approve else "draft",
        )
        if plan.solve_status == "INFEASIBLE":
            return {
                "success": False,
                "group": resolved,
                "error": "Could not seat group without violating hard constraints.",
                "reasons": plan.infeasibility_reasons,
            }

        if auto_approve or state.approved_plan is None:
            plan.status = "approved"
            state.approved_plan = plan
            state.draft_proposal = None
        else:
            from .main import _build_proposal_diff

            state.draft_proposal = _build_proposal_diff(
                guests=state.guests,
                classified_tables=classified,
                previous_plan=state.approved_plan,
                proposed_plan=plan,
            )

        summary = (
            f"Confirmed & seated {resolved} ({len(members)} members; "
            f"{len(newly_confirmed)} newly confirmed)"
        )
        saved = ctx.save(state, action="agent_seat_group", summary=summary)

        tnum_by_id = {t.table_id: t.table_number for t in saved.classified_tables}
        seat_map = [
            {
                "guest_id": g.guest_id,
                "name": g.name,
                "table_id": plan.assignments.get(g.guest_id),
                "table_number": tnum_by_id.get(plan.assignments.get(g.guest_id, "")),
            }
            for g in members
        ]
        res = {
            "success": True,
            "version": saved.version,
            "group": resolved,
            "newly_confirmed_ids": newly_confirmed,
            "seats": seat_map,
        }
        ctx.record("mark_family_arrived_and_seat", res)
        return res

    @tool
    def add_new_guest_and_seat(
        name: str,
        group: str = "Walk-in Guests",
        email: str = "",
        group_priority: str = "normal",
        wheelchair_required: bool = False,
        draught_free_required: bool = False,
        auto_seat: bool = True,
    ) -> dict[str, Any]:
        """Add a brand-new walk-in guest and optionally seat them incrementally."""
        state = ctx.load()
        existing_nums = [
            int(m.group(1))
            for g in state.guests
            if (m := re.match(r"G-(\d+)", g.guest_id))
        ]
        next_num = (max(existing_nums) + 1) if existing_nums else (len(state.guests) + 1)
        gid = f"G-{next_num:03d}"
        prio = group_priority if group_priority in ("none", "normal", "strong") else "normal"

        guest = Guest(
            guest_id=gid,
            name=name.strip(),
            email=email.strip() or None,
            group=group.strip() or None,
            group_priority=prio,  # type: ignore[arg-type]
            rsvp_status="confirmed",
            wheelchair_required=wheelchair_required,
            draught_free_required=draught_free_required,
            role_note="Added via Strands Agent",
            auth_token=generate_guest_auth_token(state.wedding_id, gid),
        )
        state.guests.append(guest)

        assigned_table_num: Optional[int] = None
        if auto_seat:
            classified, thermal_field = compute_venue_thermodynamics(state.venue)
            state.classified_tables = classified
            state.thermal_field = thermal_field
            prev_assignments = state.approved_plan.assignments if state.approved_plan else None
            plan = solve_seating(
                guests=state.guests,
                classified_tables=classified,
                weights=state.solver_weights,
                previous_assignments=prev_assignments,
                status="approved",
            )
            if plan.solve_status == "INFEASIBLE":
                return {
                    "success": False,
                    "error": "No feasible seat found for walk-in guest.",
                    "reasons": plan.infeasibility_reasons,
                }
            state.approved_plan = plan
            state.draft_proposal = None
            tid = plan.assignments.get(gid)
            tnum_by_id = {t.table_id: t.table_number for t in classified}
            assigned_table_num = tnum_by_id.get(tid) if tid else None

        saved = ctx.save(
            state,
            action="agent_add_guest",
            summary=f"Added walk-in guest {guest.name} ({gid})",
        )
        res = {
            "success": True,
            "version": saved.version,
            "guest_id": gid,
            "name": guest.name,
            "group": guest.group,
            "table_number": assigned_table_num,
        }
        ctx.record("add_new_guest_and_seat", res)
        return res

    @tool
    def update_guest_rsvp(
        guest_ids: list[str],
        new_rsvp_status: str,
        re_solve: bool = True,
    ) -> dict[str, Any]:
        """Update RSVP status ('confirmed', 'pending', or 'declined') for one or more guest IDs."""
        if new_rsvp_status not in ("confirmed", "pending", "declined"):
            return {"success": False, "error": "Invalid rsvp_status"}
        state = ctx.load()
        gmap = {g.guest_id: g for g in state.guests}
        missing = [gid for gid in guest_ids if gid not in gmap]
        if missing:
            return {"success": False, "error": f"Unknown guest IDs: {missing}"}

        for gid in guest_ids:
            gmap[gid].rsvp_status = new_rsvp_status  # type: ignore[assignment]
            if new_rsvp_status != "confirmed" and state.approved_plan is not None:
                state.approved_plan.assignments.pop(gid, None)

        if new_rsvp_status != "confirmed":
            revoke_passes_for_guests(ctx.store, state.wedding_id, guest_ids)

        if re_solve:
            classified, thermal_field = compute_venue_thermodynamics(state.venue)
            state.classified_tables = classified
            state.thermal_field = thermal_field
            prev = state.approved_plan.assignments if state.approved_plan else None
            plan = solve_seating(
                guests=state.guests,
                classified_tables=classified,
                weights=state.solver_weights,
                previous_assignments=prev,
                status="approved",
            )
            if plan.solve_status != "INFEASIBLE":
                state.approved_plan = plan

        saved = ctx.save(
            state,
            action="agent_update_rsvp",
            summary=f"Set {len(guest_ids)} guest(s) to {new_rsvp_status}",
        )
        res = {"success": True, "version": saved.version, "updated_ids": guest_ids}
        ctx.record("update_guest_rsvp", res)
        return res

    @tool
    def manual_move_guest(
        guest_id: str,
        target_table_number: int,
        swap_with_guest_id: str = "",
    ) -> dict[str, Any]:
        """Move a seated guest to another table (optionally swapping with another guest)."""
        state = ctx.load()
        if state.approved_plan is None:
            return {"success": False, "error": "No approved seating plan exists yet."}
        target_table = next(
            (t for t in state.classified_tables if t.table_number == target_table_number),
            None,
        )
        if target_table is None:
            return {"success": False, "error": f"Table #{target_table_number} not found."}

        allowed, violations, new_assign = validate_manual_move(
            guests=state.guests,
            classified_tables=state.classified_tables,
            current_assignments=state.approved_plan.assignments,
            guest_id=guest_id,
            target_table_id=target_table.table_id,
            swap_with_guest_id=swap_with_guest_id or None,
        )
        if not allowed:
            return {
                "success": False,
                "violations": [v.model_dump() for v in violations],
            }

        hard_valid, remaining_violations, summaries, sat, unsat, metrics = evaluate_seating_plan(
            guests=state.guests,
            classified_tables=state.classified_tables,
            assignments=new_assign,
            weights=state.solver_weights,
        )
        state.approved_plan.assignments = new_assign
        state.approved_plan.table_summaries = summaries
        state.approved_plan.unoccupied_seats_total = sum(s.unoccupied_seats for s in summaries)
        state.approved_plan.hard_valid = hard_valid
        state.approved_plan.hard_violations = remaining_violations
        state.approved_plan.satisfied_preferences = sat
        state.approved_plan.unsatisfied_preferences = unsat
        state.approved_plan.metrics = metrics
        state.approved_plan.solve_status = "MANUAL"

        saved = ctx.save(
            state,
            action="agent_manual_move",
            summary=f"Moved {guest_id} to Table #{target_table_number}",
        )
        res = {
            "success": True,
            "version": saved.version,
            "guest_id": guest_id,
            "target_table_number": target_table_number,
        }
        ctx.record("manual_move_guest", res)
        return res

    @tool
    def swap_tables(
        table_a_number: int,
        table_b_number: int,
    ) -> dict[str, Any]:
        """
        Atomically swap ALL seated guests between two tables in one step (e.g. move everyone
        from Table #52 to Table #13 and everyone from Table #13 to Table #52).
        """
        if table_a_number == table_b_number:
            return {"success": False, "error": "Please specify two different table numbers."}
        state = ctx.load()
        if state.approved_plan is None:
            return {"success": False, "error": "No approved seating plan exists yet."}

        t_by_num = {t.table_number: t for t in state.classified_tables}
        table_a = t_by_num.get(table_a_number)
        table_b = t_by_num.get(table_b_number)
        if table_a is None or table_b is None:
            missing = [n for n, t in ((table_a_number, table_a), (table_b_number, table_b)) if t is None]
            return {"success": False, "error": f"Table(s) not found: {missing}"}

        new_assign = dict(state.approved_plan.assignments)
        gmap = {g.guest_id: g for g in state.guests}
        a_guests = [gid for gid, tid in new_assign.items() if tid == table_a.table_id]
        b_guests = [gid for gid, tid in new_assign.items() if tid == table_b.table_id]

        for gid in a_guests:
            new_assign[gid] = table_b.table_id
        for gid in b_guests:
            new_assign[gid] = table_a.table_id

        classified, thermal_field = compute_venue_thermodynamics(state.venue)
        state.classified_tables = classified
        state.thermal_field = thermal_field
        hard_valid, violations, summaries, sat, unsat, metrics = evaluate_seating_plan(
            guests=state.guests,
            classified_tables=classified,
            assignments=new_assign,
            weights=state.solver_weights,
        )
        state.approved_plan.assignments = new_assign
        state.approved_plan.table_summaries = summaries
        state.approved_plan.unoccupied_seats_total = sum(s.unoccupied_seats for s in summaries)
        state.approved_plan.hard_valid = hard_valid
        state.approved_plan.hard_violations = violations
        state.approved_plan.satisfied_preferences = sat
        state.approved_plan.unsatisfied_preferences = unsat
        state.approved_plan.metrics = metrics
        state.approved_plan.solve_status = "MANUAL"

        saved = ctx.save(
            state,
            action="agent_swap_tables",
            summary=(
                f"Swapped Table #{table_a_number} ({len(a_guests)} guests) "
                f"<-> Table #{table_b_number} ({len(b_guests)} guests)"
            ),
        )
        res = {
            "success": True,
            "version": saved.version,
            "table_a_number": table_a_number,
            "table_b_number": table_b_number,
            "moved_from_a_to_b": [gmap[gid].name for gid in a_guests if gid in gmap],
            "moved_from_b_to_a": [gmap[gid].name for gid in b_guests if gid in gmap],
            "total_moved": len(a_guests) + len(b_guests),
            "hard_valid": hard_valid,
            "violation_count": len(violations),
            "violations": [v.model_dump() for v in violations],
        }
        ctx.record("swap_tables", {
            "table_a": table_a_number,
            "table_b": table_b_number,
            "moved": res["total_moved"],
            "hard_valid": hard_valid,
        })
        return res

    @tool
    def move_table_guests(
        source_table_number: int,
        target_table_number: int,
    ) -> dict[str, Any]:
        """
        Atomically move ALL seated guests from one table to another table (one-way bulk move).
        """
        if source_table_number == target_table_number:
            return {"success": False, "error": "Source and target tables must be different."}
        state = ctx.load()
        if state.approved_plan is None:
            return {"success": False, "error": "No approved seating plan exists yet."}

        t_by_num = {t.table_number: t for t in state.classified_tables}
        src = t_by_num.get(source_table_number)
        dst = t_by_num.get(target_table_number)
        if src is None or dst is None:
            missing = [n for n, t in ((source_table_number, src), (target_table_number, dst)) if t is None]
            return {"success": False, "error": f"Table(s) not found: {missing}"}

        new_assign = dict(state.approved_plan.assignments)
        gmap = {g.guest_id: g for g in state.guests}
        moving = [gid for gid, tid in new_assign.items() if tid == src.table_id]
        if not moving:
            return {
                "success": True,
                "version": state.version,
                "moved_count": 0,
                "message": f"Table #{source_table_number} has no seated guests.",
            }

        for gid in moving:
            new_assign[gid] = dst.table_id

        classified, thermal_field = compute_venue_thermodynamics(state.venue)
        state.classified_tables = classified
        state.thermal_field = thermal_field
        hard_valid, violations, summaries, sat, unsat, metrics = evaluate_seating_plan(
            guests=state.guests,
            classified_tables=classified,
            assignments=new_assign,
            weights=state.solver_weights,
        )
        state.approved_plan.assignments = new_assign
        state.approved_plan.table_summaries = summaries
        state.approved_plan.unoccupied_seats_total = sum(s.unoccupied_seats for s in summaries)
        state.approved_plan.hard_valid = hard_valid
        state.approved_plan.hard_violations = violations
        state.approved_plan.satisfied_preferences = sat
        state.approved_plan.unsatisfied_preferences = unsat
        state.approved_plan.metrics = metrics
        state.approved_plan.solve_status = "MANUAL"

        saved = ctx.save(
            state,
            action="agent_move_table_guests",
            summary=f"Moved {len(moving)} guest(s) from Table #{source_table_number} to Table #{target_table_number}",
        )
        res = {
            "success": True,
            "version": saved.version,
            "source_table_number": source_table_number,
            "target_table_number": target_table_number,
            "moved_count": len(moving),
            "moved_guests": [gmap[gid].name for gid in moving if gid in gmap],
            "hard_valid": hard_valid,
            "violation_count": len(violations),
            "violations": [v.model_dump() for v in violations],
        }
        ctx.record("move_table_guests", {
            "from": source_table_number,
            "to": target_table_number,
            "moved": len(moving),
            "hard_valid": hard_valid,
        })
        return res

    @tool
    def run_seating_optimiser(
        preserve_existing: bool = True,
        as_proposal: bool = False,
    ) -> dict[str, Any]:
        """Run the OR-Tools seating optimizer across all confirmed guests."""
        state = ctx.load()
        classified, thermal_field = compute_venue_thermodynamics(state.venue)
        state.classified_tables = classified
        state.thermal_field = thermal_field
        prev = state.approved_plan.assignments if (preserve_existing and state.approved_plan) else None
        plan = solve_seating(
            guests=state.guests,
            classified_tables=classified,
            weights=state.solver_weights,
            previous_assignments=prev,
            status="draft" if as_proposal else "approved",
        )
        if plan.solve_status == "INFEASIBLE":
            return {"success": False, "reasons": plan.infeasibility_reasons}

        if as_proposal and state.approved_plan is not None:
            from .main import _build_proposal_diff

            state.draft_proposal = _build_proposal_diff(
                guests=state.guests,
                classified_tables=classified,
                previous_plan=state.approved_plan,
                proposed_plan=plan,
            )
        else:
            plan.status = "approved"
            state.approved_plan = plan
            state.draft_proposal = None

        saved = ctx.save(
            state,
            action="agent_solve",
            summary=f"Ran seating optimizer ({plan.solve_status}, {plan.metrics.overall_satisfaction_pct}%)",
        )
        res = {
            "success": True,
            "version": saved.version,
            "solve_status": plan.solve_status,
            "satisfaction_pct": plan.metrics.overall_satisfaction_pct,
            "confirmed_seated": plan.total_confirmed_guests,
        }
        ctx.record("run_seating_optimiser", res)
        return res

    @tool
    def update_table_settings(
        table_number: int,
        capacity: int = 0,
        accessible_seats: int = -1,
        env_override: str = "",
    ) -> dict[str, Any]:
        """Adjust a table's seat capacity, wheelchair slots, or thermal zone override ('warm'|'draught'|'auto')."""
        state = ctx.load()
        target = next(
            (t for t in state.venue.tables if t.table_number == table_number),
            None,
        )
        if target is None:
            return {"success": False, "error": f"Table #{table_number} not found."}
        if capacity > 0:
            target.capacity = capacity
        if accessible_seats >= 0:
            target.accessible_seats = min(accessible_seats, target.capacity)
        if env_override == "auto":
            target.env_override = None
        elif env_override in ("warm", "draught"):
            target.env_override = env_override  # type: ignore[assignment]

        saved = ctx.save(
            state,
            action="agent_update_table",
            summary=f"Updated Table #{table_number} configuration",
        )
        res = {"success": True, "version": saved.version, "table_number": table_number}
        ctx.record("update_table_settings", res)
        return res

    @tool
    def list_state_history(limit: int = 15) -> list[dict[str, Any]]:
        """List recent delta-only state versions so you can inspect changes and choose a rollback target."""
        events = ctx.store.list_history(limit=limit, owner_sub=ctx.owner_sub)
        ctx.record("list_state_history", {"count": len(events)})
        return [e.model_dump() for e in events]

    @tool
    def rollback_to_version(
        target_version: int,
        reason: str = "User requested rollback",
    ) -> dict[str, Any]:
        """
        Roll back the wedding state to an earlier version using stored inverse deltas.
        Automatically revokes QR passes for any guests no longer confirmed after rollback.
        """
        before = ctx.load()
        prev_confirmed = {
            g.guest_id for g in before.guests if g.rsvp_status == "confirmed"
        }
        restored = ctx.store.rollback_to_version(
            target_version=target_version,
            actor="strands_agent",
            reason=reason,
            owner_sub=ctx.owner_sub,
        )
        now_confirmed = {
            g.guest_id for g in restored.guests if g.rsvp_status == "confirmed"
        }
        reverted_ids = sorted(prev_confirmed - now_confirmed)
        if reverted_ids:
            revoke_passes_for_guests(ctx.store, restored.wedding_id, reverted_ids)

        res = {
            "success": True,
            "rolled_back_from": before.version,
            "restored_to_version": target_version,
            "new_current_version": restored.version,
            "revoked_passes_for_guests": reverted_ids,
        }
        ctx.record("rollback_to_version", res)
        return res

    @tool
    def mark_guests_declined_and_reseat(
        query_or_group: str,
        re_solve: bool = True,
    ) -> dict[str, Any]:
        """
        Handle last-moment cancellations: find a confirmed guest or family/group by name/ID,
        mark them 'declined', revoke their QR pass, free their seats, and re-optimise seating
        while preserving existing seats.
        """
        state = ctx.load()
        q = query_or_group.strip()
        resolved_grp, grp_suggestions = (
            _match_group_name(state, q)
            if ("family" in q.lower() or "group" in q.lower())
            else (None, [])
        )

        targets: list[Guest] = []
        guest_suggestions: list[str] = []
        if resolved_grp:
            targets = [g for g in state.guests if g.group == resolved_grp]
        else:
            targets, guest_suggestions = _match_guest_candidates(state, q)
            if not targets:
                fallback_grp, fallback_grp_sugg = _match_group_name(state, q)
                if fallback_grp:
                    targets = [g for g in state.guests if g.group == fallback_grp]
                else:
                    grp_suggestions = grp_suggestions or fallback_grp_sugg

        if not targets:
            combined_suggestions = list(dict.fromkeys(grp_suggestions + guest_suggestions))
            if combined_suggestions:
                return {
                    "success": False,
                    "needs_confirmation": True,
                    "query": query_or_group,
                    "suggestions": combined_suggestions,
                    "error": (
                        f"No exact match for '{query_or_group}'. "
                        f"Did you mean {combined_suggestions[0]}? Ask the user to confirm before cancelling."
                    ),
                }
            return {"success": False, "error": f"No guest or group matching '{query_or_group}' found."}

        prev_assignments = (
            dict(state.approved_plan.assignments) if state.approved_plan else {}
        )
        tnum_by_id = {t.table_id: t.table_number for t in state.classified_tables}
        freed = []
        target_ids = [g.guest_id for g in targets]
        for g in targets:
            old_tid = prev_assignments.get(g.guest_id)
            g.rsvp_status = "declined"
            if state.approved_plan is not None:
                state.approved_plan.assignments.pop(g.guest_id, None)
            freed.append(
                {
                    "guest_id": g.guest_id,
                    "name": g.name,
                    "freed_table_number": tnum_by_id.get(old_tid) if old_tid else None,
                }
            )

        revoke_passes_for_guests(ctx.store, state.wedding_id, target_ids)

        if re_solve:
            classified, thermal_field = compute_venue_thermodynamics(state.venue)
            state.classified_tables = classified
            state.thermal_field = thermal_field
            keep_prev = state.approved_plan.assignments if state.approved_plan else None
            plan = solve_seating(
                guests=state.guests,
                classified_tables=classified,
                weights=state.solver_weights,
                previous_assignments=keep_prev,
                status="approved",
            )
            if plan.solve_status != "INFEASIBLE":
                state.approved_plan = plan
                state.draft_proposal = None

        saved = ctx.save(
            state,
            action="agent_last_minute_cancel",
            summary=f"Marked {len(targets)} guest(s) declined ({query_or_group}) & updated seating",
        )
        res = {
            "success": True,
            "version": saved.version,
            "declined": freed,
            "confirmed_remaining": sum(1 for g in saved.guests if g.rsvp_status == "confirmed"),
        }
        ctx.record("mark_guests_declined_and_reseat", res)
        return res

    @tool
    def send_guest_invitations(
        scope: str = "all",
        group_name: str = "",
    ) -> dict[str, Any]:
        """
        Send HTML invitation emails with Accept/Decline RSVP buttons and QR pass.
        scope: 'all' | 'all_confirmed' | 'unsent_only' | 'group'
        """
        state = ctx.load()
        valid_scope = (
            scope if scope in ("all", "all_confirmed", "unsent_only", "group") else "all"
        )
        resolved_group_name = group_name
        if valid_scope == "group" and group_name.strip():
            matched_grp, grp_suggestions = _match_group_name(state, group_name)
            if not matched_grp:
                if grp_suggestions:
                    return {
                        "success": False,
                        "needs_confirmation": True,
                        "query": group_name,
                        "suggestions": grp_suggestions,
                        "error": (
                            f"No exact group matching '{group_name}'. "
                            f"Did you mean {grp_suggestions[0]}? Ask the user to confirm before sending emails."
                        ),
                    }
                return {"success": False, "error": f"No group matching '{group_name}' found."}
            resolved_group_name = matched_grp
        resp = send_invitations(
            ctx.store,
            state,
            InvitationSendRequest(
                scope=valid_scope,  # type: ignore[arg-type]
                group_name=resolved_group_name or None,
            ),
            owner_sub=ctx.owner_sub,
        )
        if resp.tokens_generated > 0:
            ctx.save(
                state,
                action="issue_invite_tokens",
                summary=f"Issued {resp.tokens_generated} guest invitation token(s)",
            )
        res = resp.model_dump()
        ctx.record(
            "send_guest_invitations",
            {
                "sent": resp.sent_count,
                "queued": resp.queued_count,
                "test_mode": resp.test_mode,
            },
        )
        return res

    @tool
    def list_tables(env_zone: str = "") -> dict[str, Any]:
        """
        List venue tables (optionally filtered by env_zone: 'warm' or 'draught'),
        including occupancy, wheelchair capacity, temperature, and seated family/group names.
        """
        state = ctx.load()
        zf = env_zone.strip().lower()
        assignments = state.approved_plan.assignments if state.approved_plan else {}
        gmap = {g.guest_id: g for g in state.guests}

        tables_out: list[dict[str, Any]] = []
        for t in sorted(state.classified_tables, key=lambda x: x.table_number):
            if zf and t.effective_env != zf:
                continue
            seated_guests = [
                gmap[gid]
                for gid, tid in assignments.items()
                if tid == t.table_id and gid in gmap
            ]
            occupied = sum(2 if g.wheelchair_required else 1 for g in seated_guests)
            groups = sorted({g.group for g in seated_guests if g.group})
            tables_out.append(
                {
                    "table_number": t.table_number,
                    "effective_env": t.effective_env,
                    "effective_temp_c": round(t.effective_temp_c, 1),
                    "capacity": t.capacity,
                    "occupied_seats": occupied,
                    "accessible_seats": t.accessible_seats,
                    "guest_count": len(seated_guests),
                    "groups": groups,
                }
            )
        ctx.record("list_tables", {"env_zone": zf or "all", "count": len(tables_out)})
        return {"env_zone": zf or "all", "table_count": len(tables_out), "tables": tables_out}

    @tool
    def validate_current_plan() -> dict[str, Any]:
        """
        Validate the current approved seating plan against all H1-H7 hard constraints
        and return satisfaction metrics plus any violation details.
        """
        state = ctx.load()
        if state.approved_plan is None:
            return {"hard_valid": False, "error": "No approved seating plan exists yet."}
        classified, thermal_field = compute_venue_thermodynamics(state.venue)
        state.classified_tables = classified
        state.thermal_field = thermal_field
        hard_valid, violations, _, _, _, metrics = evaluate_seating_plan(
            guests=state.guests,
            classified_tables=classified,
            assignments=state.approved_plan.assignments,
            weights=state.solver_weights,
        )
        res = {
            "hard_valid": hard_valid,
            "violation_count": len(violations),
            "violations": [v.model_dump() for v in violations],
            "overall_satisfaction_pct": metrics.overall_satisfaction_pct,
            "groups_intact": metrics.groups_intact,
            "groups_total": metrics.groups_total,
        }
        ctx.record("validate_current_plan", {"hard_valid": hard_valid, "violations": len(violations)})
        return res

    @tool
    def move_families_from_zone(
        source_env: str = "draught",
        target_env: str = "non_draught",
    ) -> dict[str, Any]:
        """
        Move all families/guests currently seated on tables in `source_env` ('draught')
        to 'warm' (non-draught) tables using OR-Tools CP-SAT while enforcing ALL H1-H7 hard constraints
        and preserving unaffected guests' seats wherever possible.
        """
        src = source_env.strip().lower()
        if src != "draught":
            return {"success": False, "error": "source_env must be 'draught' (only 'draught' and 'warm' zones exist)."}

        state = ctx.load()
        if state.approved_plan is None:
            return {"success": False, "error": "No approved seating plan exists yet."}

        classified, thermal_field = compute_venue_thermodynamics(state.venue)
        state.classified_tables = classified
        state.thermal_field = thermal_field
        t_by_id = {t.table_id: t for t in classified}
        prev_assignments = dict(state.approved_plan.assignments)

        source_table_ids = {t.table_id for t in classified if t.effective_env == src}
        if not source_table_ids:
            return {
                "success": True,
                "moved_count": 0,
                "hard_valid": True,
                "message": f"There are no {src} tables in the venue.",
            }

        gmap = {g.guest_id: g for g in state.guests}
        directly_in_source = {
            gid
            for gid, tid in prev_assignments.items()
            if tid in source_table_ids and gid in gmap and gmap[gid].rsvp_status == "confirmed"
        }
        affected_groups = sorted(
            {gmap[gid].group for gid in directly_in_source if gmap[gid].group}
        )
        affected_ids = set(directly_in_source)
        for g in state.guests:
            if g.rsvp_status == "confirmed" and g.group in affected_groups:
                affected_ids.add(g.guest_id)

        if not affected_ids:
            return {
                "success": True,
                "moved_count": 0,
                "hard_valid": True,
                "message": f"No confirmed guests are currently seated on {src} tables.",
            }

        # Build constrained guest copies so OR-Tools strictly keeps affected families out of draught
        solver_guests = [
            g.model_copy(
                update={
                    "draught_free_required": True if g.guest_id in affected_ids else g.draught_free_required,
                }
            )
            for g in state.guests
        ]
        # Only pass previous seats for unaffected guests as stability hint
        stable_prev = {
            gid: tid for gid, tid in prev_assignments.items() if gid not in affected_ids
        }
        plan = solve_seating(
            guests=solver_guests,
            classified_tables=classified,
            weights=state.solver_weights,
            previous_assignments=stable_prev,
            status="approved",
        )
        if plan.solve_status == "INFEASIBLE":
            res = {
                "success": False,
                "hard_valid": False,
                "source_env": src,
                "affected_families": affected_groups,
                "affected_guest_count": len(affected_ids),
                "reasons": plan.infeasibility_reasons,
            }
            ctx.record("move_families_from_zone", {"success": False, "source_env": src})
            return res

        # Verify all H1-H7 hard constraints against constrained guests (including draught-free rule)
        hard_valid, violations, _, _, _, metrics = evaluate_seating_plan(
            guests=solver_guests,
            classified_tables=classified,
            assignments=plan.assignments,
            weights=state.solver_weights,
        )
        remaining_in_source = [
            gmap[gid].name
            for gid, tid in plan.assignments.items()
            if tid in source_table_ids and gid in affected_ids
        ]

        plan.hard_valid = hard_valid
        plan.hard_violations = violations
        state.approved_plan = plan
        state.draft_proposal = None

        moved_list = []
        for gid, new_tid in sorted(plan.assignments.items()):
            old_tid = prev_assignments.get(gid)
            if old_tid != new_tid and gid in gmap:
                moved_list.append(
                    {
                        "guest_id": gid,
                        "name": gmap[gid].name,
                        "group": gmap[gid].group,
                        "from_table": t_by_id[old_tid].table_number if old_tid in t_by_id else None,
                        "to_table": t_by_id[new_tid].table_number if new_tid in t_by_id else None,
                    }
                )

        summary = (
            f"Moved {len(affected_groups) or len(affected_ids)} family/guest group(s) out of "
            f"{src} tables ({len(moved_list)} total seat changes, hard_valid={hard_valid})"
        )
        saved = ctx.save(state, action="agent_zone_move", summary=summary)
        res = {
            "success": True,
            "version": saved.version,
            "source_env": src,
            "target_env": target_env,
            "affected_families": affected_groups,
            "moved_count": len(moved_list),
            "remaining_in_source": remaining_in_source,
            "hard_valid": hard_valid,
            "violation_count": len(violations),
            "violations": [v.model_dump() for v in violations],
            "overall_satisfaction_pct": metrics.overall_satisfaction_pct,
            "moved_sample": moved_list[:20],
        }
        ctx.record(
            "move_families_from_zone",
            {
                "source_env": src,
                "moved": len(moved_list),
                "hard_valid": hard_valid,
                "families": len(affected_groups),
            },
        )
        return res

    return [
        get_wedding_overview,
        search_guests,
        list_tables,
        get_table_details,
        validate_current_plan,
        move_families_from_zone,
        mark_family_arrived_and_seat,
        add_new_guest_and_seat,
        update_guest_rsvp,
        manual_move_guest,
        swap_tables,
        move_table_guests,
        run_seating_optimiser,
        update_table_settings,
        list_state_history,
        rollback_to_version,
        mark_guests_declined_and_reseat,
        send_guest_invitations,
    ]


SYSTEM_PROMPT = """You are the Shaadi Reception Operations Copilot built with AWS Strands Agents.
You manage an Indian winter wedding seating plan, guest list, delta-versioned database state, and HTML invitations.

RSVP meanings:
- confirmed: guest said they will come (must be seated).
- declined: guest won't come (unseated; confirmed guests can also decline at the last moment, freeing seats).
- pending: guest has not replied yet (unseated until confirmed).

Admin Privilege:
- You are operating inside the authenticated Admin Panel, so you can change ANY guest's RSVP status directly without requiring guest tokens. (Tokens are stored in the database and are only verified when guests respond via email links or scan their QR at the Admin QR Scanner.)

Rules:
- Always inspect current state or search guests before guessing guest IDs or table numbers.
- Use `list_tables(env_zone="draught")` to inspect tables by thermal zone in one call instead of calling `get_table_details` repeatedly.
- If asked to swap two tables (e.g. "shift the people from table 52 to table 13 and move the people from table 13 to table 52"), ALWAYS call `swap_tables(table_a_number=52, table_b_number=13)` once instead of moving guests individually. For one-way bulk moves of a whole table, call `move_table_guests`.
- If asked to move families out of draught (or cold) tables and validate hard constraints, call `move_families_from_zone(source_env="draught")` — it uses OR-Tools CP-SAT to relocate them, checks all H1-H7 hard constraints, and returns exact feasibility/violation details. Use `validate_current_plan()` whenever asked to check hard constraints on the current plan.
- Manual Move Constraints: Single-guest manual moves enforce capacity (`H1_CAPACITY`), valid confirmed guests/tables (`H2_*`), and wheelchair bays (`H6_ACCESSIBILITY`). `H4_SEPARATION` and `H7_DRAUGHT` do not block manual moves and are surfaced only as advisory warnings.
- Vague Move Refusal: Explicitly REFUSE vague or underspecified move prompts such as "move Varma to a different table", "shift Rahul to another table", "put Priya somewhere else", or "move Sharma" that omit an exact destination table number (or an explicit guest when multiple people share the name). NEVER pick a random/arbitrary table or call `manual_move_guest`, `move_table_guests`, or `swap_tables` on a vague request. Ask the user to provide the **exact guest name (or guest ID)** and **exact destination table number** (e.g., "Move Rahul Varma to Table #14"). Exception: explicit zone relocations like "move families out of draught tables" still use `move_families_from_zone`.
- Typo & Ambiguity Confirmation: If any tool returns `needs_confirmation: true` with `suggestions` (for example a misspelled name like "srivastva" matching "Srivastava Family"), NEVER guess or modify seating immediately. Instead ask the user clearly: "Did you mean **<suggestion>**? Please confirm if you'd like me to proceed." If the user confirms in their next message (e.g. "yes", "yeah", "confirm"), immediately carry out the confirmed action.
- If the user says a family arrived (e.g. "The Sharma family just arrived, find seats for them"), call `mark_family_arrived_and_seat`.
- If a confirmed guest or family cannot come at the last moment (e.g. "Sudhar Raj won't make it tonight", "Suresh Sharma cancelled"), call `mark_guests_declined_and_reseat` to mark them declined, free their seats, and re-optimise seating cleanly.
- If the user corrects a previous mistake (e.g. "Wait that's not the Sharma family, that's the Gupta family" or "undo that"), FIRST call `list_state_history` to find the version right before the mistake, call `rollback_to_version` to undo it cleanly using stored inverse deltas, and THEN call `mark_family_arrived_and_seat("Gupta")`.
- Keep replies concise and scannable (the UI automatically renders a visual seating diff card listing every moved guest, so summarize totals, hard-constraint validation status, and key families).
"""


_MOVE_VERB_RE = re.compile(
    r"\b(?:move|shift|relocate|transfer|reseat|re-seat|reassign|re-assign|put|change)\b",
    re.IGNORECASE,
)
_EXPLICIT_TABLE_NUM_RE = re.compile(
    r"(?:\btable\s*#?\s*\d+\b|\bt\s*#?\s*\d+\b|#\s*\d+\b)",
    re.IGNORECASE,
)
_VAGUE_DEST_RE = re.compile(
    r"\b(?:"
    r"(?:a\s+|some\s+|any\s+|the\s+)?(?:different|another|other|new|better|random|separate|diff)\s+tables?"
    r"|somewhere\s+else"
    r"|elsewhere"
    r"|anywhere\s+else"
    r"|different\s+(?:seat|spot|place)"
    r"|another\s+(?:seat|spot|place)"
    r"|change\s+(?:his|her|their|the)?\s*tables?"
    r")\b",
    re.IGNORECASE,
)
_ZONE_RELOCATION_RE = re.compile(
    r"\b(?:draught|draft|cold|warm)\b.*\b(?:table|tables|zone|seat|seats)\b"
    r"|\b(?:out\s+of|from)\s+(?:the\s+)?(?:draught|draft|cold|warm)\b",
    re.IGNORECASE,
)
_EXPLICIT_SWAP_RE = re.compile(
    r"\b(?:swap|exchange|switch)\b.*\btable\s*#?\s*\d+",
    re.IGNORECASE,
)


def _detect_vague_move_request(message: str, state: WeddingState) -> Optional[str]:
    """
    Explicitly reject vague or underspecified move requests such as
    'move varma to a different table', 'shift Rahul somewhere else', or 'move Sharma'
    that do not specify an exact destination table number.
    """
    text = message.strip()
    if not text:
        return None
    if not _MOVE_VERB_RE.search(text):
        return None
    # Allow requests that explicitly name a table number or perform an explicit zone move/swap
    if _EXPLICIT_TABLE_NUM_RE.search(text) or _EXPLICIT_SWAP_RE.search(text):
        return None
    if _ZONE_RELOCATION_RE.search(text):
        return None

    lower = text.lower()
    # Ignore explicit non-seating verbs like "change RSVP" / "change email"
    if "change" in lower and not (
        "table" in lower or "seat" in lower or _VAGUE_DEST_RE.search(text)
    ):
        return None
    # Ignore pure arrival/cancellation phrasings that happen to contain "put"/"move"
    if any(
        k in lower
        for k in ("just arrived", "won't come", "can't come", "cancelled", "canceled", "declined", "undo", "rollback", "revert")
    ):
        return None

    # Trigger on explicit vague destinations ("different table", "another table", "somewhere else", etc.)
    is_vague_dest = bool(_VAGUE_DEST_RE.search(text))
    # Also trigger on bare move/shift/relocate/reseat commands with no destination table at all
    bare_move = bool(
        re.match(
            r"^\s*(?:please\s+)?(?:can you\s+|could you\s+)?(?:move|shift|relocate|transfer|reseat|re-seat|reassign|re-assign)\s+[a-zA-Z]",
            text,
            re.IGNORECASE,
        )
    )
    if not (is_vague_dest or bare_move):
        return None

    # Surface matching guests/groups (with fuzzy match fallback) so the user can be specific
    candidate_note = ""
    cleaned_target = re.sub(
        r"^(?:please\s+)?(?:can you\s+|could you\s+)?(?:move|shift|relocate|transfer|reseat|re-seat|reassign|re-assign|put|change)\s+",
        "",
        text,
        flags=re.IGNORECASE,
    )
    cleaned_target = re.split(
        r"\b(?:to|into|onto|at|somewhere|elsewhere|table|seat)\b",
        cleaned_target,
        maxsplit=1,
        flags=re.IGNORECASE,
    )[0]
    cleaned_target = re.sub(r"^(?:the|guest|mr\.?|mrs\.?|ms\.?)\s+", "", cleaned_target.strip(), flags=re.IGNORECASE)
    cleaned_target = re.sub(r"\s+(?:family|group)$", "", cleaned_target, flags=re.IGNORECASE).strip(" .,'\"?!")

    if cleaned_target:
        exact_guests, fuzzy_names = _match_guest_candidates(state, cleaned_target)
        t_num_by_id = {t.table_id: t.table_number for t in state.classified_tables}
        assigns = state.approved_plan.assignments if state.approved_plan else {}
        if exact_guests:
            preview = ", ".join(
                f"**{g.name}** ({g.guest_id}"
                + (f", Table #{t_num_by_id[assigns[g.guest_id]]}" if g.guest_id in assigns and assigns[g.guest_id] in t_num_by_id else ", unseated")
                + ")"
                for g in exact_guests[:5]
            )
            extra = f" (+{len(exact_guests) - 5} more)" if len(exact_guests) > 5 else ""
            candidate_note = f"\n\nMatching guest(s) for '{cleaned_target}': {preview}{extra}."
        elif fuzzy_names:
            candidate_note = (
                f"\n\nI couldn't find an exact match for '{cleaned_target}'. "
                f"Did you mean: {', '.join(f'**{n}**' for n in fuzzy_names)}?"
            )

    return (
        "Vague move requests are not allowed — I won't move a guest to an arbitrary table. "
        "Please specify both:\n"
        "1. The **exact guest name or guest ID**\n"
        "2. The **exact destination table number** (for example: *\"Move Rahul Varma to Table #14\"*)"
        + candidate_note
    )


def _format_confirmation_prompt(action_tag: str, query: str, suggestions: list[str]) -> str:
    opts = " or ".join(f"**{s}**" for s in suggestions)
    return (
        f"I couldn't find an exact match for '{query}'. "
        f"Did you mean {opts} [{action_tag}]? Reply 'yes' to confirm."
    )


def _local_fallback_turn(
    message: str,
    tools_by_name: dict[str, Any],
    ctx: AgentExecutionContext,
    history: Optional[list[dict[str, str]]] = None,
) -> str:
    """
    Deterministic offline router using the exact same Strands @tool functions when
    no cloud LLM provider is configured or reachable.
    """
    text = message.strip()
    lower = text.lower()

    vague_refusal = _detect_vague_move_request(text, ctx.load())
    if vague_refusal is not None:
        return vague_refusal

    # Handle confirmation replies ("yes", "confirm", "yeah", "correct") to a prior "Did you mean ..." prompt
    if lower in ("yes", "y", "yeah", "yep", "confirm", "correct", "yes please", "ok", "okay") and history:
        last_assistant = next(
            (m.get("content", "") for m in reversed(history) if m.get("role") == "assistant"),
            "",
        )
        cand_m = re.search(r"Did you mean \*\*([^*]+)\*\*\s*(?:\[(\w+)\])?", last_assistant)
        if cand_m:
            confirmed_name = cand_m.group(1).strip()
            action_tag = (cand_m.group(2) or "seat").lower()
            if action_tag == "cancel":
                res = tools_by_name["mark_guests_declined_and_reseat"](query_or_group=confirmed_name)
                if res.get("success"):
                    freed_str = ", ".join(
                        f"{d['name']}"
                        + (f" (freed Table #{d['freed_table_number']})" if d["freed_table_number"] else "")
                        for d in res["declined"]
                    )
                    return (
                        f"Updated to declined & re-optimised seating (v{res['version']}): "
                        f"{freed_str}. Confirmed remaining: {res['confirmed_remaining']}."
                    )
                return f"Could not mark '{confirmed_name}' declined: {res.get('error')}"
            if action_tag == "invite":
                resp = tools_by_name["send_guest_invitations"](scope="group", group_name=confirmed_name)
                return (
                    f"Processed invitations for {confirmed_name}: {resp.get('sent_count', 0)} sent, "
                    f"{resp.get('queued_count', 0)} queued, {resp.get('skipped_count', 0)} skipped."
                )
            if action_tag == "search":
                sres = tools_by_name["search_guests"](query=confirmed_name)
                matches = sres.get("matches", []) if isinstance(sres, dict) else sres
                if not matches:
                    return f"No guests found matching '{confirmed_name}'."
                return "\n".join(
                    f"{m['name']} ({m['guest_id']}, {m['rsvp_status']})"
                    + (f" -> Table #{m['table_number']}" if m["table_number"] else " -> Unseated")
                    for m in matches[:10]
                )
            res = tools_by_name["mark_family_arrived_and_seat"](group_query=confirmed_name)
            if res.get("success"):
                tables_str = ", ".join(
                    f"{s['name']} -> Table #{s['table_number']}" for s in res["seats"]
                )
                return f"Confirmed & seated {res['group']} (v{res['version']}): {tables_str}."
            return f"Could not seat '{confirmed_name}': {res.get('error')}"

    # Pattern 1: Correction + replacement ("not the X family, that's the Y family")
    corr_match = re.search(
        r"not\s+(?:the\s+)?([a-zA-Z]+)\s*(?:family|group)?.*?(?:that'?s|it'?s|is)\s+(?:the\s+)?([a-zA-Z]+)\s*(?:family|group)?",
        lower,
    )
    if corr_match:
        wrong_grp = corr_match.group(1)
        right_grp = corr_match.group(2)
        history_evs = tools_by_name["list_state_history"](limit=10)
        target_ver = None
        for ev in history_evs:
            if wrong_grp in ev.get("summary", "").lower() and ev.get("parent_version"):
                target_ver = int(ev["parent_version"])
                break
        if target_ver is None and len(history_evs) >= 2 and history_evs[0].get("parent_version"):
            target_ver = int(history_evs[0]["parent_version"])

        rb_msg = ""
        if target_ver is not None:
            rb = tools_by_name["rollback_to_version"](
                target_version=target_ver,
                reason=f"Misidentified {wrong_grp.title()} as {right_grp.title()}",
            )
            rb_msg = (
                f"Rolled back v{rb['rolled_back_from']} -> v{rb['restored_to_version']}. "
            )

        seated = tools_by_name["mark_family_arrived_and_seat"](group_query=right_grp)
        if seated.get("success"):
            tables_str = ", ".join(
                f"{s['name']} -> Table #{s['table_number']}" for s in seated["seats"]
            )
            return f"{rb_msg}Seated {seated['group']} (v{seated['version']}): {tables_str}."
        if seated.get("needs_confirmation") and seated.get("suggestions"):
            return rb_msg + _format_confirmation_prompt("seat", right_grp, seated["suggestions"])
        return f"{rb_msg}Could not seat '{right_grp}': {seated.get('error')}"

    # Pattern 2: Explicit rollback / undo
    if any(k in lower for k in ("rollback", "undo", "revert")):
        ver_m = re.search(r"v(?:ersion)?\s*(\d+)", lower)
        history_evs = tools_by_name["list_state_history"](limit=5)
        target_ver = (
            int(ver_m.group(1))
            if ver_m
            else (int(history_evs[0]["parent_version"]) if history_evs and history_evs[0].get("parent_version") else None)
        )
        if target_ver is None:
            return "Already at the earliest recorded state version; nothing to roll back."
        rb = tools_by_name["rollback_to_version"](target_version=target_ver, reason=text)
        return (
            f"Rolled back from v{rb['rolled_back_from']} to v{rb['restored_to_version']}."
        )

    # Pattern 3: Family arrived / find seats
    arr_match = re.search(
        r"(?:the\s+)?([a-zA-Z]+)\s+(?:family|group)\s+(?:just\s+)?(?:arrived|came|is here)",
        lower,
    ) or re.search(r"seat\s+(?:the\s+)?([a-zA-Z]+)\s*(?:family|group)?", lower)
    if arr_match:
        grp = arr_match.group(1)
        res = tools_by_name["mark_family_arrived_and_seat"](group_query=grp)
        if res.get("success"):
            tables_str = ", ".join(
                f"{s['name']} -> Table #{s['table_number']}" for s in res["seats"]
            )
            return f"Confirmed & seated {res['group']} (v{res['version']}): {tables_str}."
        if res.get("needs_confirmation") and res.get("suggestions"):
            return _format_confirmation_prompt("seat", grp, res["suggestions"])
        return f"Could not seat '{grp}': {res.get('error')}"

    # Pattern 3b: Last-moment cancellation ("X can't come / won't come / cancelled / declined")
    cancel_match = re.search(
        r"(?:mark\s+)?([a-zA-Z0-9\s\-]+?)\s+(?:can'?t come|cannot come|won'?t come|will not come|couldn'?t make it|can'?t make it|cancelled|canceled|declined|not coming)",
        lower,
    )
    if cancel_match:
        who = re.sub(r"^(?:the|guest)\s+", "", cancel_match.group(1).strip())
        res = tools_by_name["mark_guests_declined_and_reseat"](query_or_group=who)
        if res.get("success"):
            freed_str = ", ".join(
                f"{d['name']}" + (f" (freed Table #{d['freed_table_number']})" if d["freed_table_number"] else "")
                for d in res["declined"]
            )
            return (
                f"Updated to declined & re-optimised seating (v{res['version']}): "
                f"{freed_str}. Confirmed remaining: {res['confirmed_remaining']}."
            )
        if res.get("needs_confirmation") and res.get("suggestions"):
            return _format_confirmation_prompt("cancel", who, res["suggestions"])
        return f"Could not mark '{who}' declined: {res.get('error')}"

    # Pattern 4: Send invitations
    if any(k in lower for k in ("send invite", "send invitation", "email invite", "mail invite", "send my", "send mail")):
        grp_m = re.search(r"to\s+(?:the\s+)?([a-zA-Z]+)\s+family", lower)
        if grp_m:
            resp = tools_by_name["send_guest_invitations"](
                scope="group", group_name=grp_m.group(1)
            )
            if resp.get("needs_confirmation") and resp.get("suggestions"):
                return _format_confirmation_prompt("invite", grp_m.group(1), resp["suggestions"])
        elif "all" in lower:
            resp = tools_by_name["send_guest_invitations"](scope="all")
        else:
            resp = tools_by_name["send_guest_invitations"](scope="all")
        return (
            f"Processed invitations: {resp['sent_count']} sent, {resp['queued_count']} queued, "
            f"{resp['skipped_count']} skipped"
            + (
                f" (TEST MODE: delivered only to {resp['effective_recipient_override']})."
                if resp["test_mode"]
                else "."
            )
        )

    # Pattern 4a: Swap two tables ("shift people from table X to table Y and Y to X" / "swap table X and Y")
    swap_m = re.search(r"swap\s+tables?\s*#?(\d+)\s+(?:and|with|<->|to)\s+tables?\s*#?(\d+)", lower)
    if not swap_m:
        t_nums = re.findall(r"table\s*#?(\d+)", lower)
        if len(t_nums) >= 2 and any(k in lower for k in ("swap", "exchange", "switch")) or (
            len(t_nums) >= 4 and t_nums[0] == t_nums[3] and t_nums[1] == t_nums[2]
        ):
            swap_m = re.match(r"(\d+):(\d+)", f"{t_nums[0]}:{t_nums[1]}")
    if swap_m:
        ta, tb = int(swap_m.group(1)), int(swap_m.group(2))
        res = tools_by_name["swap_tables"](table_a_number=ta, table_b_number=tb)
        if res.get("success"):
            return (
                f"Swapped Table #{ta} ({len(res['moved_from_a_to_b'])} guests) and "
                f"Table #{tb} ({len(res['moved_from_b_to_a'])} guests) at v{res['version']}. "
                f"Hard constraints valid: {res['hard_valid']} ({res['violation_count']} violations)."
            )
        return f"Could not swap tables: {res.get('error')}"

    # Pattern 4b: Move families out of draught / cold tables
    if "draught" in lower and any(k in lower for k in ("move", "relocate", "shift", "re-seat", "reseat")):
        res = tools_by_name["move_families_from_zone"](source_env="draught")
        if res.get("success"):
            if res.get("moved_count", 0) == 0:
                return res.get("message", "No confirmed guests are on draught tables.")
            return (
                f"Moved {len(res.get('affected_families', []))} family/group(s) out of draught tables "
                f"({res['moved_count']} guest seat changes, v{res['version']}). "
                f"Hard constraints valid: {res['hard_valid']} ({res['violation_count']} violations)."
            )
        return (
            f"Cannot relocate all draught-table families without violating hard constraints: "
            + "; ".join(res.get("reasons", [res.get("error", "Infeasible")]))
        )

    # Pattern 4c: Validate hard constraints
    if any(k in lower for k in ("validate", "hard constraint", "check constraint")):
        res = tools_by_name["validate_current_plan"]()
        if res.get("hard_valid"):
            return (
                f"All hard constraints (H1–H7) are valid. "
                f"Satisfaction: {res['overall_satisfaction_pct']}% ({res['groups_intact']}/{res['groups_total']} groups intact)."
            )
        return (
            f"Found {res.get('violation_count', 0)} hard constraint violation(s): "
            + "; ".join(v.get("message", "") for v in res.get("violations", [])[:5])
        )

    # Pattern 5: History
    if "history" in lower or "timeline" in lower or "versions" in lower:
        hist = tools_by_name["list_state_history"](limit=8)
        lines = [f"v{h['version']} [{h['action']}] — {h['summary']}" for h in hist]
        return "Recent state history:\n" + "\n".join(lines)

    # Pattern 6: Find / where is guest
    find_m = re.search(r"(?:where is|find|search)\s+([a-zA-Z0-9\s\-]+)", lower)
    if find_m:
        q = find_m.group(1).strip()
        sres = tools_by_name["search_guests"](query=q)
        matches = sres.get("matches", []) if isinstance(sres, dict) else sres
        if not matches:
            suggestions = sres.get("did_you_mean", []) if isinstance(sres, dict) else []
            if suggestions:
                return _format_confirmation_prompt("search", q, suggestions)
            return f"No guests found matching '{q}'."
        lines = [
            f"{m['name']} ({m['guest_id']}, {m['rsvp_status']})"
            + (f" -> Table #{m['table_number']}" if m["table_number"] else " -> Unseated")
            for m in matches[:10]
        ]
        return "\n".join(lines)

    ov = tools_by_name["get_wedding_overview"]()
    return (
        f"{ov['wedding_name']} (v{ov['version']}): {ov['confirmed_guests']} confirmed, "
        f"{ov['pending_guests']} pending, {ov['declined_guests']} declined across "
        f"{ov['total_tables']} tables ({ov['total_capacity']} seats). "
        "Ask me to seat arriving families, search guests, send invitations, or roll back changes."
    )


def _build_llm_model() -> tuple[Optional[Any], str]:
    """
    Build the configured Strands model provider:
    1) Gemini (free-tier default `gemini-3.5-flash-lite`) when GEMINI_API_KEY is set
    2) Amazon Bedrock when USE_BEDROCK_AGENT=true
    """
    provider = os.environ.get("LLM_PROVIDER", "").strip().lower()
    if provider == "local":
        return None, "local"

    gemini_key = _resolve_gemini_api_key()
    if gemini_key and provider in ("", "gemini"):
        from strands.models.gemini import GeminiModel

        model_id = os.environ.get("GEMINI_MODEL_ID", DEFAULT_GEMINI_MODEL_ID).strip() or DEFAULT_GEMINI_MODEL_ID
        max_tokens = int(os.environ.get("GEMINI_MAX_TOKENS", "1024"))
        return (
            GeminiModel(
                client_args={"api_key": gemini_key},
                model_id=model_id,
                params={"temperature": 0.1, "max_output_tokens": max_tokens},
            ),
            "gemini",
        )

    use_bedrock = os.environ.get("USE_BEDROCK_AGENT", "false").strip().lower() == "true"
    if use_bedrock:
        region = (
            os.environ.get("BEDROCK_REGION")
            or os.environ.get("AWS_REGION")
            or os.environ.get("AWS_DEFAULT_REGION")
            or "ap-south-1"
        )
        model_id = os.environ.get("BEDROCK_MODEL_ID", DEFAULT_BEDROCK_MODEL_ID).strip()
        max_tokens = int(os.environ.get("BEDROCK_MAX_TOKENS", "2048"))
        return (
            BedrockModel(
                region_name=region,
                model_id=model_id,
                max_tokens=max_tokens,
                temperature=0.1,
            ),
            "bedrock",
        )

    return None, "local"


def _build_prompt(message: str, history: Optional[list[dict[str, str]]]) -> str:
    if not history:
        return message
    recent = "\n".join(
        f"{m.get('role', 'user')}: {m.get('content', '')}" for m in history[-6:]
    )
    return f"Recent conversation:\n{recent}\n\nCurrent user request: {message}"


def run_agent_turn(
    store: StateStoreProtocol,
    owner_sub: str,
    default_state_factory: Any,
    message: str,
    history: Optional[list[dict[str, str]]] = None,
) -> AgentChatResponse:
    """
    Execute one conversational turn using the AWS Strands Agents SDK + configured
    LLM provider (Gemini free-tier model or Amazon Bedrock), falling back cleanly
    to the deterministic local tool router if unavailable.
    """
    _load_local_env()
    ctx = AgentExecutionContext(
        store=store,
        owner_sub=owner_sub,
        default_state_factory=default_state_factory,
    )
    before_state = ctx.load()

    # Deterministic guardrail: reject vague move prompts before calling any LLM or tool
    vague_refusal = _detect_vague_move_request(message, before_state)
    if vague_refusal is not None:
        return AgentChatResponse(
            reply=vague_refusal,
            used_bedrock=False,
            actions_taken=[],
            seat_diff=_compute_agent_seat_diff(before_state, before_state),
            state_version=before_state.version,
            state=before_state,
        )

    tools = _build_tools(ctx)
    tools_by_name = {fn.__name__: fn for fn in tools}

    used_llm = False
    reply_text = ""

    model, provider_name = _build_llm_model()
    if model is not None:
        try:
            agent = Agent(
                model=model,
                tools=tools,
                system_prompt=SYSTEM_PROMPT,
                callback_handler=None,
            )
            result = agent(_build_prompt(message, history))
            reply_text = str(result).strip()
            used_llm = True
        except Exception as exc:
            logger.warning("Strands %s model unavailable (%s); using local tool router.", provider_name, exc)
            reply_text = _local_fallback_turn(message, tools_by_name, ctx, history=history)
    else:
        reply_text = _local_fallback_turn(message, tools_by_name, ctx, history=history)

    final_state = ctx.load()
    return AgentChatResponse(
        reply=reply_text,
        used_bedrock=used_llm,
        actions_taken=ctx.actions_taken,
        seat_diff=_compute_agent_seat_diff(before_state, final_state),
        state_version=final_state.version,
        state=final_state,
    )


async def stream_agent_turn(
    store: StateStoreProtocol,
    owner_sub: str,
    default_state_factory: Any,
    message: str,
    history: Optional[list[dict[str, str]]] = None,
) -> AsyncIterator[dict[str, Any]]:
    """
    Stream live tool-calling lifecycle events and incremental text tokens from
    Strands `Agent.stream_async(...)`, finishing with a `done` event containing
    the full state, actions_taken, and structured seat_diff.
    """
    _load_local_env()
    ctx = AgentExecutionContext(
        store=store,
        owner_sub=owner_sub,
        default_state_factory=default_state_factory,
    )
    before_state = ctx.load()

    # Deterministic guardrail: reject vague move prompts before calling any LLM or tool
    vague_refusal = _detect_vague_move_request(message, before_state)
    if vague_refusal is not None:
        yield {"type": "text_delta", "delta": vague_refusal}
        payload = AgentChatResponse(
            reply=vague_refusal,
            used_bedrock=False,
            actions_taken=[],
            seat_diff=_compute_agent_seat_diff(before_state, before_state),
            state_version=before_state.version,
            state=before_state,
        )
        yield {"type": "done", "payload": payload.model_dump()}
        return

    tools = _build_tools(ctx)
    tools_by_name = {fn.__name__: fn for fn in tools}

    model, provider_name = _build_llm_model()
    used_llm = False
    reply_chunks: list[str] = []
    final_reply = ""
    seen_tool_starts: dict[str, str] = {}

    if model is not None:
        yield {"type": "status", "provider": provider_name, "label": "Thinking..."}
        try:
            agent = Agent(
                model=model,
                tools=tools,
                system_prompt=SYSTEM_PROMPT,
                callback_handler=None,
            )
            prompt = _build_prompt(message, history)
            async for ev in agent.stream_async(prompt):
                if not isinstance(ev, dict):
                    continue
                if "current_tool_use" in ev and isinstance(ev["current_tool_use"], dict):
                    tu = ev["current_tool_use"]
                    tid = str(tu.get("toolUseId") or "")
                    tname = str(tu.get("name") or "")
                    if tid and tname and tid not in seen_tool_starts:
                        seen_tool_starts[tid] = tname
                        yield {
                            "type": "tool_start",
                            "tool_use_id": tid,
                            "tool": tname,
                        }
                elif "message" in ev and isinstance(ev["message"], dict):
                    msg = ev["message"]
                    if msg.get("role") == "user":
                        for item in msg.get("content", []):
                            if isinstance(item, dict) and "toolResult" in item:
                                tr = item["toolResult"]
                                tid = str(tr.get("toolUseId") or "")
                                tname = seen_tool_starts.get(tid, "tool")
                                status = str(tr.get("status") or "success")
                                yield {
                                    "type": "tool_end",
                                    "tool_use_id": tid,
                                    "tool": tname,
                                    "status": status,
                                }
                elif "data" in ev and isinstance(ev["data"], str) and ev["data"]:
                    reply_chunks.append(ev["data"])
                    yield {"type": "text_delta", "delta": ev["data"]}
                elif "result" in ev:
                    final_reply = str(ev["result"]).strip()
            used_llm = True
        except Exception as exc:
            logger.warning("Strands %s stream unavailable (%s); falling back locally.", provider_name, exc)
            if not reply_chunks:
                fallback = _local_fallback_turn(message, tools_by_name, ctx, history=history)
                final_reply = fallback
                yield {"type": "text_delta", "delta": fallback}
    else:
        yield {"type": "status", "provider": "local", "label": "Running local router..."}
        fallback = _local_fallback_turn(message, tools_by_name, ctx, history=history)
        final_reply = fallback
        for act in ctx.actions_taken:
            tname = str(act.get("tool") or "tool")
            yield {"type": "tool_end", "tool_use_id": tname, "tool": tname, "status": "success"}
        yield {"type": "text_delta", "delta": fallback}

    final_state = ctx.load()
    reply_text = (final_reply or "".join(reply_chunks)).strip()
    payload = AgentChatResponse(
        reply=reply_text,
        used_bedrock=used_llm,
        actions_taken=ctx.actions_taken,
        seat_diff=_compute_agent_seat_diff(before_state, final_state),
        state_version=final_state.version,
        state=final_state,
    )
    yield {"type": "done", "payload": payload.model_dump()}
