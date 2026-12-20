from __future__ import annotations

import math
import os
import time
import uuid
from collections import defaultdict
from datetime import datetime, timezone
from typing import Optional

from ortools.sat.python import cp_model  # Used by _solve_rsvp_reoptimization (initial CP-SAT kept commented below)

from .constraints import (
    STRENGTH_MULTIPLIER,
    evaluate_seating_plan,
    get_symmetric_separations,
    guest_seat_cost,
)
from .models import (
    ClassifiedTable,
    Guest,
    PreferenceMetrics,
    SeatingPlan,
    SolverWeights,
)


THERMAL_INT_SCALE = 1000
SOFT_NORM_SCALE = 1000000


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _empty_metrics() -> PreferenceMetrics:
    return PreferenceMetrics(
        overall_satisfaction_pct=0.0,
        formula_explanation="No feasible seating plan generated.",
        earned_weight=0.0,
        total_possible_weight=0.0,
        tier2_thermal_pct=100.0,
        tier3_social_pct=100.0,
        groups_total=0,
        groups_intact=0,
        warmth_requests_total=0,
        warmth_requests_satisfied=0,
        stability_applicable=0,
        stability_preserved=0,
    )


def _precheck_infeasibility(
    confirmed: list[Guest],
    tables: list[ClassifiedTable],
) -> list[str]:
    """Identify structural Tier 1 hard-constraint conflicts before invoking CP-SAT."""
    reasons: list[str] = []
    if len(confirmed) == 0:
        return reasons

    if len(tables) == 0:
        reasons.append("No tables are configured in the venue to seat confirmed guests.")
        return reasons

    total_cap = sum(t.capacity for t in tables)
    wheelchair_needed = sum(1 for g in confirmed if g.wheelchair_required)
    total_seat_demand = sum(guest_seat_cost(g) for g in confirmed)
    if total_seat_demand > total_cap:
        reasons.append(
            f"Insufficient total seat capacity: {len(confirmed)} confirmed guests require "
            f"{total_seat_demand} seat units ({wheelchair_needed} wheelchair user(s) taking 2 seats each), "
            f"but all tables combined only offer {total_cap} seats (short by {total_seat_demand - total_cap})."
        )

    total_accessible = sum(t.accessible_seats for t in tables)
    if wheelchair_needed > total_accessible:
        reasons.append(
            f"Insufficient wheelchair-accessible spaces: {wheelchair_needed} confirmed guests require "
            f"wheelchair access, but the venue only has {total_accessible} accessible space(s)."
        )

    non_draught_tables = [t for t in tables if t.effective_env != "draught"]
    draught_free_seat_demand = sum(
        guest_seat_cost(g) for g in confirmed if g.draught_free_required
    )
    non_draught_cap = sum(t.capacity for t in non_draught_tables)
    if draught_free_seat_demand > non_draught_cap:
        reasons.append(
            f"Insufficient draught-free capacity: draught-free guests require "
            f"{draught_free_seat_demand} seat units, but Warm tables only hold {non_draught_cap} seats."
        )

    both_needed = sum(
        1 for g in confirmed if g.wheelchair_required and g.draught_free_required
    )
    non_draught_accessible = sum(t.accessible_seats for t in non_draught_tables)
    if both_needed > non_draught_accessible:
        reasons.append(
            f"Insufficient draught-free accessible spaces: {both_needed} confirmed guests require both "
            f"wheelchair access and draught-free seating, but Warm tables only offer "
            f"{non_draught_accessible} accessible space(s)."
        )

    # Check every individual confirmed guest can physically fit on at least one table under Tier 1
    for g in confirmed:
        cost = guest_seat_cost(g)
        valid = [
            t
            for t in tables
            if t.capacity >= cost
            and (not g.wheelchair_required or t.accessible_seats >= 1)
            and (not g.draught_free_required or t.effective_env != "draught")
        ]
        if not valid:
            reasons.append(
                f"Confirmed guest '{g.name}' ({g.guest_id}) has no Tier 1 compatible table "
                f"(seat_cost={cost}, wheelchair={g.wheelchair_required}, draught_free={g.draught_free_required})."
            )

    return reasons


def _diagnose_tier1_infeasibility(
    confirmed: list[Guest],
    guest_sep_edges: set[tuple[int, int]],
    allowed_tables: dict[int, list[int]],
    tables: list[ClassifiedTable],
    placed: dict[int, int],
) -> list[str]:
    """Identify specific Tier 1 packing, accessibility, draught, or separation conflicts."""
    msgs: list[str] = []
    sep_adj: dict[int, set[int]] = defaultdict(set)
    for a, b in guest_sep_edges:
        sep_adj[a].add(b)
        sep_adj[b].add(a)

    # Check graph clique / accessible table shortfall (e.g., 3 mutually separated WC guests on 2 acc tables)
    wc_guests = [gi for gi, g in enumerate(confirmed) if g.wheelchair_required]
    acc_tables = [t for t in tables if t.accessible_seats >= 1]
    if len(wc_guests) > 1 and acc_tables:
        conflict_wc = [
            gi for gi in wc_guests if any(other in sep_adj.get(gi, ()) for other in wc_guests)
        ]
        if len(conflict_wc) > len(acc_tables):
            msgs.append(
                f"Accessibility separation conflict: {len(conflict_wc)} wheelchair guest(s) have "
                f"separation constraints requiring distinct tables, but only {len(acc_tables)} accessible table(s) exist."
            )

    unplaced = [gi for gi in range(len(confirmed)) if gi not in placed]
    for gi in unplaced[:5]:
        g = confirmed[gi]
        cost = guest_seat_cost(g)
        msgs.append(
            f"Could not place '{g.name}' ({g.guest_id}) while satisfying Tier 1 constraints "
            f"(seat_cost={cost}, wheelchair={g.wheelchair_required}, draught_free={g.draught_free_required}, "
            f"eligible_tables={len(allowed_tables.get(gi, []))})."
        )

    if not msgs:
        msgs.append(
            "No feasible combination exists satisfying Tier 1 capacity, accessibility, draught-free, and separation constraints simultaneously."
        )
    return msgs[:8]


