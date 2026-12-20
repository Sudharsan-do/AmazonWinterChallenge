from __future__ import annotations

import csv
import io
import re
from typing import Any, Literal, Optional

import openpyxl

from .models import CsvImportResponse, CsvImportRowError, Guest, PreferenceStrength, RsvpStatus


TEMPLATE_HEADERS = [
    "guest_id",
    "name",
    "email",
    "group",
    "group_priority",
    "rsvp_status",
    "wheelchair_required",
    "draught_free_required",
    "must_not_sit_with",
    "role_note",
]

TEMPLATE_SAMPLE_ROWS = [
    [
        "G-001",
        "Harishankar Sharma",
        "harishankar.sharma@shaadi-mail.example",
        "Sharma Family",
        "strong",
        "confirmed",
        "false",
        "true",
        "",
        "Bride's Grandfather",
    ],
    [
        "G-002",
        "Kamla Devi Sharma",
        "kamla.sharma@shaadi-mail.example",
        "Sharma Family",
        "strong",
        "confirmed",
        "true",
        "true",
        "",
        "Bride's Grandmother",
    ],
    [
        "G-003",
        "Suresh Sharma",
        "suresh.sharma@winter-rsvp.example",
        "Sharma Family",
        "normal",
        "confirmed",
        "false",
        "false",
        "G-004,G-005",
        "Uncle A (separate from Uncle B & C)",
    ],
    [
        "G-004",
        "Ramesh Verma",
        "ramesh.verma@guest-invite.example",
        "Verma Family",
        "normal",
        "confirmed",
        "false",
        "false",
        "G-003",
        "Uncle B (separate from Uncle A)",
    ],
    [
        "G-005",
        "Aarav Sharma",
        "aarav.sharma@shaadi-mail.example",
        "Sharma Family",
        "normal",
        "confirmed",
        "false",
        "false",
        "G-003",
        "Bride's Nephew",
    ],
    [
        "G-006",
        "Meera Sharma",
        "meera.sharma@winter-rsvp.example",
        "Delhi Design Circle",
        "normal",
        "confirmed",
        "false",
        "false",
        "",
        "Friend Group Member",
    ],
    [
        "G-007",
        "Vikram Kapoor",
        "vikram.kapoor@guest-invite.example",
        "Kapoor Family",
        "strong",
        "pending",
        "false",
        "false",
        "",
        "Pending late RSVP example",
    ],
]


def generate_csv_template() -> str:
    """Return a clean downloadable CSV template with sample Indian winter wedding rows."""
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(TEMPLATE_HEADERS)
    for row in TEMPLATE_SAMPLE_ROWS:
        writer.writerow(row)
    return buf.getvalue()


def export_guests_csv(guests: list[Guest]) -> str:
    """Export current guests to CSV matching the import template format."""
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(TEMPLATE_HEADERS)
    for g in sorted(guests, key=lambda item: item.guest_id):
        writer.writerow(
            [
                g.guest_id,
                g.name,
                g.email or "",
                g.group or "",
                g.group_priority,
                g.rsvp_status,
                str(g.wheelchair_required).lower(),
                str(g.draught_free_required).lower(),
                ",".join(g.must_not_sit_with),
                g.role_note or "",
            ]
        )
    return buf.getvalue()


def _parse_bool(raw: Any, default: bool = False) -> tuple[bool, Optional[str]]:
    if raw is None:
        return default, None
    s = str(raw).strip().lower()
    if s == "":
        return default, None
    if s in {"true", "1", "yes", "y"}:
        return True, None
    if s in {"false", "0", "no", "n"}:
        return False, None
    return default, f"Invalid boolean '{raw}' (expected true/false, yes/no, or 1/0)."


def _parse_rsvp(raw: Any) -> tuple[RsvpStatus, Optional[str]]:
    if raw is None or str(raw).strip() == "":
        return "confirmed", None
    s = str(raw).strip().lower()
    if s in {"confirmed", "pending", "declined"}:
        return s, None  # type: ignore[return-value]
    return "confirmed", f"Invalid rsvp_status '{raw}' (expected confirmed, pending, or declined)."


def _parse_group_pref(raw: Any, has_group: bool) -> tuple[PreferenceStrength, Optional[str]]:
    if raw is None or str(raw).strip() == "":
        return ("normal" if has_group else "none"), None
    s = str(raw).strip().lower()
    if s in {"none", "false", "0", "no"}:
        return "none", None
    if s in {"normal", "true", "1", "yes"}:
        return "normal", None
    if s in {"strong", "high"}:
        return "strong", None
    return "normal", f"Invalid group priority '{raw}' (expected none, normal, or strong)."


