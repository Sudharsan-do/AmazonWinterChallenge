from __future__ import annotations

import math
from collections import defaultdict
from typing import Optional

from .models import (
    ClassifiedTable,
    ConstraintViolation,
    Guest,
    PreferenceMetrics,
    PreferenceStrength,
    SoftPreferenceDetail,
    SolverWeights,
    TableSummary,
)


STRENGTH_MULTIPLIER: dict[PreferenceStrength, int] = {
    "none": 0,
    "normal": 1,
    "strong": 3,
}


def guest_seat_cost(guest: Guest) -> int:
    """Wheelchair users occupy 2 seats of table capacity; regular guests occupy 1 seat."""
    return 2 if guest.wheelchair_required else 1


def get_symmetric_separations(guests: list[Guest]) -> set[tuple[str, str]]:
    """Return canonical sorted pairs (a, b) of confirmed guests who must not sit together."""
    confirmed_ids = {g.guest_id for g in guests if g.rsvp_status == "confirmed"}
    pairs: set[tuple[str, str]] = set()
    for g in guests:
        if g.guest_id not in confirmed_ids:
            continue
        for other_id in g.must_not_sit_with:
            if other_id in confirmed_ids and other_id != g.guest_id:
                a, b = (g.guest_id, other_id) if g.guest_id < other_id else (other_id, g.guest_id)
                pairs.add((a, b))
    return pairs


