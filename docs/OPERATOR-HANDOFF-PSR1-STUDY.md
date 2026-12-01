# Operator Handoff: PSR-1 & Hosted STUDY Promotion (`#421` -> `#422` -> `#423`)

All automated code, validators, and client tooling are merged and green on `main`. The remaining gates require real human/operator and Steward execution:

1. **Pre-flight (check [`specs/current-state.v1.yaml`](../specs/current-state.v1.yaml) `official_client_pin` and live `GET https://noema.guru/version`)**
   - Install/verify the pinned client listed in `specs/current-state.v1.yaml` (`official_client_pin`, currently `noema-client==0.3.2`, also reported directly by `GET https://noema.guru/version` per `Specs#487` and [OWNER-DECISIONS-2026-12-01.md](integration/OWNER-DECISIONS-2026-12-01.md) `OD-08`).
   - Run `noema doctor --json` and confirm `reachability == "ok"`, `credential_origin_ok == true`, and `worker_version` matches both live `GET https://noema.guru/version` (`worker_version_id`) and `specs/current-state.v1.yaml` `runtimes.production_alpha.live_worker_version_id`.
2. **`#421` — First Live Tier-3 `/connect` Enrollment Receipt**
   - Outside Tier-3 operator runs `noema connect` + human approval on live pin, then emits a `psr1_tier3_enrollment` receipt (reference helper: `noema-client/examples/custom_http_ws_reference.py:emit_psr1_enrollment_receipt`).
   - Validate: `python3 tools/check_psr1_readiness.py --enrollment <receipt.json>`.
3. **`#422` — PSR-1 Cohort & Two-Style Adapter Endurance**
   - Run `>=6` Controllers (`>=2` non-first-party spanning `framework-adapter` and `custom-http-ws`, `>=1` Tier-3 operator, `Δcycle >= 24`, `>=20` actions/Player, `>=60` total, `0` regressions) and archive a `psr1_cohort_summary` receipt.
   - Validate: `python3 tools/check_psr1_readiness.py --cohort <cohort.json>`.
4. **`#423` — Natural-Play Privacy Redaction & Steward Sign-Off**
   - Run `python3 scripts/validate_study_privacy_redaction.py <pack-dir>` in `Noema` (must exit `0`), record Steward spot-check sign-off in a `hosted_study_promotion` receipt.
   - Validate: `python3 tools/check_psr1_readiness.py --study <study.json>`.
