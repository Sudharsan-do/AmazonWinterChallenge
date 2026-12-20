from __future__ import annotations

import json
import os
import smtplib
from datetime import datetime, timezone
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Any, Optional
from urllib.parse import quote

from .models import (
    Guest,
    InvitationSendRequest,
    InvitationSendResponse,
    WeddingState,
)
from .persistence import StateStoreProtocol
from .qr_passes import generate_qr_png_bytes, issue_or_refresh_pass


def is_email_test_mode() -> bool:
    """
    Simple toggle for testing phase vs production deployment:
    - True: only send mail to @gmail.com guest addresses (skip synthetic .example rows).
    - False: send mail to every guest email address in the database.
    """
    return os.environ.get("EMAIL_TEST_MODE", "true").strip().lower() == "true"


def get_public_app_url() -> str:
    return os.environ.get("PUBLIC_APP_URL", "http://127.0.0.1:8000").strip().rstrip("/")


def resolve_effective_recipient(guest: Guest) -> Optional[str]:
    """
    During EMAIL_TEST_MODE=true, only deliver to real `@gmail.com` guest addresses
    (e.g. sudharraj2205@gmail.com) and skip synthetic `.example` addresses.
    """
    email = (guest.email or "").strip()
    if not email:
        return None
    if is_email_test_mode():
        if email.lower().endswith("@gmail.com"):
            return email
        return None
    return email


def build_invitation_mime(
    state: WeddingState,
    guest: Guest,
    sender_email: str,
    recipient_email: str,
    qr_token: str,
) -> MIMEMultipart:
    """
    Build a rich, responsive HTML wedding invitation containing:
    - Accept (`confirmed`) & Decline (`declined`) RSVP links backed by the guest's DB token
    - Embedded scannable QR entry pass (`cid:qr-pass`, auth-only)
    """
    app_url = get_public_app_url()
    encoded_tok = quote(qr_token, safe="")
    accept_url = f"{app_url}/?rsvp_token={encoded_tok}&choice=confirmed"
    decline_url = f"{app_url}/?rsvp_token={encoded_tok}&choice=declined"

    msg = MIMEMultipart("related")
    msg["Subject"] = f"You're Invited: {state.wedding_name} — RSVP & Entry Pass"
    msg["From"] = sender_email
    msg["To"] = recipient_email

    couple = state.couple_names or state.wedding_name
    date_line = f"📅 <strong>{state.event_date}</strong>" if state.event_date else ""
    group_line = f" · {guest.group}" if guest.group else ""

    html_body = f"""<!DOCTYPE html>
<html>
  <head><meta charset="utf-8" /></head>
  <body style="margin:0; padding:24px; background-color:#0D1829; font-family: Georgia, 'Times New Roman', serif; color:#2D1E17;">
    <table role="presentation" width="100%" cellspacing="0" cellpadding="0">
      <tr>
        <td align="center">
          <table role="presentation" width="560" cellspacing="0" cellpadding="0" style="max-width:560px; width:100%; background:#FAF5EB; border:2px solid #C9A96E; border-radius:18px; overflow:hidden; box-shadow:0 18px 40px rgba(0,0,0,0.35);">
            <!-- Royal Header -->
            <tr>
              <td style="background:linear-gradient(135deg,#3D0F1C,#61182C); padding:28px 24px; text-align:center; border-bottom:2px solid #C9A96E;">
                <div style="font-size:11px; letter-spacing:3px; text-transform:uppercase; color:#FCD34D; font-family:sans-serif; margin-bottom:6px;">
                  ✦ Winter Wedding Reception Invitation ✦
                </div>
                <h1 style="margin:0; font-size:28px; color:#FEF3C7; font-weight:bold;">
                  {couple}
                </h1>
                <div style="margin-top:8px; font-size:13px; color:#FDE68A; font-family:sans-serif;">
                  {state.wedding_name}
                </div>
              </td>
            </tr>

            <!-- Body -->
            <tr>
              <td style="padding:28px 28px 18px 28px; background:#FFFDF8;">
                <p style="margin:0 0 12px 0; font-size:17px; color:#3D0F1C;">
                  Namaste <strong>{guest.name}</strong>,
                </p>
                <p style="margin:0 0 16px 0; font-size:14px; line-height:1.65; color:#44403C; font-family:sans-serif;">
                  We warmly invite you to join us in celebrating <strong>{couple}</strong>!
                  {f"<br/>{date_line}" if date_line else ""}
                </p>

                <!-- RSVP Acceptance Card -->
                <div style="background:#FAF5EB; border:1px solid #E5D4B3; border-radius:14px; padding:18px; text-align:center; margin:18px 0;">
                  <div style="font-size:12px; font-family:sans-serif; color:#78716C; text-transform:uppercase; letter-spacing:1.2px; margin-bottom:12px;">
                    Kindly Confirm Your Attendance
                  </div>
                  <table role="presentation" cellspacing="0" cellpadding="0" style="margin:0 auto;">
                    <tr>
                      <td style="padding:0 6px;">
                        <a href="{accept_url}" style="display:inline-block; background:#047857; color:#FFFFFF; text-decoration:none; font-family:sans-serif; font-size:13px; font-weight:bold; padding:11px 20px; border-radius:10px;">
                          ✓ Yes, I Will Attend
                        </a>
                      </td>
                      <td style="padding:0 6px;">
                        <a href="{decline_url}" style="display:inline-block; background:#FFF1F2; color:#881337; border:1px solid #FDA4AF; text-decoration:none; font-family:sans-serif; font-size:13px; font-weight:bold; padding:10px 18px; border-radius:10px;">
                          ✕ Regretfully Decline
                        </a>
                      </td>
                    </tr>
                  </table>
                  <div style="margin-top:10px; font-size:11px; font-family:sans-serif; color:#78716C;">
                    Status remains <strong>Pending</strong> until you respond.
                  </div>
                </div>

                <!-- QR Pass Section -->
                <div style="text-align:center; margin:20px 0 8px 0; padding-top:16px; border-top:1px dashed #D6C3A1;">
                  <div style="font-size:12px; font-family:sans-serif; font-weight:bold; color:#4A1221; margin-bottom:8px;">
                    Your Personal Venue Entry QR Pass
                  </div>
                  <img src="cid:qr-pass" alt="Guest Entry QR Pass" style="width:190px; height:190px; border:2px solid #C9A96E; border-radius:12px; background:#FFFDF8; padding:6px;" />
                  <p style="margin:10px 0 0 0; font-size:11px; font-family:sans-serif; color:#78716C;">
                    Present this QR pass at the entrance scanner upon arrival to verify your guest entry &amp; confirm check-in.
                  </p>
                </div>
              </td>
            </tr>

            <!-- Footer -->
            <tr>
              <td style="background:#F3E9D6; padding:14px 24px; text-align:center; font-size:11px; font-family:sans-serif; color:#6B5B4D; border-top:1px solid #E5D4B3;">
                Guest ID: <strong>{guest.guest_id}</strong>{group_line}
              </td>
            </tr>
          </table>
        </td>
      </tr>
    </table>
  </body>
</html>"""

    alt = MIMEMultipart("alternative")
    alt.attach(
        MIMEText(
            f"Namaste {guest.name}, you are invited to {state.wedding_name} ({couple}).\n"
            f"Confirm attendance: {accept_url}\n"
            f"Decline: {decline_url}\n"
            f"Present the attached QR pass at the venue entrance (Guest ID: {guest.guest_id}).",
            "plain",
        )
    )
    alt.attach(MIMEText(html_body, "html"))
    msg.attach(alt)

    qr_img = MIMEImage(generate_qr_png_bytes(qr_token), _subtype="png")
    qr_img.add_header("Content-ID", "<qr-pass>")
    qr_img.add_header("Content-Disposition", "inline", filename=f"{guest.guest_id}_pass.png")
    msg.attach(qr_img)
    return msg