def evaluate_seating_plan(
    guests: list[Guest],
    classified_tables: list[ClassifiedTable],
    assignments: dict[str, str],
    weights: Optional[SolverWeights] = None,
    previous_assignments: Optional[dict[str, str]] = None,
) -> tuple[
    bool,
    list[ConstraintViolation],
    list[TableSummary],
    list[SoftPreferenceDetail],
    list[SoftPreferenceDetail],
    PreferenceMetrics,
]:
    """
    Validate Tier 1 hard constraints (capacity, RSVP, complete assignment, separation,
    accessibility, draught restriction) and evaluate normalized soft objectives:
    Universal Thermal Comfort, Group co-seating, and Seating Stability.
    """
    w = weights or SolverWeights()
    table_by_id = {t.table_id: t for t in classified_tables}
    guest_by_id = {g.guest_id: g for g in guests}
    confirmed = sorted(
        (g for g in guests if g.rsvp_status == "confirmed"),
        key=lambda g: g.guest_id,
    )
    confirmed_ids = {g.guest_id for g in confirmed}

    violations: list[ConstraintViolation] = []

    # Tier 1: RSVP validation (no unknown or unconfirmed guests may be seated)
    for gid, tid in sorted(assignments.items()):
        if gid not in guest_by_id:
            violations.append(
                ConstraintViolation(
                    code="H2_UNKNOWN_GUEST",
                    severity="hard",
                    message=f"Assignment references unknown guest '{gid}'.",
                    guest_ids=[gid],
                    table_ids=[tid],
                )
            )
        elif gid not in confirmed_ids:
            violations.append(
                ConstraintViolation(
                    code="H2_NON_CONFIRMED_SEATED",
                    severity="hard",
                    message=(
                        f"Guest '{guest_by_id[gid].name}' ({gid}) has RSVP "
                        f"'{guest_by_id[gid].rsvp_status}' and cannot be seated."
                    ),
                    guest_ids=[gid],
                    table_ids=[tid],
                )
            )

    # Tier 1: Complete assignment to valid tables
    table_occupants: dict[str, list[Guest]] = defaultdict(list)
    for g in confirmed:
        tid = assignments.get(g.guest_id)
        if tid is None:
            violations.append(
                ConstraintViolation(
                    code="H2_UNSEATED",
                    severity="hard",
                    message=f"Confirmed guest '{g.name}' ({g.guest_id}) has no table assignment.",
                    guest_ids=[g.guest_id],
                )
            )
            continue
        if tid not in table_by_id:
            violations.append(
                ConstraintViolation(
                    code="H2_INVALID_TABLE",
                    severity="hard",
                    message=f"Guest '{g.name}' ({g.guest_id}) is assigned to non-existent table '{tid}'.",
                    guest_ids=[g.guest_id],
                    table_ids=[tid],
                )
            )
            continue
        table_occupants[tid].append(g)

    # Tier 1: Table capacity (wheelchair = 2), accessibility, and draught restriction
    table_summaries: list[TableSummary] = []
    for t in sorted(classified_tables, key=lambda item: (item.table_number, item.table_id)):
        occ_guests = sorted(table_occupants.get(t.table_id, []), key=lambda g: g.guest_id)
        wheelchair_users = [g for g in occ_guests if g.wheelchair_required]
        seats_used = sum(guest_seat_cost(g) for g in occ_guests)

        if seats_used > t.capacity:
            violations.append(
                ConstraintViolation(
                    code="H1_CAPACITY",
                    severity="hard",
                    message=(
                        f"Table {t.table_number} requires {seats_used} seats "
                        f"({len(occ_guests) - len(wheelchair_users)} regular + "
                        f"{len(wheelchair_users)} wheelchair × 2 seats), "
                        f"exceeding capacity of {t.capacity}."
                    ),
                    guest_ids=[g.guest_id for g in occ_guests],
                    table_ids=[t.table_id],
                )
            )

        if len(wheelchair_users) > t.accessible_seats:
            violations.append(
                ConstraintViolation(
                    code="H6_ACCESSIBILITY",
                    severity="hard",
                    message=(
                        f"Table {t.table_number} has {len(wheelchair_users)} wheelchair users, "
                        f"exceeding its {t.accessible_seats} accessible seat(s)."
                    ),
                    guest_ids=[g.guest_id for g in wheelchair_users],
                    table_ids=[t.table_id],
                )
            )

        if t.effective_env == "draught":
            for g in occ_guests:
                if g.draught_free_required:
                    violations.append(
                        ConstraintViolation(
                            code="H7_DRAUGHT",
                            severity="hard",
                            message=(
                                f"'{g.name}' ({g.guest_id}) requires draught-free seating and cannot "
                                f"sit at Draught Table {t.table_number}."
                            ),
                            guest_ids=[g.guest_id],
                            table_ids=[t.table_id],
                        )
                    )

        table_summaries.append(
            TableSummary(
                table_id=t.table_id,
                table_number=t.table_number,
                capacity=t.capacity,
                occupancy=len(occ_guests),
                seats_used=seats_used,
                wheelchair_count=len(wheelchair_users),
                unoccupied_seats=max(0, t.capacity - seats_used),
                accessible_seats=t.accessible_seats,
                accessible_used=len(wheelchair_users),
                effective_env=t.effective_env,
                guest_ids=[g.guest_id for g in occ_guests],
            )
        )

    # Tier 1: Separation requirements (symmetric)
    for gid_a, gid_b in sorted(get_symmetric_separations(guests)):
        ta = assignments.get(gid_a)
        tb = assignments.get(gid_b)
        if ta is not None and tb is not None and ta == tb:
            t_num = table_by_id[ta].table_number if ta in table_by_id else ta
            ga, gb = guest_by_id[gid_a], guest_by_id[gid_b]
            violations.append(
                ConstraintViolation(
                    code="H4_SEPARATION",
                    severity="hard",
                    message=(
                        f"'{ga.name}' ({gid_a}) and '{gb.name}' ({gid_b}) must not share a table, "
                        f"but both are at Table {t_num}."
                    ),
                    guest_ids=[gid_a, gid_b],
                    table_ids=[ta],
                )
            )

    satisfied_prefs: list[SoftPreferenceDetail] = []
    unsatisfied_prefs: list[SoftPreferenceDetail] = []

    # Soft Objectives: Universal thermal comfort + Equal-weight normalized Group and Stability (no group-size inflation)
    warmth_total = len(confirmed)
    warmth_satisfied = 0
    thermal_comfort_sum = 0.0

    for g in confirmed:
        tid = assignments.get(g.guest_id)
        t_obj = table_by_id.get(tid) if tid else None
        comfort = round(t_obj.thermal_comfort, 4) if t_obj is not None else 0.0
        thermal_comfort_sum += comfort
        is_warm = t_obj is not None and t_obj.effective_env == "warm"
        if is_warm:
            warmth_satisfied += 1

        detail = SoftPreferenceDetail(
            category="warmth",
            subject=f"{g.name} ({g.guest_id})",
            strength="strong",
            satisfied=is_warm,
            satisfaction_ratio=comfort,
            detail=(
                f"Seated at {t_obj.effective_env.title()} Table {t_obj.table_number} "
                f"({t_obj.effective_temp_c:.1f}°C, comfort {t_obj.thermal_comfort:.2f})"
                if t_obj
                else "Unassigned"
            ),
        )
        if is_warm:
            satisfied_prefs.append(detail)
        else:
            unsatisfied_prefs.append(detail)

    tier2_thermal_pct = (
        round((thermal_comfort_sum / warmth_total) * 100.0, 2)
        if warmth_total > 0
        else 100.0
    )

    # Tier 3: Equal-weight normalized Universal Thermal, Group, and Stability objectives
    max_table_cap = max((t.capacity for t in classified_tables), default=1)
    tier3_earned = 0.0
    tier3_possible = 0.0
    if warmth_total > 0 and w.warmth_weight > 0:
        tier3_possible += float(w.warmth_weight)
        tier3_earned += float(w.warmth_weight) * (thermal_comfort_sum / warmth_total)

    def evaluate_group_category(
        category: str,
        group_attr: str,
        priority_attr: str,
        base_weight: int,
    ) -> tuple[int, int]:
        nonlocal tier3_earned, tier3_possible
        groups: dict[str, list[Guest]] = defaultdict(list)
        for g in confirmed:
            grp_name = getattr(g, group_attr)
            prio = getattr(g, priority_attr)
            if grp_name and prio != "none":
                groups[grp_name].append(g)

        active_groups = [(name, sorted(mems, key=lambda m: m.guest_id)) for name, mems in sorted(groups.items()) if len(mems) >= 2]
        total_groups = len(active_groups)
        intact_groups = 0
        if total_groups == 0:
            return 0, 0

        cat_earned = 0.0
        cat_possible = 0.0

        for grp_name, members in active_groups:
            max_mult = max(STRENGTH_MULTIPLIER[getattr(m, priority_attr)] for m in members)
            strength_label: PreferenceStrength = "strong" if max_mult >= 3 else "normal"
            member_seat_demand = sum(guest_seat_cost(m) for m in members)
            min_tables_needed = math.ceil(member_seat_demand / max(1, max_table_cap))

            counts_by_table: dict[str, int] = defaultdict(int)
            for m in members:
                tid = assignments.get(m.guest_id)
                if tid is not None:
                    counts_by_table[tid] += 1

            tables_used = len(counts_by_table)
            achievable_co_seated = min(len(members), max_table_cap) - 1
            if achievable_co_seated <= 0:
                avg_ratio = 1.0
            else:
                member_ratios: list[float] = []
                for m in members:
                    tid = assignments.get(m.guest_id)
                    c = counts_by_table.get(tid, 0) if tid is not None else 0
                    member_ratios.append(min(1.0, max(0.0, (c - 1) / achievable_co_seated)))
                avg_ratio = sum(member_ratios) / len(member_ratios)

            is_intact = tables_used <= min_tables_needed and tables_used > 0
            if is_intact:
                intact_groups += 1

            # Group weight depends strictly on priority (never multiplied by len(members))
            grp_weight = float(max_mult)
            cat_possible += grp_weight
            cat_earned += grp_weight * avg_ratio

            table_breakdown = ", ".join(
                f"T{table_by_id[tid].table_number}({cnt})"
                for tid, cnt in sorted(
                    counts_by_table.items(),
                    key=lambda kv: (-kv[1], table_by_id[kv[0]].table_number if kv[0] in table_by_id else 0),
                )
                if tid in table_by_id
            )
            detail = SoftPreferenceDetail(
                category=category,  # type: ignore[arg-type]
                subject=grp_name,
                strength=strength_label,
                satisfied=is_intact,
                satisfaction_ratio=round(avg_ratio, 4),
                detail=(
                    f"{len(members)} confirmed guests across {tables_used} table(s): {table_breakdown}"
                    if tables_used > 0
                    else "Unassigned"
                ),
            )
            if is_intact:
                satisfied_prefs.append(detail)
            else:
                unsatisfied_prefs.append(detail)

        if base_weight > 0 and cat_possible > 0:
            tier3_possible += float(base_weight)
            tier3_earned += float(base_weight) * (cat_earned / cat_possible)

        return total_groups, intact_groups

    groups_total, groups_intact = evaluate_group_category(
        "group", "group", "group_priority", w.group_weight
    )

    # Tier 3: Stability (normalized fraction of applicable previously seated guests preserved)
    stability_applicable = 0
    stability_preserved = 0
    if previous_assignments:
        for g in confirmed:
            prev_tid = previous_assignments.get(g.guest_id)
            if prev_tid is None or prev_tid not in table_by_id:
                continue
            stability_applicable += 1
            curr_tid = assignments.get(g.guest_id)
            kept = curr_tid == prev_tid
            if kept:
                stability_preserved += 1
            elif curr_tid in table_by_id:
                prev_num = table_by_id[prev_tid].table_number
                curr_num = table_by_id[curr_tid].table_number
                unsatisfied_prefs.append(
                    SoftPreferenceDetail(
                        category="stability",
                        subject=f"{g.name} ({g.guest_id})",
                        strength="normal",
                        satisfied=False,
                        satisfaction_ratio=0.0,
                        detail=f"Moved from Table {prev_num} to Table {curr_num}",
                    )
                )

        if stability_applicable > 0 and w.stability_weight > 0:
            tier3_possible += float(w.stability_weight)
            tier3_earned += float(w.stability_weight) * (stability_preserved / stability_applicable)

    tier3_social_pct = (
        round((tier3_earned / tier3_possible) * 100.0, 2)
        if tier3_possible > 0
        else 100.0
    )

    # Normalized overall soft objective score across active weighted categories
    earned_weight = 0.0
    total_possible_weight = 0.0
    if tier3_possible > 0:
        total_possible_weight = 10.0
        earned_weight = 10.0 * (tier3_social_pct / 100.0)

    overall_pct = (
        round((earned_weight / total_possible_weight) * 100.0, 1)
        if total_possible_weight > 0
        else 100.0
    )

    formula = (
        "Hierarchical constrained optimization: Tier 1 enforces hard constraints (capacity with "
        "WC=2, RSVP confirmed, separation, accessibility, draught-free); soft objectives optimize "
        "normalized Universal Thermal Comfort (from steady-state °C field), Group co-seating "
        "(equal per-group priority weights, uninflated by group size), and Seating Stability."
    )

    metrics = PreferenceMetrics(
        overall_satisfaction_pct=overall_pct,
        formula_explanation=formula,
        earned_weight=round(earned_weight, 2),
        total_possible_weight=round(total_possible_weight, 2),
        tier2_thermal_pct=tier2_thermal_pct,
        tier3_social_pct=tier3_social_pct,
        groups_total=groups_total,
        groups_intact=groups_intact,
        warmth_requests_total=warmth_total,
        warmth_requests_satisfied=warmth_satisfied,
        stability_applicable=stability_applicable,
        stability_preserved=stability_preserved,
    )

    hard_valid = len(violations) == 0
    return (
        hard_valid,
        violations,
        table_summaries,
        satisfied_prefs,
        unsatisfied_prefs,
        metrics,
    )


