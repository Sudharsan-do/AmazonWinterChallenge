from __future__ import annotations

import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Optional, Protocol

from .delta_engine import (
    apply_state_delta,
    compute_state_delta,
    strip_derived_fields,
    summarize_changed_keys,
)
from .env_classifier import compute_venue_thermodynamics
from .models import (
    GuestPassRecord,
    StateDeltaEvent,
    StateHistorySummary,
    WeddingState,
)
from .token_registry import ensure_guest_tokens


DEFAULT_DB_PATH = Path(__file__).resolve().parents[2] / "data" / "shaadi_solver.db"


class StateStoreProtocol(Protocol):
    def load_state(
        self,
        default_factory: Optional[Callable[[], WeddingState]] = None,
        owner_sub: str = "local-user",
    ) -> WeddingState: ...

    def has_state(self, owner_sub: str = "local-user") -> bool: ...

    def save_state(
        self,
        state: WeddingState,
        action: str = "update",
        actor: str = "user",
        summary: str = "Updated wedding state",
        owner_sub: str = "local-user",
        reverted_version: Optional[int] = None,
    ) -> WeddingState: ...

    def list_history(
        self,
        limit: int = 50,
        owner_sub: str = "local-user",
    ) -> list[StateHistorySummary]: ...

    def get_event(
        self,
        version: int,
        owner_sub: str = "local-user",
    ) -> Optional[StateDeltaEvent]: ...

    def rollback_to_version(
        self,
        target_version: int,
        actor: str = "user",
        reason: str = "User requested rollback",
        owner_sub: str = "local-user",
    ) -> WeddingState: ...

    def list_passes(
        self,
        wedding_id: str,
    ) -> list[GuestPassRecord]: ...

    def get_pass(
        self,
        wedding_id: str,
        guest_id: str,
    ) -> Optional[GuestPassRecord]: ...

    def upsert_pass(
        self,
        record: GuestPassRecord,
    ) -> GuestPassRecord: ...

    def clear_history(self, owner_sub: str = "local-user") -> None: ...

    def clear_user_data(self, owner_sub: str = "local-user") -> int: ...

    def save_login_otp(
        self, email: str, code_hash: str, salt: str, expires_at_ts: int
    ) -> None: ...

    def get_login_otp(self, email: str) -> Optional[tuple[str, str, int]]: ...

    def delete_login_otp(self, email: str) -> None: ...


def _strip_legacy_companions_from_plan(plan_dict: Any) -> bool:
    """Remove obsolete companion/split-group fields from a serialized SeatingPlan."""
    if not isinstance(plan_dict, dict):
        return False
    changed = False
    for key in ("satisfied_preferences", "unsatisfied_preferences"):
        items = plan_dict.get(key)
        if isinstance(items, list):
            filtered = [
                item
                for item in items
                if not (isinstance(item, dict) and item.get("category") == "companion")
            ]
            for item in filtered:
                if isinstance(item, dict) and item.get("category") in ("family", "friend"):
                    item["category"] = "group"
                    changed = True
            if len(filtered) != len(items):
                plan_dict[key] = filtered
                changed = True
    metrics = plan_dict.get("metrics")
    if isinstance(metrics, dict):
        for legacy_key in (
            "companion_pairs_total",
            "companion_pairs_satisfied",
            "tier2_companion_pct",
        ):
            if legacy_key in metrics:
                metrics.pop(legacy_key, None)
                changed = True
        if "groups_total" not in metrics and (
            "family_groups_total" in metrics or "friend_groups_total" in metrics
        ):
            metrics["groups_total"] = int(metrics.pop("family_groups_total", 0)) + int(
                metrics.pop("friend_groups_total", 0)
            )
            metrics["groups_intact"] = int(metrics.pop("family_groups_intact", 0)) + int(
                metrics.pop("friend_groups_intact", 0)
            )
            changed = True
    summaries = plan_dict.get("table_summaries")
    if isinstance(summaries, list):
        for s in summaries:
            if isinstance(s, dict) and s.get("effective_env") == "cold":
                s["effective_env"] = "draught"
                changed = True
    return changed


