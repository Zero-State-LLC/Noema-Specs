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

## External receipt custody

**OBSERVED** · [ADR-0009, decisions 2–5](../../docs/adr/0009-psr1-and-study-promotion-evidence.md) ties the natural-play harvest to the original PSR-1 cohort window. Review follows the cohort. Deliberate interventions stay excluded. [ADR-015](../../docs/adr/0015-internal-engineering-acceptance-and-scope-realignment.md) keeps internal qualification separate.

**OBSERVED** · Run `python3 .agents/psr_custody.py` from the Specs root after individual receipt validation. This offline check classifies the committed directory on each invocation. It never advances a campaign gate.

| Receipt set or change | Result | Interpretation |
|---|---|---|
| No external files, including an internal-only run | PENDING | OBSERVED · No external enrollment is recorded. |
| Add enrollment | ENROLLMENT | OBSERVED · The external cohort is still missing. |
| Add the cohort to enrollment | COHORT | OBSERVED · The external pair is present. |
| Record a HOLD | HOLD | OBSERVED · A hold supplies no promotion. An orphan cohort still fails. |
| Cite the external cohort in a promotion receipt | LINKED | OBSERVED · Reference, Worker and world agree. |
| Cite the external cohort when the summary omits Worker or world | UNVERIFIED | NOT_COMPUTABLE · The summary cannot establish both identifiers. |
| Supply a cohort without enrollment or a promotion without the pair | Rejected | OBSERVED · A prerequisite is missing. |
| Substitute internal evidence, a different cohort or conflicting identifiers | Rejected | OBSERVED · These inputs cannot establish the external link. |

```mermaid
flowchart LR
    PENDING -->|enrollment| ENROLLMENT
    ENROLLMENT -->|cohort| COHORT
    COHORT -->|matching reference and identifiers| LINKED
    COHORT -->|matching reference but incomplete metadata| UNVERIFIED
    COHORT -->|hold verdict| HOLD
    ENROLLMENT -->|hold verdict| HOLD
    PENDING -->|hold verdict| HOLD
```

**OBSERVED** · The [Steward receipt template](../../docs/STUDY-PRIVACY-REDACTION-SPEC.md#steward-promotion-receipt-template-json) allows a path or a commit SHA. A path identifies `psr1_cohort_summary.json` relative to this directory or the repository root. For a SHA, the check reads that same file from the local Git object and compares its JSON with the current summary. Use a checkout containing the cited commit. The enrollment can predate the cohort's Worker release.

**NOT_COMPUTABLE** · A matching reference cannot prove a contiguous cycle interval, independent operation, redaction quality, consent or Steward independence. Reviewers still inspect the evidence pack, its intervention log and its eligibility ledger. Missing metadata remains visible even when every supplied receipt passes its individual checks.
