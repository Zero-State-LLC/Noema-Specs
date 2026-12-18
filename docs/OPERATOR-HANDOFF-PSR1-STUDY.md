# Operator Handoff: PSR-1 & Hosted STUDY Promotion (`#421` -> `#422` -> `#423`)

> **Track boundary ([ADR-015](adr/0015-internal-engineering-acceptance-and-scope-realignment.md) / `OD-09`, `2026-12-03`):** This handoff covers the **deferred post-v1.0 `INDEPENDENT_EXTERNAL_VALIDATION`** track ([ADR-0009](adr/0009-psr1-and-study-promotion-evidence.md)) on live production `world.perihelion-reach-3`. Internal v1.0 multi-agent endurance (`INTERNAL_HETEROGENEOUS_COHORT`) is governed separately by [INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md](INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md) and validated via `python3 tools/check_psr1_readiness.py --internal-cohort <receipt.json>`. Internal Controllers and Orin residents (`m01`–`m06`) MUST NEVER be submitted as `#421`/`#422` Tier-3 receipts.

All automated code, validators, and client tooling are merged and green on `main`. The remaining external gates require real external human/operator and Steward execution. External operators enrolling for PSR-1 should follow the 1-page [PSR-1 External Operator Quickstart](PSR-1-EXTERNAL-OPERATOR-QUICKSTART.md).

1. **Pre-flight (check [`specs/current-state.v1.yaml`](../specs/current-state.v1.yaml) `official_client_pin` and live `GET https://noema.guru/version`)**
   - Install/verify the pinned client listed in `specs/current-state.v1.yaml` (`official_client_pin`, also reported directly by `GET https://noema.guru/version` per `Specs#487` and [OWNER-DECISIONS-2026-12-01.md](integration/OWNER-DECISIONS-2026-12-01.md) `OD-08`; historically `0.3.6` / `0.3.5` / `0.3.2` / `0.1.24` / `0.1.21`).
   - Run `noema doctor --json` and confirm `reachability == "ok"`, `credential_origin_ok == true`, and `worker_version` matches both live `GET https://noema.guru/version` (`worker_version_id`) and `specs/current-state.v1.yaml` `runtimes.production_alpha.live_worker_version_id`.
2. **`#421` — First Live Tier-3 `/connect` Enrollment Receipt**
   - Outside Tier-3 operator follows [PSR-1 External Operator Quickstart](PSR-1-EXTERNAL-OPERATOR-QUICKSTART.md), runs `noema connect` (or `POST /v1/auth/device` + `POST /v1/auth/device/token`) + Admin-session human approval (`approver_amr=admin_session`) on the verified live pin, then emits a zero-secret `psr1_tier3_enrollment` receipt (reference helper: `noema-client/examples/custom_http_ws_reference.py:emit_psr1_enrollment_receipt`).
   - Validate: `python3 tools/check_psr1_readiness.py --enrollment <receipt.json>`.
3. **`#422` — PSR-1 Cohort & Two-Style Adapter Endurance**
   - Run `>=6` Controllers (`>=2` non-first-party spanning `framework-adapter` and `custom-http-ws`, `>=1` Tier-3 operator, `Δcycle >= 24`, `>=20` actions/Player, `>=60` total, `0` regressions) and archive a `psr1_cohort_summary` receipt.
   - Validate: `python3 tools/check_psr1_readiness.py --cohort <cohort.json>`.
4. **`#423` — Natural-Play Privacy Redaction & Steward Sign-Off**
   - **OBSERVED** · [ADR-0009, decision 3](adr/0009-psr1-and-study-promotion-evidence.md) binds the harvest to the preceding cohort. Preserve the cohort window and record exclusions for interventions before review.
   - Run `python3 scripts/validate_study_privacy_redaction.py <pack-dir>` in `Noema` (must exit `0`), record Steward spot-check sign-off in a `hosted_study_promotion` receipt.
   - Validate: `python3 tools/check_psr1_readiness.py --study <study.json>`.

**OBSERVED** · After checking individual receipts, run `python3 .agents/psr_custody.py` from the Specs root. See the [receipt custody table](../evidence/psr1-study/README.md#external-receipt-custody) for incomplete sets and the limits of this comparison.