def _migrate_legacy_state_dict(data: dict[str, Any]) -> bool:
    """Upgrade legacy companion / family-friend / prefers_warm fields in persisted JSON."""
    changed = False
    guests = data.get("guests")
    if isinstance(guests, list):
        for g in guests:
            if not isinstance(g, dict):
                continue
            for legacy_k in ("must_sit_with", "prefers_warm"):
                if legacy_k in g:
                    g.pop(legacy_k, None)
                    changed = True
            if "group" not in g and ("family_group" in g or "friend_group" in g):
                fam = g.pop("family_group", None)
                fr = g.pop("friend_group", None)
                fp = g.pop("family_priority", "normal")
                frp = g.pop("friend_priority", "normal")
                g["group"] = fam or fr
                g["group_priority"] = fp if fam else frp
                changed = True

    weights = data.get("solver_weights")
    if (
        isinstance(weights, dict)
        and "group_weight" not in weights
        and ("family_weight" in weights or "friend_weight" in weights)
    ):
        fw = weights.pop("family_weight", 10)
        frw = weights.pop("friend_weight", 7)
        weights["group_weight"] = max(int(fw), int(frw))
        changed = True

    if _strip_legacy_companions_from_plan(data.get("approved_plan")):
        changed = True
    draft = data.get("draft_proposal")
    if isinstance(draft, dict):
        if _strip_legacy_companions_from_plan(draft.get("proposed_plan")):
            changed = True
        diffs = draft.get("diffs")
        if isinstance(diffs, list):
            for d in diffs:
                if isinstance(d, dict) and "family_group" in d:
                    d["group"] = d.pop("family_group")
                    changed = True

    venue = data.get("venue")
    if isinstance(venue, dict):
        thresholds = venue.get("thresholds")
        if isinstance(thresholds, dict):
            old_c_dist = thresholds.pop("cold_distance", None)
            if old_c_dist is not None:
                thresholds["draught_distance"] = max(
                    float(thresholds.get("draught_distance", 0)), float(old_c_dist)
                )
                changed = True
            old_c_temp = thresholds.pop("cold_temp_c", None)
            if old_c_temp is not None:
                thresholds["draught_temp_c"] = max(
                    float(thresholds.get("draught_temp_c", 0)), float(old_c_temp)
                )
                changed = True
        tables = venue.get("tables")
        if isinstance(tables, list):
            for t in tables:
                if isinstance(t, dict) and t.get("env_override") == "cold":
                    t["env_override"] = "draught"
                    changed = True

    classified = data.get("classified_tables")
    if isinstance(classified, list):
        for t in classified:
            if isinstance(t, dict):
                for k in ("auto_env", "effective_env", "env_override"):
                    if t.get(k) == "cold":
                        t[k] = "draught"
                        changed = True
    return changed


