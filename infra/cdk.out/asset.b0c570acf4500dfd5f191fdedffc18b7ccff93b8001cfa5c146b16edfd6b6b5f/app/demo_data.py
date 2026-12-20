from __future__ import annotations

import random
from datetime import datetime, timezone

from .env_classifier import compute_venue_thermodynamics
from .models import (
    EnvThresholds,
    Guest,
    HeatSource,
    Opening,
    SolverWeights,
    TableConfig,
    VenueConfig,
    WeddingState,
)
from .solver import solve_seating
from .token_registry import generate_guest_auth_token


def build_demo_venue() -> VenueConfig:
    """Create a spacious 56x44 Indian winter wedding hall with 64 round tables (7 seats each = 448 seats)."""
    openings = [
        Opening(
            opening_id="OP-ENT-1",
            label="Main South Entrance",
            kind="entrance",
            wall="south",
            offset=23.5,
            length=9.0,
        ),
        Opening(
            opening_id="OP-WIN-N1",
            label="North West Glass Window",
            kind="window",
            wall="north",
            offset=2.5,
            length=12.0,
        ),
        Opening(
            opening_id="OP-WIN-N2",
            label="North East Glass Window",
            kind="window",
            wall="north",
            offset=41.5,
            length=12.0,
        ),
        Opening(
            opening_id="OP-WIN-W1",
            label="West Upper Veranda Window",
            kind="window",
            wall="west",
            offset=3.0,
            length=10.5,
        ),
        Opening(
            opening_id="OP-WIN-W2",
            label="West Lower Veranda Window",
            kind="window",
            wall="west",
            offset=26.5,
            length=10.5,
        ),
        Opening(
            opening_id="OP-WIN-E1",
            label="East Upper Veranda Window",
            kind="window",
            wall="east",
            offset=3.0,
            length=10.5,
        ),
        Opening(
            opening_id="OP-WIN-E2",
            label="East Lower Veranda Window",
            kind="window",
            wall="east",
            offset=26.5,
            length=10.5,
        ),
        Opening(
            opening_id="OP-WIN-S1",
            label="South West Courtyard Window",
            kind="window",
            wall="south",
            offset=6.0,
            length=10.5,
        ),
        Opening(
            opening_id="OP-WIN-S2",
            label="South East Courtyard Window",
            kind="window",
            wall="south",
            offset=39.5,
            length=10.5,
        ),
    ]

    heaters = [
        HeatSource(heater_id="H-NW", label="Mandap West Hearth", x=19.6, y=3.0, power=5.5),
        HeatSource(heater_id="H-NE", label="Mandap East Hearth", x=36.4, y=3.0, power=5.5),
        HeatSource(heater_id="H-W", label="West Banquet Brazier", x=4.0, y=18.3, power=4.2),
        HeatSource(heater_id="H-E", label="East Banquet Brazier", x=52.0, y=18.3, power=4.2),
    ]

    # 64 round tables in an 8x8 estate grid (7 seats each = 448 seat units across wide aisles & central carpet)
    xs = [3.2, 9.8, 16.6, 23.4, 32.6, 39.4, 46.2, 52.8]
    ys = [3.2, 8.6, 14.0, 19.4, 24.6, 30.0, 35.4, 40.8]

    tables: list[TableConfig] = []
    idx = 0
    for r, y in enumerate(ys):
        for c, x in enumerate(xs):
            idx += 1
            # 16 accessible interior/mid tables (2 wheelchair slots each = 32 accessible seats)
            is_accessible = (2 <= r <= 5) and (c in (1, 2, 5, 6))
            acc = 2 if is_accessible else 0
            label = None
            if r == 1 and c in (3, 4):
                label = "Mandap Honor"
            elif r == 2 and c in (2, 5):
                label = "Royal Wing"

            tables.append(
                TableConfig(
                    table_id=f"T-{idx:02d}",
                    table_number=idx,
                    name=label,
                    x=x,
                    y=y,
                    capacity=7,
                    accessible_seats=acc,
                )
            )

    return VenueConfig(
        width=56.0,
        height=44.0,
        table_radius=1.0,
        mandap_wall="north",
        thresholds=EnvThresholds(
            draught_distance=7.8,
            base_indoor_temp_c=21.5,
            ambient_outside_temp_c=4.0,
            draught_temp_c=19.2,
        ),
        openings=openings,
        heaters=heaters,
        tables=tables,
    )


