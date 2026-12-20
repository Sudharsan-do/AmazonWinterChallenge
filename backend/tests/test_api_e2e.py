from __future__ import annotations

import importlib
from pathlib import Path

from fastapi.testclient import TestClient


def _create_isolated_client(tmp_path: Path, monkeypatch) -> TestClient:
    db_file = tmp_path / "e2e_test.db"
    monkeypatch.setenv("SHAADI_DB_PATH", str(db_file))
    import app.main as main_mod

    importlib.reload(main_mod)
    return TestClient(main_mod.app)


def test_api_end_to_end_workflows(tmp_path: Path, monkeypatch):
    client = _create_isolated_client(tmp_path, monkeypatch)

    # 1. Health & initial seeded 400-guest, 64-table (capacity 7) demo state + 2D thermal field
    assert client.get("/api/health").json() == {"status": "ok"}
    state = client.get("/api/state").json()
    assert state["is_demo"] is True
    assert len(state["guests"]) == 400
    assert len(state["classified_tables"]) == 64
    assert all(t["capacity"] == 7 for t in state["classified_tables"])
    assert state["thermal_field"] is not None
    assert state["thermal_field"]["nx"] == 45
    assert state["approved_plan"]["hard_valid"] is True

    # 2. CSV template download & invalid import rejection
    tpl_res = client.get("/api/guests/template.csv")
    assert tpl_res.status_code == 200
    assert "guest_id,name" in tpl_res.text

    bad_csv = "guest_id,name,rsvp_status\nX-1,Valid,confirmed\n,NoId,invalid_status\n"
    bad_imp = client.post(
        "/api/guests/import",
        files={"file": ("bad.csv", bad_csv.encode("utf-8"), "text/csv")},
        data={"mode": "replace"},
    )
    assert bad_imp.status_code == 200
    imp_json = bad_imp.json()
    assert imp_json["success"] is False
    assert len(imp_json["errors"]) >= 2

    # 2b. Late RSVP -> Discard must restore original RSVP statuses & remove unapproved queued guests
    pending_ids = [
        g["guest_id"] for g in state["guests"] if g["rsvp_status"] == "pending"
    ]
    assert len(pending_ids) == 12
    assert sum(1 for g in state["guests"] if g["rsvp_status"] == "pending" and g["draught_free_required"]) == 8
    confirmed_sample_id = next(
        g["guest_id"] for g in state["guests"] if g["rsvp_status"] == "confirmed"
    )
    assert all(g.get("auth_token") for g in state["guests"])

    discard_rsvp_res = client.post(
        "/api/rsvp/late",
        json={
            "new_guests": [
                {
                    "guest_id": "G-TMP-999",
                    "name": "Temporary Late Guest",
                    "group": "Temp Family",
                    "group_priority": "normal",
                    "rsvp_status": "confirmed",
                }
            ],
            "status_updates": {
                pending_ids[0]: "confirmed",
                confirmed_sample_id: "declined",
            },
        },
    )
    assert discard_rsvp_res.status_code == 200
    assert discard_rsvp_res.json()["draft_proposal"] is not None

    discarded_state = client.post("/api/proposal/discard").json()
    assert discarded_state["draft_proposal"] is None
    assert len(discarded_state["guests"]) == 400
    restored_by_id = {g["guest_id"]: g for g in discarded_state["guests"]}
    assert "G-TMP-999" not in restored_by_id
    assert restored_by_id[pending_ids[0]]["rsvp_status"] == "pending"
    assert restored_by_id[confirmed_sample_id]["rsvp_status"] == "confirmed"
    assert discarded_state["approved_plan"]["total_confirmed_guests"] == 384
    assert discarded_state["approved_plan"]["hard_valid"] is True

    # 3. Late RSVP confirming the 12 pending guests -> reviewable proposal -> approve
    rsvp_res = client.post(
        "/api/rsvp/late",
        json={
            "new_guests": [],
            "status_updates": {gid: "confirmed" for gid in pending_ids},
        },
    )
    assert rsvp_res.status_code == 200
    rsvp_state = rsvp_res.json()
    assert rsvp_state["draft_proposal"] is not None
    assert rsvp_state["draft_proposal"]["added_count"] == 12
    # Approved plan must still have 384 until approved!
    assert rsvp_state["approved_plan"]["total_confirmed_guests"] == 384

    approve_res = client.post("/api/proposal/approve")
    assert approve_res.status_code == 200
    approved_state = approve_res.json()
    assert approved_state["draft_proposal"] is None
    assert approved_state["approved_plan"]["total_confirmed_guests"] == 396
    assert approved_state["approved_plan"]["hard_valid"] is True

    # 4. Manual move allows H7_DRAUGHT as an advisory override (while capacity/accessibility stay enforced)
    draught_table = next(
        t for t in approved_state["classified_tables"] if t["effective_env"] == "draught"
    )
    # Pick a draught table that has at least 1 free seat so H1_CAPACITY does not block it
    open_draught_table = next(
        (
            t
            for t in approved_state["classified_tables"]
            if t["effective_env"] == "draught"
            and next(
                (s["unoccupied_seats"] for s in approved_state["approved_plan"]["table_summaries"] if s["table_id"] == t["table_id"]),
                0,
            ) >= 1
        ),
        draught_table,
    )
    manual_move_res = client.post(
        "/api/plan/manual-move",
        json={
            "guest_id": "G-001",
            "target_table_id": open_draught_table["table_id"],
            "apply_to": "approved",
        },
    )
    assert manual_move_res.status_code == 200
    move_json = manual_move_res.json()
    assert move_json["allowed"] is True
    assert move_json["updated_plan"]["assignments"]["G-001"] == open_draught_table["table_id"]
    assert any(v["code"] == "H7_DRAUGHT" for v in move_json["violations"])
    assert all(g.get("email") and "@" in g["email"] for g in state["guests"])

    # 5. Manual table environmental override & reset demo
    override_res = client.patch(
        f"/api/venue/tables/{draught_table['table_id']}",
        json={
            "table_id": draught_table["table_id"],
            "table_number": draught_table["table_number"],
            "x": draught_table["x"],
            "y": draught_table["y"],
            "capacity": draught_table["capacity"],
            "accessible_seats": draught_table["accessible_seats"],
            "env_override": "warm",
        },
    )
    assert override_res.status_code == 200
    updated_t = next(
        t
        for t in override_res.json()["classified_tables"]
        if t["table_id"] == draught_table["table_id"]
    )
    assert updated_t["auto_env"] == "draught"
    assert updated_t["effective_env"] == "warm"

    # 6. Create custom wedding distinct from demo, then reset demo
    custom_res = client.post(
        "/api/wedding/create",
        json={
            "wedding_name": "Custom Reception",
            "couple_names": "A & B",
            "event_date": "2026-12-25",
            "width": 20,
            "height": 14,
            "table_count": 6,
            "default_capacity": 8,
            "accessible_table_count": 2,
            "accessible_seats_per_table": 2,
        },
    )
    assert custom_res.status_code == 200
    assert custom_res.json()["is_demo"] is False
    assert len(custom_res.json()["classified_tables"]) == 6
    assert len(custom_res.json()["guests"]) == 0

    reset_res = client.post("/api/wedding/reset-demo")
    assert reset_res.status_code == 200
    assert reset_res.json()["is_demo"] is True
    assert len(reset_res.json()["guests"]) == 400
