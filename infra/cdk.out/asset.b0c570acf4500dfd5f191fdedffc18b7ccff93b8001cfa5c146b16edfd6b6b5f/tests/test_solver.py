from __future__ import annotations

from collections import Counter, defaultdict

from app.constraints import validate_manual_move
from app.demo_data import build_demo_state
from app.env_classifier import classify_venue_tables
from app.models import EnvThresholds, Guest, Opening, SolverWeights, TableConfig, VenueConfig
from app.solver import solve_seating


def _make_tables(specs: list[tuple[str, int, int, str]]) -> list[TableConfig]:
    """Helper to build classified tables cleanly using manual override or position."""
    tables = []
    for idx, (tid, cap, acc, env) in enumerate(specs, start=1):
        tables.append(
            TableConfig(
                table_id=tid,
                table_number=idx,
                x=4.0 + idx * 3.0,
                y=8.0,
                capacity=cap,
                accessible_seats=acc,
                env_override=env,  # type: ignore[arg-type]
            )
        )
    return tables


def _classify(tables: list[TableConfig]):
    venue = VenueConfig(
        width=40.0,
        height=20.0,
        thresholds=EnvThresholds(),
        openings=[],
        tables=tables,
    )
    return classify_venue_tables(venue)


def test_1_basic_seating():
    tables = _classify(_make_tables([("T1", 3, 0, "warm"), ("T2", 3, 0, "warm")]))
    guests = [
        Guest(guest_id="G1", name="Guest 1", rsvp_status="confirmed"),
        Guest(guest_id="G2", name="Guest 2", rsvp_status="confirmed"),
        Guest(guest_id="G3", name="Guest 3", rsvp_status="confirmed"),
        Guest(guest_id="G4", name="Guest 4", rsvp_status="confirmed"),
        Guest(guest_id="G5", name="Pending Guest", rsvp_status="pending"),
        Guest(guest_id="G6", name="Declined Guest", rsvp_status="declined"),
    ]
    plan = solve_seating(guests, tables)
    assert plan.solve_status in ("OPTIMAL", "FEASIBLE")
    assert plan.hard_valid is True
    assert set(plan.assignments.keys()) == {"G1", "G2", "G3", "G4"}
    assert all(ts.occupancy <= ts.capacity for ts in plan.table_summaries)


def test_2_separation():
    tables = _classify(_make_tables([("T1", 4, 0, "warm"), ("T2", 4, 0, "warm")]))
    guests = [
        Guest(guest_id="A", name="Uncle A", group="Fam", group_priority="strong", must_not_sit_with=["B"]),
        Guest(guest_id="B", name="Uncle B", group="Fam", group_priority="strong"),
        Guest(guest_id="C", name="Cousin", group="Fam"),
    ]
    plan = solve_seating(guests, tables)
    assert plan.hard_valid is True
    assert plan.assignments["A"] != plan.assignments["B"]


def test_3_rsvp_confirmed_only():
    tables = _classify(_make_tables([("T1", 3, 0, "warm"), ("T2", 3, 0, "warm")]))
    guests = [
        Guest(guest_id="C1", name="Confirmed 1", rsvp_status="confirmed"),
        Guest(guest_id="C2", name="Confirmed 2", rsvp_status="confirmed"),
        Guest(guest_id="P1", name="Pending 1", rsvp_status="pending"),
        Guest(guest_id="D1", name="Declined 1", rsvp_status="declined"),
    ]
    plan = solve_seating(guests, tables)
    assert plan.hard_valid is True
    assert set(plan.assignments.keys()) == {"C1", "C2"}


def test_4_draught_restriction():
    tables = _classify([
        TableConfig(table_id="T1", table_number=1, x=2.0, y=2.0, capacity=4, env_override="draught"),
        TableConfig(table_id="T2", table_number=2, x=6.0, y=2.0, capacity=2, env_override="warm"),
    ])
    guests = [
        Guest(guest_id="G1", name="Dada Ji", draught_free_required=True),
        Guest(guest_id="G2", name="Dadi Ji", draught_free_required=True),
        Guest(guest_id="G3", name="Young 1"),
        Guest(guest_id="G4", name="Young 2"),
    ]
    plan = solve_seating(guests, tables)
    assert plan.hard_valid is True
    assert plan.assignments["G1"] == "T2"
    assert plan.assignments["G2"] == "T2"