def _parse_id_list(raw: Any) -> list[str]:
    if raw is None:
        return []
    s = str(raw).strip()
    if not s:
        return []
    tokens = [tok.strip() for tok in re.split(r"[;|,]", s) if tok.strip()]
    # Deduplicate preserving order
    seen: set[str] = set()
    out: list[str] = []
    for tok in tokens:
        if tok not in seen:
            seen.add(tok)
            out.append(tok)
    return out


def _read_tabular_rows(filename: str, content: bytes) -> tuple[list[str], list[tuple[int, dict[str, Any]]], Optional[str]]:
    lower_name = filename.lower()
    if lower_name.endswith(".xlsx") or lower_name.endswith(".xlsm"):
        try:
            wb = openpyxl.load_workbook(io.BytesIO(content), read_only=True, data_only=True)
            ws = wb.active
            rows_iter = ws.iter_rows(values_only=True)
            header_raw = next(rows_iter, None)
            if header_raw is None:
                return [], [], "Excel workbook is empty."
            headers = [str(h).strip().lower() if h is not None else "" for h in header_raw]
            parsed_rows: list[tuple[int, dict[str, Any]]] = []
            for idx, vals in enumerate(rows_iter, start=2):
                if all(v is None or str(v).strip() == "" for v in vals):
                    continue
                row_dict = {
                    headers[ci]: vals[ci] if ci < len(vals) else None
                    for ci in range(len(headers))
                    if headers[ci]
                }
                parsed_rows.append((idx, row_dict))
            return headers, parsed_rows, None
        except Exception as exc:
            return [], [], f"Failed to read Excel file: {exc}"

    # Default: CSV (UTF-8 with optional BOM)
    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError:
        try:
            text = content.decode("latin-1")
        except Exception as exc:
            return [], [], f"Failed to decode CSV text: {exc}"

    reader = csv.reader(io.StringIO(text))
    header_raw = next(reader, None)
    if header_raw is None:
        return [], [], "CSV file is empty."
    headers = [h.strip().lower() for h in header_raw]
    parsed_rows = []
    for idx, vals in enumerate(reader, start=2):
        if all(str(v).strip() == "" for v in vals):
            continue
        row_dict = {
            headers[ci]: vals[ci] if ci < len(vals) else ""
            for ci in range(len(headers))
            if headers[ci]
        }
        parsed_rows.append((idx, row_dict))
    return headers, parsed_rows, None


