from __future__ import annotations

import hmac
import secrets
from typing import Optional

from .models import Guest, WeddingState


def generate_guest_auth_token(wedding_id: str, guest_id: str) -> str:
    """
    Generate a cryptographically random per-guest token stored in the database.
    (Not derived from guessable fields; stored in Guest.auth_token in SQLite/DynamoDB.)
    """
    del wedding_id  # token is unique random material stored in DB
    rand = secrets.token_urlsafe(18)
    return f"SHD-{guest_id}-{rand}"


def ensure_guest_tokens(state: WeddingState) -> bool:
    """Ensure every guest on `state` has a computer-generated `auth_token` in DB."""
    changed = False
    for g in state.guests:
        if not g.auth_token:
            g.auth_token = generate_guest_auth_token(state.wedding_id, g.guest_id)
            changed = True
    return changed


def verify_guest_token_in_db(
    guests: list[Guest],
    guest_id: str,
    provided_token: Optional[str],
) -> tuple[bool, str]:
    """Verify `provided_token` against the guest's stored `auth_token` in the database."""
    tok = (provided_token or "").strip()
    if not tok:
        return False, f"Missing guest token for '{guest_id}'."
    guest = next((g for g in guests if g.guest_id == guest_id), None)
    if guest is None:
        return False, f"Guest '{guest_id}' not found in database."
    expected = (guest.auth_token or "").strip()
    if not expected:
        return False, f"No database token issued yet for '{guest_id}'."
    if not hmac.compare_digest(tok, expected):
        return False, f"Invalid token for guest '{guest_id}'."
    return True, "Authorized via database token."


def find_guest_by_token_in_db(
    guests: list[Guest],
    provided_token: str,
) -> Optional[Guest]:
    """Look up a guest directly in the database by their stored `auth_token`."""
    tok = provided_token.strip()
    if not tok:
        return None
    for g in guests:
        stored = (g.auth_token or "").strip()
        if stored and hmac.compare_digest(tok, stored):
            return g
    return None