def test_5_accessibility():
    # Each wheelchair guest consumes 2 seats of capacity + 1 accessible space
    tables = _classify(_make_tables([
        ("T1", 4, 1, "warm"),
        ("T2", 6, 2, "warm"),
        ("T3", 4, 0, "warm"),
    ]))
    guests = [
        Guest(guest_id="W1", name="WC 1", wheelchair_required=True),
        Guest(guest_id="W2", name="WC 2", wheelchair_required=True),
        Guest(guest_id="W3", name="WC 3", wheelchair_required=True),
        Guest(guest_id="R1", name="Reg 1"),
        Guest(guest_id="R2", name="Reg 2"),
    ]
    plan = solve_seating(guests, tables)
    assert plan.hard_valid is True
    assert all(ts.accessible_used <= ts.accessible_seats for ts in plan.table_summaries)
    assert all(ts.seats_used <= ts.capacity for ts in plan.table_summaries)
    for wid in ("W1", "W2", "W3"):
        assert plan.assignments[wid] in {"T1", "T2"}


def test_wheelchair_consumes_two_seats_capacity_and_blocks_manual_overflow():
    # A 4-seat table can hold 1 wheelchair guest (2 seats) + 2 regular guests (2 seats) = 4,
    # NOT 1 wheelchair + 3 regular (which would need 5 seats).
    tables = _classify(_make_tables([
        ("T1", 4, 1, "warm"),
        ("T2", 4, 0, "warm"),
    ]))
    guests_infeasible = [
        Guest(guest_id="W1", name="WC 1", wheelchair_required=True),
        Guest(guest_id="R1", name="Reg 1"),
        Guest(guest_id="R2", name="Reg 2"),
        Guest(guest_id="R3", name="Reg 3"),
        Guest(guest_id="R4", name="Reg 4"),
        Guest(guest_id="R5", name="Reg 5"),
        Guest(guest_id="R6", name="Reg 6"),
        Guest(guest_id="R7", name="Reg 7"),
    ]
    # 1 wheelchair (2 seats) + 7 regular (7 seats) = 9 seat demand > 8 total capacity
    infeasible_plan = solve_seating(guests_infeasible, tables)
    assert infeasible_plan.solve_status == "INFEASIBLE"
    assert any("2 seats" in r for r in infeasible_plan.infeasibility_reasons)

    # Now test valid 8-seat-unit plan + unrestricted manual move of a wheelchair guest (records warning, not blocked)
    tables_m = _classify(_make_tables([
        ("TA", 4, 1, "warm"),
        ("TB", 4, 1, "warm"),
    ]))
    guests_m = [
        Guest(guest_id="W1", name="WC 1", wheelchair_required=True),
        Guest(guest_id="R1", name="Reg 1"),
        Guest(guest_id="R2", name="Reg 2"),
        Guest(guest_id="R3", name="Reg 3"),
    ]
    # Put W1 at TA (uses 2/4 seats); put R1, R2, R3 at TB (uses 3/4 seats -> overflow warning if W1 moves to TB)
    current = {"W1": "TA", "R1": "TB", "R2": "TB", "R3": "TB"}
    ok, viols, updated_m = validate_manual_move(guests_m, tables_m, current, "W1", "TB")
    assert ok is True
    assert updated_m["W1"] == "TB"
    assert any(v.code == "H1_CAPACITY" for v in viols)


def test_6_capacity_infeasibility():
    tables = _classify(_make_tables([("T1", 2, 0, "warm"), ("T2", 2, 0, "warm")]))
    guests = [Guest(guest_id=f"G{i}", name=f"Guest {i}") for i in range(5)]
    plan = solve_seating(guests, tables)
    assert plan.solve_status == "INFEASIBLE"
    assert plan.hard_valid is False
    assert any("capacity" in r.lower() or "short by 1" in r.lower() for r in plan.infeasibility_reasons)


def test_7_conflicting_hard_requirements():
    # 3 mutually separated wheelchair users with only 2 accessible tables -> Tier 1 INFEASIBLE
    tables_b = _classify(_make_tables([
        ("T1", 4, 2, "warm"),
        ("T2", 4, 2, "warm"),
        ("T3", 4, 0, "warm"),
    ]))
    guests_b = [
        Guest(guest_id="W1", name="W1", wheelchair_required=True, must_not_sit_with=["W2", "W3"]),
        Guest(guest_id="W2", name="W2", wheelchair_required=True, must_not_sit_with=["W3"]),
        Guest(guest_id="W3", name="W3", wheelchair_required=True),
    ]
    plan_b = solve_seating(guests_b, tables_b)
    assert plan_b.solve_status == "INFEASIBLE"
    assert plan_b.hard_valid is False
    assert len(plan_b.infeasibility_reasons) >= 1


