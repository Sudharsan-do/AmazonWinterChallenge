from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from typing import Any, Callable, Optional

import boto3
from boto3.dynamodb.conditions import Key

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


class DynamoPersistence:
    """
    Amazon DynamoDB single-table store implementing:
    - Materialized current state (`STATE#CURRENT`) minus recomputable derived fields
    - Immutable delta-only event log (`EVENT#<version:08d>`) via TransactWriteItems
    - Periodic checkpoints (`CHECKPOINT#<version:08d>`) every 50 versions
    - Authorization-only QR pass records (`PASS#<wedding_id>` / `GUEST#<guest_id>`)
    """

    CHECKPOINT_INTERVAL = 50

    def __init__(
        self,
        table_name: Optional[str] = None,
        region_name: Optional[str] = None,
    ) -> None:
        self.table_name = table_name or os.environ["SHAADI_DDB_TABLE"]
        self.region = region_name or os.environ.get("AWS_REGION") or os.environ.get("AWS_DEFAULT_REGION")
        self._ddb = boto3.resource("dynamodb", region_name=self.region)
        self._client = boto3.client("dynamodb", region_name=self.region)
        self._table = self._ddb.Table(self.table_name)

    @staticmethod
    def _wedding_pk(owner_sub: str, wedding_id: str) -> str:
        return f"TENANT#{owner_sub}#WEDDING#{wedding_id}"

    @staticmethod
    def _user_pk(owner_sub: str) -> str:
        return f"USER#{owner_sub}"

    @staticmethod
    def _pass_pk(wedding_id: str) -> str:
        return f"PASS#{wedding_id}"

    def _get_active_wedding_id(self, owner_sub: str) -> Optional[str]:
        resp = self._table.get_item(
            Key={"PK": self._user_pk(owner_sub), "SK": "ACTIVE_WEDDING"}
        )
        item = resp.get("Item")
        return item.get("wedding_id") if item else None

    def has_state(self, owner_sub: str = "local-user") -> bool:
        return self._get_active_wedding_id(owner_sub) is not None

    def load_state(
        self,
        default_factory: Optional[Callable[[], WeddingState]] = None,
        owner_sub: str = "local-user",
    ) -> WeddingState:
        wedding_id = self._get_active_wedding_id(owner_sub)
        if wedding_id:
            resp = self._table.get_item(
                Key={"PK": self._wedding_pk(owner_sub, wedding_id), "SK": "STATE#CURRENT"}
            )
            item = resp.get("Item")
            if item and "payload_json" in item:
                from .persistence import _migrate_legacy_state_dict

                raw = json.loads(item["payload_json"])
                raw.setdefault("classified_tables", [])
                raw.setdefault("thermal_field", None)
                _migrate_legacy_state_dict(raw)
                state = WeddingState.model_validate(raw)
                classified, thermal_field = compute_venue_thermodynamics(state.venue)
                state.classified_tables = classified
                state.thermal_field = thermal_field
                ensure_guest_tokens(state)
                return state

        if default_factory is None:
            raise RuntimeError(
                f"No persisted wedding state found for user '{owner_sub}'."
            )
        initial = default_factory()
        initial.owner_sub = owner_sub
        return self.save_state(
            initial,
            action="initial_seed",
            actor="system",
            summary="Initialized wedding workspace",
            owner_sub=owner_sub,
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
        state.owner_sub = owner_sub

        classified, thermal_field = compute_venue_thermodynamics(state.venue)
        state.classified_tables = classified
        state.thermal_field = thermal_field
        ensure_guest_tokens(state)

        pk = self._wedding_pk(owner_sub, state.wedding_id)
        existing_resp = self._table.get_item(Key={"PK": pk, "SK": "STATE#CURRENT"})
        existing_item = existing_resp.get("Item")

        prev_dict: dict[str, Any] = {}
        prev_version: Optional[int] = None
        if existing_item and "payload_json" in existing_item:
            prev_dict = json.loads(existing_item["payload_json"])
            prev_version = int(existing_item.get("version", prev_dict.get("version", 1)))
            state.version = prev_version + 1
        else:
            state.version = 1

        # Store only compact non-derived state in DynamoDB (well under 400KB item limit)
        compact_dict = strip_derived_fields(json.loads(state.model_dump_json()))
        compact_json = json.dumps(compact_dict)
        fwd_patch, inv_patch = compute_state_delta(prev_dict, compact_dict)

        state_put: dict[str, Any] = {
            "TableName": self.table_name,
            "Item": {
                "PK": {"S": pk},
                "SK": {"S": "STATE#CURRENT"},
                "wedding_id": {"S": state.wedding_id},
                "owner_sub": {"S": owner_sub},
                "version": {"N": str(state.version)},
                "updated_at": {"S": now},
                "payload_json": {"S": compact_json},
            },
        }
        if prev_version is not None:
            state_put["ConditionExpression"] = "version = :expected"
            state_put["ExpressionAttributeValues"] = {
                ":expected": {"N": str(prev_version)}
            }

        event_item: dict[str, Any] = {
            "PK": {"S": pk},
            "SK": {"S": f"EVENT#{state.version:08d}"},
            "wedding_id": {"S": state.wedding_id},
            "version": {"N": str(state.version)},
            "action": {"S": action},
            "actor": {"S": actor},
            "summary": {"S": summary},
            "forward_patch_json": {"S": json.dumps(fwd_patch)},
            "inverse_patch_json": {"S": json.dumps(inv_patch)},
            "created_at": {"S": now},
        }
        if prev_version is not None:
            event_item["parent_version"] = {"N": str(prev_version)}
        if reverted_version is not None:
            event_item["reverted_version"] = {"N": str(reverted_version)}

        transact_items: list[dict[str, Any]] = [
            {"Put": state_put},
            {"Put": {"TableName": self.table_name, "Item": event_item}},
            {
                "Put": {
                    "TableName": self.table_name,
                    "Item": {
                        "PK": {"S": self._user_pk(owner_sub)},
                        "SK": {"S": "ACTIVE_WEDDING"},
                        "wedding_id": {"S": state.wedding_id},
                        "updated_at": {"S": now},
                    },
                }
            },
        ]

        if state.version % self.CHECKPOINT_INTERVAL == 0:
            transact_items.append(
                {
                    "Put": {
                        "TableName": self.table_name,
                        "Item": {
                            "PK": {"S": pk},
                            "SK": {"S": f"CHECKPOINT#{state.version:08d}"},
                            "version": {"N": str(state.version)},
                            "payload_json": {"S": compact_json},
                            "created_at": {"S": now},
                        },
                    }
                }
            )

        self._client.transact_write_items(TransactItems=transact_items)
        return state

    def list_history(
        self,
        limit: int = 50,
        owner_sub: str = "local-user",
    ) -> list[StateHistorySummary]:
        wedding_id = self._get_active_wedding_id(owner_sub)
        if not wedding_id:
            return []
        resp = self._table.query(
            KeyConditionExpression=Key("PK").eq(self._wedding_pk(owner_sub, wedding_id))
            & Key("SK").begins_with("EVENT#"),
            ScanIndexForward=False,
            Limit=limit,
        )
        out: list[StateHistorySummary] = []
        for item in resp.get("Items", []):
            fwd = json.loads(item["forward_patch_json"])
            out.append(
                StateHistorySummary(
                    version=int(item["version"]),
                    parent_version=(
                        int(item["parent_version"])
                        if "parent_version" in item
                        else None
                    ),
                    action=item["action"],
                    actor=item["actor"],
                    summary=item["summary"],
                    changed_keys=summarize_changed_keys(fwd),
                    reverted_version=(
                        int(item["reverted_version"])
                        if "reverted_version" in item
                        else None
                    ),
                    created_at=item["created_at"],
                )
            )
        return out

    def get_event(
        self,
        version: int,
        owner_sub: str = "local-user",
    ) -> Optional[StateDeltaEvent]:
        wedding_id = self._get_active_wedding_id(owner_sub)
        if not wedding_id:
            return None
        resp = self._table.get_item(
            Key={
                "PK": self._wedding_pk(owner_sub, wedding_id),
                "SK": f"EVENT#{version:08d}",
            }
        )
        item = resp.get("Item")
        if not item:
            return None
        return StateDeltaEvent(
            version=int(item["version"]),
            parent_version=(
                int(item["parent_version"]) if "parent_version" in item else None
            ),
            action=item["action"],
            actor=item["actor"],
            summary=item["summary"],
            forward_patch=json.loads(item["forward_patch_json"]),
            inverse_patch=json.loads(item["inverse_patch_json"]),
            reverted_version=(
                int(item["reverted_version"]) if "reverted_version" in item else None
            ),
            created_at=item["created_at"],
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

        pk = self._wedding_pk(owner_sub, current.wedding_id)
        resp = self._table.query(
            KeyConditionExpression=Key("PK").eq(pk)
            & Key("SK").between(
                f"EVENT#{target_version + 1:08d}",
                f"EVENT#{current.version:08d}",
            ),
            ScanIndexForward=False,
        )
        items = resp.get("Items", [])
        expected = list(range(current.version, target_version, -1))
        found = [int(it["version"]) for it in items]
        if found != expected:
            raise ValueError(
                f"Incomplete delta chain between v{current.version} and v{target_version}."
            )

        working = strip_derived_fields(json.loads(current.model_dump_json()))
        for it in items:
            working = apply_state_delta(working, json.loads(it["inverse_patch_json"]))

        pre_restored = WeddingState.model_validate(
            {
                **working,
                "classified_tables": [],
                "thermal_field": None,
                "version": target_version,
            }
        )
        classified, thermal_field = compute_venue_thermodynamics(pre_restored.venue)
        restored = WeddingState.model_validate(
            {
                **working,
                "classified_tables": classified,
                "thermal_field": thermal_field,
                "version": target_version,
                "updated_at": datetime.now(timezone.utc).isoformat(),
            }
        )
        self._table.put_item(
            Item={
                "PK": pk,
                "SK": "STATE#CURRENT",
                "entity_type": "state",
                "wedding_id": restored.wedding_id,
                "version": restored.version,
                "updated_at": restored.updated_at,
                "payload_json": restored.model_dump_json(),
            }
        )
        with self._table.batch_writer() as batch:
            for it in items:
                batch.delete_item(Key={"PK": pk, "SK": it["SK"]})
        return restored

    def list_passes(self, wedding_id: str) -> list[GuestPassRecord]:
        resp = self._table.query(
            KeyConditionExpression=Key("PK").eq(self._pass_pk(wedding_id))
            & Key("SK").begins_with("GUEST#")
        )
        out: list[GuestPassRecord] = []
        for it in resp.get("Items", []):
            out.append(
                GuestPassRecord(
                    guest_id=it["guest_id"],
                    wedding_id=it["wedding_id"],
                    pass_version=int(it.get("pass_version", 1)),
                    jti=it["jti"],
                    invite_status=it.get("invite_status", "not_sent"),
                    last_sent_at=it.get("last_sent_at"),
                    last_sent_to=it.get("last_sent_to"),
                    checked_in_at=it.get("checked_in_at"),
                )
            )
        return sorted(out, key=lambda p: p.guest_id)

    def get_pass(self, wedding_id: str, guest_id: str) -> Optional[GuestPassRecord]:
        resp = self._table.get_item(
            Key={"PK": self._pass_pk(wedding_id), "SK": f"GUEST#{guest_id}"}
        )
        it = resp.get("Item")
        if not it:
            return None
        return GuestPassRecord(
            guest_id=it["guest_id"],
            wedding_id=it["wedding_id"],
            pass_version=int(it.get("pass_version", 1)),
            jti=it["jti"],
            invite_status=it.get("invite_status", "not_sent"),
            last_sent_at=it.get("last_sent_at"),
            last_sent_to=it.get("last_sent_to"),
            checked_in_at=it.get("checked_in_at"),
        )

    def upsert_pass(self, record: GuestPassRecord) -> GuestPassRecord:
        item: dict[str, Any] = {
            "PK": self._pass_pk(record.wedding_id),
            "SK": f"GUEST#{record.guest_id}",
            "guest_id": record.guest_id,
            "wedding_id": record.wedding_id,
            "pass_version": record.pass_version,
            "jti": record.jti,
            "invite_status": record.invite_status,
        }
        if record.last_sent_at is not None:
            item["last_sent_at"] = record.last_sent_at
        if record.last_sent_to is not None:
            item["last_sent_to"] = record.last_sent_to
        if record.checked_in_at is not None:
            item["checked_in_at"] = record.checked_in_at
        self._table.put_item(Item=item)
        return record

    def clear_history(self, owner_sub: str = "local-user") -> None:
        # DynamoDB events are immutable; starting a new wedding creates a fresh wedding_id PK.
        return None

    def _query_all_keys_for_pk(self, pk: str) -> list[dict[str, Any]]:
        keys: list[dict[str, Any]] = []
        kwargs: dict[str, Any] = {
            "KeyConditionExpression": Key("PK").eq(pk),
            "ProjectionExpression": "PK, SK, wedding_id",
        }
        while True:
            resp = self._table.query(**kwargs)
            keys.extend(resp.get("Items", []))
            lek = resp.get("LastEvaluatedKey")
            if not lek:
                break
            kwargs["ExclusiveStartKey"] = lek
        return keys

    def clear_user_data(self, owner_sub: str = "local-user") -> int:
        """Delete all state, delta events, checkpoints, and pass items for owner_sub."""
        pks_to_delete: set[str] = {self._user_pk(owner_sub)}
        wedding_ids: set[str] = set()

        active_wid = self._get_active_wedding_id(owner_sub)
        if active_wid:
            wedding_ids.add(active_wid)
            pks_to_delete.add(self._wedding_pk(owner_sub, active_wid))

        tenant_prefix = f"TENANT#{owner_sub}#WEDDING#"
        scan_kwargs: dict[str, Any] = {
            "FilterExpression": "begins_with(PK, :tp)",
            "ExpressionAttributeValues": {":tp": tenant_prefix},
            "ProjectionExpression": "PK, wedding_id",
        }
        while True:
            scan_resp = self._table.scan(**scan_kwargs)
            for item in scan_resp.get("Items", []):
                pk_val = item.get("PK")
                if isinstance(pk_val, str):
                    pks_to_delete.add(pk_val)
                    wid = item.get("wedding_id") or pk_val.split("#WEDDING#", 1)[-1]
                    if wid:
                        wedding_ids.add(str(wid))
            lek = scan_resp.get("LastEvaluatedKey")
            if not lek:
                break
            scan_kwargs["ExclusiveStartKey"] = lek

        for wid in wedding_ids:
            pks_to_delete.add(self._pass_pk(wid))

        items_to_delete: list[dict[str, Any]] = []
        for pk in pks_to_delete:
            items_to_delete.extend(self._query_all_keys_for_pk(pk))

        if not items_to_delete:
            return 0

        deleted = 0
        with self._table.batch_writer() as batch:
            for item in items_to_delete:
                batch.delete_item(Key={"PK": item["PK"], "SK": item["SK"]})
                deleted += 1
        return deleted

    def save_login_otp(
        self, email: str, code_hash: str, salt: str, expires_at_ts: int
    ) -> None:
        self._table.put_item(
            Item={
                "PK": f"OTP#{email}",
                "SK": "CODE",
                "code_hash": code_hash,
                "salt": salt,
                "expires_at": int(expires_at_ts),
                "created_at": datetime.now(timezone.utc).isoformat(),
            }
        )

    def get_login_otp(self, email: str) -> Optional[tuple[str, str, int]]:
        resp = self._table.get_item(Key={"PK": f"OTP#{email}", "SK": "CODE"})
        item = resp.get("Item")
        if not item:
            return None
        return (
            str(item["code_hash"]),
            str(item["salt"]),
            int(item["expires_at"]),
        )

    def delete_login_otp(self, email: str) -> None:
        self._table.delete_item(Key={"PK": f"OTP#{email}", "SK": "CODE"})
