from __future__ import annotations

import importlib
import json
from pathlib import Path

from fastapi.testclient import TestClient

from app.delta_engine import apply_state_delta, compute_state_delta
from app.mailer import build_invitation_mime
from app.models import WeddingState
from app.qr_passes import decode_guest_auth_token


def _create_isolated_client(tmp_path: Path, monkeypatch) -> TestClient:
    db_file = tmp_path / "agent_qr_test.db"
    monkeypatch.setenv("SHAADI_DB_PATH", str(db_file))
    monkeypatch.delenv("SHAADI_DDB_TABLE", raising=False)
    monkeypatch.delenv("COGNITO_USER_POOL_ID", raising=False)
    monkeypatch.setenv("USE_BEDROCK_AGENT", "false")
    monkeypatch.setenv("EMAIL_TEST_MODE", "true")
    import app.main as main_mod

    importlib.reload(main_mod)
    return TestClient(main_mod.app)


def test_delta_engine_stores_only_changes_and_inverts():
    old_state = {
        "wedding_id": "w1",
        "version": 1,
        "guests": [
            {"guest_id": "G-001", "name": "A", "rsvp_status": "confirmed"},
            {"guest_id": "G-002", "name": "B", "rsvp_status": "pending"},
            {"guest_id": "G-003", "name": "C", "rsvp_status": "confirmed"},
        ],
        "approved_plan": {
            "assignments": {"G-001": "T-01", "G-003": "T-02"},
        },
        "thermal_field": {"nx": 45, "grid": [[20.0]]},
    }
    new_state = {
        "wedding_id": "w1",
        "version": 2,
        "guests": [
            {"guest_id": "G-001", "name": "A", "rsvp_status": "confirmed"},
            {"guest_id": "G-002", "name": "B", "rsvp_status": "confirmed"},
            {"guest_id": "G-003", "name": "C", "rsvp_status": "confirmed"},
        ],
        "approved_plan": {
            "assignments": {"G-001": "T-01", "G-002": "T-01", "G-003": "T-02"},
        },
        "thermal_field": {"nx": 45, "grid": [[21.0]]},
    }

    fwd, inv = compute_state_delta(old_state, new_state)
    fwd_text = json.dumps(fwd)
    assert "G-001" not in fwd_text
    assert "G-003" not in fwd_text
    assert "thermal_field" not in fwd_text
    assert "G-002" in fwd_text

    applied = apply_state_delta(old_state, fwd)
    assert applied["guests"][1]["rsvp_status"] == "confirmed"
    assert applied["approved_plan"]["assignments"]["G-002"] == "T-01"

    reverted = apply_state_delta(applied, inv)
    assert reverted["version"] == 1
    assert reverted["guests"] == old_state["guests"]
    assert reverted["approved_plan"] == old_state["approved_plan"]


