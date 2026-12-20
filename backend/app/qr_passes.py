from __future__ import annotations

import base64
import io
import os
import time
import uuid
from datetime import datetime, timezone
from functools import lru_cache
from typing import Optional
from urllib.parse import parse_qs, urlparse

import jwt
import qrcode

from .auth import get_app_signing_secret
from .models import Guest, GuestPassRecord, PublicRsvpInfoResponse, QrVerifyResponse, WeddingState
from .persistence import StateStoreProtocol
from .token_registry import find_guest_by_token_in_db, generate_guest_auth_token, verify_guest_token_in_db


def _get_qr_signing_secret() -> str:
    return get_app_signing_secret()


def sign_guest_auth_token(
    record: GuestPassRecord,
    db_auth_token: Optional[str] = None,
    owner_sub: str = "local-user",
) -> str:
    """
    Create a cryptographically signed QR authorization token.
    Intentionally encodes ONLY wedding/guest identity + pass version (never table or seat).
    """
    payload = {
        "typ": "shaadi_guest_auth",
        "wid": record.wedding_id,
        "gid": record.guest_id,
        "pv": record.pass_version,
        "jti": record.jti,
        "osub": owner_sub,
        "iat": int(time.time()),
    }
    if db_auth_token:
        payload["ctk"] = db_auth_token
    return jwt.encode(payload, _get_qr_signing_secret(), algorithm="HS256")


def _extract_raw_token(token: str) -> str:
    raw = token.strip()
    if ("rsvp_token=" in raw or "t=" in raw) and (
        raw.startswith("http://") or raw.startswith("https://") or raw.startswith("shaadi://")
    ):
        parsed = urlparse(raw)
        qs = parse_qs(parsed.query)
        if qs.get("rsvp_token"):
            return qs["rsvp_token"][0]
        if qs.get("t"):
            return qs["t"][0]
    return raw


def decode_guest_auth_token(token: str) -> dict:
    """Verify and decode a signed guest authorization QR token."""
    raw = _extract_raw_token(token)
    claims = jwt.decode(raw, _get_qr_signing_secret(), algorithms=["HS256"])
    if claims.get("typ") != "shaadi_guest_auth":
        raise jwt.InvalidTokenError("Token type is not shaadi_guest_auth")
    return claims


