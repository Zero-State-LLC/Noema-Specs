#!/usr/bin/env python3
"""Validators for operator-locked PSR-1 (#383/#363), STUDY (#362), and RFC-0131 (#396) contracts."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
CURRENT_STATE_PATH = REPO_ROOT / "specs" / "current-state.v1.yaml"
DEFAULT_CLIENT_PIN = "noema-client==0.3.3"


def active_official_client_pin() -> str:
    """Return the active hosted_live official_client_pin from specs/current-state.v1.yaml."""
    if CURRENT_STATE_PATH.is_file():
        text = CURRENT_STATE_PATH.read_text(encoding="utf-8")
        m = re.search(r"^\s*official_client_pin:\s*(noema-client==[0-9]+\.[0-9]+\.[0-9]+)\s*$", text, re.M)
        if m:
            return m.group(1)
    return DEFAULT_CLIENT_PIN


def validate_psr1_enrollment_receipt(doc: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    expected_client = active_official_client_pin()
    if doc.get("receipt_type") != "psr1_tier3_enrollment":
        errs.append("receipt_type must be 'psr1_tier3_enrollment'")
    if doc.get("operator_tier") != 3:
        errs.append("operator_tier must be 3")
    if doc.get("enrollment_route") != "device-code:/connect":
        errs.append("enrollment_route must be 'device-code:/connect'")
    if doc.get("client_package") != expected_client:
        errs.append(f"client_package must be '{expected_client}'")
    if doc.get("first_observe_ok") is not True:
        errs.append("first_observe_ok must be true")
    for field in ("recorded_at", "operator_org", "server_origin", "worker_version_id", "world_id"):
        if not doc.get(field):
            errs.append(f"missing required field: {field}")
    return errs


def validate_psr1_cohort_summary(doc: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    if doc.get("total_controllers", 0) < 6:
        errs.append("total_controllers must be >= 6")
    if doc.get("non_first_party_controllers", 0) < 2:
        errs.append("non_first_party_controllers must be >= 2")
    styles = set(doc.get("non_first_party_styles", []))
    if not {"framework-adapter", "custom-http-ws"}.issubset(styles):
        errs.append("non_first_party_styles must include both 'framework-adapter' and 'custom-http-ws'")
    if doc.get("tier3_operators", 0) < 1:
        errs.append("tier3_operators must be >= 1")
    if doc.get("delta_cycle", 0) < 24:
        errs.append("delta_cycle must be >= 24")
    if doc.get("min_actions_per_player", 0) < 20:
        errs.append("min_actions_per_player must be >= 20")
    if doc.get("total_actions", 0) < 60:
        errs.append("total_actions must be >= 60")
    if doc.get("protocol_regressions", 1) != 0:
        errs.append("protocol_regressions must be 0")
    return errs


def validate_study_promotion_receipt(doc: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    if doc.get("receipt_type") != "hosted_study_promotion":
        errs.append("receipt_type must be 'hosted_study_promotion'")
    if doc.get("reconstruction_verified") is not True:
        errs.append("reconstruction_verified must be true")
    if doc.get("automated_redaction_exit_code") != 0:
        errs.append("automated_redaction_exit_code must be 0")
    if doc.get("steward_spot_check_passed") is not True:
        errs.append("steward_spot_check_passed must be true")
    if doc.get("verdict") not in {"PROMOTE_HOSTED_STUDY", "HOLD"}:
        errs.append("verdict must be 'PROMOTE_HOSTED_STUDY' or 'HOLD'")
    for field in ("recorded_at", "worker_version_id", "world_id", "psr1_receipt_ref", "evidence_pack_ref", "steward"):
        if not doc.get(field):
            errs.append(f"missing required field: {field}")
    return errs


def validate_rfc0131_invite_request(doc: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    if not doc.get("human_principal_id"):
        errs.append("human_principal_id is required (contact-only targets deferred)")
    role = doc.get("role", "study-admin")
    if role != "study-admin":
        errs.append("v1 role must be 'study-admin'")
    ttl = doc.get("ttl_days", 7)
    if not isinstance(ttl, int) or ttl < 1 or ttl > 14:
        errs.append("ttl_days must be an integer between 1 and 14")
    return errs


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def validate_internal_cohort_receipt(receipt: dict[str, Any]) -> list[str]:
    """Validate an ADR-015 M2 internal_cohort_acceptance receipt (fail-closed)."""
    errs: list[str] = []
    if receipt.get("receipt_type") != "internal_cohort_acceptance":
        errs.append("receipt_type must be 'internal_cohort_acceptance'")
    if receipt.get("evidence_class") != "INTERNAL_HETEROGENEOUS_COHORT":
        errs.append("evidence_class must be 'INTERNAL_HETEROGENEOUS_COHORT'")
    if receipt.get("external_tier3_claimed") is not False:
        errs.append("external_tier3_claimed must be false (internal cohort cannot claim Tier-3 validation)")
    if receipt.get("system_residents_excluded") is not True:
        errs.append("system_residents_excluded must be true (Orin system residents m01-m06 cannot count as ordinary Players)")
    if receipt.get("provenance") != "internal_test_world":
        errs.append("provenance must be 'internal_test_world'")
    for field in ("recorded_at", "engine_commit", "client_package"):
        val = receipt.get(field)
        if not isinstance(val, str) or not val.strip():
            errs.append(f"missing required field: {field}")
    if receipt.get("world_scope") != "isolated_test_world":
        errs.append("world_scope must be 'isolated_test_world'")
    world_id = receipt.get("world_id")
    if not isinstance(world_id, str) or not world_id.strip():
        errs.append("missing required field: world_id")
    else:
        wid = world_id.strip().lower()
        if wid == "world.perihelion-reach-3" or not wid.startswith("test.") or len(wid) <= len("test."):
            errs.append("world_id must start with 'test.' and must not target production 'world.perihelion-reach-3'")
    if "server_origin" in receipt:
        origin = receipt.get("server_origin")
        if not isinstance(origin, str) or not origin.strip() or "noema.guru" in origin.lower():
            errs.append("server_origin must be a non-empty non-production origin (cannot reference 'noema.guru')")
    total_controllers = receipt.get("total_controllers")
    if not _is_int(total_controllers) or total_controllers < 6:
        errs.append("total_controllers must be an integer >= 6")
    raw_styles = receipt.get("client_styles")
    styles = set(raw_styles) if isinstance(raw_styles, (list, set, tuple)) else set()
    if not {"official-client", "custom-http-ws"}.issubset(styles):
        errs.append("client_styles must include both 'official-client' and 'custom-http-ws'")
    delta_cycle = receipt.get("delta_cycle")
    if not _is_int(delta_cycle) or delta_cycle < 24:
        errs.append("delta_cycle must be an integer >= 24")
    min_actions = receipt.get("min_actions_per_player")
    if not _is_int(min_actions) or min_actions < 20:
        errs.append("min_actions_per_player must be an integer >= 20")
    total_actions = receipt.get("total_actions")
    if not _is_int(total_actions) or total_actions < 60:
        errs.append("total_actions must be an integer >= 60")
    regressions = receipt.get("protocol_regressions")
    if not _is_int(regressions) or regressions != 0:
        errs.append("protocol_regressions must be 0")
    if receipt.get("reconnect_recovery_verified") is not True:
        errs.append("reconnect_recovery_verified must be true")
    if receipt.get("meaningful_outcomes_observed") is not True:
        errs.append("meaningful_outcomes_observed must be true")
    if receipt.get("distinct_controller_identities") is not True:
        errs.append("distinct_controller_identities must be true")
    if receipt.get("independent_cognitive_state") is not True:
        errs.append("independent_cognitive_state must be true")
    return errs