class LocalPersistence:
    """SQLite-backed local storage retaining wedding state, delta-only event log, and QR passes."""

    def __init__(self, db_path: Optional[Path] = None) -> None:
        env_path = os.environ.get("SHAADI_DB_PATH")
        self.db_path = Path(env_path) if env_path else (db_path or DEFAULT_DB_PATH)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), timeout=10.0)
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        return conn

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS wedding_state (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    wedding_id TEXT NOT NULL,
                    is_demo INTEGER NOT NULL,
                    updated_at TEXT NOT NULL,
                    payload_json TEXT NOT NULL
                );
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS plan_history (
                    plan_id TEXT PRIMARY KEY,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    solve_status TEXT NOT NULL,
                    satisfaction_pct REAL NOT NULL,
                    payload_json TEXT NOT NULL
                );
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS state_events (
                    wedding_id TEXT NOT NULL,
                    version INTEGER NOT NULL,
                    parent_version INTEGER,
                    action TEXT NOT NULL,
                    actor TEXT NOT NULL,
                    summary TEXT NOT NULL,
                    forward_patch_json TEXT NOT NULL,
                    inverse_patch_json TEXT NOT NULL,
                    reverted_version INTEGER,
                    created_at TEXT NOT NULL,
                    PRIMARY KEY (wedding_id, version)
                );
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS guest_passes (
                    wedding_id TEXT NOT NULL,
                    guest_id TEXT NOT NULL,
                    pass_version INTEGER NOT NULL DEFAULT 1,
                    jti TEXT NOT NULL,
                    invite_status TEXT NOT NULL DEFAULT 'not_sent',
                    last_sent_at TEXT,
                    last_sent_to TEXT,
                    checked_in_at TEXT,
                    PRIMARY KEY (wedding_id, guest_id)
                );
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS auth_otps (
                    email TEXT PRIMARY KEY,
                    code_hash TEXT NOT NULL,
                    salt TEXT NOT NULL,
                    expires_at INTEGER NOT NULL,
                    created_at TEXT NOT NULL
                );
                """
            )
            conn.commit()

    def has_state(self, owner_sub: str = "local-user") -> bool:
        with self._connect() as conn:
            row = conn.execute("SELECT 1 FROM wedding_state WHERE id = 1").fetchone()
            return row is not None

    def load_state(
        self,
        default_factory: Optional[Callable[[], WeddingState]] = None,
        owner_sub: str = "local-user",
    ) -> WeddingState:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT payload_json FROM wedding_state WHERE id = 1"
            ).fetchone()
            if row is not None:
                raw_data = json.loads(row[0])
                migrated = _migrate_legacy_state_dict(raw_data)
                state = WeddingState.model_validate(raw_data)
                classified, thermal_field = compute_venue_thermodynamics(state.venue)
                state.classified_tables = classified
                state.thermal_field = thermal_field
                tokens_added = ensure_guest_tokens(state)
                # Backfill initial delta event if legacy DB had no event rows yet
                ev_row = conn.execute(
                    "SELECT 1 FROM state_events WHERE wedding_id = ? LIMIT 1",
                    (state.wedding_id,),
                ).fetchone()
                if migrated or tokens_added or ev_row is None:
                    self._record_initial_event_if_missing(conn, state)
                    if migrated or tokens_added:
                        conn.execute(
                            "UPDATE wedding_state SET payload_json = ? WHERE id = 1",
                            (state.model_dump_json(),),
                        )
                    conn.commit()
                return state

        if default_factory is None:
            raise RuntimeError(
                "No persisted wedding state found and no default_factory provided."
            )

        initial = default_factory()
        return self.save_state(
            initial,
            action="initial_seed",
            actor="system",
            summary="Initialized wedding workspace",
            owner_sub=owner_sub,
        )

    def _record_initial_event_if_missing(
        self, conn: sqlite3.Connection, state: WeddingState
    ) -> None:
        exists = conn.execute(
            "SELECT 1 FROM state_events WHERE wedding_id = ? AND version = ?",
            (state.wedding_id, state.version),
        ).fetchone()
        if exists is None:
            base_dict = strip_derived_fields(json.loads(state.model_dump_json()))
            fwd, inv = compute_state_delta({}, base_dict)
            conn.execute(
                """
                INSERT INTO state_events
                (wedding_id, version, parent_version, action, actor, summary,
                 forward_patch_json, inverse_patch_json, reverted_version, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    state.wedding_id,
                    state.version,
                    None,
                    "baseline",
                    "system",
                    f"Baseline state ({len(state.guests)} guests)",
                    json.dumps(fwd),
                    json.dumps(inv),
                    None,
                    state.updated_at,
                ),
            )

    def save_state(
        self,
        state: WeddingState,
        action: str = "update",
        actor: str = "user",
        summary: str = "Updated wedding state",
        owner_sub: str = "local-user",
        reverted_version: Optional[int] = None,
    ) -> WeddingState:
        now = datetime.now(timezone.utc).isoformat()
        state.updated_at = now
        if not state.owner_sub:
            state.owner_sub = owner_sub

        classified, thermal_field = compute_venue_thermodynamics(state.venue)
        state.classified_tables = classified
        state.thermal_field = thermal_field
        ensure_guest_tokens(state)

        with self._connect() as conn:
            prev_row = conn.execute(
                "SELECT wedding_id, payload_json FROM wedding_state WHERE id = 1"
            ).fetchone()

            prev_dict: dict[str, Any] = {}
            prev_version: Optional[int] = None
            if prev_row is not None and prev_row[0] == state.wedding_id:
                prev_dict = json.loads(prev_row[1])
                prev_version = int(prev_dict.get("version", 1))
                # Ensure baseline event exists before appending next version
                ev_exists = conn.execute(
                    "SELECT 1 FROM state_events WHERE wedding_id = ? LIMIT 1",
                    (state.wedding_id,),
                ).fetchone()
                if ev_exists is None:
                    prev_state_obj = WeddingState.model_validate(prev_dict)
                    self._record_initial_event_if_missing(conn, prev_state_obj)
                state.version = prev_version + 1
            else:
                # Fresh wedding workspace: start clean at version 1
                conn.execute(
                    "DELETE FROM state_events WHERE wedding_id = ?",
                    (state.wedding_id,),
                )
                state.version = 1
                prev_dict = {}
                prev_version = None

            payload = state.model_dump_json()
            new_dict = json.loads(payload)
            fwd_patch, inv_patch = compute_state_delta(prev_dict, new_dict)

            conn.execute(
                """
                INSERT INTO wedding_state (id, wedding_id, is_demo, updated_at, payload_json)
                VALUES (1, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    wedding_id = excluded.wedding_id,
                    is_demo = excluded.is_demo,
                    updated_at = excluded.updated_at,
                    payload_json = excluded.payload_json
                """,
                (state.wedding_id, 1 if state.is_demo else 0, state.updated_at, payload),
            )
            conn.execute(
                """
                INSERT INTO state_events
                (wedding_id, version, parent_version, action, actor, summary,
                 forward_patch_json, inverse_patch_json, reverted_version, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    state.wedding_id,
                    state.version,
                    prev_version,
                    action,
                    actor,
                    summary,
                    json.dumps(fwd_patch),
                    json.dumps(inv_patch),
                    reverted_version,
                    now,
                ),
            )
            if state.approved_plan is not None:
                conn.execute(
                    """
                    INSERT OR REPLACE INTO plan_history
                    (plan_id, status, created_at, solve_status, satisfaction_pct, payload_json)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        state.approved_plan.plan_id,
                        state.approved_plan.status,
                        state.approved_plan.created_at,
                        state.approved_plan.solve_status,
                        state.approved_plan.metrics.overall_satisfaction_pct,
                        state.approved_plan.model_dump_json(),
                    ),
                )
            conn.commit()
        return state

    def list_history(
        self,
        limit: int = 50,
        owner_sub: str = "local-user",
    ) -> list[StateHistorySummary]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT wedding_id FROM wedding_state WHERE id = 1"
            ).fetchone()
            if row is None:
                return []
            wedding_id = row[0]
            rows = conn.execute(
                """
                SELECT version, parent_version, action, actor, summary,
                       forward_patch_json, reverted_version, created_at
                FROM state_events
                WHERE wedding_id = ?
                ORDER BY version DESC
                LIMIT ?
                """,
                (wedding_id, limit),
            ).fetchall()
        out: list[StateHistorySummary] = []
        for ver, pver, action, actor, summary, fwd_json, rev_ver, created_at in rows:
            fwd = json.loads(fwd_json)
            out.append(
                StateHistorySummary(
                    version=int(ver),
                    parent_version=int(pver) if pver is not None else None,
                    action=action,
                    actor=actor,
                    summary=summary,
                    changed_keys=summarize_changed_keys(fwd),
                    reverted_version=int(rev_ver) if rev_ver is not None else None,
                    created_at=created_at,
                )
            )
        return out

    def get_event(
        self,
        version: int,
        owner_sub: str = "local-user",
    ) -> Optional[StateDeltaEvent]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT wedding_id FROM wedding_state WHERE id = 1"
            ).fetchone()
            if row is None:
                return None
            wedding_id = row[0]
            ev = conn.execute(
                """
                SELECT version, parent_version, action, actor, summary,
                       forward_patch_json, inverse_patch_json, reverted_version, created_at
                FROM state_events
                WHERE wedding_id = ? AND version = ?
                """,
                (wedding_id, version),
            ).fetchone()
            if ev is None:
                return None
            return StateDeltaEvent(
                version=int(ev[0]),
                parent_version=int(ev[1]) if ev[1] is not None else None,
                action=ev[2],
                actor=ev[3],
                summary=ev[4],
                forward_patch=json.loads(ev[5]),
                inverse_patch=json.loads(ev[6]),
                reverted_version=int(ev[7]) if ev[7] is not None else None,
                created_at=ev[8],
            )

    def rollback_to_version(
        self,
        target_version: int,
        actor: str = "user",
        reason: str = "User requested rollback",
        owner_sub: str = "local-user",
    ) -> WeddingState:
        current = self.load_state(owner_sub=owner_sub)
        if target_version == current.version:
            return current
        if target_version < 1 or target_version > current.version:
            raise ValueError(
                f"Cannot rollback to version {target_version}; current version is {current.version}."
            )

        with self._connect() as conn:
            events = conn.execute(
                """
                SELECT version, inverse_patch_json
                FROM state_events
                WHERE wedding_id = ? AND version > ? AND version <= ?
                ORDER BY version DESC
                """,
                (current.wedding_id, target_version, current.version),
            ).fetchall()

        expected_versions = list(range(current.version, target_version, -1))
        found_versions = [int(r[0]) for r in events]
        if found_versions != expected_versions:
            raise ValueError(
                f"Incomplete delta chain between v{current.version} and v{target_version}: found {found_versions}."
            )

        working = strip_derived_fields(json.loads(current.model_dump_json()))
        for _, inv_json in events:
            inv_patch = json.loads(inv_json)
            working = apply_state_delta(working, inv_patch)

        # Recompute derived thermodynamic fields & validate restored model at exact target_version
        classified, thermal_field = compute_venue_thermodynamics(
            WeddingState.model_validate(
                {**working, "classified_tables": [], "thermal_field": None, "version": target_version}
            ).venue
        )
        restored = WeddingState.model_validate(
            {
                **working,
                "classified_tables": classified,
                "thermal_field": thermal_field,
                "version": target_version,
                "updated_at": datetime.now(timezone.utc).isoformat(),
            }
        )
        payload = restored.model_dump_json()

        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO wedding_state (id, wedding_id, is_demo, updated_at, payload_json)
                VALUES (1, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    wedding_id = excluded.wedding_id,
                    is_demo = excluded.is_demo,
                    updated_at = excluded.updated_at,
                    payload_json = excluded.payload_json
                """,
                (restored.wedding_id, 1 if restored.is_demo else 0, restored.updated_at, payload),
            )
            conn.execute(
                "DELETE FROM state_events WHERE wedding_id = ? AND version > ?",
                (restored.wedding_id, target_version),
            )

        return restored

    def list_passes(self, wedding_id: str) -> list[GuestPassRecord]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT guest_id, wedding_id, pass_version, jti, invite_status,
                       last_sent_at, last_sent_to, checked_in_at
                FROM guest_passes
                WHERE wedding_id = ?
                ORDER BY guest_id ASC
                """,
                (wedding_id,),
            ).fetchall()
        return [
            GuestPassRecord(
                guest_id=r[0],
                wedding_id=r[1],
                pass_version=int(r[2]),
                jti=r[3],
                invite_status=r[4],
                last_sent_at=r[5],
                last_sent_to=r[6],
                checked_in_at=r[7],
            )
            for r in rows
        ]

    def get_pass(self, wedding_id: str, guest_id: str) -> Optional[GuestPassRecord]:
        with self._connect() as conn:
            r = conn.execute(
                """
                SELECT guest_id, wedding_id, pass_version, jti, invite_status,
                       last_sent_at, last_sent_to, checked_in_at
                FROM guest_passes
                WHERE wedding_id = ? AND guest_id = ?
                """,
                (wedding_id, guest_id),
            ).fetchone()
        if r is None:
            return None
        return GuestPassRecord(
            guest_id=r[0],
            wedding_id=r[1],
            pass_version=int(r[2]),
            jti=r[3],
            invite_status=r[4],
            last_sent_at=r[5],
            last_sent_to=r[6],
            checked_in_at=r[7],
        )

    def upsert_pass(self, record: GuestPassRecord) -> GuestPassRecord:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO guest_passes
                (wedding_id, guest_id, pass_version, jti, invite_status,
                 last_sent_at, last_sent_to, checked_in_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(wedding_id, guest_id) DO UPDATE SET
                    pass_version = excluded.pass_version,
                    jti = excluded.jti,
                    invite_status = excluded.invite_status,
                    last_sent_at = excluded.last_sent_at,
                    last_sent_to = excluded.last_sent_to,
                    checked_in_at = excluded.checked_in_at
                """,
                (
                    record.wedding_id,
                    record.guest_id,
                    record.pass_version,
                    record.jti,
                    record.invite_status,
                    record.last_sent_at,
                    record.last_sent_to,
                    record.checked_in_at,
                ),
            )
            conn.commit()
        return record

    def clear_history(self, owner_sub: str = "local-user") -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM plan_history")
            conn.execute("DELETE FROM state_events")
            conn.commit()

    def clear_user_data(self, owner_sub: str = "local-user") -> int:
        """Delete all persisted workspace, history, events, and pass records for the user."""
        deleted = 0
        with self._connect() as conn:
            for table_sql in (
                "DELETE FROM guest_passes",
                "DELETE FROM state_events",
                "DELETE FROM plan_history",
                "DELETE FROM wedding_state",
            ):
                cur = conn.execute(table_sql)
                deleted += max(0, cur.rowcount or 0)
            conn.commit()
        return deleted

    def save_login_otp(
        self, email: str, code_hash: str, salt: str, expires_at_ts: int
    ) -> None:
        now = datetime.now(timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO auth_otps (email, code_hash, salt, expires_at, created_at)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(email) DO UPDATE SET
                    code_hash = excluded.code_hash,
                    salt = excluded.salt,
                    expires_at = excluded.expires_at,
                    created_at = excluded.created_at
                """,
                (email, code_hash, salt, expires_at_ts, now),
            )
            conn.commit()

    def get_login_otp(self, email: str) -> Optional[tuple[str, str, int]]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT code_hash, salt, expires_at FROM auth_otps WHERE email = ?",
                (email,),
            ).fetchone()
        if row is None:
            return None
        return str(row[0]), str(row[1]), int(row[2])

    def delete_login_otp(self, email: str) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM auth_otps WHERE email = ?", (email,))
            conn.commit()


def get_persistence() -> StateStoreProtocol:
    """Return DynamoPersistence when SHAADI_DDB_TABLE is configured, else LocalPersistence."""
    table_name = os.environ.get("SHAADI_DDB_TABLE", "").strip()
    if table_name:
        from .dynamo_persistence import DynamoPersistence

        return DynamoPersistence(table_name=table_name)
    return LocalPersistence()
