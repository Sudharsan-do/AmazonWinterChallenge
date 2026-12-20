from __future__ import annotations

import copy
from typing import Any

# Keyed list paths that should be diffed by entity ID instead of positional array index,
# so inserting or reordering one guest or table only records that single item's delta.
_KEYED_LIST_FIELDS: dict[str, str] = {
    "guests": "guest_id",
    "venue.tables": "table_id",
    "venue.openings": "opening_id",
    "venue.heaters": "heater_id",
}

# Derived fields deterministically recomputed from `venue` on load/rollback;
# omitting them keeps delta records tiny.
_DERIVED_ROOT_FIELDS = {"classified_tables", "thermal_field"}


def strip_derived_fields(state_dict: dict[str, Any]) -> dict[str, Any]:
    """Return a shallow copy of a serialized WeddingState without deterministic derived fields."""
    return {k: v for k, v in state_dict.items() if k not in _DERIVED_ROOT_FIELDS}


def _diff_keyed_list(
    old_items: list[dict[str, Any]],
    new_items: list[dict[str, Any]],
    key_field: str,
) -> tuple[dict[str, Any], dict[str, Any]]:
    old_map = {item[key_field]: item for item in old_items if isinstance(item, dict) and key_field in item}
    new_map = {item[key_field]: item for item in new_items if isinstance(item, dict) and key_field in item}
    old_order = [item[key_field] for item in old_items if isinstance(item, dict) and key_field in item]
    new_order = [item[key_field] for item in new_items if isinstance(item, dict) and key_field in item]

    fwd_items: dict[str, Any] = {}
    inv_items: dict[str, Any] = {}

    for k in sorted(set(old_map) | set(new_map)):
        if k not in old_map:
            fwd_items[k] = {"__op": "add", "value": copy.deepcopy(new_map[k])}
            inv_items[k] = {"__op": "remove"}
        elif k not in new_map:
            fwd_items[k] = {"__op": "remove"}
            inv_items[k] = {"__op": "add", "value": copy.deepcopy(old_map[k])}
        elif old_map[k] != new_map[k]:
            f_sub, i_sub = _diff_values(old_map[k], new_map[k], path="")
            fwd_items[k] = {"__op": "patch", "patch": f_sub}
            inv_items[k] = {"__op": "patch", "patch": i_sub}

    fwd: dict[str, Any] = {"__keyed_list": key_field, "items": fwd_items}
    inv: dict[str, Any] = {"__keyed_list": key_field, "items": inv_items}
    if old_order != new_order:
        fwd["order"] = new_order
        inv["order"] = old_order
    return fwd, inv


def _apply_keyed_list(
    current_items: list[dict[str, Any]],
    patch: dict[str, Any],
) -> list[dict[str, Any]]:
    key_field = patch["__keyed_list"]
    by_key = {
        item[key_field]: copy.deepcopy(item)
        for item in current_items
        if isinstance(item, dict) and key_field in item
    }
    order = [item[key_field] for item in current_items if isinstance(item, dict) and key_field in item]

    for k, entry in patch.get("items", {}).items():
        op = entry.get("__op")
        if op == "add":
            by_key[k] = copy.deepcopy(entry["value"])
            if k not in order:
                order.append(k)
        elif op == "remove":
            by_key.pop(k, None)
            order = [x for x in order if x != k]
        elif op == "patch":
            if k in by_key:
                by_key[k] = _apply_value(by_key[k], entry["patch"])

    target_order = patch.get("order")
    if isinstance(target_order, list):
        return [by_key[k] for k in target_order if k in by_key]
    return [by_key[k] for k in order if k in by_key]


def _diff_values(old_val: Any, new_val: Any, path: str) -> tuple[Any, Any]:
    if path in _KEYED_LIST_FIELDS and isinstance(old_val, list) and isinstance(new_val, list):
        return _diff_keyed_list(old_val, new_val, _KEYED_LIST_FIELDS[path])

    if isinstance(old_val, dict) and isinstance(new_val, dict):
        fwd: dict[str, Any] = {}
        inv: dict[str, Any] = {}
        for k in sorted(set(old_val) | set(new_val)):
            sub_path = f"{path}.{k}" if path else str(k)
            if k not in old_val:
                fwd[k] = {"__op": "set", "value": copy.deepcopy(new_val[k])}
                inv[k] = {"__op": "del"}
            elif k not in new_val:
                fwd[k] = {"__op": "del"}
                inv[k] = {"__op": "set", "value": copy.deepcopy(old_val[k])}
            elif old_val[k] != new_val[k]:
                f_sub, i_sub = _diff_values(old_val[k], new_val[k], sub_path)
                fwd[k] = f_sub
                inv[k] = i_sub
        return {"__dict_diff": fwd}, {"__dict_diff": inv}

    return {"__op": "set", "value": copy.deepcopy(new_val)}, {
        "__op": "set",
        "value": copy.deepcopy(old_val),
    }


def _apply_value(current_val: Any, patch: Any) -> Any:
    if isinstance(patch, dict):
        if "__keyed_list" in patch and isinstance(current_val, list):
            return _apply_keyed_list(current_val, patch)
        if "__dict_diff" in patch and isinstance(current_val, dict):
            result = copy.deepcopy(current_val)
            for k, sub_patch in patch["__dict_diff"].items():
                if isinstance(sub_patch, dict) and sub_patch.get("__op") == "del":
                    result.pop(k, None)
                elif isinstance(sub_patch, dict) and sub_patch.get("__op") == "set":
                    result[k] = copy.deepcopy(sub_patch["value"])
                else:
                    result[k] = _apply_value(result.get(k), sub_patch)
            return result
        if patch.get("__op") == "set":
            return copy.deepcopy(patch["value"])
    return copy.deepcopy(patch)


def compute_state_delta(
    old_state_dict: dict[str, Any],
    new_state_dict: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, Any]]:
    """
    Compute minimal bidirectional deltas `(forward_patch, inverse_patch)` between
    two serialized WeddingState dictionaries (excluding derived thermodynamic fields).
    """
    clean_old = strip_derived_fields(old_state_dict)
    clean_new = strip_derived_fields(new_state_dict)
    if clean_old == clean_new:
        return {"__dict_diff": {}}, {"__dict_diff": {}}
    return _diff_values(clean_old, clean_new, path="")


def apply_state_delta(base_state_dict: dict[str, Any], patch: dict[str, Any]) -> dict[str, Any]:
    """Apply a forward or inverse delta patch to a serialized WeddingState dictionary."""
    clean_base = strip_derived_fields(base_state_dict)
    return _apply_value(clean_base, patch)


def summarize_changed_keys(forward_patch: dict[str, Any]) -> list[str]:
    """Extract top-level field names touched by a delta patch for human/agent timelines."""
    diff_map = forward_patch.get("__dict_diff")
    if not isinstance(diff_map, dict):
        return []
    return sorted(k for k in diff_map.keys() if k != "updated_at")
