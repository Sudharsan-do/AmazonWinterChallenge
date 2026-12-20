from __future__ import annotations

import io
import openpyxl

from app.csv_io import (
    export_guests_csv,
    generate_csv_template,
    parse_and_validate_guests_file,
)
from app.models import Guest


def test_template_roundtrip_is_valid():
    csv_text = generate_csv_template()
    resp, parsed = parse_and_validate_guests_file(
        filename="template.csv",
        content=csv_text.encode("utf-8"),
        existing_guests=[],
        mode="replace",
    )
    assert resp.success is True
    assert resp.errors == []
    assert resp.imported_count == len(parsed)
    assert len(parsed) >= 6


def test_invalid_rows_are_rejected_and_reported():
    bad_csv = "\n".join([
        "guest_id,name,group,group_priority,rsvp_status,wheelchair_required,draught_free_required,must_not_sit_with",
        "G-1,Aarav,Sharma,normal,confirmed,false,false,G-999",
        "G-1,Duplicate ID,Sharma,badprio,maybe,invalid_bool,false,",
        ",Missing ID,Sharma,normal,confirmed,false,false,",
    ])
    resp, result_guests = parse_and_validate_guests_file(
        filename="bad.csv",
        content=bad_csv.encode("utf-8"),
        existing_guests=[Guest(guest_id="KEEP", name="Existing")],
        mode="replace",
    )
    assert resp.success is False
    assert len(resp.errors) >= 5
    # Must NOT silently discard existing guests when validation fails
    assert [g.guest_id for g in result_guests] == ["KEEP"]


def test_excel_import_and_csv_export():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append([
        "guest_id", "name", "group", "group_priority", "rsvp_status",
        "wheelchair_required", "draught_free_required", "must_not_sit_with"
    ])
    ws.append(["E-1", "Dada Ji", "Kapoor Family", "strong", "confirmed", False, True, "E-2, E-3"])
    ws.append(["E-2", "Dadi Ji", "Kapoor Family", "strong", "confirmed", True, True, "E-1"])
    ws.append(["E-3", "Uncle B", "Verma Family", "normal", "confirmed", False, False, "E-1"])

    buf = io.BytesIO()
    wb.save(buf)

    resp, guests = parse_and_validate_guests_file(
        filename="guests.xlsx",
        content=buf.getvalue(),
        existing_guests=[],
        mode="replace",
    )
    assert resp.success is True
    assert len(guests) == 3
    assert guests[1].wheelchair_required is True
    assert guests[0].group_priority == "strong"
    assert guests[0].must_not_sit_with == ["E-2", "E-3"]

    exported = export_guests_csv(guests)
    assert "Dada Ji" in exported
    assert "E-1" in exported
    assert '"E-2,E-3"' in exported or "E-2,E-3" in exported