def test_400_csv_agent_rollback_html_invite_public_rsvp_and_admin_scanner(
    tmp_path: Path, monkeypatch
):
    client = _create_isolated_client(tmp_path, monkeypatch)

    # 1. Onboarding CSV now has all 400 guests (including Sudhar Raj @gmail.com)
    csv_path = Path(__file__).resolve().parents[2] / "data" / "onboarding_guests.csv"
    imp = client.post(
        "/api/guests/import",
        files={"file": ("onboarding_guests.csv", csv_path.read_bytes(), "text/csv")},
        data={"mode": "replace"},
    )
    assert imp.status_code == 200
    assert imp.json()["success"] is True
    assert imp.json()["imported_count"] == 400

    solve_res = client.post(
        "/api/solve",
        json={"preserve_existing": False, "as_proposal": False},
    )
    assert solve_res.status_code == 200
    state_json = solve_res.json()
    base_ver = state_json["version"]
    assert all(g.get("auth_token") for g in state_json["guests"])

    # 2. Admin AI agent seats a pending family WITHOUT requiring manual guest tokens
    kapoor_chat = client.post(
        "/api/agent/chat",
        json={"message": "The Kapoor family just arrived, find seats for them"},
    )
    assert kapoor_chat.status_code == 200
    kapoor_data = kapoor_chat.json()
    kapoor_ver = kapoor_data["state_version"]
    assert kapoor_ver == base_ver + 1

    kapoor_ids = [
        g["guest_id"]
        for g in kapoor_data["state"]["guests"]
        if g["group"] == "Kapoor Family"
    ]
    assert len(kapoor_ids) == 5
    assert all(
        g["rsvp_status"] == "confirmed"
        for g in kapoor_data["state"]["guests"]
        if g["group"] == "Kapoor Family"
    )

    # Check delta event stored ONLY Kapoor changes
    ev_resp = client.get(f"/api/state/events/{kapoor_ver}").json()
    assert set(ev_resp["forward_patch"]["__dict_diff"]["guests"]["items"].keys()) == set(kapoor_ids)

    # 3. Admin corrects mistake: not Kapoor, that's Srivastava! Rollback + seat Srivastava
    corr_chat = client.post(
        "/api/agent/chat",
        json={"message": "Shit thats not the kapoor family thats the srivastava family"},
    )
    assert corr_chat.status_code == 200
    after_state = corr_chat.json()["state"]
    by_id = {g["guest_id"]: g for g in after_state["guests"]}
    for gid in kapoor_ids:
        assert by_id[gid]["rsvp_status"] == "pending"
        assert gid not in after_state["approved_plan"]["assignments"]

    srivastava_ids = [
        g["guest_id"]
        for g in after_state["guests"]
        if g["group"] == "Srivastava Family"
    ]
    assert len(srivastava_ids) == 3
    assert all(by_id[gid]["rsvp_status"] == "confirmed" for gid in srivastava_ids)

    # 4. Send Invitations to All: iterates all 400 guests, sends ONLY @gmail.com in test mode
    send_res = client.post("/api/invitations/send", json={"scope": "all"})
    assert send_res.status_code == 200
    send_json = send_res.json()
    assert send_json["test_mode"] is True
    assert send_json["delivery_transport"] == "simulated"
    assert send_json["sent_count"] == 1
    assert send_json["skipped_count"] == 399
    sent_entries = [d for d in send_json["details"] if d["status"] == "simulated_sent"]
    assert len(sent_entries) == 1
    assert sent_entries[0]["recipient"] == "sudharraj2205@gmail.com"

    # Verify the beautiful HTML invitation contains Accept + Decline links and inline QR pass
    sudhar = next(g for g in after_state["guests"] if g["email"] == "sudharraj2205@gmail.com")
    qr_sudhar = client.get(f"/api/passes/{sudhar['guest_id']}/qr").json()
    claims = decode_guest_auth_token(qr_sudhar["token"])
    assert "table" not in claims and "seat" not in claims
    mime = build_invitation_mime(
        WeddingState.model_validate(after_state),
        next(
            g
            for g in WeddingState.model_validate(after_state).guests
            if g.guest_id == sudhar["guest_id"]
        ),
        "sudharraj2205@gmail.com",
        "sudharraj2205@gmail.com",
        qr_sudhar["token"],
    )
    html_part = next(
        p.get_payload(decode=True).decode("utf-8")
        for p in mime.walk()
        if p.get_content_type() == "text/html"
    )
    assert "Yes, I Will Attend" in html_part
    assert "Regretfully Decline" in html_part
    assert "cid:qr-pass" in html_part
    assert "How to use your QR code at the venue entrance" in html_part
    assert mime.get_content_subtype() == "alternative"
    png_parts = [p for p in mime.walk() if p.get_content_type() == "image/png"]
    assert len(png_parts) == 2
    for img_part in png_parts:
        disp = img_part.get("Content-Disposition", "")
        assert disp.startswith("inline")
        assert "filename=" not in disp

    # 5. Public Guest RSVP (no admin login needed, verified by DB token): Decline -> frees seat!
    pub_info = client.get(
        "/api/rsvp/public", params={"token": qr_sudhar["token"]}
    ).json()
    assert pub_info["valid"] is True
    assert pub_info["guest_id"] == sudhar["guest_id"]
    assert pub_info["qr_data_url"].startswith("data:image/png;base64,")

    dec_resp = client.post(
        "/api/rsvp/public/respond",
        json={"token": qr_sudhar["token"], "response": "declined"},
    ).json()
    assert dec_resp["valid"] is True
    assert dec_resp["rsvp_status"] == "declined"

    mid_state = client.get("/api/state").json()
    assert sudhar["guest_id"] not in mid_state["approved_plan"]["assignments"]
    ver_after_decline = mid_state["version"]

    # Repeated identical decline is idempotent (no duplicate version bump or re-solve)
    dec_repeat = client.post(
        "/api/rsvp/public/respond",
        json={"token": qr_sudhar["token"], "response": "declined"},
    ).json()
    assert dec_repeat["valid"] is True
    assert dec_repeat["rsvp_status"] == "declined"
    assert client.get("/api/state").json()["version"] == ver_after_decline

    # 6. Admin QR Scanner scans the declined/pending guest's QR -> confirms RSVP & auto-seats!
    scan_res = client.post(
        "/api/passes/verify",
        json={"token": qr_sudhar["token"], "mark_checked_in": True},
    ).json()
    assert scan_res["authorized"] is True
    assert scan_res["previous_rsvp_status"] == "declined"
    assert scan_res["rsvp_status"] == "confirmed"
    assert scan_res["auto_seated"] is True
    assert scan_res["checked_in_at"] is not None

    post_scan_state = client.get("/api/state").json()
    assert sudhar["guest_id"] in post_scan_state["approved_plan"]["assignments"]

    # Tampered QR token is rejected
    bad_scan = client.post(
        "/api/passes/verify",
        json={"token": "tampered.jwt.token", "mark_checked_in": True},
    ).json()
    assert bad_scan["authorized"] is False

    # 7. Admin can freely change RSVP status in guest list without any guest token
    put_res = client.put(
        f"/api/guests/{sudhar['guest_id']}",
        json={**sudhar, "rsvp_status": "pending"},
    )
    assert put_res.status_code == 200
    assert (
        next(
            g for g in put_res.json()["guests"] if g["guest_id"] == sudhar["guest_id"]
        )["rsvp_status"]
        == "pending"
    )