def _send_via_ses(raw_mime: MIMEMultipart, sender: str, recipient: str) -> str:
    import boto3

    region = (
        os.environ.get("SES_REGION")
        or os.environ.get("AWS_REGION")
        or os.environ.get("AWS_DEFAULT_REGION")
        or "ap-south-1"
    )
    ses = boto3.client("ses", region_name=region)
    kwargs: dict[str, Any] = {
        "Source": sender,
        "Destinations": [recipient],
        "RawMessage": {"Data": raw_mime.as_bytes()},
    }
    config_set = os.environ.get("SES_CONFIGURATION_SET", "").strip()
    if config_set:
        kwargs["ConfigurationSetName"] = config_set
    resp = ses.send_raw_email(**kwargs)
    return str(resp.get("MessageId", ""))


def _send_via_smtp(raw_mime: MIMEMultipart, sender: str, recipient: str) -> str:
    host = os.environ["SMTP_HOST"].strip()
    port = int(os.environ.get("SMTP_PORT", "587"))
    user = os.environ.get("SMTP_USER", "").strip()
    password = os.environ.get("SMTP_PASSWORD", "").strip()
    with smtplib.SMTP(host, port, timeout=15) as server:
        server.starttls()
        if user and password:
            server.login(user, password)
        server.sendmail(sender, [recipient], raw_mime.as_bytes())
    return f"smtp://{host}:{port}"