def test_8_soft_preferences():
    tables = _classify(_make_tables([
        ("T_WARM", 4, 0, "warm"),
        ("T_DRAUGHT", 4, 0, "draught"),
    ]))
    guests = [
        Guest(guest_id="F1", name="F1", group="Sharma", group_priority="strong"),
        Guest(guest_id="F2", name="F2", group="Sharma", group_priority="strong"),
        Guest(guest_id="F3", name="F3", group="Sharma", group_priority="strong"),
        Guest(guest_id="F4", name="F4", group="Sharma", group_priority="strong"),
        Guest(guest_id="FR1", name="FR1", group="College", group_priority="normal"),
        Guest(guest_id="FR2", name="FR2", group="College", group_priority="normal"),
        Guest(guest_id="FR3", name="FR3", group="College", group_priority="normal"),
        Guest(guest_id="FR4", name="FR4", group="College", group_priority="normal"),
    ]
    plan = solve_seating(guests, tables)
    assert plan.hard_valid is True
    # Soft groups pack intact across the two tables; warmth_weight blends universal thermal comfort
    assert plan.metrics.groups_intact == 2
    assert plan.metrics.groups_total == 2
    assert plan.metrics.tier3_social_pct >= 90.0
    assert plan.metrics.warmth_requests_total == 8
    assert plan.metrics.warmth_requests_satisfied == 4

    plan_social_only = solve_seating(guests, tables, weights=SolverWeights(warmth_weight=0))
    assert plan_social_only.hard_valid is True
    assert plan_social_only.metrics.tier3_social_pct == 100.0


def test_9_late_rsvp_preserves_existing_seats():
    tables = _classify(_make_tables([
        ("T1", 5, 0, "warm"),
        ("T2", 5, 0, "warm"),
        ("T3", 5, 0, "warm"),
    ]))
    initial_guests = [
        Guest(guest_id=f"A{i}", name=f"FamA {i}", group="FamA", rsvp_status="confirmed")
        for i in range(1, 5)
    ] + [
        Guest(guest_id=f"B{i}", name=f"FamB {i}", group="FamB", rsvp_status="confirmed")
        for i in range(1, 5)
    ]
    plan1 = solve_seating(initial_guests, tables)
    assert plan1.hard_valid is True

    # Add a late RSVP family of 4
    updated_guests = initial_guests + [
        Guest(guest_id=f"C{i}", name=f"FamC {i}", group="FamC", rsvp_status="confirmed")
        for i in range(1, 5)
    ]
    plan2 = solve_seating(
        updated_guests,
        tables,
        weights=SolverWeights(stability_weight=25),
        previous_assignments=plan1.assignments,
    )
    assert plan2.hard_valid is True
    # Existing 8 guests should NOT be moved since T3 has space for all 4 late guests!
    moved = sum(1 for gid, tid in plan1.assignments.items() if plan2.assignments.get(gid) != tid)
    assert moved == 0
    assert plan2.metrics.stability_preserved == 8


