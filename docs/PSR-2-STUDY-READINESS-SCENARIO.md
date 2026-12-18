# Population and Study Readiness — Gate PSR-2 Scenario Contract (hosted STUDY evidence readiness)

**Status:** evidence contract for an unproven Gate (**deferred post-v1.0 `INDEPENDENT_EXTERNAL_VALIDATION` track** per [ADR-015](adr/0015-internal-engineering-acceptance-and-scope-realignment.md) / `OD-09`; internal v1.0 `STUDY` pipeline qualification runs separately under `INTERNAL_CIVILIZATION_RESEARCH` on the isolated canonical TypeScript engine per [ADR-014](adr/0014-typescript-canonical-replay-and-research-engine.md) and [ADR-015](adr/0015-internal-engineering-acceptance-and-scope-realignment.md) with identical `ADR-002` redaction and evidence custody). Window, K, and N **locked** (#381; Danny human-yes on merge, 2026-10-31); interim Research & Ethics Steward (`Daniel Meyer (CTO, Zero State LLC — interim Research & Ethics Steward)`) and PSR-2 consent basis **locked** (2026-12-02). **BLOCKED** until PSR-1 is COMPLETE and the natural-play evidence floors below are met. Not a runbook, not a COMPLETE claim, not a STUDY reopen, and not authority to deploy.
**Campaign:** [Population and Study Readiness](POPULATION-AND-STUDY-READINESS.md)
**Machine baseline:** [`current-state.v1.yaml`](../specs/current-state.v1.yaml) (`hosted_study_pipeline: BLOCKED`, `surfaces.study_hosted: BLOCKED`)
**Decision issues:** [#362](https://github.com/Zero-State-LLC/Noema-Specs/issues/362) (gate definition) · spec [#379](https://github.com/Zero-State-LLC/Noema-Specs/issues/379)
**Groundwork (authoritative; completed here, not replaced):** [STUDY reopen companion](LCA-STUDY-REOPEN-COMPANION.md) · [STUDY readiness audit](STUDY-READINESS-AUDIT-2026-09-21.md) (gaps G1–G9) · [live scorecard](LCA-STUDY-REOPEN-LIVE-SCORECARD-2026-09-21.md)
**Suggested candidate:** `psr2-study-evidence-readiness`

PSR-2 proves that hosted STUDY is **ready to host**: real natural play exists, its Observations are research-eligible, and the offline research spine can turn them into a candidate and a reproducibility bundle. It does **not** host STUDY. It adds no routes, schemas, Deploy, or RFC.

## Prerequisites

- **PSR-1 COMPLETE.** Its population is what produces natural play.
- **Research and ethics steward named:** Daniel Meyer (CTO, Zero State LLC — interim Research & Ethics Steward). Every criteria value is locked.
- **Consent basis locked and signed:** Daniel Meyer (CTO, Zero State LLC — interim Research & Ethics Steward) holds interim steward sign-off over the locked PSR-2 consent and opt-in basis below for all third-party Players in the window.

## Consent basis (locked)

PSR-2 research eligibility requires **both** of the following consent controls together:

1. **Explicit `/connect` operator opt-in:** each participating external Controller's human operator explicitly opts into research eligibility during `/connect` authorization (no silent or retroactive opt-in).
2. **[ADR-002](adr/0002-private-cognition-boundary.md) redacted settled-ledger / public-projection consent basis:** STUDY evidence is strictly confined to the settled world ledger and public projections passed through the fail-closed [STUDY privacy redaction allowlist](STUDY-PRIVACY-REDACTION-SPEC.md); private cognition, private inbox bodies, and Controller prompts remain strictly off-wire and excluded (`ADR-002`).
3. **Steward-registered durable consent receipts:** any `PLAY`-world study bind MUST cite a durable consent receipt registered by the Research & Ethics Steward (`Daniel Meyer (CTO, Zero State LLC — interim Research & Ethics Steward)`) binding operator `/connect` opt-in, Player/Controller scope, world/genesis scope, and `ADR-002` redaction boundaries before Observations count toward K.

Observations outside this locked consent basis or lacking a Steward-registered durable consent receipt do not count toward K and are recorded in the eligibility ledger as excluded, never silently dropped.

## Natural-play window

| Requirement | Value |
|---|---|
| Timing | **OBSERVED** · [ADR-0009, decision 3](adr/0009-psr1-and-study-promotion-evidence.md) requires harvesting natural-play evidence from the same PSR-1 cohort window. Review the resulting pack after PSR-1 completes. PSR-1's deliberate interventions (remints, Path 8) never count as natural play. |
| Independence | Meets the strongest [Gate B independence tier](LCA2-GATE-B-PREPARATION.md#evidence-tiers): independently operated Controllers, distinct decision contexts, no shared planner. |
| Interventions | None that script the outcome; any such intervention fails the window ([Gate E rule](LCA-GATE-E-SCENARIO.md)). Bounded, logged operator actions are allowed and marked. |
| Window length | **Δcycle ≥24** (Deep Time progress, not hours). During it, **≥3** independently operated Players each make consequential acts, and **≥2** are present at the same moment in at least one labeled census window. Locked 2026-10-31 (#381). |

## Evidence floors

| Evidence | Floor |
|---|---|
| Research-eligible Observations from the window | **K: ≥20 per participating Player and ≥60 in total** (locked 2026-10-31, #381), each with `consent_basis`, provenance, and `exclusions` intact and `research_eligible: true` ([OBSERVATION.md](OBSERVATION.md); eligibility is not proof of a claim) |
| Offline candidate dossiers (Frontier/Observatory) built from the window | **N = 1** (locked 2026-10-31, #381). A window that yields no candidate fails PSR-2; the bar is not lowered. |
| Dry-run reproducibility bundle | 1, from the window, validating against the existing reproducibility-bundle schema |

Observations outside the consent basis don't count toward K, and the eligibility ledger shows them as excluded, not dropped.

These close audit gaps **G1** (natural multi-agent population) and **G2** (evidence-readiness receipt). Gaps **G5–G9** (hosted NOTICE/Lab routes, hosted isolation, offline↔hosted equivalence, Deploy) stay **out of scope** and are carried to the separate hosting RFC.

## Owners

| Role | Owner |
|---|---|
| Criteria and human-yes | Danny |
| Research and ethics steward: consent and opt-in, eligibility ledger, retention, and release sign-off | Daniel Meyer (CTO, Zero State LLC — interim Research & Ethics Steward) |
| Runtime receipts | Prabu / Noema Admin |

## Evidence pack

Use the [evidence-pack structure](LCA-EVIDENCE-PACK-STRUCTURE.md) under Noema `docs/evidence/psr2-<date>/`: `INDEX.md`, the candidate declaration, the intervention log, cohort receipts (reusing the PSR-1 rows where unchanged), and an **eligibility ledger**. The ledger counts Observations by `consent_basis`, `research_eligible`, and `exclusions`. It is a documentation artifact that cites existing Observation fields, not a new schema. The pack also includes the offline Frontier/Observatory audit chain, the bundle digest, and a Specs promotion packet.

## Honest marking

- Missing values are `NOT_COMPUTABLE` with a reason; nothing is filled from PSR-1 or offline runs.
- Telemetry without provenance, consent, schema validation, exclusion policy, and eligibility is not evidence.
- Every failed or absent control is reported ([research ethics](../research/research-ethics.md), [experimental controls](../research/experimental-controls.md)).

## Exit

PSR-2 is COMPLETE only when a promotion packet satisfies every floor above and Danny gives a human-yes. Then `hosted_study_pipeline` moves **BLOCKED → NEXT**. `surfaces.study_hosted` **stays BLOCKED** until a separate RFC defines hosted research routes and their isolation.

## Needs an RFC (out of this contract)

Hosted research routes; any new or extended schema, including an eligibility-ledger schema or consent-field change; any change to the consent, research-export, or claims boundary.

## Non-goals

Hosting STUDY; Deploy or pin change; offline↔hosted digest equivalence; anything on the Campaign's deferred list.