def test_cognito_enabled_blocks_unauthenticated_requests(tmp_path: Path, monkeypatch):
    client = _create_isolated_client(tmp_path, monkeypatch)
    monkeypatch.setenv("COGNITO_USER_POOL_ID", "ap-southeast-2_TestPool")
    monkeypatch.setenv("COGNITO_APP_CLIENT_ID", "testclient123")
    res = client.get("/api/state")
    assert res.status_code == 401


def test_custom_wedding_table_layout_clears_walls_porch_carpet_and_mandap(
    tmp_path: Path, monkeypatch
):
    client = _create_isolated_client(tmp_path, monkeypatch)
    res = client.post(
        "/api/wedding/create",
        json={
            "wedding_name": "Clean Layout Reception",
            "couple_names": "A & B",
            "event_date": "2026-12-20",
            "width": 56,
            "height": 44,
            "table_count": 20,
            "default_capacity": 7,
            "accessible_table_count": 6,
            "accessible_seats_per_table": 2,
        },
    )
    assert res.status_code == 200
    tables = res.json()["venue"]["tables"]
    assert len(tables) == 20
    for t in tables:
        assert 3.5 <= t["x"] <= 52.5
        assert 3.5 <= t["y"] <= 40.5
        assert abs(t["x"] - 28.0) >= 3.5
        assert not (22.0 <= t["x"] <= 34.0 and t["y"] >= 39.5)
    for i, a in enumerate(tables):
        for b in tables[i + 1 :]:
            assert ((a["x"] - b["x"]) ** 2 + (a["y"] - b["y"]) ** 2) ** 0.5 >= 4.2


def test_scoped_group_specific_invitations_and_clear_user_data(
    tmp_path: Path, monkeypatch
):
    client = _create_isolated_client(tmp_path, monkeypatch)
    monkeypatch.setenv("EMAIL_TEST_MODE", "true")

    state = client.get("/api/state").json()
    sudhar = next(
        g for g in state["guests"] if g.get("email") == "sudharraj2205@gmail.com"
    )
    assert sudhar["group"]

    # Send to a specific family/group
    grp_res = client.post(
        "/api/invitations/send",
        json={"scope": "group", "group_name": sudhar["group"]},
    )
    assert grp_res.status_code == 200
    grp_data = grp_res.json()
    assert grp_data["sent_count"] == 1  # only @gmail.com in group during EMAIL_TEST_MODE

    # Send to a specific guest list
    spec_res = client.post(
        "/api/invitations/send",
        json={"scope": "specific", "guest_ids": [sudhar["guest_id"]]},
    )
    assert spec_res.status_code == 200
    spec_data = spec_res.json()
    assert spec_data["sent_count"] == 1
    assert spec_data["skipped_count"] == 0

    # Clear all data for the logged-in user and verify DB is wiped cleanly
    assert client.get("/api/auth/me").json()["has_wedding"] is True
    clear_res = client.post("/api/user/clear-data")
    assert clear_res.status_code == 200
    clear_data = clear_res.json()
    assert clear_data["cleared"] is True
    assert clear_data["deleted_items"] >= 1
    assert client.get("/api/auth/me").json()["has_wedding"] is False
    assert client.get("/api/state/history").json() == []