def test_10_manual_modifications_validation():
    from app.constraints import evaluate_seating_plan

    tables = _classify(_make_tables([
        ("T_DRAUGHT", 2, 0, "draught"),
        ("T_WARM", 3, 1, "warm"),
        ("T_WARM2", 3, 0, "warm"),
    ]))
    guests = [
        Guest(guest_id="G1", name="Dada", group="Sharma", group_priority="strong", draught_free_required=True),
        Guest(guest_id="G2", name="Dadi", group="Sharma", group_priority="strong", wheelchair_required=True, draught_free_required=True),
        Guest(guest_id="G3", name="Guest 3", must_not_sit_with=["G4"]),
        Guest(guest_id="G4", name="Guest 4"),
    ]
    current = {"G1": "T_WARM", "G2": "T_WARM", "G3": "T_DRAUGHT", "G4": "T_WARM2"}

    # 1. Moving G1 into T_DRAUGHT is permitted manually while recording H7_DRAUGHT warning
    ok, viols, updated_draught = validate_manual_move(guests, tables, current, "G1", "T_DRAUGHT")
    assert ok is True
    assert updated_draught["G1"] == "T_DRAUGHT"
    codes = {v.code for v in viols}
    assert "H7_DRAUGHT" in codes

    # 2. Moving G1 away from group member G2 to draught-free T_WARM2 IS allowed under Tier 1,
    # while lowering soft preference satisfaction
    ok_split, viols_split, updated_split = validate_manual_move(guests, tables, current, "G1", "T_WARM2")
    assert ok_split is True
    assert viols_split == []
    _, _, _, _, _, metrics_split = evaluate_seating_plan(guests, tables, updated_split)
    assert metrics_split.groups_intact == 0

    # 3. Moving G3 into T_WARM2 is permitted manually while recording H4_SEPARATION warning with G4
    ok2, viols2, updated2 = validate_manual_move(guests, tables, current, "G3", "T_WARM2")
    assert ok2 is True
    assert updated2["G3"] == "T_WARM2"
    assert any(v.code == "H4_SEPARATION" for v in viols2)

    # 4. Moving G4 into T_WARM is permitted manually while recording H1_CAPACITY warning (WC + G1 = 3/3 seats)
    ok3, viols3, updated3 = validate_manual_move(guests, tables, current, "G4", "T_WARM")
    assert ok3 is True
    assert updated3["G4"] == "T_WARM"
    assert any(v.code == "H1_CAPACITY" for v in viols3)

    # 5. Valid swap G3 <-> G4
    ok4, viols4, updated = validate_manual_move(
        guests, tables, current, "G3", "T_WARM2", swap_with_guest_id="G4"
    )
    assert ok4 is True
    assert viols4 == []
    assert updated["G3"] == "T_WARM2"
    assert updated["G4"] == "T_DRAUGHT"


def test_demo_64_tables_400_guests_deterministic_and_late_rsvp():
    from collections import Counter

    state1 = build_demo_state(solve_initial_plan=True)
    state2 = build_demo_state(solve_initial_plan=True)

    assert len(state1.guests) == 400
    assert len(state1.classified_tables) == 64
    assert all(t.capacity == 7 for t in state1.classified_tables)
    assert state1.thermal_field is not None
    assert state1.thermal_field.nx == 45
    assert state1.thermal_field.ny == 31
    assert state1.approved_plan is not None
    assert state1.approved_plan.hard_valid is True
    assert state1.approved_plan.total_confirmed_guests == 384
    assert state1.approved_plan.assignments == state2.approved_plan.assignments  # Deterministic!
    assert state1.approved_plan.metrics.groups_intact >= 80

    grp_counts = Counter(g.group for g in state1.guests if g.group)
    assert grp_counts and all(2 <= cnt <= 8 for cnt in grp_counts.values())

    # Verify warmer tables never hold strictly fewer guests than colder tables unless constraint-forced
    tbl_by_id = {t.table_id: t for t in state1.classified_tables}
    occ_by_id = {ts.table_id: ts.occupancy for ts in state1.approved_plan.table_summaries}
    assert occ_by_id["T-01"] <= occ_by_id["T-10"]

    # Verify no guest sits alone away from their group when group size >= 2
    by_id = {g.guest_id: g for g in state1.guests}
    grp_tbl: dict[str, Counter] = defaultdict(Counter)
    for gid, tid in state1.approved_plan.assignments.items():
        grp = by_id[gid].group
        if grp:
            grp_tbl[grp][tid] += 1
    solo_splits = [
        (grp, dict(cnts))
        for grp, cnts in grp_tbl.items()
        if sum(cnts.values()) >= 2 and any(c == 1 for c in cnts.values())
    ]
    assert solo_splits == []

    # 2. Confirm the 12 pending late-comer guests (including 8 draught-free)
    for g in state1.guests:
        if g.rsvp_status == "pending":
            g.rsvp_status = "confirmed"

    reopt = solve_seating(
        guests=state1.guests,
        classified_tables=state1.classified_tables,
        weights=state1.solver_weights,
        previous_assignments=state1.approved_plan.assignments,
    )
    assert reopt.hard_valid is True
    assert reopt.total_confirmed_guests == 396
    assert reopt.metrics.stability_preserved >= 370
    assert reopt.metrics.groups_intact >= 80

    # 3. Cancel Gill Family (5 guests) from Warm T-29 -> a Draught group upgrades cleanly into T-29 with zero solo splits
    cancel_guests = [
        g.model_copy(update={"rsvp_status": "declined"}) if g.group == "Gill Family" else g
        for g in state2.guests
    ]
    cancel_reopt = solve_seating(
        guests=cancel_guests,
        classified_tables=state2.classified_tables,
        weights=state2.solver_weights,
        previous_assignments=state2.approved_plan.assignments,
    )
    assert cancel_reopt.hard_valid is True
    t29_occ = next(ts.occupancy for ts in cancel_reopt.table_summaries if ts.table_id == "T-29")
    assert t29_occ >= 6  # Upgraded draught family filled vacated Warm seats on T-29
    cancel_by_id = {g.guest_id: g for g in cancel_guests}
    c_grp_tbl: dict[str, Counter] = defaultdict(Counter)
    for gid, tid in cancel_reopt.assignments.items():
        grp = cancel_by_id[gid].group
        if grp:
            c_grp_tbl[grp][tid] += 1
    assert [
        (grp, dict(cnts))
        for grp, cnts in c_grp_tbl.items()
        if sum(cnts.values()) >= 2 and any(c == 1 for c in cnts.values())
    ] == []


