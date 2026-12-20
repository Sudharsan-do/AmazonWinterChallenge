from __future__ import annotations

from pathlib import Path

from app.demo_data import build_demo_guests, build_demo_venue
from app.env_classifier import classify_venue_tables
from app.models import SolverWeights, WeddingState
from app.persistence import LocalPersistence
from app.solver import solve_seating


def test_sqlite_persistence_across_restart(tmp_path: Path):
    db_file = tmp_path / "test_shaadi.db"
    store1 = LocalPersistence(db_path=db_file)

    venue = build_demo_venue()
    # Shrink guests slightly for snappy unit test
    guests = build_demo_guests()[:40]
    for g in guests:
        g.must_not_sit_with = [x for x in g.must_not_sit_with if any(o.guest_id == x for o in guests)]
    venue.tables = venue.tables[:6]
    classified = classify_venue_tables(venue)
    plan = solve_seating(guests, classified, SolverWeights(), status="approved")

    state = WeddingState(
        wedding_id="persist-1",
        wedding_name="Riya & Arjun Reception",
        couple_names="Riya & Arjun",
        event_date="2026-12-20",
        is_demo=False,
        updated_at="2026-12-12T00:00:00Z",
        venue=venue,
        classified_tables=classified,
        guests=guests,
        approved_plan=plan,
        draft_proposal=None,
        solver_weights=SolverWeights(group_weight=14),
    )
    store1.save_state(state)

    # Simulate process restart with new LocalPersistence instance
    store2 = LocalPersistence(db_path=db_file)
    reloaded = store2.load_state()
    assert reloaded.wedding_id == "persist-1"
    assert reloaded.wedding_name == "Riya & Arjun Reception"
    assert reloaded.is_demo is False
    assert len(reloaded.guests) == 40
    assert len(reloaded.venue.tables) == 6
    assert reloaded.approved_plan is not None
    assert reloaded.approved_plan.assignments == plan.assignments
    assert reloaded.solver_weights.group_weight == 14


def test_sqlite_migrates_legacy_companion_payload(tmp_path: Path):
    import json
    import sqlite3

    db_file = tmp_path / "legacy_shaadi.db"
    store = LocalPersistence(db_path=db_file)
    venue = build_demo_venue()
    venue.tables = venue.tables[:4]
    guests = build_demo_guests()[:12]
    classified = classify_venue_tables(venue)
    plan = solve_seating(guests, classified, SolverWeights(), status="approved")
    state = WeddingState(
        wedding_id="legacy-1",
        wedding_name="Legacy Reception",
        couple_names="A & B",
        event_date="2026-12-12",
        is_demo=False,
        updated_at="2026-12-12T00:00:00Z",
        venue=venue,
        classified_tables=classified,
        guests=guests,
        approved_plan=plan,
        draft_proposal=None,
        solver_weights=SolverWeights(),
    )
    store.save_state(state)

    # Inject legacy companion fields directly into persisted JSON payload
    payload = json.loads(state.model_dump_json())
    payload["guests"][0]["must_sit_with"] = ["G-002"]
    payload["approved_plan"]["satisfied_preferences"].append({
        "category": "companion",
        "subject": "Legacy Pair",
        "strength": "strong",
        "satisfied": True,
        "satisfaction_ratio": 1.0,
        "detail": "Seated together at Table 1",
    })
    payload["approved_plan"]["metrics"]["companion_pairs_total"] = 1
    payload["approved_plan"]["metrics"]["companion_pairs_satisfied"] = 1
    payload["approved_plan"]["metrics"]["tier2_companion_pct"] = 100.0
    with sqlite3.connect(str(db_file)) as conn:
        conn.execute("UPDATE wedding_state SET payload_json = ? WHERE id = 1", (json.dumps(payload),))
        conn.commit()

    migrated = store.load_state()
    assert len(migrated.guests) == 12
    assert all(p.category != "companion" for p in migrated.approved_plan.satisfied_preferences)
    assert migrated.approved_plan.assignments == plan.assignments