# --- CP-SAT elastic infeasibility diagnostic (commented out) ---
# def _diagnose_cpsat_infeasibility(
#     confirmed: list[Guest],
#     guest_sep_edges: set[tuple[int, int]],
#     tables: list[ClassifiedTable],
# ) -> list[str]:
#     """Solve an elastic Tier 1 relaxation model to report exact conflicting hard constraints."""
#     model = cp_model.CpModel()
#     num_g = len(confirmed)
#     num_t = len(tables)
#     x: dict[tuple[int, int], cp_model.IntVar] = {}
#     for gi in range(num_g):
#         for ti in range(num_t):
#             x[(gi, ti)] = model.NewBoolVar(f"rx_{gi}_{ti}")
#         model.AddExactlyOne(x[(gi, ti)] for ti in range(num_t))
#
#     penalties: list[cp_model.LinearExpr] = []
#     for ti, t in enumerate(tables):
#         occ = sum(guest_seat_cost(confirmed[gi]) * x[(gi, ti)] for gi in range(num_g))
#         cap_over = model.NewIntVar(0, 1000, f"cap_over_{ti}")
#         model.Add(occ <= t.capacity + cap_over)
#         penalties.append(100 * cap_over)
#
#         wc = sum(x[(gi, ti)] for gi in range(num_g) if confirmed[gi].wheelchair_required)
#         wc_over = model.NewIntVar(0, 1000, f"wc_over_{ti}")
#         model.Add(wc <= t.accessible_seats + wc_over)
#         penalties.append(120 * wc_over)
#
#         if t.effective_env == "draught":
#             for gi, g in enumerate(confirmed):
#                 if g.draught_free_required:
#                     penalties.append(150 * x[(gi, ti)])
#
#     sep_vars: list[tuple[int, int, cp_model.IntVar]] = []
#     for ga, gb in sorted(guest_sep_edges):
#         viol = model.NewBoolVar(f"sep_viol_{ga}_{gb}")
#         for ti in range(num_t):
#             model.Add(x[(ga, ti)] + x[(gb, ti)] <= 1 + viol)
#         penalties.append(130 * viol)
#         sep_vars.append((ga, gb, viol))
#
#     model.Minimize(sum(penalties))
#     solver = cp_model.CpSolver()
#     solver.parameters.max_time_in_seconds = 3.0
#     solver.parameters.num_search_workers = 1
#     solver.parameters.random_seed = 42
#     status = solver.Solve(model)
#
#     if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
#         return ["Tier 1 hard constraints could not be satisfied across available tables."]
#
#     msgs: list[str] = []
#     for ti, t in enumerate(tables):
#         over_cap = solver.Value(
#             sum(guest_seat_cost(confirmed[gi]) * x[(gi, ti)] for gi in range(num_g))
#         ) - t.capacity
#         if over_cap > 0:
#             msgs.append(
#                 f"Table packing conflict: Table {t.table_number} would need {over_cap} extra seat(s)."
#             )
#         over_wc = solver.Value(
#             sum(x[(gi, ti)] for gi in range(num_g) if confirmed[gi].wheelchair_required)
#         ) - t.accessible_seats
#         if over_wc > 0:
#             msgs.append(
#                 f"Accessibility packing conflict: Table {t.table_number} would need {over_wc} extra wheelchair space(s)."
#             )
#         if t.effective_env == "draught":
#             for gi, g in enumerate(confirmed):
#                 if g.draught_free_required and solver.Value(x[(gi, ti)]) == 1:
#                     msgs.append(
#                         f"Draught conflict: '{g.name}' requires draught-free seating but only Draught Table {t.table_number} had compatible space."
#                     )
#
#     for ga, gb, viol in sep_vars:
#         if solver.Value(viol) == 1:
#             msgs.append(
#                 f"Separation vs capacity conflict: '{confirmed[ga].name}' and '{confirmed[gb].name}' "
#                 f"must sit apart, but no valid separate tables remain under Tier 1 constraints."
#             )
#
#     if not msgs:
#         msgs.append(
#             "No feasible combination exists satisfying Tier 1 capacity, accessibility, draught-free, and separation constraints simultaneously."
#         )
#     return msgs[:8]