def parse_and_validate_guests_file(
    filename: str,
    content: bytes,
    existing_guests: list[Guest],
    mode: Literal["replace", "merge"] = "replace",
) -> tuple[CsvImportResponse, list[Guest]]:
    """
    Parse and strictly validate a CSV or Excel (.xlsx) guest import file.
    Never silently discards invalid rows: returns all row errors if any exist.
    """
    headers, rows, read_err = _read_tabular_rows(filename, content)
    if read_err:
        return (
            CsvImportResponse(
                success=False,
                imported_count=0,
                updated_count=0,
                errors=[CsvImportRowError(row_number=1, message=read_err)],
            ),
            existing_guests,
        )

    header_set = set(headers)
    missing_cols = [col for col in ("guest_id", "name") if col not in header_set]
    if missing_cols:
        return (
            CsvImportResponse(
                success=False,
                imported_count=0,
                updated_count=0,
                errors=[
                    CsvImportRowError(
                        row_number=1,
                        column=", ".join(missing_cols),
                        message=f"Missing required column(s): {', '.join(missing_cols)}.",
                    )
                ],
            ),
            existing_guests,
        )

    if not rows:
        return (
            CsvImportResponse(
                success=False,
                imported_count=0,
                updated_count=0,
                errors=[CsvImportRowError(row_number=1, message="File contains no guest rows.")],
            ),
            existing_guests,
        )

    errors: list[CsvImportRowError] = []
    parsed_guests: list[Guest] = []
    seen_ids_in_file: dict[str, int] = {}

    for row_num, row in rows:
        gid = str(row.get("guest_id") or "").strip()
        name = str(row.get("name") or "").strip()

        if not gid:
            errors.append(
                CsvImportRowError(
                    row_number=row_num,
                    column="guest_id",
                    message="Missing required guest_id.",
                )
            )
        elif gid in seen_ids_in_file:
            errors.append(
                CsvImportRowError(
                    row_number=row_num,
                    column="guest_id",
                    guest_id=gid,
                    message=f"Duplicate guest_id '{gid}' (first seen on row {seen_ids_in_file[gid]}).",
                )
            )
        else:
            seen_ids_in_file[gid] = row_num

        if not name:
            errors.append(
                CsvImportRowError(
                    row_number=row_num,
                    column="name",
                    guest_id=gid,
                    message="Guest name cannot be empty.",
                )
            )

        grp_raw = row.get("group")
        if grp_raw is None or str(grp_raw).strip() == "":
            grp_raw = row.get("family_group") or row.get("friend_group")
        grp_name = str(grp_raw).strip() if grp_raw is not None and str(grp_raw).strip() else None

        prio_raw = row.get("group_priority")
        if prio_raw is None or str(prio_raw).strip() == "":
            prio_raw = row.get("family_priority") or row.get("friend_priority")
        grp_prio, grp_err = _parse_group_pref(prio_raw, grp_name is not None)
        if grp_err:
            errors.append(
                CsvImportRowError(
                    row_number=row_num, column="group_priority", guest_id=gid, message=grp_err
                )
            )

        rsvp, rsvp_err = _parse_rsvp(row.get("rsvp_status"))
        if rsvp_err:
            errors.append(
                CsvImportRowError(
                    row_number=row_num, column="rsvp_status", guest_id=gid, message=rsvp_err
                )
            )

        wc, wc_err = _parse_bool(row.get("wheelchair_required"), False)
        if wc_err:
            errors.append(
                CsvImportRowError(
                    row_number=row_num, column="wheelchair_required", guest_id=gid, message=wc_err
                )
            )

        df, df_err = _parse_bool(row.get("draught_free_required"), False)
        if df_err:
            errors.append(
                CsvImportRowError(
                    row_number=row_num, column="draught_free_required", guest_id=gid, message=df_err
                )
            )

        must_not = _parse_id_list(row.get("must_not_sit_with"))

        if gid in must_not:
            errors.append(
                CsvImportRowError(
                    row_number=row_num,
                    column="must_not_sit_with",
                    guest_id=gid,
                    message=f"Guest '{gid}' cannot reference themselves in must_not_sit_with.",
                )
            )

        email_raw = row.get("email")
        if email_raw is None or str(email_raw).strip() == "":
            email_raw = row.get("mail") or row.get("mail_id")
        email_val = str(email_raw).strip() if email_raw is not None and str(email_raw).strip() else None

        role_raw = row.get("role_note")
        role_note = str(role_raw).strip() if role_raw is not None and str(role_raw).strip() else None

        tok_raw = row.get("auth_token")
        auth_tok = str(tok_raw).strip() if tok_raw is not None and str(tok_raw).strip() else None

        if gid and name:
            parsed_guests.append(
                Guest(
                    guest_id=gid,
                    name=name,
                    email=email_val,
                    group=grp_name,
                    group_priority=grp_prio,
                    rsvp_status=rsvp,
                    wheelchair_required=wc,
                    draught_free_required=df,
                    must_not_sit_with=must_not,
                    role_note=role_note,
                    auth_token=auth_tok,
                )
            )

    # Cross-reference validation
    existing_map = {g.guest_id: g for g in existing_guests}
    valid_target_ids = set(seen_ids_in_file.keys())
    if mode == "merge":
        valid_target_ids |= set(existing_map.keys())

    for g in parsed_guests:
        row_num = seen_ids_in_file[g.guest_id]
        for target_id in g.must_not_sit_with:
            if target_id not in valid_target_ids:
                errors.append(
                    CsvImportRowError(
                        row_number=row_num,
                        column="must_not_sit_with",
                        guest_id=g.guest_id,
                        message=f"Unknown guest_id '{target_id}' in must_not_sit_with.",
                    )
                )

    if errors:
        return (
            CsvImportResponse(
                success=False,
                imported_count=0,
                updated_count=0,
                errors=errors,
            ),
            existing_guests,
        )

    if mode == "replace":
        return (
            CsvImportResponse(
                success=True,
                imported_count=len(parsed_guests),
                updated_count=0,
                errors=[],
            ),
            parsed_guests,
        )

    # Merge mode
    merged = dict(existing_map)
    new_count = 0
    upd_count = 0
    for g in parsed_guests:
        if g.guest_id in merged:
            upd_count += 1
        else:
            new_count += 1
        merged[g.guest_id] = g

    merged_list = sorted(merged.values(), key=lambda item: item.guest_id)
    return (
        CsvImportResponse(
            success=True,
            imported_count=new_count,
            updated_count=upd_count,
            errors=[],
        ),
        merged_list,
    )
