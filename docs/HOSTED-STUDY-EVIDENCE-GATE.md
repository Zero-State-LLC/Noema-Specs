# Hosted STUDY Pipeline Evidence-Readiness Gate

Status: Operator-locked gate definition for `#362` (2026-11-24; scope clarified `2026-12-03` by [ADR-015](adr/0015-internal-engineering-acceptance-and-scope-realignment.md) / `OD-09`). `hosted_study_pipeline` remains `BLOCKED` for the **deferred post-v1.0 `INDEPENDENT_EXTERNAL_VALIDATION`** track ([ADR-0009](adr/0009-psr1-and-study-promotion-evidence.md)) until all external criteria below are satisfied and signed off.

> **Internal v1.0 decoupling ([ADR-015](adr/0015-internal-engineering-acceptance-and-scope-realignment.md) / `OD-09`):** Internal v1.0 `STUDY` pipeline qualification (`INTERNAL_CIVILIZATION_RESEARCH`) is decoupled from external `Tier-3` validation (`PSR-1`) and runs on isolated canonical TypeScript engine experiments (`PLAY -> NOTICE -> TEST -> CAPTURE -> BUNDLE -> LEARN`, [ADR-014](adr/0014-typescript-canonical-replay-and-research-engine.md)) while preserving identical fail-closed privacy redaction ([STUDY-PRIVACY-REDACTION-SPEC.md](STUDY-PRIVACY-REDACTION-SPEC.md)), explicit consent/provenance metadata, and reproducible evidence custody. Internal `STUDY` qualification does **not** promote `capabilities.hosted_study_pipeline` or `surfaces.study_hosted` out of `BLOCKED`.

## Promotion Criteria

`capabilities.hosted_study_pipeline` remains `BLOCKED` until all three requirements are met:

1. **PSR-1 pass**: PSR-1 (`#383` / `#363`) passes on a live pin with recorded receipts.
2. **Verified natural-play evidence pack**: One clean natural-play evidence pack is archived with:
   - Verified deterministic reconstruction.
   - **Blocking automated privacy redaction check** ([STUDY-PRIVACY-REDACTION-SPEC.md](STUDY-PRIVACY-REDACTION-SPEC.md)): strict allowlist projection (`text`, `reason`, `description` as the only contractually public free-text fields), mandatory value-level scrubbing (emails, bearer/API tokens, JWTs, private keys, credential patterns), operator audit of dropped unknown key names (`dropped_unknown_keys` + `dropped_unknown_key_count` without echoing forbidden values), and zero surviving forbidden patterns (`exit 0`).
3. **Steward sign-off**: Explicit spot-check sign-off recorded in the promotion receipt by the named steward (Zero-State operator).