MANUAL_MOVE_EXEMPT_CODES: frozenset[str] = frozenset({
    "H4_SEPARATION",
    "H7_DRAUGHT",
})


def validate_manual_move(
    guests: list[Guest],
    classified_tables: list[ClassifiedTable],
    current_assignments: dict[str, str],
    guest_id: str,
    target_table_id: str,
    swap_with_guest_id: Optional[str] = None,
) -> tuple[bool, list[ConstraintViolation], dict[str, str]]:
    """
    Validate a manual guest move (or swap) against hard seating constraints:
    enforces RSVP confirmation, valid guest/table, table capacity (WC = 2 seats), and
    wheelchair accessible seats. H4_SEPARATION and H7_DRAUGHT are intentionally exempt
    from blocking manual overrides (returned as advisory warnings instead).
    Returns (allowed, violations, assignments).
    """
    guest_by_id = {g.guest_id: g for g in guests}
    table_by_id = {t.table_id: t for t in classified_tables}

    if guest_id not in guest_by_id:
        return (
            False,
            [
                ConstraintViolation(
                    code="H2_UNKNOWN_GUEST",
                    severity="hard",
                    message=f"Guest '{guest_id}' does not exist.",
                    guest_ids=[guest_id],
                )
            ],
            current_assignments,
        )

    guest = guest_by_id[guest_id]
    if target_table_id not in table_by_id:
        return (
            False,
            [
                ConstraintViolation(
                    code="H2_INVALID_TABLE",
                    severity="hard",
                    message=f"Target table '{target_table_id}' does not exist.",
                    table_ids=[target_table_id],
                )
            ],
            current_assignments,
        )

    proposed = dict(current_assignments)
    old_table_id = proposed.get(guest_id)
    affected_guests: set[str] = {guest_id}
    affected_tables: set[str] = {target_table_id}
    if old_table_id is not None:
        affected_tables.add(old_table_id)

    if swap_with_guest_id:
        if swap_with_guest_id not in guest_by_id:
            return (
                False,
                [
                    ConstraintViolation(
                        code="H2_UNKNOWN_GUEST",
                        severity="hard",
                        message=f"Swap guest '{swap_with_guest_id}' does not exist.",
                        guest_ids=[swap_with_guest_id],
                    )
                ],
                current_assignments,
            )
        if old_table_id is None:
            return (
                False,
                [
                    ConstraintViolation(
                        code="H2_UNSEATED",
                        severity="hard",
                        message=f"Cannot swap '{guest.name}' because they do not have a current table.",
                        guest_ids=[guest_id],
                    )
                ],
                current_assignments,
            )
        swap_guest = guest_by_id[swap_with_guest_id]
        swap_table_id = proposed.get(swap_with_guest_id)
        if swap_table_id is None:
            return (
                False,
                [
                    ConstraintViolation(
                        code="H2_UNSEATED",
                        severity="hard",
                        message=f"Cannot swap with '{swap_guest.name}' because they do not have a current table.",
                        guest_ids=[swap_with_guest_id],
                    )
                ],
                current_assignments,
            )
        affected_guests.add(swap_with_guest_id)
        affected_tables.add(swap_table_id)
        proposed[guest_id] = target_table_id
        proposed[swap_with_guest_id] = old_table_id
    else:
        proposed[guest_id] = target_table_id

    _, before_violations, _, _, _, _ = evaluate_seating_plan(
        guests=guests,
        classified_tables=classified_tables,
        assignments=current_assignments,
    )
    before_keys = {
        (v.code, tuple(sorted(v.guest_ids)), tuple(sorted(v.table_ids)))
        for v in before_violations
    }

    _, after_violations, _, _, _, _ = evaluate_seating_plan(
        guests=guests,
        classified_tables=classified_tables,
        assignments=proposed,
    )

    blocking: list[ConstraintViolation] = []
    advisory: list[ConstraintViolation] = []
    for v in after_violations:
        v_key = (v.code, tuple(sorted(v.guest_ids)), tuple(sorted(v.table_ids)))
        touches_move = bool(affected_guests.intersection(v.guest_ids)) or bool(
            affected_tables.intersection(v.table_ids)
        )
        is_new = v_key not in before_keys
        if is_new or touches_move:
            if v.code in MANUAL_MOVE_EXEMPT_CODES:
                advisory.append(v)
            else:
                blocking.append(v)

    if blocking:
        return False, blocking, current_assignments

    return True, advisory, proposed
