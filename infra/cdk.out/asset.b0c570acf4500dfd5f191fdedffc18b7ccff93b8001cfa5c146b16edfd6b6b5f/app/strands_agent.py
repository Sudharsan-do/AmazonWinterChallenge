from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from typing import Any, Optional

from strands import Agent, tool
from strands.models.bedrock import BedrockModel

from .constraints import evaluate_seating_plan, validate_manual_move
from .env_classifier import compute_venue_thermodynamics
from .mailer import send_invitations
from .models import (
    AgentChatResponse,
    EnvZone,
    Guest,
    InvitationSendRequest,
    RsvpStatus,
    WeddingState,
)
from .persistence import StateStoreProtocol
from .qr_passes import revoke_passes_for_guests
from .solver import solve_seating
from .token_registry import generate_guest_auth_token


DEFAULT_BEDROCK_MODEL_ID = "in.anthropic.claude-haiku-4-5-20251001-v1:0"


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


def _resolve_group_name(state: WeddingState, query: str) -> Optional[str]:
    """Match a family/friend group name case-insensitively (e.g. 'Sharma' -> 'Sharma Family')."""
    q = re.sub(r"\b(the|family|group)\b", "", query.lower()).strip()
    groups = sorted({g.group for g in state.guests if g.group})
    for grp in groups:
        if grp.lower() == query.strip().lower():
            return grp
    for grp in groups:
        if q and q in grp.lower():
            return grp
    for grp in groups:
        if any(tok in grp.lower() for tok in q.split() if len(tok) >= 3):
            return grp
    return None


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
    ) -> list[dict[str, Any]]:
        """Search guests by name, ID, group, or RSVP status and show their current table."""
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
        return results[:30]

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
        resolved = _resolve_group_name(state, group_query)
        if not resolved:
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

        hard_valid, val_violations, summaries, sat, unsat, metrics = evaluate_seating_plan(
            guests=state.guests,
            classified_tables=state.classified_tables,
            assignments=new_assign,
            weights=state.solver_weights,
        )
        state.approved_plan.assignments = new_assign
        state.approved_plan.table_summaries = summaries
        state.approved_plan.unoccupied_seats_total = sum(s.unoccupied_seats for s in summaries)
        state.approved_plan.hard_valid = hard_valid
        state.approved_plan.hard_violations = val_violations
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
            "warnings": [v.message for v in val_violations],
        }
        ctx.record("manual_move_guest", res)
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
        resolved_grp = _resolve_group_name(state, q) if (
            "family" in q.lower() or "group" in q.lower()
        ) else None

        if resolved_grp:
            targets = [g for g in state.guests if g.group == resolved_grp]
        else:
            ql = q.lower()
            targets = [
                g
                for g in state.guests
                if ql == g.guest_id.lower()
                or ql in g.name.lower()
                or (g.email and ql == g.email.lower())
            ]
            if not targets:
                fallback_grp = _resolve_group_name(state, q)
                if fallback_grp:
                    targets = [g for g in state.guests if g.group == fallback_grp]

        if not targets:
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
        resp = send_invitations(
            ctx.store,
            state,
            InvitationSendRequest(
                scope=valid_scope,  # type: ignore[arg-type]
                group_name=group_name or None,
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

    return [
        get_wedding_overview,
        search_guests,
        get_table_details,
        mark_family_arrived_and_seat,
        add_new_guest_and_seat,
        update_guest_rsvp,
        manual_move_guest,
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
- If the user says a family arrived (e.g. "The Sharma family just arrived, find seats for them"), call `mark_family_arrived_and_seat`.
- If a confirmed guest or family cannot come at the last moment (e.g. "Sudhar Raj won't make it tonight", "Suresh Sharma cancelled"), call `mark_guests_declined_and_reseat` to mark them declined, free their seats, and re-optimise seating cleanly.
- If the user corrects a previous mistake (e.g. "Wait that's not the Sharma family, that's the Gupta family" or "undo that"), FIRST call `list_state_history` to find the version right before the mistake, call `rollback_to_version` to undo it cleanly using stored inverse deltas, and THEN call `mark_family_arrived_and_seat("Gupta")`.
- Report exact guest names, assigned table numbers, state versions, and any constraint warnings concisely.
"""


def _local_fallback_turn(
    message: str,
    tools_by_name: dict[str, Any],
    ctx: AgentExecutionContext,
) -> str:
    """
    Deterministic offline router using the exact same Strands @tool functions when
    Amazon Bedrock credentials/model access are not configured locally.
    """
    text = message.strip()
    lower = text.lower()

    # Pattern 1: Correction + replacement ("not the X family, that's the Y family")
    corr_match = re.search(
        r"not\s+(?:the\s+)?([a-zA-Z]+)\s*(?:family|group)?.*?(?:that'?s|it'?s|is)\s+(?:the\s+)?([a-zA-Z]+)\s*(?:family|group)?",
        lower,
    )
    if corr_match:
        wrong_grp = corr_match.group(1)
        right_grp = corr_match.group(2)
        history = tools_by_name["list_state_history"](limit=10)
        target_ver = None
        for ev in history:
            if wrong_grp in ev.get("summary", "").lower() and ev.get("parent_version"):
                target_ver = int(ev["parent_version"])
                break
        if target_ver is None and len(history) >= 2 and history[0].get("parent_version"):
            target_ver = int(history[0]["parent_version"])

        rb_msg = ""
        if target_ver is not None:
            rb = tools_by_name["rollback_to_version"](
                target_version=target_ver,
                reason=f"Misidentified {wrong_grp.title()} as {right_grp.title()}",
            )
            rb_msg = (
                f"Rolled back v{rb['rolled_back_from']} -> v{rb['restored_to_version']} "
                f"(recorded as v{rb['new_current_version']}). "
            )

        seated = tools_by_name["mark_family_arrived_and_seat"](group_query=right_grp)
        if seated.get("success"):
            tables_str = ", ".join(
                f"{s['name']} -> Table #{s['table_number']}" for s in seated["seats"]
            )
            return f"{rb_msg}Seated {seated['group']} (v{seated['version']}): {tables_str}."
        return f"{rb_msg}Could not seat '{right_grp}': {seated.get('error')}"

    # Pattern 2: Explicit rollback / undo
    if any(k in lower for k in ("rollback", "undo", "revert")):
        ver_m = re.search(r"v(?:ersion)?\s*(\d+)", lower)
        history = tools_by_name["list_state_history"](limit=5)
        target_ver = (
            int(ver_m.group(1))
            if ver_m
            else (int(history[0]["parent_version"]) if history and history[0].get("parent_version") else None)
        )
        if target_ver is None:
            return "Already at the earliest recorded state version; nothing to roll back."
        rb = tools_by_name["rollback_to_version"](target_version=target_ver, reason=text)
        return (
            f"Rolled back from v{rb['rolled_back_from']} to v{rb['restored_to_version']} "
            f"(new state v{rb['new_current_version']})."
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
        return f"Could not mark '{who}' declined: {res.get('error')}"

    # Pattern 4: Send invitations
    if any(k in lower for k in ("send invite", "send invitation", "email invite", "mail invite", "send my", "send mail")):
        grp_m = re.search(r"to\s+(?:the\s+)?([a-zA-Z]+)\s+family", lower)
        if grp_m:
            resp = tools_by_name["send_guest_invitations"](
                scope="group", group_name=grp_m.group(1)
            )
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

    # Pattern 5: History
    if "history" in lower or "timeline" in lower or "versions" in lower:
        hist = tools_by_name["list_state_history"](limit=8)
        lines = [f"v{h['version']} [{h['action']}] — {h['summary']}" for h in hist]
        return "Recent state history:\n" + "\n".join(lines)

    # Pattern 6: Find / where is guest
    find_m = re.search(r"(?:where is|find|search)\s+([a-zA-Z0-9\s\-]+)", lower)
    if find_m:
        q = find_m.group(1).strip()
        matches = tools_by_name["search_guests"](query=q)
        if not matches:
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
        "Try: 'The Sharma family just arrived, find seats for them' or 'Undo / rollback'."
    )


def run_agent_turn(
    store: StateStoreProtocol,
    owner_sub: str,
    default_state_factory: Any,
    message: str,
    history: Optional[list[dict[str, str]]] = None,
) -> AgentChatResponse:
    """
    Execute one conversational turn using the AWS Strands Agents SDK + Amazon Bedrock
    (when USE_BEDROCK_AGENT=true and AWS credentials exist), or the local deterministic
    tool router when running offline.
    """
    ctx = AgentExecutionContext(
        store=store,
        owner_sub=owner_sub,
        default_state_factory=default_state_factory,
    )
    tools = _build_tools(ctx)
    tools_by_name = {fn.__name__: fn for fn in tools}

    use_bedrock = os.environ.get("USE_BEDROCK_AGENT", "false").strip().lower() == "true"
    used_bedrock = False
    reply_text = ""

    if use_bedrock:
        region = (
            os.environ.get("BEDROCK_REGION")
            or os.environ.get("AWS_REGION")
            or os.environ.get("AWS_DEFAULT_REGION")
            or "ap-south-1"
        )
        model_id = os.environ.get("BEDROCK_MODEL_ID", DEFAULT_BEDROCK_MODEL_ID).strip()
        max_tokens = int(os.environ.get("BEDROCK_MAX_TOKENS", "2048"))
        try:
            model = BedrockModel(
                region_name=region,
                model_id=model_id,
                max_tokens=max_tokens,
                temperature=0.1,
            )
            agent = Agent(
                model=model,
                tools=tools,
                system_prompt=SYSTEM_PROMPT,
                callback_handler=None,
            )
            prompt = message
            if history:
                recent = "\n".join(
                    f"{m.get('role', 'user')}: {m.get('content', '')}"
                    for m in history[-6:]
                )
                prompt = f"Recent conversation:\n{recent}\n\nCurrent user request: {message}"
            result = agent(prompt)
            reply_text = str(result)
            used_bedrock = True
        except Exception as exc:
            # Graceful fallback if Bedrock model isn't enabled in local environment
            fallback = _local_fallback_turn(message, tools_by_name, ctx)
            reply_text = f"[Bedrock unavailable locally ({exc}); ran local tool router]\n{fallback}"
    else:
        reply_text = _local_fallback_turn(message, tools_by_name, ctx)

    final_state = ctx.load()
    return AgentChatResponse(
        reply=reply_text,
        used_bedrock=used_bedrock,
        actions_taken=ctx.actions_taken,
        state_version=final_state.version,
        state=final_state,
    )
