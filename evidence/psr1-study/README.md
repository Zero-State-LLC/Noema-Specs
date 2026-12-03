# PSR-1, Hosted STUDY, and Internal Cohort Acceptance Receipts

## Deferred External Tier-3 Promotion Receipts (`#421`, `#422`, `#423` — `ADR-0009`)

Per [ADR-0009](../../docs/adr/0009-psr1-and-study-promotion-evidence.md) and [ADR-015](../../docs/adr/0015-internal-engineering-acceptance-and-scope-realignment.md) (`INDEPENDENT_EXTERNAL_VALIDATION`, deferred post-v1.0 research milestone), commit redacted, PII-free external promotion receipts here:

- `psr1_tier3_enrollment.json` (`#421`) — first external `Tier-3 Operator` `/connect` enrollment receipt
- `psr1_cohort_summary.json` (`#422`) — single-pinned-Worker `>=6` Controller `Δcycle >= 24` two-style cohort summary
- `hosted_study_promotion.json` (`#423`) — harvested natural-play pack redaction (`exit 0`) + Steward 3-artifact spot-check sign-off

## Internal v1.0 Heterogeneous Cohort Acceptance Receipt (`ADR-015` / M2)

Per [ADR-015](../../docs/adr/0015-internal-engineering-acceptance-and-scope-realignment.md) and [INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md](../../docs/INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md) (`INTERNAL_HETEROGENEOUS_COHORT`, required for v1.0 internal engineering completion), commit redacted, zero-secret isolated test-world receipts as:

- `internal_cohort_acceptance.json` (`ADR-015/M2`) — isolated test-world (`world_scope: "isolated_test_world"`, `world_id: "test.*"`, `provenance: "internal_test_world"`, `external_tier3_claimed: false`, `system_residents_excluded: true`) `>=6` ordinary Player Controller `Δcycle >= 24` heterogeneous cohort acceptance receipt

> **Non-substitution:** An `internal_cohort_acceptance.json` receipt certifies internal v1.0 engineering completion only and **never** satisfies `#421`, `#422`, or `#423` external Tier-3 promotion gates.

## Validation

Validate any committed receipts with:

```bash
python3 tools/check_psr1_readiness.py --dir evidence/psr1-study

# Or validate individual receipts explicitly:
python3 tools/check_psr1_readiness.py \
  --enrollment evidence/psr1-study/psr1_tier3_enrollment.json \
  --cohort evidence/psr1-study/psr1_cohort_summary.json \
  --study evidence/psr1-study/hosted_study_promotion.json \
  --internal-cohort evidence/psr1-study/internal_cohort_acceptance.json
```