def generate_qr_png_bytes(token: str) -> bytes:
    """Render a high-contrast scannable QR PNG encoding the signed authorization token."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=8,
        border=3,
    )
    qr.add_data(token)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#3B1822", back_color="#FFFDF8")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def generate_qr_data_url(token: str) -> str:
    """Return a base64 PNG data URL for displaying a guest QR pass in the UI."""
    b64 = base64.b64encode(generate_qr_png_bytes(token)).decode("ascii")
    return f"data:image/png;base64,{b64}"


def issue_or_refresh_pass(
    store: StateStoreProtocol,
    wedding_id: str,
    guest: Guest,
    rotate: bool = False,
    owner_sub: str = "local-user",
) -> tuple[GuestPassRecord, str]:
    """Ensure a computer-generated token + GuestPassRecord exists in DB and return `(record, signed_token)`."""
    if not guest.auth_token:
        guest.auth_token = generate_guest_auth_token(wedding_id, guest.guest_id)

    existing = store.get_pass(wedding_id, guest.guest_id)
    if existing is None:
        record = GuestPassRecord(
            guest_id=guest.guest_id,
            wedding_id=wedding_id,
            pass_version=1,
            jti=uuid.uuid4().hex,
            invite_status="not_sent",
        )
        store.upsert_pass(record)
    elif rotate or existing.invite_status == "revoked":
        record = existing.model_copy(
            update={
                "pass_version": existing.pass_version + 1,
                "jti": uuid.uuid4().hex,
                "invite_status": "not_sent",
                "checked_in_at": None,
            }
        )
        store.upsert_pass(record)
    else:
        record = existing

    return record, sign_guest_auth_token(
        record, db_auth_token=guest.auth_token, owner_sub=owner_sub
    )


def revoke_passes_for_guests(
    store: StateStoreProtocol,
    wedding_id: str,
    guest_ids: list[str],
) -> None:
    """Invalidate existing QR passes in DB."""
    for gid in guest_ids:
        existing = store.get_pass(wedding_id, gid)
        if existing is not None and existing.invite_status != "revoked":
            store.upsert_pass(
                existing.model_copy(
                    update={
                        "invite_status": "revoked",
                        "pass_version": existing.pass_version + 1,
                        "jti": uuid.uuid4().hex,
                    }
                )
            )


def resolve_guest_from_token(
    store: StateStoreProtocol,
    state: WeddingState,
    token: str,
) -> tuple[Optional[Guest], Optional[GuestPassRecord], Optional[str]]:
    """
    Validate a guest token (signed QR JWT or raw DB token `SHD-...`) strictly against the DB.
    Returns `(guest, pass_record, error_reason)`.
    """
    raw = _extract_raw_token(token)
    if not raw:
        return None, None, "Empty token."

    if raw.startswith("SHD-"):
        guest = find_guest_by_token_in_db(state.guests, raw)
        if guest is None:
            return None, None, "Invalid guest database token."
        rec, _ = issue_or_refresh_pass(store, state.wedding_id, guest)
        return guest, rec, None

    try:
        claims = decode_guest_auth_token(raw)
    except Exception as exc:
        return None, None, f"Invalid or tampered QR token ({exc})."

    wid = str(claims.get("wid") or "")
    gid = str(claims.get("gid") or "")
    jti = str(claims.get("jti") or "")
    ctk = claims.get("ctk")

    if wid != state.wedding_id:
        return None, None, "QR pass belongs to a different wedding event."

    guest = next((g for g in state.guests if g.guest_id == gid), None)
    if guest is None:
        return None, None, "Guest is not present in the current wedding roster."

    if ctk is not None:
        ok_db, msg_db = verify_guest_token_in_db(state.guests, gid, str(ctk))
        if not ok_db:
            return guest, None, msg_db

    pass_rec = store.get_pass(state.wedding_id, gid)
    if pass_rec is None:
        return guest, None, "No active pass issued for this guest."
    if pass_rec.invite_status == "revoked":
        return guest, pass_rec, "Pass has been revoked."
    if pass_rec.jti != jti:
        return guest, pass_rec, "QR pass has been superseded by a newer pass."

    return guest, pass_rec, None


def get_public_rsvp_info(
    store: StateStoreProtocol,
    state: WeddingState,
    token: str,
) -> PublicRsvpInfoResponse:
    """Return guest RSVP card details for the public invitation response page."""
    guest, pass_rec, err = resolve_guest_from_token(store, state, token)
    if err or guest is None or pass_rec is None:
        return PublicRsvpInfoResponse(
            valid=False,
            reason=err or "Invalid invitation link.",
        )

    signed_tok = sign_guest_auth_token(
        pass_rec,
        db_auth_token=guest.auth_token,
        owner_sub=state.owner_sub or "local-user",
    )
    return PublicRsvpInfoResponse(
        valid=True,
        reason="Invitation verified.",
        wedding_name=state.wedding_name,
        couple_names=state.couple_names,
        event_date=state.event_date,
        guest_id=guest.guest_id,
        guest_name=guest.name,
        group=guest.group,
        rsvp_status=guest.rsvp_status,
        qr_data_url=generate_qr_data_url(signed_tok),
        token=signed_tok,
    )


def verify_qr_at_admin_scanner(
    store: StateStoreProtocol,
    state: WeddingState,
    token: str,
    mark_checked_in: bool = True,
) -> tuple[QrVerifyResponse, bool]:
    """
    Verify a guest's QR code at the Admin Scanner:
    - Authorizes using the guest's computer-generated DB token (no table/seat encoded).
    - Automatically confirms the guest (`rsvp_status = 'confirmed'`) regardless of prior status.
    - Marks `checked_in_at` in DB.
    Returns `(QrVerifyResponse, needs_state_save_and_reseat)`.
    """
    guest, pass_rec, err = resolve_guest_from_token(store, state, token)
    if err or guest is None or pass_rec is None:
        return (
            QrVerifyResponse(
                authorized=False,
                reason=err or "Invalid QR pass.",
                wedding_id=state.wedding_id if guest else None,
                guest_id=guest.guest_id if guest else None,
                guest_name=guest.name if guest else None,
                group=guest.group if guest else None,
                rsvp_status=guest.rsvp_status if guest else None,
            ),
            False,
        )

    prev_status = guest.rsvp_status
    status_changed = prev_status != "confirmed"
    guest.rsvp_status = "confirmed"

    checked_in_at = pass_rec.checked_in_at
    already_checked = checked_in_at is not None
    if mark_checked_in and not already_checked:
        checked_in_at = datetime.now(timezone.utc).isoformat()
        store.upsert_pass(pass_rec.model_copy(update={"checked_in_at": checked_in_at}))

    already_seated = (
        state.approved_plan is not None
        and guest.guest_id in state.approved_plan.assignments
    )
    needs_reseat = status_changed or not already_seated

    reason = (
        f"Guest authorized & RSVP confirmed (was '{prev_status}')."
        if status_changed
        else (
            "Guest authorized (already checked in earlier)."
            if already_checked
            else "Guest authorized & checked in."
        )
    )
    return (
        QrVerifyResponse(
            authorized=True,
            reason=reason,
            wedding_id=state.wedding_id,
            guest_id=guest.guest_id,
            guest_name=guest.name,
            group=guest.group,
            previous_rsvp_status=prev_status,
            rsvp_status="confirmed",
            auto_seated=needs_reseat,
            checked_in_at=checked_in_at,
        ),
        needs_reseat,
    )
