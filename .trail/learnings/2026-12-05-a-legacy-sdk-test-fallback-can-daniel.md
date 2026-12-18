---
title: A legacy SDK test fallback can hide a stale active release pin
author: Daniel
date: 2026-12-05
branch: fix/live-pin-reconciliation
id: l-a018cf5a
scope: repo
status: active
src: agent
touches:
  - docs/OPERATOR-HANDOFF-PSR1-STUDY.md
  - docs/PSR-1-COMPATIBILITY-AT-SCALE-SCENARIO.md
  - docs/PSR-1-EXTERNAL-OPERATOR-QUICKSTART.md
  - docs/handoff/NEXT.md
  - specs/current-state.v1.yaml
  - AGENTS.md
  - tools/validate_locked_contracts.py
  - tests/test_locked_contracts.py
---

## Decided
Verify the original current-version receipt directly, not only the SDK cross-repo test result. Reconcile active production metadata from live /version plus immutable runtime provenance, retaining historical evidence and all acceptance gates.
## Tried and ruled out
The SDK test passed against stale Specs because it retried using the legacy pin. That proves receipt-shape compatibility but not current-version acceptance. The direct 0.3.5 fixture failed against 0.3.3 metadata and passed after metadata reconciliation.
## Watch out
Specs full validation also hard-codes the active pin in a test. Do not silently relax it: defect506 records the mismatch and asks maintainer clearance under AGENTS.md. Internal fixture acceptance is never independent Tier-3 evidence.
In the code: tools/validate_locked_contracts.py active_official_client_pin; specs/current-state.v1.yaml; tests/test_locked_contracts.py:13; SDK tests/test_psr1_enrollment_receipt.py.