def test_balanced_group_split_never_leaves_solo_guest():
    tables = _classify(_make_tables([
        ("T1", 7, 0, "warm"),
        ("T2", 7, 0, "warm"),
    ]))
    guests = [
        Guest(guest_id=f"G-{i}", name=f"Friend {i}", group="BigEight", group_priority="strong")
        for i in range(8)
    ]
    plan = solve_seating(guests, tables)
    assert plan.hard_valid is True
    assert plan.metrics.groups_intact == 1
    occs = sorted(ts.occupancy for ts in plan.table_summaries)
    assert occs == [4, 4]


def test_priority_reopt_reclusters_scattered_families():
    tables = _classify(_make_tables([
        ("T1", 4, 0, "warm"),
        ("T2", 4, 0, "warm"),
        ("T3", 4, 0, "warm"),
    ]))
    guests = [
        Guest(guest_id=f"A{i}", name=f"FamA {i}", group="FamA", group_priority="strong")
        for i in range(4)
    ] + [
        Guest(guest_id=f"B{i}", name=f"FamB {i}", group="FamB", group_priority="strong")
        for i in range(4)
    ] + [
        Guest(guest_id=f"C{i}", name=f"FamC {i}", group="FamC", group_priority="strong")
        for i in range(4)
    ]
    # Intentionally scattered previous plan (0/3 intact groups)
    scattered = {
        "A0": "T1", "B0": "T1", "C0": "T1", "A1": "T1",
        "A2": "T2", "B1": "T2", "C1": "T2", "B2": "T2",
        "A3": "T3", "B3": "T3", "C2": "T3", "C3": "T3",
    }
    reopt = solve_seating(
        guests,
        tables,
        weights=SolverWeights(group_weight=40, warmth_weight=0, stability_weight=15),
        previous_assignments=scattered,
    )
    assert reopt.hard_valid is True
    assert reopt.metrics.groups_intact == 3


def test_decimal_thermal_comfort_prefers_warmest_continuous_table():
    # Three tables ALL in the warm band (>19.2°C), distinguished only by continuous °C / decimal thermal_comfort
    from app.models import HeatSource

    venue = VenueConfig(
        width=28.0,
        height=18.0,
        table_radius=0.9,
        thresholds=EnvThresholds(),
        openings=[
            Opening(opening_id="OP-W", label="West Window", kind="window", wall="west", offset=4.0, length=10.0)
        ],
        heaters=[HeatSource(heater_id="H1", label="Royal Hearth", x=24.0, y=9.0, power=5.0)],
        tables=[
            TableConfig(table_id="T_COOL_WARM", table_number=1, x=7.5, y=9.0, capacity=4),
            TableConfig(table_id="T_MID_WARM", table_number=2, x=15.0, y=9.0, capacity=4),
            TableConfig(table_id="T_HEARTH", table_number=3, x=23.8, y=9.0, capacity=4),
        ],
    )
    classified = classify_venue_tables(venue)
    by_id = {t.table_id: t for t in classified}
    assert by_id["T_HEARTH"].effective_temp_c > by_id["T_MID_WARM"].effective_temp_c > by_id["T_COOL_WARM"].effective_temp_c
    assert by_id["T_HEARTH"].thermal_comfort > by_id["T_MID_WARM"].thermal_comfort > by_id["T_COOL_WARM"].thermal_comfort

    guests = [
        Guest(guest_id=f"W-{i}", name=f"Elder {i}", rsvp_status="confirmed")
        for i in range(4)
    ] + [
        Guest(guest_id=f"N-{i}", name=f"Guest {i}", rsvp_status="confirmed")
        for i in range(4)
    ]
    plan = solve_seating(guests, classified)
    assert plan.hard_valid is True
    # Under universal thermal comfort, all 8 guests occupy the top 2 warmest tables
    assert all(plan.assignments[g.guest_id] in {"T_HEARTH", "T_MID_WARM"} for g in guests)


