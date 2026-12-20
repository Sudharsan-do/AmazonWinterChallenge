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


def test_local_static_otp_and_csv_onboarding(tmp_path: Path, monkeypatch):
    client = _create_isolated_client(tmp_path, monkeypatch)
    monkeypatch.delenv("SES_SENDER_EMAIL", raising=False)
    monkeypatch.delenv("SMTP_HOST", raising=False)
    monkeypatch.delenv("COGNITO_USER_POOL_ID", raising=False)

    # 1. Request OTP for organizer Gmail -> static local code 000000
    req_res = client.post(
        "/api/auth/otp/request",
        json={"email": "sudharraj2205@gmail.com"},
    )
    assert req_res.status_code == 200
    req_data = req_res.json()
    assert req_data["sent"] is True
    assert req_data["delivery_transport"] == "local_test"
    assert "000000" in (req_data.get("test_mode_hint") or "")

    # 2. Wrong OTP is rejected with 401
    bad_verify = client.post(
        "/api/auth/otp/verify",
        json={"email": "sudharraj2205@gmail.com", "code": "123456"},
    )
    assert bad_verify.status_code == 401

    # 3. Correct static OTP 000000 issues signed JWT & rejects tampered tokens
    ok_verify = client.post(
        "/api/auth/otp/verify",
        json={"email": "sudharraj2205@gmail.com", "code": "000000"},
    )
    assert ok_verify.status_code == 200
    token = ok_verify.json()["access_token"]

    bad_bearer = client.get(
        "/api/auth/me",
        headers={"Authorization": "Bearer tampered.invalid.jwt"},
    )
    assert bad_bearer.status_code == 401

    auth_headers = {"Authorization": f"Bearer {token}"}
    me = client.get("/api/auth/me", headers=auth_headers).json()
    assert me["user"]["auth_mode"] == "email_otp"
    assert me["user"]["email"] == "sudharraj2205@gmail.com"
    assert me["has_wedding"] is False

    # 4. CSV onboarding step creates workspace + imports 400-guest CSV + seats guests
    create_res = client.post(
        "/api/wedding/create",
        headers=auth_headers,
        json={
            "wedding_name": "Meera & Rohan — Winter Reception",
            "couple_names": "Meera Kapoor & Rohan Malhotra",
            "event_date": "2026-12-20",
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
