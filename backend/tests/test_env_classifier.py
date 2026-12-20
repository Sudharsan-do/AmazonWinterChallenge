from __future__ import annotations

from app.env_classifier import classify_venue_tables
from app.models import EnvThresholds, Opening, TableConfig, VenueConfig


def test_proximity_classification_zones():
    venue = VenueConfig(
        width=20.0,
        height=16.0,
        table_radius=0.7,
        thresholds=EnvThresholds(draught_distance=3.0, draught_temp_c=19.2),
        openings=[
            Opening(
                opening_id="OP-N",
                label="North Window",
                kind="window",
                wall="north",
                offset=5.0,
                length=6.0,
            ),
        ],
        tables=[
            TableConfig(table_id="T1", table_number=1, x=8.0, y=1.5, capacity=10),  # edge dist 0.8 -> draught
            TableConfig(table_id="T2", table_number=2, x=8.0, y=3.5, capacity=10),  # edge dist 2.8 <= 19.2C -> draught
            TableConfig(table_id="T3", table_number=3, x=8.0, y=8.0, capacity=10),  # edge dist 7.3 -> warm
            TableConfig(table_id="T4", table_number=4, x=8.0, y=1.5, capacity=10, env_override="warm"),
        ],
    )
    classified = classify_venue_tables(venue)
    by_id = {t.table_id: t for t in classified}

    assert by_id["T1"].auto_env == "draught"
    assert by_id["T1"].effective_env == "draught"
    assert by_id["T1"].nearest_opening_distance == 0.8

    assert by_id["T2"].auto_env == "draught"
    assert by_id["T2"].effective_env == "draught"

    assert by_id["T3"].auto_env == "warm"
    assert by_id["T3"].effective_env == "warm"

    assert by_id["T4"].auto_env == "draught"
    assert by_id["T4"].effective_env == "warm"


def test_closest_opening_and_custom_thresholds():
    venue = VenueConfig(
        width=20.0,
        height=16.0,
        table_radius=0.7,
        thresholds=EnvThresholds(draught_distance=4.5),
        openings=[
            Opening(opening_id="OP-1", label="North Door", kind="entrance", wall="north", offset=2.0, length=4.0),
            Opening(opening_id="OP-2", label="East Window", kind="window", wall="east", offset=4.0, length=4.0),
        ],
        tables=[
            TableConfig(table_id="T1", table_number=1, x=17.8, y=6.0, capacity=10),  # edge dist to East = 1.5
        ],
    )
    classified = classify_venue_tables(venue)
    assert classified[0].nearest_opening_id == "OP-2"
    assert classified[0].auto_env == "draught"


def test_no_openings_defaults_to_warm():
    venue = VenueConfig(
        width=16.0,
        height=12.0,
        openings=[],
        tables=[TableConfig(table_id="T1", table_number=1, x=2.0, y=2.0, capacity=8)],
    )
    classified = classify_venue_tables(venue)
    assert classified[0].auto_env == "warm"
    assert classified[0].nearest_opening_distance is None