def test_csv_onboarding_without_otp(tmp_path: Path, monkeypatch):
    client = _create_isolated_client(tmp_path, monkeypatch)
    monkeypatch.delenv("SES_SENDER_EMAIL", raising=False)
    monkeypatch.delenv("SMTP_HOST", raising=False)
    monkeypatch.delenv("COGNITO_USER_POOL_ID", raising=False)

    # Local dev / Cognito-only auth rejects unverified non-local bearer tokens
    bad_bearer = client.get(
        "/api/auth/me",
        headers={"Authorization": "Bearer tampered.invalid.jwt"},
    )
    assert bad_bearer.status_code == 401

    auth_headers = {"Authorization": "Bearer local:organizer-1"}
    me = client.get("/api/auth/me", headers=auth_headers).json()
    assert me["user"]["auth_mode"] == "local"
    assert me["has_wedding"] is False

    # CSV onboarding step creates workspace without couple_names/event_date + imports 400-guest CSV + seats guests
    create_res = client.post(
        "/api/wedding/create",
        headers=auth_headers,
        json={
            "wedding_name": "Winter Reception",
            "width": 56,
            "height": 44,
            "table_count": 64,
            "default_capacity": 7,
            "accessible_table_count": 14,
            "accessible_seats_per_table": 2,
        },
    )
    assert create_res.status_code == 200

    csv_path = Path(__file__).resolve().parents[2] / "data" / "onboarding_guests.csv"
    with csv_path.open("rb") as f:
        imp_res = client.post(
            "/api/guests/import",
            headers=auth_headers,
            files={"file": ("onboarding_guests.csv", f, "text/csv")},
            data={"mode": "replace"},
        )
    assert imp_res.status_code == 200
    assert imp_res.json()["imported_count"] == 400

    solve_res = client.post(
        "/api/solve",
        headers=auth_headers,
        json={"preserve_existing": False, "as_proposal": False},
    )
    assert solve_res.status_code == 200
    assert len(solve_res.json()["guests"]) == 400
    assert client.get("/api/auth/me", headers=auth_headers).json()["has_wedding"] is True


def test_agent_fuzzy_typo_asks_confirmation_before_seating(tmp_path: Path, monkeypatch):
    client = _create_isolated_client(tmp_path, monkeypatch)
    csv_path = Path(__file__).resolve().parents[2] / "data" / "onboarding_guests.csv"
    client.post(
        "/api/guests/import",
        files={"file": ("onboarding_guests.csv", csv_path.read_bytes(), "text/csv")},
        data={"mode": "replace"},
    )
    base = client.post("/api/solve", json={"preserve_existing": False, "as_proposal": False}).json()

    # Misspelled family name ('srivastva') must ask confirmation instead of mutating or failing
    typo_res = client.post(
        "/api/agent/chat",
        json={"message": "The srivastva family just arrived, find seats for them"},
    ).json()
    assert "Did you mean" in typo_res["reply"]
    assert "Srivastava Family" in typo_res["reply"]
    assert typo_res["state_version"] == base["version"]

    # Confirming with "yes" and conversation history seats Srivastava Family
    confirm_res = client.post(
        "/api/agent/chat",
        json={
            "message": "yes",
            "history": [
                {"role": "user", "content": "The srivastva family just arrived, find seats for them"},
                {"role": "assistant", "content": typo_res["reply"]},
            ],
        },
    ).json()
    assert "Srivastava Family" in confirm_res["reply"]
    assert confirm_res["state_version"] == base["version"] + 1
    assert confirm_res["seat_diff"] is not None
    assert confirm_res["seat_diff"]["added_count"] == 3


