from tools.validate_locked_contracts import (
    active_official_client_pin,
    validate_internal_cohort_receipt,
    validate_psr1_cohort_summary,
    validate_psr1_enrollment_receipt,
    validate_rfc0131_invite_request,
    validate_study_promotion_receipt,
)


def test_psr1_enrollment_receipt_valid_and_invalid() -> None:
    expected_pin = active_official_client_pin()
    assert expected_pin == "noema-client==0.3.6"
    valid = {
        "receipt_type": "psr1_tier3_enrollment",
        "recorded_at": "2026-12-03T07:30:00Z",
        "operator_tier": 3,
        "operator_org": "external-lab",
        "server_origin": "https://noema.guru",
        "worker_version_id": "d28b974a-ea19-470d-868a-020d5bbee5ac",
        "world_id": "world.perihelion-reach-3",
        "client_package": expected_pin,
        "enrollment_route": "device-code:/connect",
        "first_observe_ok": True,
    }
    assert validate_psr1_enrollment_receipt(valid) == []
    bad = {**valid, "client_package": "noema-client==0.1.24", "operator_tier": 1}
    assert len(validate_psr1_enrollment_receipt(bad)) == 2


def test_psr1_cohort_summary_valid_and_invalid() -> None:
    valid = {
        "total_controllers": 6,
        "non_first_party_controllers": 2,
        "non_first_party_styles": ["framework-adapter", "custom-http-ws"],
        "tier3_operators": 1,
        "delta_cycle": 24,
        "min_actions_per_player": 20,
        "total_actions": 60,
        "protocol_regressions": 0,
    }
    assert validate_psr1_cohort_summary(valid) == []
    bad = {**valid, "non_first_party_styles": ["framework-adapter"], "protocol_regressions": 1}
    assert len(validate_psr1_cohort_summary(bad)) == 2


def test_study_promotion_receipt_valid_and_invalid() -> None:
    valid = {
        "receipt_type": "hosted_study_promotion",
        "recorded_at": "2026-11-24T05:00:00Z",
        "worker_version_id": "42a45e7e-8e0f-4461-8ec6-b09a03805360",
        "world_id": "world.perihelion-reach-3",
        "psr1_receipt_ref": "docs/evidence/psr1.json",
        "evidence_pack_ref": "sha256:abc123",
        "reconstruction_verified": True,
        "automated_redaction_exit_code": 0,
        "steward": "Zero-State operator",
        "steward_spot_check_passed": True,
        "verdict": "PROMOTE_HOSTED_STUDY",
    }
    assert validate_study_promotion_receipt(valid) == []
    bad = {**valid, "automated_redaction_exit_code": 1}
    assert len(validate_study_promotion_receipt(bad)) == 1


def test_rfc0131_invite_request_valid_and_invalid() -> None:
    assert validate_rfc0131_invite_request({"human_principal_id": "hp_123", "ttl_days": 7}) == []
    bad = {"human_principal_id": "", "role": "global-admin", "ttl_days": 30}
    assert len(validate_rfc0131_invite_request(bad)) == 3


def test_internal_cohort_receipt_valid_and_invalid() -> None:
    valid = {
        "receipt_type": "internal_cohort_acceptance",
        "evidence_class": "INTERNAL_HETEROGENEOUS_COHORT",
        "external_tier3_claimed": False,
        "system_residents_excluded": True,
        "provenance": "internal_test_world",
        "recorded_at": "2026-12-03T18:00:00Z",
        "world_scope": "isolated_test_world",
        "world_id": "test.isolated-m2-cohort-001",
        "server_origin": "http://127.0.0.1:8787",
        "engine_commit": "9aa3f7ef49ea70e9fe4a5d839681ca0bc1597271",
        "client_package": "noema-client==0.3.3",
        "total_controllers": 6,
        "client_styles": ["official-client", "custom-http-ws"],
        "delta_cycle": 24,
        "min_actions_per_player": 20,
        "total_actions": 120,
        "protocol_regressions": 0,
        "reconnect_recovery_verified": True,
        "meaningful_outcomes_observed": True,
        "distinct_controller_identities": True,
        "independent_cognitive_state": True,
    }
    assert validate_internal_cohort_receipt(valid) == []

    # Must fail closed if external_tier3_claimed is True or missing
    tier3_spoof = {**valid, "external_tier3_claimed": True}
    errs = validate_internal_cohort_receipt(tier3_spoof)
    assert len(errs) == 1 and "external_tier3_claimed" in errs[0]

    tier3_missing = {k: v for k, v in valid.items() if k != "external_tier3_claimed"}
    errs = validate_internal_cohort_receipt(tier3_missing)
    assert len(errs) == 1 and "external_tier3_claimed" in errs[0]

    # Must fail closed if system_residents_excluded is False or missing
    sys_included = {**valid, "system_residents_excluded": False}
    errs = validate_internal_cohort_receipt(sys_included)
    assert len(errs) == 1 and "system_residents_excluded" in errs[0]

    sys_missing = {k: v for k, v in valid.items() if k != "system_residents_excluded"}
    errs = validate_internal_cohort_receipt(sys_missing)
    assert len(errs) == 1 and "system_residents_excluded" in errs[0]

    # Must fail closed if provenance is missing or not 'internal_test_world'
    prov_missing = {k: v for k, v in valid.items() if k != "provenance"}
    errs = validate_internal_cohort_receipt(prov_missing)
    assert len(errs) == 1 and "provenance" in errs[0]

    # Must fail closed if targeting production world (case-insensitive) or any non-test.* world
    for bad_world in ("world.perihelion-reach-3", "WORLD.PERIHELION-REACH-3", "world.isolated-m2-cohort-001", "test."):
        errs = validate_internal_cohort_receipt({**valid, "world_id": bad_world})
        assert len(errs) == 1 and "world_id" in errs[0], (bad_world, errs)

    # Must fail closed if server_origin references noema.guru (case-insensitive)
    for bad_origin in ("https://noema.guru", "https://API.NOEMA.GURU/v1", ""):
        errs = validate_internal_cohort_receipt({**valid, "server_origin": bad_origin})
        assert len(errs) == 1 and "server_origin" in errs[0], (bad_origin, errs)

    # Must fail closed if required metadata fields are missing or empty
    for req_field in ("recorded_at", "engine_commit", "client_package"):
        missing_doc = {k: v for k, v in valid.items() if k != req_field}
        errs = validate_internal_cohort_receipt(missing_doc)
        assert len(errs) == 1 and req_field in errs[0], (req_field, errs)

    # Must fail closed on multiple threshold / independence / scope violations
    bad = {
        **valid,
        "world_scope": "production",
        "provenance": "production",
        "total_controllers": 5,
        "client_styles": ["official-client"],
        "delta_cycle": 12,
        "min_actions_per_player": 10,
        "total_actions": 50,
        "protocol_regressions": 1,
        "reconnect_recovery_verified": False,
        "meaningful_outcomes_observed": False,
        "distinct_controller_identities": False,
        "independent_cognitive_state": False,
    }
    assert len(validate_internal_cohort_receipt(bad)) == 12