def _select_target_guests(
    store: StateStoreProtocol,
    state: WeddingState,
    req: InvitationSendRequest,
) -> list[Guest]:
    if req.scope == "all":
        return list(state.guests)
    if req.scope == "specific":
        id_set = set(req.guest_ids)
        return [g for g in state.guests if g.guest_id in id_set]
    if req.scope == "group":
        q = (req.group_name or "").strip().lower()
        return [g for g in state.guests if g.group and q in g.group.lower()]
    if req.scope == "unsent_only":
        existing = {p.guest_id: p for p in store.list_passes(state.wedding_id)}
        return [
            g
            for g in state.guests
            if g.guest_id not in existing
            or existing[g.guest_id].invite_status in ("not_sent", "revoked", "bounced")
        ]
    return [g for g in state.guests if g.rsvp_status == "confirmed"]


def send_invitations(
    store: StateStoreProtocol,
    state: WeddingState,
    req: InvitationSendRequest,
    owner_sub: str = "local-user",
) -> InvitationSendResponse:
    """
    Generate/ensure computer-generated DB tokens + QR passes for all targeted guests,
    and dispatch beautiful HTML invitation emails.
    - When EMAIL_TEST_MODE=true, ONLY `@gmail.com` guest emails are delivered (skips `.example`).
    - When INVITE_SQS_QUEUE_URL is set, enqueues to SQS for async SES delivery.
    - When SES_SENDER_EMAIL is set (without SQS), sends via Amazon SES.
    - When SMTP_HOST is set, sends via SMTP.
    - Otherwise simulates locally and clearly reports transport='simulated'.
    """
    targets = _select_target_guests(store, state, req)
    sqs_url = os.environ.get("INVITE_SQS_QUEUE_URL", "").strip()
    ses_sender = os.environ.get("SES_SENDER_EMAIL", "").strip()
    smtp_host = os.environ.get("SMTP_HOST", "").strip()
    smtp_sender = os.environ.get("SMTP_USER", "").strip() or ses_sender

    sqs_client = None
    if sqs_url:
        import boto3

        region = os.environ.get("AWS_REGION") or os.environ.get("AWS_DEFAULT_REGION")
        sqs_client = boto3.client("sqs", region_name=region)

    transport = (
        "sqs"
        if sqs_client is not None
        else ("ses" if ses_sender else ("smtp" if smtp_host else "simulated"))
    )

    sent_count = 0
    queued_count = 0
    skipped_count = 0
    tokens_generated = 0
    details: list[dict[str, Any]] = []
    now = datetime.now(timezone.utc).isoformat()

    for guest in targets:
        had_token = bool(guest.auth_token)
        pass_rec, token = issue_or_refresh_pass(
            store, state.wedding_id, guest, owner_sub=owner_sub
        )
        if not had_token:
            tokens_generated += 1

        recipient = resolve_effective_recipient(guest)
        if not recipient:
            skipped_count += 1
            details.append(
                {
                    "guest_id": guest.guest_id,
                    "name": guest.name,
                    "status": "skipped",
                    "reason": (
                        "Skipped non-@gmail.com address in EMAIL_TEST_MODE (DB token generated)"
                        if is_email_test_mode()
                        else "No email address"
                    ),
                }
            )
            continue

        if sqs_client is not None:
            sqs_client.send_message(
                QueueUrl=sqs_url,
                MessageBody=json.dumps(
                    {
                        "owner_sub": owner_sub,
                        "wedding_id": state.wedding_id,
                        "guest_id": guest.guest_id,
                        "recipient": recipient,
                        "token": token,
                    }
                ),
            )
            store.upsert_pass(
                pass_rec.model_copy(
                    update={"invite_status": "queued", "last_sent_to": recipient}
                )
            )
            queued_count += 1
            details.append(
                {
                    "guest_id": guest.guest_id,
                    "name": guest.name,
                    "recipient": recipient,
                    "status": "queued",
                }
            )
        elif ses_sender:
            mime = build_invitation_mime(state, guest, ses_sender, recipient, token)
            msg_id = _send_via_ses(mime, ses_sender, recipient)
            store.upsert_pass(
                pass_rec.model_copy(
                    update={
                        "invite_status": "sent",
                        "last_sent_at": now,
                        "last_sent_to": recipient,
                    }
                )
            )
            sent_count += 1
            details.append(
                {
                    "guest_id": guest.guest_id,
                    "name": guest.name,
                    "recipient": recipient,
                    "status": "sent",
                    "ses_message_id": msg_id,
                }
            )
        elif smtp_host and smtp_sender:
            mime = build_invitation_mime(state, guest, smtp_sender, recipient, token)
            msg_id = _send_via_smtp(mime, smtp_sender, recipient)
            store.upsert_pass(
                pass_rec.model_copy(
                    update={
                        "invite_status": "sent",
                        "last_sent_at": now,
                        "last_sent_to": recipient,
                    }
                )
            )
            sent_count += 1
            details.append(
                {
                    "guest_id": guest.guest_id,
                    "name": guest.name,
                    "recipient": recipient,
                    "status": "sent",
                    "smtp_relay": msg_id,
                }
            )
        else:
            _ = build_invitation_mime(
                state,
                guest,
                sender_email="noreply@shaadi-solver.local",
                recipient_email=recipient,
                qr_token=token,
            )
            store.upsert_pass(
                pass_rec.model_copy(
                    update={
                        "invite_status": "sent",
                        "last_sent_at": now,
                        "last_sent_to": recipient,
                    }
                )
            )
            sent_count += 1
            details.append(
                {
                    "guest_id": guest.guest_id,
                    "name": guest.name,
                    "recipient": recipient,
                    "status": "simulated_sent",
                }
            )

    notice: Optional[str] = None
    if transport == "simulated":
        notice = (
            "Simulated locally: neither SES_SENDER_EMAIL (AWS SES) nor SMTP_HOST/SMTP_USER/SMTP_PASSWORD "
            "is configured, so no real email left this machine."
        )

    return InvitationSendResponse(
        sent_count=sent_count,
        queued_count=queued_count,
        skipped_count=skipped_count,
        tokens_generated=tokens_generated,
        test_mode=is_email_test_mode(),
        delivery_transport=transport,  # type: ignore[arg-type]
        notice=notice,
        effective_recipient_override="@gmail.com only" if is_email_test_mode() else None,
        details=details,
    )