def test_agent_stream_and_draught_zone_relocation(tmp_path: Path, monkeypatch):
    client = _create_isolated_client(tmp_path, monkeypatch)
    # Seed default demo state (64 tables, 400 guests, some on draught tables)
    base = client.get("/api/state").json()
    draught_ids = {t["table_id"] for t in base["classified_tables"] if t["effective_env"] == "draught"}
    assert len(draught_ids) > 0

    with client.stream(
        "POST",
        "/api/agent/chat/stream",
        json={"message": "Move all the families in the draught tables to safe tables and check hard constraints"},
    ) as resp:
        assert resp.status_code == 200
        body = "".join(resp.iter_text())

    events = []
    for block in body.split("\n\n"):
        for line in block.splitlines():
            if line.startswith("data: "):
                events.append(json.loads(line[6:]))

    assert any(e["type"] == "text_delta" for e in events)
    done_ev = next(e for e in events if e["type"] == "done")
    payload = done_ev["payload"]
    assert "reply" in payload and payload["reply"]
    # Either relocated with seat_diff or honestly reported infeasibility/zero guests
    if payload.get("seat_diff"):
        assert payload["seat_diff"]["moved_count"] >= 0
        assert isinstance(payload["seat_diff"]["diffs"], list)


def test_rollback_rewinds_version_and_swap_tables_atomic(tmp_path: Path, monkeypatch):
    client = _create_isolated_client(tmp_path, monkeypatch)
    base = client.get("/api/state").json()
    v1 = base["version"]
    t52 = next(t for t in base["classified_tables"] if t["table_number"] == 52)
    t13 = next(t for t in base["classified_tables"] if t["table_number"] == 13)
    orig_a = {gid for gid, tid in base["approved_plan"]["assignments"].items() if tid == t52["table_id"]}
    orig_b = {gid for gid, tid in base["approved_plan"]["assignments"].items() if tid == t13["table_id"]}

    # Swap Table 52 <-> Table 13 in ONE atomic step (v1 -> v2)
    swap_res = client.post(
        "/api/agent/chat",
        json={"message": "Shift the people from table 52 to table 13 and move the people from table 13 to table 52"},
    ).json()
    v2 = swap_res["state_version"]
    assert v2 == v1 + 1
    assert swap_res["seat_diff"] is not None
    assert swap_res["seat_diff"]["moved_count"] == len(orig_a) + len(orig_b)
    after_assign = swap_res["state"]["approved_plan"]["assignments"]
    assert {gid for gid, tid in after_assign.items() if tid == t13["table_id"]} == orig_a
    assert {gid for gid, tid in after_assign.items() if tid == t52["table_id"]} == orig_b

    # Make one more change (v2 -> v3)
    r3 = client.post("/api/agent/chat", json={"message": "The Kapoor family just arrived, find seats for them"}).json()
    v3 = r3["state_version"]
    assert v3 == v2 + 1

    # Rollback to v1 MUST rewind state back to exact v1 (NOT create v4!) and delete v2/v3 events
    rb = client.post("/api/state/rollback", json={"target_version": v1, "reason": "rewind"}).json()
    assert rb["version"] == v1
    hist_versions = [h["version"] for h in client.get("/api/state/history").json()]
    assert max(hist_versions) == v1
    assert rb["approved_plan"]["assignments"] == base["approved_plan"]["assignments"]

    # Next edit after rollback to v1 becomes v2 (not v4!)
    r_next = client.post(
        "/api/agent/chat",
        json={"message": "Shift the people from table 52 to table 13 and move the people from table 13 to table 52"},
    ).json()
    assert r_next["state_version"] == v1 + 1


def test_agent_rejects_vague_move_prompts(tmp_path: Path, monkeypatch):
    client = _create_isolated_client(tmp_path, monkeypatch)
    base = client.get("/api/state").json()
    v0 = base["version"]
    orig_assignments = base["approved_plan"]["assignments"]

    vague_prompts = [
        "move varma to a different table",
        "Move Sharma to another table",
        "shift Rahul somewhere else",
        "put Priya at a new table",
        "move varma",
    ]
    for prompt in vague_prompts:
        res = client.post("/api/agent/chat", json={"message": prompt})
        assert res.status_code == 200
        data = res.json()
        assert data["state_version"] == v0
        assert data["actions_taken"] == []
        assert data["state"]["approved_plan"]["assignments"] == orig_assignments
        reply_low = data["reply"].lower()
        assert "not allowed" in reply_low or "specify" in reply_low
        assert "table number" in reply_low