def build_demo_guests() -> list[Guest]:
    """
    Deterministic 400-guest synthetic winter wedding dataset:
    - 391 confirmed + 5 pending (Kapoor Family incl. 1 WC = 6 seat units) + 4 declined = 400 total.
    - All family groups strictly between 2 and 5 members (average ~3.8).
    - All friend groups strictly between 2 and 8 members.
    - Includes wheelchair users, draught-free elders, and separated Uncle A / Uncle B.
    """
    rng = random.Random(20261212)

    male_first = [
        "Aarav", "Vivaan", "Aditya", "Rohan", "Kabir", "Arjun", "Siddharth", "Karan",
        "Vikram", "Nikhil", "Rajesh", "Suresh", "Ramesh", "Mahesh", "Harish", "Deepak",
        "Prashant", "Manish", "Gaurav", "Sameer", "Tarun", "Varun", "Kunal", "Ankur",
        "Devansh", "Ishaan", "Pranav", "Samarth", "Raghav", "Abhinav", "Kartik", "Yash",
        "Mohan", "Gopal", "Ashok", "Vinod", "Sanjay", "Dinesh", "Mukesh", "Nitin",
        "Pankaj", "Alok", "Anil", "Sunil", "Rakesh", "Satish", "Umesh", "Hemant",
    ]
    female_first = [
        "Ananya", "Diya", "Sanya", "Meera", "Priya", "Neha", "Pooja", "Kavita",
        "Sunita", "Vandana", "Shalini", "Ritu", "Nidhi", "Kiran", "Swati", "Archana",
        "Aishwarya", "Isha", "Aditi", "Shruti", "Radhika", "Tanvi", "Riya", "Nandini",
        "Kamla", "Shanti", "Savita", "Padma", "Usha", "Rekha", "Lata", "Geeta",
        "Bhavna", "Seema", "Alka", "Aarti", "Deepa", "Poonam", "Suman", "Jyoti",
        "Chitra", "Pallavi", "Madhu", "Kalyani", "Rohini", "Sneha", "Mona", "Kajal",
    ]
    middle_initials = ["", " Kumar", " Singh", " Devi", " Prasad", " Chandra"]

    guests: list[Guest] = []
    gid_counter = 1
    used_names: set[str] = set()

    def next_gid() -> str:
        nonlocal gid_counter
        gid = f"G-{gid_counter:03d}"
        gid_counter += 1
        return gid

    # 1. Core Featured Families (Sharma: 5 confirmed + Verma: 5 confirmed = 10 confirmed)
    g_dada_sharma = next_gid()    # G-001 (draught-free Grandfather)
    g_dadi_sharma = next_gid()    # G-002 (WC Grandmother)
    g_father_sharma = next_gid()  # G-003
    g_bride_sharma = next_gid()   # G-004
    g_uncle_a = next_gid()        # G-005 (Separated from Uncle B G-010)

    g_dada_verma = next_gid()     # G-006
    g_dadi_verma = next_gid()     # G-007 (WC)
    g_father_verma = next_gid()   # G-008
    g_groom_verma = next_gid()    # G-009
    g_uncle_b = next_gid()        # G-010 (Separated from Uncle A G-005)

    featured = [
        # Sharma Family (5 members)
        Guest(
            guest_id=g_dada_sharma, name="Harishankar Sharma", group="Sharma Family",
            group_priority="strong", rsvp_status="confirmed",
            draught_free_required=True,
            role_note="Bride's Grandfather",
        ),
        Guest(
            guest_id=g_dadi_sharma, name="Kamla Devi Sharma", group="Sharma Family",
            group_priority="strong", rsvp_status="confirmed", wheelchair_required=True,
            draught_free_required=True,
            role_note="Bride's Grandmother",
        ),
        Guest(
            guest_id=g_father_sharma, name="Rajendra Sharma", group="Sharma Family",
            group_priority="strong", rsvp_status="confirmed",
            role_note="Father of the Bride",
        ),
        Guest(
            guest_id=g_bride_sharma, name="Ananya Sharma", group="Sharma Family",
            group_priority="strong", rsvp_status="confirmed",
            role_note="Bride",
        ),
        Guest(
            guest_id=g_uncle_a, name="Suresh Sharma", group="Sharma Family",
            group_priority="normal", rsvp_status="confirmed",
            must_not_sit_with=[g_uncle_b], role_note="Uncle A (Must separate from Uncle B)",
        ),
        # Verma Family (5 members)
        Guest(
            guest_id=g_dada_verma, name="Mahendra Verma", group="Verma Family",
            group_priority="strong", rsvp_status="confirmed", draught_free_required=True,
            role_note="Groom's Grandfather",
        ),
        Guest(
            guest_id=g_dadi_verma, name="Shanti Devi Verma", group="Verma Family",
            group_priority="strong", rsvp_status="confirmed", wheelchair_required=True,
            draught_free_required=True, role_note="Groom's Grandmother",
        ),
        Guest(
            guest_id=g_father_verma, name="Alok Verma", group="Verma Family",
            group_priority="strong", rsvp_status="confirmed",
            role_note="Father of the Groom",
        ),
        Guest(
            guest_id=g_groom_verma, name="Kabir Verma", group="Verma Family",
            group_priority="strong", rsvp_status="confirmed",
            role_note="Groom",
        ),
        Guest(
            guest_id=g_uncle_b, name="Ramesh Verma", group="Verma Family",
            group_priority="normal", rsvp_status="confirmed",
            must_not_sit_with=[g_uncle_a], role_note="Uncle B (Must separate from Uncle A)",
        ),
    ]
    for g in featured:
        used_names.add(g.name)
    guests.extend(featured)

    def pick_unique_name(surname: str, idx: int) -> str:
        pool = female_first if idx % 2 == 1 else male_first
        for attempt in range(30):
            first = rng.choice(pool)
            mid = middle_initials[(idx + attempt) % len(middle_initials)] if attempt > 4 else ""
            candidate = f"{first}{mid} {surname}"
            if candidate not in used_names:
                used_names.add(candidate)
                return candidate
        fallback = f"{rng.choice(pool)} {surname} ({len(used_names) + 1})"
        used_names.add(fallback)
        return fallback

    # 2. Additional Diverse Family Groups (79 families of 2..5 members totaling 302 confirmed -> 312 confirmed)
    # Contains 8 wheelchair users across families -> 10 confirmed wheelchair users total (+1 pending = 11)
    family_surnames = [
        "Malhotra", "Mehta", "Agarwal", "Gupta", "Khanna", "Bhatia", "Bansal", "Mittal",
        "Joshi", "Kulkarni", "Deshmukh", "Nair", "Iyer", "Chatterjee", "Banerjee", "Mukherjee",
        "Patel", "Shah", "Chopra", "Tandon", "Saxena", "Srivastava", "Tripathi", "Mishra",
        "Pandey", "Tiwari", "Rao", "Reddy", "Menon", "Pillai", "Chauhan", "Rathore",
        "Sinha", "Prasad", "Bose", "Dutta", "Gill", "Sandhu", "Grewal", "Bedi",
        "Sethi", "Ahluwalia", "Chawla", "Khurana", "Sood", "Nanda", "Bajaj", "Mahajan",
        "Singhal", "Garg", "Jindal", "Khandelwal", "Lohia", "Poddar", "Ruia", "Goenka",
        "Birla", "Kothari", "Doshi", "Parekh", "Zaveri", "Modi", "Parikh", "Thakkar",
        "Desai", "Kamat", "Hegde", "Shenoy", "Pai", "Nayak", "Shukla", "Dwivedi",
        "Chaturvedi", "Dubey", "Pathak", "Kulkarni-East", "Patel-West", "Gupta-North", "Mehta-South",
    ]
    family_sizes = ([5, 4, 3, 2, 5, 4, 3, 4, 5, 3, 4, 4] * 6) + [5, 4, 4, 4, 4, 3, 2]
    assert len(family_surnames) == len(family_sizes) == 79
    assert sum(family_sizes) == 302
    assert all(2 <= sz <= 5 for sz in family_sizes)

    wc_family_indices = {2, 6, 11, 17, 24, 32, 41, 53}
    elder_family_indices = set(range(0, 79, 3))

    for fam_idx, (surname, fsize) in enumerate(zip(family_surnames, family_sizes)):
        clean_surname = surname.split("-")[0]
        fam_label = f"{surname} Family"
        fam_prio = "strong" if fam_idx % 2 == 0 else "normal"

        fam_gids: list[str] = []
        for _ in range(fsize):
            fam_gids.append(next_gid())

        for i, gid in enumerate(fam_gids):
            is_wc = (fam_idx in wc_family_indices) and (i == 0)
            is_elder = (fam_idx in elder_family_indices) and (i == 0)
            draught_free = is_elder or is_wc or (i == 1 and rng.random() < 0.20)

            guests.append(
                Guest(
                    guest_id=gid,
                    name=pick_unique_name(clean_surname, i),
                    group=fam_label,
                    group_priority=fam_prio,
                    rsvp_status="confirmed",
                    wheelchair_required=is_wc,
                    draught_free_required=draught_free,
                    role_note=(
                        "Wheelchair Accessible" if is_wc
                        else ("Elder Guest" if is_elder else "Family Member")
                    ),
                )
            )

    # 3. Friend Social Groups (15 groups of 2..8 members totaling 79 confirmed -> 391 confirmed total)
    friend_specs = [
        ("College Hostel Gang", 8, "strong"),
        ("Work Engineering Squad", 7, "normal"),
        ("Delhi School Reunion", 6, "strong"),
        ("Mumbai Design Circle", 5, "normal"),
        ("Dance Sangeet Crew", 4, "strong"),
        ("jaipur Book Club", 3, "normal"),
        ("Mountain Trek Buddies", 2, "normal"),
        ("Tennis Club Doubles", 7, "normal"),
        ("Graduate Lab Cohort", 6, "strong"),
        ("Music Jam Collective", 5, "normal"),
        ("Childhood Colony Friends", 8, "strong"),
        ("Photography Guild", 6, "normal"),
        ("Startup Founders Circle", 5, "normal"),
        ("Culinary Tasting Group", 4, "normal"),
        ("Cricket Weekend XI", 3, "normal"),
    ]
    assert sum(sz for _, sz, _ in friend_specs) == 79
    assert all(2 <= sz <= 8 for _, sz, _ in friend_specs)

    surnames_pool = ["Sarin", "Sen", "Rastogi", "Bhardwaj", "Goel", "Arora", "Suri", "Bhargava"]
    for grp_idx, (grp_name, grp_size, fprio) in enumerate(friend_specs):
        clean_grp = grp_name[:1].upper() + grp_name[1:]
        for i in range(grp_size):
            gid = next_gid()
            sname = surnames_pool[(grp_idx + i) % len(surnames_pool)]
            guests.append(
                Guest(
                    guest_id=gid,
                    name=pick_unique_name(sname, i + grp_idx),
                    group=clean_grp,
                    group_priority=fprio,
                    rsvp_status="confirmed",
                    role_note=clean_grp,
                )
            )

    # Convert two late-replying groups (Srivastava Family=3, Culinary Tasting Group=4) to pending with draught-free guests
    # so the demo starts with 12 diverse pending late-comers (8 draught-free) and 384 confirmed guests.
    pending_extra_groups = {"Srivastava Family", "Culinary Tasting Group"}
    for idx, g in enumerate(guests):
        if g.group in pending_extra_groups and g.rsvp_status == "confirmed":
            g.rsvp_status = "pending"
            if idx % 2 == 0:
                g.draught_free_required = True
            g.role_note = "Late RSVP (Pending)"

    # 4. Pending Late RSVP Family (5 guests: Kapoor Family including 1 wheelchair + 4 draught-free)
    for i in range(5):
        gid = next_gid()
        is_wc = i == 0
        is_df = i < 4
        guests.append(
            Guest(
                guest_id=gid,
                name=pick_unique_name("Kapoor", i),
                group="Kapoor Family",
                group_priority="strong",
                rsvp_status="pending",
                wheelchair_required=is_wc,
                draught_free_required=is_df,
                role_note="Late RSVP Family (Pending)",
            )
        )

    # 5. Declined guests (4 guests in 2 couple families of size 2 -> 400 total)
    for fam_s in ("Kohli", "Oberoi"):
        for i in range(2):
            gid = next_gid()
            guests.append(
                Guest(
                    guest_id=gid,
                    name=pick_unique_name(fam_s, i),
                    group=f"{fam_s} Family",
                    rsvp_status="declined",
                    role_note="Regrets (Declined)",
                )
            )

    assert len(guests) == 400, f"Expected 400 demo guests, got {len(guests)}"

    # Populate synthetic email addresses deterministically without disturbing demographic RNG
    mail_rng = random.Random(20261213)
    mail_domains = ("shaadi-mail.example", "winter-rsvp.example", "guest-invite.example")
    for g in guests:
        clean_parts = [p for p in "".join(ch if ch.isalnum() else " " for ch in g.name.lower()).split() if p]
        slug = ".".join(clean_parts) or g.guest_id.lower()
        tag = g.guest_id.lower().replace("-", "")
        g.email = f"{slug}.{tag}@{mail_rng.choice(mail_domains)}"

    # Assign the organizer/verified guest entry for live entry & QR verification testing
    target_guest = next(
        (
            g
            for g in guests
            if g.rsvp_status == "confirmed"
            and not g.wheelchair_required
            and not g.draught_free_required
            and not g.must_not_sit_with
            and g.guest_id not in {f"G-{i:03d}" for i in range(1, 11)}
        ),
        None,
    )
    if target_guest is not None:
        target_guest.name = "Sudhar Raj"
        target_guest.email = "sudharraj2205@gmail.com"
        target_guest.role_note = "Verified Organizer / Guest Entry"

    for g in guests:
        g.auth_token = generate_guest_auth_token("demo-sharma-verma-2026", g.guest_id)

    return guests


def build_demo_state(solve_initial_plan: bool = True) -> WeddingState:
    """Build the complete deterministic 64-table (7 seats), 400-guest Indian winter wedding reception."""
    venue = build_demo_venue()
    classified, thermal_field = compute_venue_thermodynamics(venue)
    guests = build_demo_guests()
    weights = SolverWeights()
    now = datetime.now(timezone.utc).isoformat()

    approved_plan = None
    if solve_initial_plan:
        approved_plan = solve_seating(
            guests=guests,
            classified_tables=classified,
            weights=weights,
            previous_assignments=None,
            status="approved",
        )

    return WeddingState(
        wedding_id="demo-sharma-verma-2026",
        wedding_name="Ananya & Kabir — Winter Reception",
        couple_names="Ananya Sharma & Kabir Verma",
        event_date="2026-12-12",
        is_demo=True,
        updated_at=now,
        venue=venue,
        classified_tables=classified,
        thermal_field=thermal_field,
        guests=guests,
        approved_plan=approved_plan,
        draft_proposal=None,
        solver_weights=weights,
    )