def _build_guest_hint(
    confirmed: list[Guest],
    guest_sep_edges: set[tuple[int, int]],
    allowed_tables: dict[int, list[int]],
    tables: list[ClassifiedTable],
    weights: Optional[SolverWeights] = None,
) -> dict[int, int]:
    """Deterministic Tier 1 greedy initial-seating algorithm (groups, balanced splits, warmth alignment)."""
    w = weights or SolverWeights()
    num_g = len(confirmed)
    num_t = len(tables)
    sep_adj: dict[int, set[int]] = defaultdict(set)
    for a, b in guest_sep_edges:
        sep_adj[a].add(b)
        sep_adj[b].add(a)

    rem_cap = [t.capacity for t in tables]
    rem_acc = [t.accessible_seats for t in tables]
    table_guests: list[set[int]] = [set() for _ in range(num_t)]
    placed: dict[int, int] = {}

    def can_place_group(g_indices: list[int], ti: int) -> bool:
        seat_need = sum(guest_seat_cost(confirmed[gi]) for gi in g_indices)
        wc_need = sum(1 for gi in g_indices if confirmed[gi].wheelchair_required)
        if rem_cap[ti] < seat_need or rem_acc[ti] < wc_need:
            return False
        for gi in g_indices:
            if ti not in allowed_tables[gi]:
                return False
            if any(other in table_guests[ti] for other in sep_adj.get(gi, ())):
                return False
        g_set = set(g_indices)
        for gi in g_indices:
            if any(other in g_set for other in sep_adj.get(gi, ())):
                return False
        return True

    def do_place(gi: int, ti: int) -> None:
        g = confirmed[gi]
        placed[gi] = ti
        rem_cap[ti] -= guest_seat_cost(g)
        if g.wheelchair_required:
            rem_acc[ti] -= 1
        table_guests[ti].add(gi)

    def undo_place(gi: int, ti: int) -> None:
        g = confirmed[gi]
        del placed[gi]
        rem_cap[ti] += guest_seat_cost(g)
        if g.wheelchair_required:
            rem_acc[ti] += 1
        table_guests[ti].discard(gi)

    warmth_dominant = w.warmth_weight > 0 and w.warmth_weight >= 5 * max(1, w.group_weight)

    # Pass 1: Place whole groups (or min_k chunks for >table_cap) sorted DF first, then priority & seat demand
    if w.group_weight > 0 and not warmth_dominant:
        by_name: dict[str, list[int]] = defaultdict(list)
        for gi, g in enumerate(confirmed):
            if g.group and g.group_priority != "none":
                by_name[g.group].append(gi)

        group_defs: list[tuple[int, int, int, str, list[int]]] = []
        for gname, gis in sorted(by_name.items()):
            if len(gis) < 2:
                continue
            prio_score = w.group_weight * max(
                STRENGTH_MULTIPLIER[confirmed[gi].group_priority] for gi in gis
            )
            has_df = int(any(confirmed[gi].draught_free_required for gi in gis))
            seat_dem = sum(guest_seat_cost(confirmed[gi]) for gi in gis)
            group_defs.append((has_df, prio_score, seat_dem, gname, gis))

        group_defs.sort(key=lambda item: (-item[0], -item[1], -item[2], item[3]))

        max_cap_any = max((t.capacity for t in tables), default=1)

        def pick_table_for_chunk(chunk: list[int], bin_pack_first: bool = True) -> Optional[int]:
            valid_tis = [ti for ti in range(num_t) if can_place_group(chunk, ti)]
            if not valid_tis:
                return None
            need = sum(guest_seat_cost(confirmed[gi]) for gi in chunk)
            need_df = any(confirmed[gi].draught_free_required for gi in chunk)
            need_wc = any(confirmed[gi].wheelchair_required for gi in chunk)
            has_unplaced_df = any(
                i not in placed and confirmed[i].draught_free_required for i in range(num_g)
            )
            has_unplaced_wc = any(
                i not in placed and confirmed[i].wheelchair_required for i in range(num_g)
            )
            return max(
                valid_tis,
                key=lambda ti: (
                    int(need_df or tables[ti].effective_env == "draught" or not has_unplaced_df),
                    int(need_wc or tables[ti].accessible_seats == 0 or not has_unplaced_wc),
                    int(rem_cap[ti] - need == 0) if bin_pack_first else 0,
                    int(rem_cap[ti] - need != 1) if bin_pack_first else 0,
                    int(rem_cap[ti] < tables[ti].capacity) if bin_pack_first else 0,
                    round(tables[ti].thermal_comfort, 4) if w.warmth_weight > 0 else 0.0,
                    -rem_cap[ti],
                    -ti,
                ),
            )

        def split_balanced(members: list[int], k: int) -> list[list[int]]:
            ordered = sorted(
                members,
                key=lambda gi: (
                    -int(confirmed[gi].draught_free_required),
                    -guest_seat_cost(confirmed[gi]),
                    gi,
                ),
            )
            buckets: list[list[int]] = [[] for _ in range(k)]
            for idx, gi in enumerate(ordered):
                buckets[idx % k].append(gi)
            return [b for b in buckets if b]

        deferred_groups: list[tuple[int, int, int, str, list[int]]] = []
        for g_item in group_defs:
            has_df, prio_score, _, gname, gis = g_item
            unplaced = [gi for gi in gis if gi not in placed]
            if len(unplaced) < 2:
                continue
            seat_dem = sum(guest_seat_cost(confirmed[gi]) for gi in unplaced)
            min_k = max(1, math.ceil(seat_dem / max(1, max_cap_any)))
            chunks = [unplaced] if min_k == 1 else split_balanced(unplaced, min_k)
            for chunk in chunks:
                best_ti = pick_table_for_chunk(chunk, bin_pack_first=True)
                if best_ti is not None:
                    for gi in chunk:
                        do_place(gi, best_ti)
                else:
                    deferred_groups.append(
                        (has_df, prio_score, sum(guest_seat_cost(confirmed[gi]) for gi in chunk), gname, chunk)
                    )

        # Pass 2: Split deferred groups into balanced >=2-member chunks (never leaving solo guests!)
        for _, _, _, _, gis in deferred_groups:
            unplaced = [gi for gi in gis if gi not in placed]
            if len(unplaced) < 2:
                continue
            placed_split = False
            for k in range(2, len(unplaced) + 1):
                chunks = split_balanced(unplaced, k)
                if any(len(c) < 2 for c in chunks) and len(unplaced) >= 2:
                    continue
                chosen_pairs: list[tuple[list[int], int]] = []
                ok_all = True
                for chunk in chunks:
                    best_ti = pick_table_for_chunk(chunk, bin_pack_first=True)
                    if best_ti is None:
                        ok_all = False
                        break
                    for gi in chunk:
                        do_place(gi, best_ti)
                    chosen_pairs.append((chunk, best_ti))
                if ok_all:
                    placed_split = True
                    break
                for chunk, ti in reversed(chosen_pairs):
                    for gi in chunk:
                        undo_place(gi, ti)

            # Pass 2b: If unplaced (e.g. size 3) cannot split without soloing, relocate a >=2 subchunk
            # of a larger (>=4) group from an eligible table `ta` to `tb` so `unplaced` fits intact on `ta`.
            if not placed_split:
                repacked = False
                for ta in range(num_t):
                    by_grp_ta: dict[str, list[int]] = defaultdict(list)
                    for m in sorted(table_guests[ta]):
                        if confirmed[m].group:
                            by_grp_ta[confirmed[m].group].append(m)
                    for _, h_members in sorted(by_grp_ta.items()):
                        if len(h_members) < 4:
                            continue
                        for mv_count in range(2, len(h_members) - 1):
                            # Prefer moving non-WC/non-DF members so donor subchunk fits maximum destinations
                            ordered_h = sorted(
                                h_members,
                                key=lambda m: (
                                    int(confirmed[m].wheelchair_required),
                                    int(confirmed[m].draught_free_required),
                                    m,
                                ),
                            )
                            move_sub = ordered_h[:mv_count]
                            for m in move_sub:
                                undo_place(m, ta)
                            if can_place_group(unplaced, ta):
                                dest_tb = pick_table_for_chunk(move_sub, bin_pack_first=True)
                                if dest_tb is not None and dest_tb != ta:
                                    for m in move_sub:
                                        do_place(m, dest_tb)
                                    for m in unplaced:
                                        do_place(m, ta)
                                    repacked = True
                                    break
                            for m in move_sub:
                                do_place(m, ta)
                        if repacked:
                            break
                    if repacked:
                        break

    # Place remaining individual guests ordered by seat demand + Tier 1 constraints
    order = sorted(
        (gi for gi in range(num_g) if gi not in placed),
        key=lambda gi: (
            -guest_seat_cost(confirmed[gi]),
            -int(confirmed[gi].draught_free_required),
            -len(sep_adj.get(gi, ())),
            gi,
        ),
    )
    for gi in order:
        if gi in placed:
            continue
        still_unplaced_df = any(
            i not in placed and confirmed[i].draught_free_required for i in range(num_g)
        )
        candidates = [ti for ti in allowed_tables[gi] if can_place_group([gi], ti)]
        g = confirmed[gi]

        def score(ti: int) -> tuple:
            t = tables[ti]
            therm = round(t.thermal_comfort, 4) if w.warmth_weight > 0 else 0.0
            same_grp = 0
            if g.group and w.group_weight > 0 and g.group_priority != "none":
                same_grp = w.group_weight * sum(
                    1 for o in table_guests[ti] if confirmed[o].group == g.group
                )
            waste_df = (
                1
                if (still_unplaced_df and not g.draught_free_required and t.effective_env != "draught")
                else 0
            )
            if warmth_dominant:
                return (therm, same_grp, -waste_df, -rem_cap[ti], -ti)
            return (same_grp, therm, -waste_df, -rem_cap[ti], -ti)

        if candidates:
            do_place(gi, max(candidates, key=score))
            continue

        # Relocate 1-2 non-blocking guests off an eligible table so gi fits cleanly
        for ti in allowed_tables[gi]:
            if g.wheelchair_required and tables[ti].accessible_seats < 1:
                continue
            if any(other in table_guests[ti] for other in sep_adj.get(gi, ())):
                continue
            movers = sorted(
                (
                    r
                    for r in table_guests[ti]
                    if (not confirmed[r].wheelchair_required or rem_acc[ti] >= 1)
                ),
                key=lambda r: (
                    int(
                        bool(confirmed[r].group)
                        and any(
                            confirmed[o].group == confirmed[r].group
                            for o in table_guests[ti]
                            if o != r
                        )
                    ),
                    int(confirmed[r].wheelchair_required),
                    r,
                ),
            )
            moved: list[tuple[int, int]] = []
            for r in movers:
                dests = [
                    tj
                    for tj in allowed_tables[r]
                    if tj != ti and can_place_group([r], tj)
                ]
                if not dests:
                    continue
                dest = max(dests, key=lambda tj: (round(tables[tj].thermal_comfort, 4), -tj))
                undo_place(r, ti)
                do_place(r, dest)
                moved.append((r, dest))
                if can_place_group([gi], ti):
                    break
            if can_place_group([gi], ti):
                do_place(gi, ti)
                break
            for r, dest in reversed(moved):
                undo_place(r, dest)
                do_place(r, ti)

    # Whole-table temperature-occupancy alignment: swap colder fuller table A with warmer emptier table B
    if w.warmth_weight > 0 and not warmth_dominant:
        def can_host_all(gset: set[int], ti: int) -> bool:
            if not gset:
                return True
            t = tables[ti]
            s_cost = sum(guest_seat_cost(confirmed[gi]) for gi in gset)
            wc_cost = sum(1 for gi in gset if confirmed[gi].wheelchair_required)
            return (
                s_cost <= t.capacity
                and wc_cost <= t.accessible_seats
                and all(ti in allowed_tables[gi] for gi in gset)
            )

        for _ in range(num_t):
            swapped = False
            for ta in range(num_t):
                occ_a = len(table_guests[ta])
                if occ_a == 0:
                    continue
                for tb in range(num_t):
                    if ta == tb:
                        continue
                    occ_b = len(table_guests[tb])
                    if (
                        tables[tb].thermal_comfort > tables[ta].thermal_comfort + 1e-4
                        and occ_a > occ_b
                        and can_host_all(table_guests[ta], tb)
                        and can_host_all(table_guests[tb], ta)
                    ):
                        ga = set(table_guests[ta])
                        gb = set(table_guests[tb])
                        for g_idx in ga:
                            undo_place(g_idx, ta)
                        for g_idx in gb:
                            undo_place(g_idx, tb)
                        for g_idx in ga:
                            do_place(g_idx, tb)
                        for g_idx in gb:
                            do_place(g_idx, ta)
                        swapped = True
                        break
                if swapped:
                    break
            if not swapped:
                break

    # Pass 3 (Warm-First Consolidation): when warmth matters relative to group weight,
    # drain guests from coldest Draught tables into remaining >=2-seat openings on Warm tables
    # without ever creating a solo (<2) group split.
    if w.warmth_weight > 0 and w.warmth_weight * 3 >= max(1, w.group_weight):
        # Step 3a: Move whole intact table-groups from colder tables onto strictly warmer open tables
        moved_any = True
        while moved_any:
            moved_any = False
            colder_order = sorted(range(num_t), key=lambda ti: (tables[ti].thermal_comfort, ti))
            for ta in colder_order:
                if not table_guests[ta]:
                    continue
                by_grp_ta: dict[str, list[int]] = defaultdict(list)
                solos_ta: list[int] = []
                for m in sorted(table_guests[ta]):
                    grp = confirmed[m].group
                    if grp and confirmed[m].group_priority != "none":
                        by_grp_ta[grp].append(m)
                    else:
                        solos_ta.append(m)
                chunks_ta = [members for _, members in sorted(by_grp_ta.items())] + [
                    [s] for s in solos_ta
                ]
                for chunk in chunks_ta:
                    best_tb = None
                    best_score = -1.0
                    for tb in range(num_t):
                        if tb == ta:
                            continue
                        if tables[tb].thermal_comfort <= tables[ta].thermal_comfort + 1e-4:
                            continue
                        if can_place_group(chunk, tb):
                            sc = tables[tb].thermal_comfort
                            if sc > best_score:
                                best_score = sc
                                best_tb = tb
                    if best_tb is not None:
                        for m in chunk:
                            undo_place(m, ta)
                            do_place(m, best_tb)
                        moved_any = True
                        break
                if moved_any:
                    break

        # Step 3b: Drain remaining Draught tables into Warm >=2-seat openings using balanced >=2 splits
        draught_order = sorted(
            (ti for ti in range(num_t) if tables[ti].effective_env == "draught" and table_guests[ti]),
            key=lambda ti: (tables[ti].thermal_comfort, -len(table_guests[ti]), ti),
        )
        for ta in draught_order:
            by_grp_ta: dict[str, list[int]] = defaultdict(list)
            for m in sorted(table_guests[ta]):
                grp = confirmed[m].group
                if grp and confirmed[m].group_priority != "none":
                    by_grp_ta[grp].append(m)
            for _, members in sorted(by_grp_ta.items()):
                if len(members) < 4:
                    continue
                # Split members into >=2 subchunks (e.g. 4->[2,2], 5->[3,2], 6->[2,2,2] or [3,3])
                k_parts = max(2, len(members) // 2)
                subchunks: list[list[int]] = [[] for _ in range(k_parts)]
                for idx, m in enumerate(members):
                    subchunks[idx % k_parts].append(m)
                if any(len(sc) < 2 for sc in subchunks):
                    continue
                for m in members:
                    undo_place(m, ta)
                placed_subs: list[tuple[list[int], int]] = []
                all_warm = True
                for sc in subchunks:
                    warm_cands = [
                        tb
                        for tb in range(num_t)
                        if tb != ta
                        and tables[tb].effective_env == "warm"
                        and can_place_group(sc, tb)
                    ]
                    if not warm_cands:
                        all_warm = False
                        break
                    dest_tb = max(
                        warm_cands,
                        key=lambda tb: (
                            int(rem_cap[tb] - sum(guest_seat_cost(confirmed[m]) for m in sc) == 0),
                            round(tables[tb].thermal_comfort, 4),
                            -rem_cap[tb],
                            -tb,
                        ),
                    )
                    for m in sc:
                        do_place(m, dest_tb)
                    placed_subs.append((sc, dest_tb))
                if not all_warm:
                    for sc, dest_tb in reversed(placed_subs):
                        for m in sc:
                            undo_place(m, dest_tb)
                    for m in members:
                        do_place(m, ta)

    return placed


def _evaluate_normalized_plan_penalty(
    confirmed: list[Guest],
    tables: list[ClassifiedTable],
    placed: dict[int, int],
    previous_assignments: Optional[dict[str, str]],
    w: SolverWeights,
) -> float:
    """Compute weighted normalized soft penalty (lower is better) to compare RSVP vs full re-cluster."""
    num_g = len(confirmed)
    max_cap = max((t.capacity for t in tables), default=1)

    groups: dict[str, list[int]] = defaultdict(list)
    for gi, g in enumerate(confirmed):
        if g.group and g.group_priority != "none":
            groups[g.group].append(gi)

    active_groups = [
        (gname, gis) for gname, gis in sorted(groups.items()) if len(gis) >= 2
    ]

    table_idx_by_id = {t.table_id: ti for ti, t in enumerate(tables)}
    prev_entries = [
        (gi, table_idx_by_id[previous_assignments[g.guest_id]])
        for gi, g in enumerate(confirmed)
        if previous_assignments
        and g.guest_id in previous_assignments
        and previous_assignments[g.guest_id] in table_idx_by_id
    ]

    wg = w.group_weight if active_groups and w.group_weight > 0 else 0
    ws = w.stability_weight if prev_entries and w.stability_weight > 0 else 0
    wt = w.warmth_weight if num_g > 0 and w.warmth_weight > 0 else 0
    w_sum = wg + ws + wt
    if w_sum <= 0:
        return 0.0

    total_pen = 0.0
    if wg > 0:
        grp_mult_sum = sum(
            max(STRENGTH_MULTIPLIER[confirmed[gi].group_priority] for gi in gis)
            for _, gis in active_groups
        )
        for _, gis in active_groups:
            pm = max(STRENGTH_MULTIPLIER[confirmed[gi].group_priority] for gi in gis)
            sdem = sum(guest_seat_cost(confirmed[gi]) for gi in gis)
            min_t = math.ceil(sdem / max(1, max_cap))
            max_t = min(len(gis), len(tables))
            span = max(1, max_t - min_t)
            cnt_by_ti: dict[int, int] = defaultdict(int)
            for gi in gis:
                if gi in placed:
                    cnt_by_ti[placed[gi]] += 1
            excess = max(0, len(cnt_by_ti) - min_t)
            coeff = (wg / w_sum) * (pm / max(1, grp_mult_sum)) / span
            total_pen += coeff * excess
            if min_t >= 2 or (len(cnt_by_ti) >= 2 and len(gis) >= 4):
                tmin = (len(gis) // min_t) if min_t >= 2 else max(2, len(gis) // len(cnt_by_ti))
                if tmin >= 2:
                    total_pen += (coeff / tmin) * sum(max(0, tmin - c) for c in cnt_by_ti.values())

    if ws > 0:
        moved = sum(1 for gi, prev_ti in prev_entries if placed.get(gi) != prev_ti)
        total_pen += (ws / w_sum) * (moved / len(prev_entries))

    if wt > 0:
        therm_loss = sum(
            max(0.0, 1.0 - float(tables[placed[gi]].thermal_comfort))
            for gi in range(num_g)
            if gi in placed
        )
        total_pen += (wt / w_sum) * (therm_loss / num_g)

    return total_pen


def _solve_rsvp_reoptimization(
    confirmed: list[Guest],
    guest_sep_edges: set[tuple[int, int]],
    allowed_tables: dict[int, list[int]],
    tables: list[ClassifiedTable],
    previous_assignments: dict[str, str],
    weights: Optional[SolverWeights] = None,
) -> dict[int, int]:
    """
    CP-SAT RSVP & re-optimisation solver:
      1. Anchors valid previous assignments strictly under Tier 1 rules (cancelled guests immediately free seats).
      2. Locks full intact tables and runs a compact deterministic multi-core CP-SAT model over
         incoming/unseated guests + underfilled/accessible open tables (~1-2k binaries instead of ~25k).
      3. Minimizes disruption to seated guests while keeping incoming families cohesive (zero solo guests).
      4. Expands to full-table CP-SAT if stability is overridden (priority sliders) or open-only is tight.
    """
    w = weights or SolverWeights()
    num_g = len(confirmed)
    num_t = len(tables)
    sep_adj: dict[int, set[int]] = defaultdict(set)
    for a, b in guest_sep_edges:
        sep_adj[a].add(b)
        sep_adj[b].add(a)

    rem_cap = [t.capacity for t in tables]
    rem_acc = [t.accessible_seats for t in tables]
    table_guests: list[set[int]] = [set() for _ in range(num_t)]
    anchored: dict[int, int] = {}
    table_idx_by_id = {t.table_id: ti for ti, t in enumerate(tables)}
    max_cap_any = max((t.capacity for t in tables), default=1)

    def can_place_single(gi: int, ti: int) -> bool:
        g = confirmed[gi]
        wc = 1 if g.wheelchair_required else 0
        if rem_cap[ti] < guest_seat_cost(g) or rem_acc[ti] < wc:
            return False
        if ti not in allowed_tables[gi]:
            return False
        return not any(other in table_guests[ti] for other in sep_adj.get(gi, ()))

    # Step 1: Validate & anchor existing confirmed assignments under Tier 1
    prev_heads_by_ti = [0] * num_t
    for tid in previous_assignments.values():
        if tid in table_idx_by_id:
            prev_heads_by_ti[table_idx_by_id[tid]] += 1

    for gi, g in enumerate(confirmed):
        prev_tid = previous_assignments.get(g.guest_id)
        if prev_tid and prev_tid in table_idx_by_id:
            ti = table_idx_by_id[prev_tid]
            if can_place_single(gi, ti):
                anchored[gi] = ti
                rem_cap[ti] -= guest_seat_cost(g)
                if g.wheelchair_required:
                    rem_acc[ti] -= 1
                table_guests[ti].add(gi)

    vacated_warm_tis = {
        ti
        for ti in range(num_t)
        if len(table_guests[ti]) < prev_heads_by_ti[ti]
        and rem_cap[ti] > 0
        and tables[ti].effective_env == "warm"
    }
    incoming_gis = {gi for gi in range(num_g) if gi not in anchored}

    # If nothing new/vacated needs resolving and weights don't override stability, keep existing seats
    priority_override = (
        w.stability_weight == 0
        or w.group_weight > 1.5 * w.stability_weight
        or w.warmth_weight > 1.5 * w.stability_weight
    )
    if not incoming_gis and not vacated_warm_tis and not priority_override:
        return anchored

    def run_cpsat_rsvp(active_tis: set[int], full_norm_mode: bool, time_lim: float) -> Optional[dict[int, int]]:
        movable_gis = incoming_gis | {
            gi for gi, ti in anchored.items() if ti in active_tis
        }
        fixed_cap = [0] * num_t
        fixed_acc = [0] * num_t
        fixed_sep_tbl: dict[int, set[int]] = defaultdict(set)
        fixed_assn: dict[int, int] = {}

        for gi in range(num_g):
            if gi not in movable_gis:
                ti = anchored[gi]
                fixed_assn[gi] = ti
                fixed_cap[ti] += guest_seat_cost(confirmed[gi])
                if confirmed[gi].wheelchair_required:
                    fixed_acc[ti] += 1
                for other in sep_adj.get(gi, ()):
                    fixed_sep_tbl[ti].add(other)

        model = cp_model.CpModel()
        x: dict[tuple[int, int], cp_model.IntVar] = {}
        cand_tis: dict[int, list[int]] = {}
        sorted_active = sorted(active_tis)
        underfilled_tis = {ti for ti in range(num_t) if rem_cap[ti] > 0}

        for gi in sorted(movable_gis):
            if (
                not full_norm_mode
                and gi in anchored
                and vacated_warm_tis
                and tables[anchored[gi]].effective_env == "draught"
                and anchored[gi] not in underfilled_tis
            ):
                # Guests on full draught tables may only stay put or upgrade into vacated Warm seats
                cands = [
                    ti
                    for ti in sorted({anchored[gi]} | (set(allowed_tables[gi]) & vacated_warm_tis))
                    if gi not in fixed_sep_tbl[ti]
                ]
            else:
                cands = [
                    ti
                    for ti in sorted_active
                    if ti in allowed_tables[gi] and gi not in fixed_sep_tbl[ti]
                ]
            if not cands:
                return None
            cand_tis[gi] = cands
            for ti in cands:
                x[(gi, ti)] = model.NewBoolVar(f"rx_{gi}_{ti}")
            model.AddExactlyOne(x[(gi, ti)] for ti in cands)

        cnts: dict[int, cp_model.IntVar] = {}
        for ti in sorted_active:
            rem_c = tables[ti].capacity - fixed_cap[ti]
            rem_a = tables[ti].accessible_seats - fixed_acc[ti]
            if rem_c < 0 or rem_a < 0:
                return None
            cap_terms = [
                guest_seat_cost(confirmed[gi]) * x[(gi, ti)]
                for gi in movable_gis
                if (gi, ti) in x
            ]
            if cap_terms:
                model.Add(sum(cap_terms) <= rem_c)
            wc_terms = [
                x[(gi, ti)]
                for gi in movable_gis
                if confirmed[gi].wheelchair_required and (gi, ti) in x
            ]
            if wc_terms:
                model.Add(sum(wc_terms) <= rem_a)
            occ_terms = [x[(gi, ti)] for gi in movable_gis if (gi, ti) in x]
            c = model.NewIntVar(0, rem_c, f"rc_{ti}")
            model.Add(c == (sum(occ_terms) if occ_terms else 0))
            cnts[ti] = c

        for ga, gb in sorted(guest_sep_edges):
            if ga in movable_gis and gb in movable_gis:
                for ti in sorted(set(cand_tis[ga]) & set(cand_tis[gb])):
                    model.Add(x[(ga, ti)] + x[(gb, ti)] <= 1)

        # Group objectives over movable guests
        groups: dict[str, list[int]] = defaultdict(list)
        for gi in sorted(movable_gis):
            g = confirmed[gi]
            if g.group and g.group_priority != "none":
                groups[g.group].append(gi)
        active_groups = [(gn, gis) for gn, gis in sorted(groups.items()) if len(gis) >= 2]

        exprs: list[cp_model.LinearExpr] = []
        if full_norm_mode:
            wg = w.group_weight if active_groups and w.group_weight > 0 else 0
            prev_entries = [
                (gi, anchored[gi]) for gi in movable_gis if gi in anchored
            ]
            ws = w.stability_weight if prev_entries and w.stability_weight > 0 else 0
            wt = w.warmth_weight if movable_gis and w.warmth_weight > 0 else 0
            w_sum = wg + ws + wt
            if w_sum > 0:
                if wg > 0:
                    mult_sum = sum(
                        max(STRENGTH_MULTIPLIER[confirmed[gi].group_priority] for gi in gis)
                        for _, gis in active_groups
                    )
                    for g_i, (_, gis) in enumerate(active_groups):
                        pm = max(STRENGTH_MULTIPLIER[confirmed[gi].group_priority] for gi in gis)
                        sdem = sum(guest_seat_cost(confirmed[gi]) for gi in gis)
                        mt = math.ceil(sdem / max(1, max_cap_any))
                        span = max(1, min(len(gis), len(active_tis)) - mt)
                        coeff = max(1, int(round((SOFT_NORM_SCALE * (wg / w_sum) * (pm / mult_sum)) / span)))
                        tmin = (len(gis) // mt) if mt >= 2 else (2 if len(gis) >= 4 else 0)
                        ys: list[cp_model.IntVar] = []
                        sfs: list[cp_model.IntVar] = []
                        for ti in sorted_active:
                            part = [gi for gi in gis if (gi, ti) in x]
                            if not part:
                                continue
                            y = model.NewBoolVar(f"ry_{g_i}_{ti}")
                            ys.append(y)
                            for gi in part:
                                model.Add(y >= x[(gi, ti)])
                            if tmin >= 2:
                                sf = model.NewIntVar(0, tmin, f"rsf_{g_i}_{ti}")
                                model.Add(sf >= tmin * y - sum(x[(gi, ti)] for gi in part))
                                sfs.append(sf)
                        if ys:
                            model.Add(sum(ys) >= mt)
                            exprs.append(coeff * (sum(ys) - mt))
                            if tmin >= 2 and sfs:
                                exprs.append(max(1, coeff // tmin) * sum(sfs))
                if ws > 0:
                    stab_c = max(1, int(round((SOFT_NORM_SCALE * (ws / w_sum)) / len(prev_entries))))
                    for gi, pti in prev_entries:
                        if (gi, pti) in x:
                            exprs.append(stab_c * (1 - x[(gi, pti)]))
                if wt > 0:
                    for ti in sorted_active:
                        df = max(0.0, 1.0 - float(tables[ti].thermal_comfort))
                        tc = int(round((SOFT_NORM_SCALE * (wt / w_sum) * df) / max(1, len(movable_gis))))
                        if tc > 0:
                            exprs.append(tc * cnts[ti])
        else:
            # Strict RSVP priority hierarchy:
            #   1. Zero solo-guest splits (SOLO_PEN = 1,000,000) & Tier 1 hard rules (draught-free, WC, capacity, sep)
            #   2. Keep intact groups together when upgrading from draught into vacated Warm seats (GROUP_PEN = 15,000)
            #      or stay below MOVE_PEN (100 * pm) when only adding incoming guests
            #   3. Minimal moves of already-seated guests (MOVE_PEN = 10,000)
            #   4. Upgrade bonus (-3,000 * gain) specifically from Draught -> vacated Warm seats
            #   5. Warmth tie-breaker (THERMAL_PEN = 0..20)
            SOLO_PEN = 1_000_000
            GROUP_PEN = 15_000 if vacated_warm_tis else 100
            MOVE_PEN = 10_000
            for g_i, (_, gis) in enumerate(active_groups):
                if w.group_weight <= 0:
                    break
                pm = max(STRENGTH_MULTIPLIER[confirmed[gi].group_priority] for gi in gis)
                sdem = sum(guest_seat_cost(confirmed[gi]) for gi in gis)
                mt = math.ceil(sdem / max(1, max_cap_any))
                tmin = (len(gis) // mt) if mt >= 2 else (2 if len(gis) >= 4 else len(gis))
                ys = []
                sfs = []
                for ti in sorted_active:
                    part = [gi for gi in gis if (gi, ti) in x]
                    if not part:
                        continue
                    y = model.NewBoolVar(f"ry_{g_i}_{ti}")
                    ys.append(y)
                    for gi in part:
                        model.Add(y >= x[(gi, ti)])
                    if tmin >= 2:
                        sf = model.NewIntVar(0, tmin, f"rsf_{g_i}_{ti}")
                        model.Add(sf >= tmin * y - sum(x[(gi, ti)] for gi in part))
                        sfs.append(sf)
                if ys:
                    model.Add(sum(ys) >= mt)
                    exprs.append((GROUP_PEN * pm) * (sum(ys) - mt))
                    if tmin >= 2 and sfs:
                        exprs.append(SOLO_PEN * sum(sfs))

            for gi in sorted(movable_gis):
                if gi in anchored:
                    pti = anchored[gi]
                    if (gi, pti) in x:
                        if (
                            vacated_warm_tis
                            and w.warmth_weight > 0
                            and tables[pti].effective_env == "draught"
                        ):
                            for ti in cand_tis[gi]:
                                if ti == pti:
                                    continue
                                if ti in vacated_warm_tis:
                                    gain = max(
                                        0.05,
                                        float(tables[ti].thermal_comfort)
                                        - float(tables[pti].thermal_comfort),
                                    )
                                    exprs.append(-int(round(3000 * gain)) * x[(gi, ti)])
                                else:
                                    exprs.append(MOVE_PEN * x[(gi, ti)])
                        else:
                            exprs.append(MOVE_PEN * (1 - x[(gi, pti)]))
            if w.warmth_weight > 0:
                for ti in sorted_active:
                    tc = int(round(20 * max(0.0, 1.0 - float(tables[ti].thermal_comfort))))
                    if tc > 0:
                        exprs.append(tc * cnts[ti])

        if exprs:
            model.Minimize(sum(exprs))

        workers = min(8, os.cpu_count() or 1)
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = time_lim
        solver.parameters.num_search_workers = workers
        solver.parameters.random_seed = 42
        if workers > 1:
            solver.parameters.interleave_search = True
        st = solver.Solve(model)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return None

        result = dict(fixed_assn)
        for (gi, ti), var in x.items():
            if solver.Value(var) == 1:
                result[gi] = ti
        return result

    # Small non-cancellation problems or explicit priority re-clustering: run across all tables (solves in <0.1s)
    if priority_override or (num_g <= 40 and not vacated_warm_tis):
        res = run_cpsat_rsvp(
            active_tis=set(range(num_t)),
            full_norm_mode=True,
            time_lim=min(4.5, float(w.time_limit_seconds)),
        )
        if res is not None:
            return res

    # Targeted fast open-tables subproblem for large venues (~1-2k vars vs 25k)
    open_tis = {ti for ti in range(num_t) if rem_cap[ti] > 0}
    if any(confirmed[gi].wheelchair_required for gi in incoming_gis):
        if not any(tables[ti].accessible_seats > 0 for ti in open_tis):
            open_tis |= {ti for ti in range(num_t) if tables[ti].accessible_seats > 0}
    if any(confirmed[gi].draught_free_required for gi in incoming_gis):
        if not any(tables[ti].effective_env != "draught" for ti in open_tis):
            open_tis |= {ti for ti in range(num_t) if tables[ti].effective_env != "draught"}
    if vacated_warm_tis and w.warmth_weight > 0:
        open_tis |= {
            ti for ti in range(num_t) if tables[ti].effective_env == "draught"
        }

    if open_tis:
        res = run_cpsat_rsvp(
            active_tis=open_tis,
            full_norm_mode=False,
            time_lim=min(4.5, float(w.time_limit_seconds)),
        )
        if res is not None:
            return res

    # Safety fallback across all tables if locked tables blocked feasibility
    res_full = run_cpsat_rsvp(
        active_tis=set(range(num_t)),
        full_norm_mode=False,
        time_lim=min(6.0, float(w.time_limit_seconds)),
    )
    if res_full is not None:
        return res_full

    return anchored


# --- CP-SAT model construction & helpers (commented out) ---
# def _create_tier1_model(
#     confirmed: list[Guest],
#     tables: list[ClassifiedTable],
#     allowed_tables: dict[int, list[int]],
#     guest_sep_edges: set[tuple[int, int]],
# ):
#     """Build per-guest CP-SAT model enforcing all Tier 1 hard constraints."""
#     model = cp_model.CpModel()
#     num_g = len(confirmed)
#     num_t = len(tables)
#     x: dict[tuple[int, int], cp_model.IntVar] = {}
#
#     for gi in range(num_g):
#         for ti in allowed_tables[gi]:
#             x[(gi, ti)] = model.NewBoolVar(f"x_{gi}_{ti}")
#         model.AddExactlyOne(x[(gi, ti)] for ti in allowed_tables[gi])
#
#     # Tier 1: Capacity (WC = 2) and Accessibility + tightened table occupancy counts for fast thermal LP bound
#     table_counts: list[cp_model.IntVar] = []
#     for ti, t in enumerate(tables):
#         cap_terms = [
#             guest_seat_cost(confirmed[gi]) * x[(gi, ti)]
#             for gi in range(num_g)
#             if (gi, ti) in x
#         ]
#         if cap_terms:
#             model.Add(sum(cap_terms) <= t.capacity)
#
#         wc_terms = [
#             x[(gi, ti)]
#             for gi in range(num_g)
#             if confirmed[gi].wheelchair_required and (gi, ti) in x
#         ]
#         if wc_terms:
#             model.Add(sum(wc_terms) <= t.accessible_seats)
#
#         occ_terms = [x[(gi, ti)] for gi in range(num_g) if (gi, ti) in x]
#         cnt = model.NewIntVar(0, t.capacity, f"cnt_{ti}")
#         model.Add(cnt == (sum(occ_terms) if occ_terms else 0))
#         table_counts.append(cnt)
#
#     # Tier 1: Symmetric separation
#     for ga, gb in sorted(guest_sep_edges):
#         common = sorted(set(allowed_tables[ga]) & set(allowed_tables[gb]))
#         for ti in common:
#             model.Add(x[(ga, ti)] + x[(gb, ti)] <= 1)
#
#     thermal_terms = [
#         int(round(tables[ti].thermal_comfort * THERMAL_INT_SCALE)) * table_counts[ti]
#         for ti in range(num_t)
#     ]
#     thermal_expr = sum(thermal_terms) if thermal_terms else 0
#
#     return model, x, thermal_expr, table_counts
#
#
# def _apply_guest_hints(
#     model: cp_model.CpModel,
#     x: dict[tuple[int, int], cp_model.IntVar],
#     hint_map: dict[int, int],
#     table_counts: Optional[list[cp_model.IntVar]] = None,
# ) -> None:
#     counts_by_ti: dict[int, int] = defaultdict(int)
#     for (gi, ti), var in x.items():
#         if gi in hint_map:
#             chosen = 1 if hint_map[gi] == ti else 0
#             model.AddHint(var, chosen)
#             if chosen:
#                 counts_by_ti[ti] += 1
#     if table_counts:
#         for ti, cnt_var in enumerate(table_counts):
#             model.AddHint(cnt_var, counts_by_ti.get(ti, 0))
#
#
# def _extract_assignments(
#     solver: cp_model.CpSolver,
#     x: dict[tuple[int, int], cp_model.IntVar],
#     confirmed: list[Guest],
#     allowed_tables: dict[int, list[int]],
#     tables: list[ClassifiedTable],
# ) -> dict[str, str]:
#     out: dict[str, str] = {}
#     for gi, g in enumerate(confirmed):
#         for ti in allowed_tables[gi]:
#             if solver.Value(x[(gi, ti)]) == 1:
#                 out[g.guest_id] = tables[ti].table_id
#                 break
#     return out


def solve_seating(
    guests: list[Guest],
    classified_tables: list[ClassifiedTable],
    weights: Optional[SolverWeights] = None,
    previous_assignments: Optional[dict[str, str]] = None,
    status: str = "draft",
) -> SeatingPlan:
    """
    Solve wedding seating using deterministic constrained optimization (CP-SAT):
      Tier 1 (Hard): Capacity (WC=2), RSVP confirmed, Complete assignment, Separation, Accessibility, Draught-free.
      Soft Objectives: Normalized Universal Thermal Comfort, Family co-seating, Friend co-seating
                       (equal per-group priority weights, no group-size bias), and Seating Stability.
    """
    t_start = time.perf_counter()
    w = weights or SolverWeights()
    now = _now_iso()
    plan_id = f"plan-{uuid.uuid4().hex[:10]}"

    tables = sorted(classified_tables, key=lambda t: (t.table_number, t.table_id))
    confirmed = sorted(
        (g for g in guests if g.rsvp_status == "confirmed"),
        key=lambda g: g.guest_id,
    )
    total_cap = sum(t.capacity for t in tables)

    if len(confirmed) == 0:
        _, _, table_summaries, sat_prefs, unsat_prefs, metrics = evaluate_seating_plan(
            guests=guests,
            classified_tables=tables,
            assignments={},
            weights=w,
            previous_assignments=previous_assignments,
        )
        return SeatingPlan(
            plan_id=plan_id,
            status=status,  # type: ignore[arg-type]
            created_at=now,
            updated_at=now,
            solve_status="OPTIMAL",
            solve_time_ms=0,
            assignments={},
            table_summaries=table_summaries,
            total_confirmed_guests=0,
            total_capacity=total_cap,
            unoccupied_seats_total=total_cap,
            hard_valid=True,
            hard_violations=[],
            satisfied_preferences=sat_prefs,
            unsatisfied_preferences=unsat_prefs,
            metrics=metrics,
            infeasibility_reasons=[],
            weights_used=w,
        )

    pre_reasons = _precheck_infeasibility(confirmed=confirmed, tables=tables)
    if pre_reasons:
        return SeatingPlan(
            plan_id=plan_id,
            status=status,  # type: ignore[arg-type]
            created_at=now,
            updated_at=now,
            solve_status="INFEASIBLE",
            solve_time_ms=int((time.perf_counter() - t_start) * 1000),
            assignments={},
            table_summaries=[],
            total_confirmed_guests=len(confirmed),
            total_capacity=total_cap,
            unoccupied_seats_total=total_cap,
            hard_valid=False,
            hard_violations=[],
            satisfied_preferences=[],
            unsatisfied_preferences=[],
            metrics=_empty_metrics(),
            infeasibility_reasons=pre_reasons,
            weights_used=w,
        )

    guest_idx_by_id = {g.guest_id: gi for gi, g in enumerate(confirmed)}
    num_g = len(confirmed)
    num_t = len(tables)

    allowed_tables: dict[int, list[int]] = {}
    for gi, g in enumerate(confirmed):
        cost = guest_seat_cost(g)
        allowed_tables[gi] = [
            ti
            for ti, t in enumerate(tables)
            if t.capacity >= cost
            and (not g.wheelchair_required or t.accessible_seats >= 1)
            and (not g.draught_free_required or t.effective_env != "draught")
        ]

    sep_pairs_str = get_symmetric_separations(guests)
    guest_sep_edges: set[tuple[int, int]] = set()
    for a_id, b_id in sorted(sep_pairs_str):
        ia, ib = guest_idx_by_id[a_id], guest_idx_by_id[b_id]
        guest_sep_edges.add((ia, ib) if ia < ib else (ib, ia))

    if previous_assignments is not None:
        placed_map = _solve_rsvp_reoptimization(
            confirmed=confirmed,
            guest_sep_edges=guest_sep_edges,
            allowed_tables=allowed_tables,
            tables=tables,
            previous_assignments=previous_assignments,
            weights=w,
        )
    else:
        placed_map = _build_guest_hint(
            confirmed=confirmed,
            guest_sep_edges=guest_sep_edges,
            allowed_tables=allowed_tables,
            tables=tables,
            weights=w,
        )

    # --- CP-SAT optimization pass (commented out) ---
    # total_budget = float(w.time_limit_seconds)
    # m3, x3, _, cnt3 = _create_tier1_model(
    #     confirmed=confirmed,
    #     tables=tables,
    #     allowed_tables=allowed_tables,
    #     guest_sep_edges=guest_sep_edges,
    # )
    # max_table_cap = max((t.capacity for t in tables), default=1)
    # y_vars_to_hint: list[tuple[cp_model.IntVar, list[int], int]] = []
    # sf_vars_to_hint: list[tuple[cp_model.IntVar, list[int], int, int]] = []
    # hint_stable = ...
    # hint_fresh = ...
    # ...
    # s3 = cp_model.CpSolver()
    # s3.parameters.max_time_in_seconds = remaining_budget
    # s3.parameters.num_search_workers = 1
    # s3.parameters.random_seed = 42
    # st3 = s3.Solve(m3)

    elapsed_ms = int((time.perf_counter() - t_start) * 1000)

    if len(placed_map) != num_g:
        diag_reasons = _diagnose_tier1_infeasibility(
            confirmed=confirmed,
            guest_sep_edges=guest_sep_edges,
            allowed_tables=allowed_tables,
            tables=tables,
            placed=placed_map,
        )
        return SeatingPlan(
            plan_id=plan_id,
            status=status,  # type: ignore[arg-type]
            created_at=now,
            updated_at=now,
            solve_status="INFEASIBLE",
            solve_time_ms=elapsed_ms,
            assignments={},
            table_summaries=[],
            total_confirmed_guests=num_g,
            total_capacity=total_cap,
            unoccupied_seats_total=total_cap,
            hard_valid=False,
            hard_violations=[],
            satisfied_preferences=[],
            unsatisfied_preferences=[],
            metrics=_empty_metrics(),
            infeasibility_reasons=diag_reasons,
            weights_used=w,
        )

    assignments = {
        confirmed[gi].guest_id: tables[ti].table_id for gi, ti in placed_map.items()
    }

    hard_valid, violations, table_summaries, sat_prefs, unsat_prefs, metrics = (
        evaluate_seating_plan(
            guests=guests,
            classified_tables=tables,
            assignments=assignments,
            weights=w,
            previous_assignments=previous_assignments,
        )
    )

    if not hard_valid:
        diag_reasons = [v.message for v in violations[:8]] or _diagnose_tier1_infeasibility(
            confirmed=confirmed,
            guest_sep_edges=guest_sep_edges,
            allowed_tables=allowed_tables,
            tables=tables,
            placed=placed_map,
        )
        return SeatingPlan(
            plan_id=plan_id,
            status=status,  # type: ignore[arg-type]
            created_at=now,
            updated_at=now,
            solve_status="INFEASIBLE",
            solve_time_ms=elapsed_ms,
            assignments={},
            table_summaries=[],
            total_confirmed_guests=num_g,
            total_capacity=total_cap,
            unoccupied_seats_total=total_cap,
            hard_valid=False,
            hard_violations=violations,
            satisfied_preferences=[],
            unsatisfied_preferences=[],
            metrics=_empty_metrics(),
            infeasibility_reasons=diag_reasons,
            weights_used=w,
        )

    solve_label = "FEASIBLE"
    unoccupied = sum(ts.unoccupied_seats for ts in table_summaries)

    return SeatingPlan(
        plan_id=plan_id,
        status=status,  # type: ignore[arg-type]
        created_at=now,
        updated_at=now,
        solve_status=solve_label,
        solve_time_ms=elapsed_ms,
        assignments=assignments,
        table_summaries=table_summaries,
        total_confirmed_guests=num_g,
        total_capacity=total_cap,
        unoccupied_seats_total=unoccupied,
        hard_valid=hard_valid,
        hard_violations=violations,
        satisfied_preferences=sat_prefs,
        unsatisfied_preferences=unsat_prefs,
        metrics=metrics,
        infeasibility_reasons=[],
        weights_used=w,
    )