def process_sqs_invite_event(event: dict[str, Any], store: StateStoreProtocol) -> dict[str, Any]:
    """AWS Lambda handler helper for SQS-triggered Amazon SES invitation delivery."""
    ses_sender = os.environ["SES_SENDER_EMAIL"]
    processed = 0
    for record in event.get("Records", []):
        body = json.loads(record["body"])
        owner_sub = body.get("owner_sub", "local-user")
        guest_id = body["guest_id"]
        recipient = body["recipient"]
        token = body["token"]

        state = store.load_state(owner_sub=owner_sub)
        guest = next((g for g in state.guests if g.guest_id == guest_id), None)
        if guest is None:
            continue

        if is_email_test_mode() and not recipient.lower().endswith("@gmail.com"):
            continue

        mime = build_invitation_mime(state, guest, ses_sender, recipient, token)
        _send_via_ses(mime, ses_sender, recipient)

        existing = store.get_pass(state.wedding_id, guest_id)
        if existing is not None:
            store.upsert_pass(
                existing.model_copy(
                    update={
                        "invite_status": "sent",
                        "last_sent_at": datetime.now(timezone.utc).isoformat(),
                        "last_sent_to": recipient,
                    }
                )
            )
        processed += 1
    return {"processed": processed}


def send_organizer_otp_email(recipient_email: str, code: str) -> str:
    """
    Send a 6-digit organizer login OTP to recipient_email via SES or SMTP,
    or report 'local_test' when running offline without mail credentials.
    """
    ses_sender = os.environ.get("SES_SENDER_EMAIL", "").strip()
    smtp_host = os.environ.get("SMTP_HOST", "").strip()
    smtp_sender = os.environ.get("SMTP_USER", "").strip() or ses_sender

    if not ses_sender and not (smtp_host and smtp_sender):
        return "local_test"

    sender = ses_sender or smtp_sender
    msg = MIMEMultipart("alternative")
    msg["Subject"] = "Shaadi Seating Solver — Organizer Verification Code"
    msg["From"] = sender
    msg["To"] = recipient_email
    msg.attach(
        MIMEText(
            f"Your Shaadi Seating Solver verification code is: {code}\n"
            "This code expires in 10 minutes.",
            "plain",
        )
    )
    msg.attach(
        MIMEText(
            f"""<div style="font-family:sans-serif;max-width:460px;margin:auto;padding:24px;border:1px solid #C9A96E;border-radius:14px;background:#FAF5EB;color:#2D1E17;">
              <h2 style="margin:0 0 8px 0;color:#4A1221;">Shaadi Seating Solver</h2>
              <p style="font-size:13px;color:#44403C;">Use this verification code to sign in as the reception organizer:</p>
              <div style="margin:16px 0;padding:14px;text-align:center;font-size:28px;font-weight:bold;letter-spacing:6px;background:#FFFDF8;border:2px solid #C9A96E;border-radius:10px;color:#3D0F1C;">{code}</div>
              <p style="font-size:11px;color:#78716C;">Valid for 10 minutes. Ignore if you did not request this login.</p>
            </div>""",
            "html",
        )
    )

    if ses_sender:
        _send_via_ses(msg, ses_sender, recipient_email)
        return "ses"
    _send_via_smtp(msg, smtp_sender, recipient_email)
    return "smtp"
