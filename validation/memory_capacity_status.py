from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "specs" / "controller-memory-capacity-status.schema.json"


def validate_capacity_status(status: dict[str, Any]) -> list[str]:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    errors = [
        f"schema: {error.message}"
        for error in Draft202012Validator(schema).iter_errors(status)
    ]
    if errors:
        return errors

    usage = status["usage"]
    component_total = sum(usage[key] for key in ("database_bytes", "wal_bytes", "temp_bytes"))
    if usage["total_bytes"] != component_total:
        errors.append("total_bytes must equal database_bytes + wal_bytes + temp_bytes")
    cap = usage["max_total_bytes"]
    if cap is not None and usage["total_bytes"] > cap:
        errors.append("total_bytes exceeds max_total_bytes")
    return errors
