from __future__ import annotations

import io
import json
import os
import smtplib
from datetime import datetime, timezone
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from functools import lru_cache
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


@lru_cache(maxsize=1)
def _generate_invite_header_png() -> bytes:
    """
    Generate a lightweight parchment-themed traditional Indian wedding header banner
    (banana-leaf corners + hanging brass diyas) so Gmail renders the visual inline
    without relying on <svg> (which Gmail strips).
    """
    from PIL import Image, ImageDraw

    w, h = 560, 96
    parchment = (245, 236, 216)
    img = Image.new("RGB", (w, h), parchment)
    draw = ImageDraw.Draw(img)

    # Subtle arch tint at top
    draw.pieslice([40, -70, w - 40, 92], 0, 180, fill=(239, 226, 198))

    # Banana-leaf corner fronds (left & right)
    leaf_dark = (62, 92, 27)
    leaf_light = (92, 130, 42)
    vein = (128, 166, 70)
    for sign in (-1, 1):
        cx = 0 if sign == -1 else w
        # Main frond polygon
        pts1 = [
            (cx, 0),
            (cx + sign * 128, 0),
            (cx + sign * 92, 46),
            (cx + sign * 42, 74),
            (cx, 82),
        ]
        draw.polygon(pts1, fill=leaf_dark)
        pts2 = [
            (cx, 0),
            (cx + sign * 102, 0),
            (cx + sign * 70, 34),
            (cx + sign * 24, 54),
            (cx, 60),
        ]
        draw.polygon(pts2, fill=leaf_light)
        draw.line([(cx, 4), (cx + sign * 86, 40)], fill=vein, width=2)
        draw.line([(cx + sign * 24, 16), (cx + sign * 48, 48)], fill=vein, width=1)
        draw.line([(cx + sign * 46, 22), (cx + sign * 72, 42)], fill=vein, width=1)

    # Garland arc + hanging brass diyas
    gold = (196, 146, 54)
    bowl = (154, 88, 24)
    flame_outer = (234, 118, 28)
    flame_inner = (253, 224, 71)
    draw.arc([78, -58, w - 78, 72], 12, 168, fill=gold, width=2)

    diya_xs = [125, 176, 228, 280, 332, 384, 435]
    for dx in diya_xs:
        norm = (dx - 280) / 170.0
        string_y = int(42 - 14 * (norm * norm))
        top_y = max(6, int(18 - 10 * (norm * norm)))
        draw.line([(dx, top_y), (dx, string_y)], fill=gold, width=2)
        # Diya bowl
        draw.chord([dx - 11, string_y, dx + 11, string_y + 12], 0, 180, fill=bowl)
        # Diya flame
        draw.polygon(
            [(dx, string_y - 8), (dx - 4, string_y + 1), (dx + 4, string_y + 1)],
            fill=flame_outer,
        )
        draw.ellipse([dx - 2, string_y - 4, dx + 2, string_y + 1], fill=flame_inner)

    # Small maroon ornamental diya/lotus emblem in center
    maroon = (90, 36, 27)
    draw.ellipse([273, 66, 287, 80], outline=gold, width=2, fill=maroon)
    draw.line([(230, 73), (266, 73)], fill=gold, width=1)
    draw.line([(294, 73), (330, 73)], fill=gold, width=1)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def build_invitation_mime(
    state: WeddingState,
    guest: Guest,
    sender_email: str,
    recipient_email: str,
    qr_token: str,
) -> MIMEMultipart:
    """
    Build a traditional parchment-style Indian wedding HTML invitation containing:
    - Accept (`confirmed`) & Decline (`declined`) RSVP links backed by the guest's DB token
    - Inline-embedded scannable QR entry pass (`cid:qr-pass`, auth-only) + header banner
      structured as multipart/alternative -> [text/plain, multipart/related -> [text/html, images]]
      so Gmail renders images inline rather than as downloadable attachments.
    """
    app_url = get_public_app_url()
    encoded_tok = quote(qr_token, safe="")
    pass_url = f"{app_url}/?rsvp_token={encoded_tok}"
    accept_url = f"{app_url}/?rsvp_token={encoded_tok}&choice=confirmed"
    decline_url = f"{app_url}/?rsvp_token={encoded_tok}&choice=declined"

    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"Wedding Reception Invitation & Entry Pass — {state.wedding_name}"
    msg["From"] = sender_email
    msg["To"] = recipient_email

    title = state.wedding_name
    subtitle = (
        state.couple_names
        if state.couple_names and state.couple_names != state.wedding_name
        else ""
    )
    group_val = guest.group or "Invited Guest"
    date_row = (
        f'<div style="margin-top:4px; font-size:13px; color:#4A3528;">{state.event_date}</div>'
        if state.event_date
        else ""
    )

    html_body = f"""<!DOCTYPE html>
<html>
  <head><meta charset="utf-8" /></head>
  <body style="margin:0; padding:24px 10px; background-color:#EAE0CC; font-family: Georgia, 'Times New Roman', serif; color:#3B281E;">
    <table role="presentation" width="100%" cellspacing="0" cellpadding="0">
      <tr>
        <td align="center">
          <table role="presentation" width="560" cellspacing="0" cellpadding="0" style="max-width:560px; width:100%; background-color:#F5ECD8; border:2px solid #C49236; border-radius:8px; overflow:hidden;">
            <!-- Traditional Diya & Banana-Leaf Arch Header -->
            <tr>
              <td style="padding:0; line-height:0; background-color:#F5ECD8;">
                <img src="cid:invite-header" alt="Wedding Reception Invitation" width="560" style="display:block; width:100%; height:auto;" />
              </td>
            </tr>

            <!-- Main Parchment Card -->
            <tr>
              <td style="padding:8px 28px 26px 28px; text-align:center;">
                <div style="font-family:Arial, Helvetica, sans-serif; font-size:11px; letter-spacing:2.2px; text-transform:uppercase; color:#6E4726; margin-bottom:10px;">
                  Please Join Us For The Celebration Of
                </div>

                <h1 style="margin:0; font-size:28px; line-height:1.22; color:#3E5C1B; font-weight:bold; font-style:italic;">
                  {title}
                </h1>
                {f'<div style="margin-top:6px; font-size:15px; color:#5A241B; font-weight:bold;">{subtitle}</div>' if subtitle else ""}

                <div style="margin:18px auto 14px auto; width:72%; border-top:1px solid #C9A96E;"></div>

                <p style="margin:0 0 18px 0; font-size:16px; line-height:1.5; color:#3B281E;">
                  Dear <strong>{guest.name}</strong>, we look forward to welcoming you.
                </p>

                <!-- Traditional Two-Column :: Details :: Block -->
                <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="margin-bottom:20px; border-top:1px solid #DFCCA8; border-bottom:1px solid #DFCCA8; background-color:#FAF3E3;">
                  <tr>
                    <td width="50%" valign="top" style="padding:14px 12px; text-align:center; border-right:1px solid #DFCCA8;">
                      <div style="font-size:12px; letter-spacing:1.4px; color:#5A241B; font-weight:bold;">
                        :: GUEST DETAILS ::
                      </div>
                      <div style="margin-top:6px; font-size:13px; color:#3B281E;">
                        <strong>{guest.name}</strong>
                      </div>
                      <div style="margin-top:3px; font-family:Arial, Helvetica, sans-serif; font-size:12px; color:#6E4726;">
                        {group_val}
                      </div>
                    </td>
                    <td width="50%" valign="top" style="padding:14px 12px; text-align:center;">
                      <div style="font-size:12px; letter-spacing:1.4px; color:#5A241B; font-weight:bold;">
                        :: RECEPTION ::
                      </div>
                      <div style="margin-top:6px; font-size:13px; color:#3B281E;">
                        Guest ID: <strong>{guest.guest_id}</strong>
                      </div>
                      {date_row or '<div style="margin-top:3px; font-family:Arial, Helvetica, sans-serif; font-size:12px; color:#6E4726;">Personal Entry Pass Below</div>'}
                    </td>
                  </tr>
                </table>

                <!-- :: RSVP :: Section -->
                <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background-color:#FBF6EA; border:1px solid #D5BA87; border-radius:6px; margin-bottom:22px;">
                  <tr>
                    <td style="padding:16px 14px; text-align:center;">
                      <div style="font-size:12px; letter-spacing:1.5px; color:#5A241B; font-weight:bold; margin-bottom:12px;">
                        :: KINDLY CONFIRM YOUR ATTENDANCE ::
                      </div>
                      <table role="presentation" cellspacing="0" cellpadding="0" style="margin:0 auto;">
                        <tr>
                          <td style="padding:0 6px;">
                            <a href="{accept_url}" style="display:inline-block; background-color:#3E5C1B; color:#FFFDF9; text-decoration:none; font-family:Arial, Helvetica, sans-serif; font-size:13px; font-weight:bold; padding:11px 20px; border-radius:5px;">
                              Yes, I Will Attend
                            </a>
                          </td>
                          <td style="padding:0 6px;">
                            <a href="{decline_url}" style="display:inline-block; background-color:#FFFDF9; color:#7A2323; border:1px solid #C48A8A; text-decoration:none; font-family:Arial, Helvetica, sans-serif; font-size:13px; font-weight:bold; padding:10px 18px; border-radius:5px;">
                              Regretfully Decline
                            </a>
                          </td>
                        </tr>
                      </table>
                      <div style="margin-top:9px; font-family:Arial, Helvetica, sans-serif; font-size:11px; color:#6E5A47;">
                        You may update your RSVP anytime using the links above.
                      </div>
                    </td>
                  </tr>
                </table>

                <!-- :: ENTRY QR PASS :: -->
                <div style="font-size:12px; letter-spacing:1.5px; color:#5A241B; font-weight:bold; margin-bottom:10px;">
                  :: VENUE ENTRANCE QR PASS ::
                </div>
                <img src="cid:qr-pass" alt="Guest Entry QR Pass" width="184" height="184" style="display:block; margin:0 auto; width:184px; height:184px; border:2px solid #C49236; border-radius:6px; background:#FFFFFF; padding:6px;" />
                <div style="margin-top:10px; font-family:Arial, Helvetica, sans-serif; font-size:12px;">
                  <a href="{pass_url}" style="color:#5A241B; text-decoration:underline; font-weight:bold;">
                    Open Entry Pass in Browser
                  </a>
                </div>

                <!-- Clear Gate Instructions -->
                <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="margin-top:16px; background-color:#FAF3E3; border:1px solid #DFCCA8; border-radius:6px; text-align:left;">
                  <tr>
                    <td style="padding:14px 18px; font-family:Arial, Helvetica, sans-serif; font-size:12px; line-height:1.55; color:#3B281E;">
                      <div style="font-weight:bold; color:#5A241B; margin-bottom:6px; text-align:center;">
                        How to use your QR code at the venue entrance
                      </div>
                      <ol style="margin:0; padding-left:18px;">
                        <li style="margin-bottom:4px;">Tap <strong>Yes, I Will Attend</strong> above before arriving so your seat is reserved.</li>
                        <li style="margin-bottom:4px;">Keep this email open on your phone at the reception gate (or tap <strong>Open Entry Pass in Browser</strong>).</li>
                        <li>Present this QR code to the host scanner at the entrance to verify your pass and view your assigned table.</li>
                      </ol>
                    </td>
                  </tr>
                </table>
              </td>
            </tr>

            <!-- Footer -->
            <tr>
              <td style="background-color:#EDE0C4; padding:12px 24px; text-align:center; font-family:Arial, Helvetica, sans-serif; font-size:11px; color:#5A4432; border-top:1px solid #C9A96E;">
                Warm regards · {title} · Guest ID: <strong>{guest.guest_id}</strong>
              </td>
            </tr>
          </table>
        </td>
      </tr>
    </table>
  </body>
</html>"""

    msg.attach(
        MIMEText(
            f"Please join us for {title}\n\n"
            f"Dear {guest.name},\n"
            f"Confirm attendance: {accept_url}\n"
            f"Decline: {decline_url}\n\n"
            f"Open your venue entrance QR pass: {pass_url}\n"
            f"How to use at the entrance:\n"
            f"1. Tap the attendance link above to confirm your RSVP.\n"
            f"2. Keep this email or the pass link open on your phone at the venue.\n"
            f"3. Show the QR code to the host scanner at the reception entrance.\n"
            f"Guest ID: {guest.guest_id} | Group: {group_val}\n",
            "plain",
            "utf-8",
        )
    )

    related = MIMEMultipart("related")
    related.attach(MIMEText(html_body, "html", "utf-8"))

    header_img = MIMEImage(_generate_invite_header_png(), _subtype="png")
    header_img.add_header("Content-ID", "<invite-header>")
    header_img.add_header("X-Attachment-Id", "invite-header")
    header_img.add_header("Content-Disposition", "inline")
    related.attach(header_img)

    qr_img = MIMEImage(generate_qr_png_bytes(qr_token), _subtype="png")
    qr_img.add_header("Content-ID", "<qr-pass>")
    qr_img.add_header("X-Attachment-Id", "qr-pass")
    qr_img.add_header("Content-Disposition", "inline")
    related.attach(qr_img)

    msg.attach(related)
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