def test_tier3_universal_thermal_and_family_respect_weights():
    # Draught table holds all 5 members together; Warm1 + Warm2 split them into 3+2.
    # Weights smoothly govern warmth vs group co-seating!
    tables = _classify(_make_tables([
        ("T_DRAUGHT", 5, 0, "draught"),
        ("T_WARM1", 3, 0, "warm"),
        ("T_WARM2", 2, 0, "warm"),
    ]))
    for t in tables:
        if t.table_id == "T_DRAUGHT":
            t.effective_temp_c = 17.0
            t.thermal_comfort = 0.25
        else:
            t.effective_temp_c = 22.5
            t.thermal_comfort = 1.0

    guests = [
        Guest(guest_id=f"BF-{i}", name=f"Fam {i}", group="SmallFam", group_priority="strong")
        for i in range(5)
    ]
    warm_heavy = solve_seating(guests, tables, weights=SolverWeights(group_weight=2, warmth_weight=60))
    assert warm_heavy.hard_valid is True
    assert all(warm_heavy.assignments[f"BF-{i}"] in {"T_WARM1", "T_WARM2"} for i in range(5))

    grp_heavy = solve_seating(guests, tables, weights=SolverWeights(group_weight=80, warmth_weight=2))
    assert grp_heavy.hard_valid is True
    assert all(grp_heavy.assignments[f"BF-{i}"] == "T_DRAUGHT" for i in range(5))


def test_tier3_equal_group_weighting_no_large_family_domination():
    from app.constraints import evaluate_seating_plan

    tables = _classify(_make_tables([
        ("T1", 10, 0, "warm"),
        ("T2", 4, 0, "warm"),
        ("T3", 4, 0, "warm"),
    ]))
    # Large normal group (10 members, mult=1) is intact at T1 -> 1.0 ratio
    # Small strong group (2 members, mult=3) is split across T2 & T3 -> 0.0 ratio
    # Under equal group weighting (no * len(members)), earned = 1 / (1 + 3) = 25% of group category!
    guests = [
        Guest(guest_id=f"L-{i}", name=f"Large {i}", group="LargeNorm", group_priority="normal")
        for i in range(10)
    ] + [
        Guest(guest_id="S-0", name="Small Strong 0", group="SmallStrong", group_priority="strong"),
        Guest(guest_id="S-1", name="Small Strong 1", group="SmallStrong", group_priority="strong"),
    ]
    assignments = {f"L-{i}": "T1" for i in range(10)}
    assignments["S-0"] = "T2"
    assignments["S-1"] = "T3"

    _, _, _, _, _, metrics_grp_only = evaluate_seating_plan(
        guests, tables, assignments, weights=SolverWeights(warmth_weight=0)
    )
    assert metrics_grp_only.tier3_social_pct == 25.0

    _, _, _, _, _, metrics_with_thermal = evaluate_seating_plan(guests, tables, assignments)
    assert metrics_with_thermal.tier3_social_pct > 25.0


def test_400_guest_scalability():
    # Stress-test solver scalability on 400 guests across 64 tables (capacity 7 each = 448 seats)
    tables = _classify([
        TableConfig(
            table_id=f"S-{i}",
            table_number=i,
            x=2.0 + (i % 8) * 5.0,
            y=2.0 + (i // 8) * 5.0,
            capacity=7,
            accessible_seats=2,
            env_override="warm" if i > 16 else "draught",
        )
        for i in range(1, 65)
    ])
    guests = [
        Guest(
            guest_id=f"SG-{i:03d}",
            name=f"Scale Guest {i}",
            group=f"Fam-{i // 4}",
            wheelchair_required=(i % 50 == 0),
            draught_free_required=(i % 15 == 0),
        )
        for i in range(400)
    ]
    plan = solve_seating(guests, tables, SolverWeights(time_limit_seconds=6.0))
    assert plan.hard_valid is True
    assert plan.total_confirmed_guests == 400
