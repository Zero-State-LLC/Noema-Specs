from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "specs" / "controller-memory-retention-profile.schema.json"


def validate_profile(profile: dict[str, Any], *, deployment: bool = False) -> list[str]:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    errors = [
        f"schema: {error.message}"
        for error in Draft202012Validator(schema).iter_errors(profile)
    ]
    if errors:
        return errors

    limits = profile["limits"]
    allocated_and_reserved = sum(
        limits[key]
        for key in (
            "max_database_bytes",
            "max_wal_bytes",
            "max_temp_bytes",
            "reserve_protected_bytes",
            "reserve_receipt_bytes",
            "reserve_compaction_bytes",
        )
    )
    if allocated_and_reserved > limits["max_total_bytes"]:
        errors.append("component limits and disjoint reserves exceed max_total_bytes")
    if limits["max_summary_bytes"] > limits["max_database_bytes"]:
        errors.append("max_summary_bytes exceeds max_database_bytes")
    if limits["max_operator_pin_bytes"] > limits["max_database_bytes"]:
        errors.append("max_operator_pin_bytes exceeds max_database_bytes")
    if limits["max_operator_pin_count"] == 0 and limits["max_operator_pin_bytes"] != 0:
        errors.append("pin bytes must be zero when operator pins are disabled")
    if deployment and profile["qualification_status"] != "measured":
        errors.append("fixture profile cannot qualify a deployment")
    return errors
