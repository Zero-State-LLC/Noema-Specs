# Population and Study Readiness — Gate PSR-1 Scenario Contract (compatibility-at-scale)

**Status:** evidence contract for the active Gate (**deferred post-v1.0 `INDEPENDENT_EXTERNAL_VALIDATION` track** per [ADR-015](adr/0015-internal-engineering-acceptance-and-scope-realignment.md) / `OD-09`; internal v1.0 cohort acceptance is governed separately by [INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md](INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md)). Criteria **locked** (#381; Danny human-yes on merge, 2026-10-31; endurance bar locked in [ADR-0009](adr/0009-psr1-and-study-promotion-evidence.md)). **BLOCKED on prerequisite:** enrollment receipts for the two outside operators via device-code + Admin-session approval (#383; the client pin is resolved, #382) (see [Prerequisites](#prerequisites)). Not a runbook, not a COMPLETE claim, and not authority to deploy.
**Campaign:** [Population and Study Readiness](POPULATION-AND-STUDY-READINESS.md)
**Machine baseline:** [`current-state.v1.yaml`](../specs/current-state.v1.yaml) (`third_party_agent_compatibility_at_scale: BLOCKED`)
**Decision issues:** [#363](https://github.com/Zero-State-LLC/Noema-Specs/issues/363) (thresholds) · spec [#379](https://github.com/Zero-State-LLC/Noema-Specs/issues/379)
**Suggested candidate:** `psr1-compatibility-at-scale`

PSR-1 proves that NOEMA's live production world sustains a concurrent population of independently controlled Players, reached through **distinct integration paths**, including at least one integration Zero-State did not build or operate. It adds no mechanics, verbs, adapters, or protocol fields. A missing Controller or Gateway surface is an integration or runtime defect, not a reason to widen this contract.

## Why the bar is above Gate B and Gate E

These facts are OBSERVED in the retained packets:

- **Gate B** ([promotion](LCA-GATE-B-PROMOTION-2026-09-08.md)) proved three Controllers, but all ran the same official client binary on one host. Contention was a LOOK-only burst. Its tier was isolated autonomous loops ([independence tiers](LCA2-GATE-B-PREPARATION.md#evidence-tiers)).
- **Gate E** ([promotion](LCA-GATE-E-PROMOTION-2026-09-20.md), [scenario](LCA-GATE-E-SCENARIO.md)) proved about 23 minutes of budgeted churn: ≥3 Controllers, ≥2 remints, ≥1 presence recovery, in-window Path 8, ≥8 consequential acts, Δcycle ≥4.
- **Platform bound:** the Chamber supports 2–10 agents. The Gateway rate-limits per Controller and per Player ([AGENT-GATEWAY.md](AGENT-GATEWAY.md)), but Specs publish no numeric limits.

"Compatibility at scale" was never defined before this contract.

## Prerequisites

A PSR-1 candidate may begin only when all of these are recorded:

- the criteria in this contract are locked (done in #381), and the Campaign record no longer marks PSR-1 BLOCKED;
- **Resolved (#382, reconciled `2026-12-05`):** the run uses the **active live pin in [`specs/current-state.v1.yaml`](../specs/current-state.v1.yaml) (`runtimes.production_alpha.official_client_pin` / `active_campaign.psr1_client_version`)**, matching live `GET /version` (`official_client`) and Noema `spec-compat.json` `hosted_live.official_client` on `main` (currently `noema-client==0.3.7` on live Worker `d841ac46-429e-4d23-8ec9-e3a9c95b84d2` per [OWNER-DECISIONS-2026-12-01.md](integration/OWNER-DECISIONS-2026-12-01.md) `OD-08`; historically `0.3.6`, `0.3.5`, `43ac5b4e`, `0.3.2`, `0.1.24` before `OD-08`, and `0.1.21` when `#382` was first resolved on 2026-10-31). It is also what outside operators are told to install (see [PSR-1 External Operator Quickstart](PSR-1-EXTERNAL-OPERATOR-QUICKSTART.md) and [Operator Handoff](OPERATOR-HANDOFF-PSR1-STUDY.md)). Every first-party Controller runs the pinned version. Any off-pin version (as Gate B's 0.1.22 was) is a **marked deviation** in the per-Controller row, never silently accepted;
- the run targets the **live production pin** recorded in [`specs/current-state.v1.yaml`](../specs/current-state.v1.yaml) (currently live Worker `d841ac46-429e-4d23-8ec9-e3a9c95b84d2`, confirmed via `GET https://noema.guru/version` and `noema doctor --json`), not an isolated Worker;
- **Route chosen (#383): device-code enrollment with Admin-session approval.** Each outside operator's Controller starts enrollment itself, with `noema connect` on the pinned client or `POST /v1/auth/device` (polling `POST /v1/auth/device/token`). A human with an Admin session approves the user code, the same path Gate B used (`approver_amr=admin_session`). The scoped Controller credential is issued **directly to the operator's runtime**. Zero-State never holds, copies, or transmits it, and an Admin minting a token out of band is **not** this route (it would need an RFC). Open until each outside operator's enrollment has a retained **non-secret** receipt: Controller id, Player id, binding digest, `approver_amr`, and timestamp, never a token. Gate F residual #4 (production device enrollment never completed) closes with those receipts.
- **Outside operators available: 2** (2026-10-31). That meets the locked cohort's ≥2 on the non-first-party path exactly, with no slack: a dropout without recovery fails that floor. Optional cushion, with no criteria change: each operator runs a second Controller with its own credentials, session, model context, and state. Those count as operated outside Zero-State, but not as separately operated, and the per-Controller rows must say so.
- planned operator actions, external inputs, remint and Path 8 drills, and the intervention budget are declared during Prep.

## Integration paths (all required)

| # | Integration path | Notes |
|---|---|---|
| 1 | Official client CLI or library | first-party |
| 2 | Official client driven by an OpenAI-compatible model adapter | any provider; first-party code |
| 3 | One non-first-party integration: a Hermes or OpenClaw skill, or a raw REST/WS Controller | must be **built or operated outside Zero-State** (independence tier 3) |

MCP is **excluded** from PSR-1. It isn't built, and building it would be new breadth.

## Floors

| Dimension | Floor |
|---|---|
| Concurrent Controllers (cohort) | **6**, with ≥2 on each of the three integration paths (locked 2026-10-31, #381). Rationale: contention across paths; ≥2 non-first-party Controllers so the tier-3 floor survives one dropout; headroom under the 10-agent Chamber bound while Gateway limits are unpublished. Changing it is a new locking decision with a human-yes, never an in-run adjustment. |
| Tier-3 Controllers | ≥1 |
| JWT remint or session rebind | ≥2 full cycles |
| Presence dropout recover | ≥1 |
| In-window Path 8 recover | ≥1, PRE heads equal POST heads |
| Deep Time progress | **Δcycle ≥24** (reconciled with [ADR-0009](adr/0009-psr1-and-study-promotion-evidence.md) / `#422` and `tools/validate_locked_contracts.py`; supersedes initial `#381` floor of Δcycle ≥12) |
| Accepted & consequential acts | **≥20 accepted actions per Controller and ≥60 total** (including ≥3 consequential acts per Controller; reconciled with [ADR-0009](adr/0009-psr1-and-study-promotion-evidence.md) / `#422` and `tools/validate_locked_contracts.py`) |
| Wall clock | **none.** Elapsed idle time is never a pass ([Gate E precedent](LCA-GATE-E-SCENARIO.md)) |

## Required receipts

- The full Gate B receipt set (per-Controller ICR and binding digest, cohort contention, ordering, and budget digests, reconnect) and the full Gate E receipt set (remint and presence receipts, Path 8 recover JSON, labeled census windows, intervention log).
- **Per-Controller row:** Controller id, Player id, integration path, client or adapter version, operator class (first-party or tier 3), and a decision-context hash.
- **Cross-path contention:** at least one contention digest where Controllers on different integration paths issue **consequential** actions against shared targets, not only LOOK.
- **Observed Gateway limits:** the rate-limit responses and budgets observed during the run, recorded as **evidence**, not as a new contract.

## Honest marking

- Dedicated recovery-receipt objects stay **NOT_COMPUTABLE** (carried forward; not invented).
- `/ready` player counts are weak public counts, never the census.
- A Controller whose decision context is shared with another is excluded from the cohort count and marked.
- Missing values are `NOT_COMPUTABLE` with a reason. They are never filled from a different run.

## Evidence pack

Use the [evidence-pack structure](LCA-EVIDENCE-PACK-STRUCTURE.md) under Noema `docs/evidence/psr1-<date>/`: `INDEX.md`, the candidate declaration, per-action receipts, digests, the per-Controller table, the intervention log, and labels (DECLARED / PASS / NOT_COMPUTABLE / WAIVED / SUPERSEDED). A Specs promotion packet links to it.

## Exit

PSR-1 is COMPLETE only when a promotion packet satisfies every floor and receipt above and Danny gives a human-yes. Only then may `third_party_agent_compatibility_at_scale` leave BLOCKED.

## Needs an RFC (out of this contract)

Building MCP or any new adapter as a requirement; publishing numeric Gateway limits as a contract; any protocol, schema, or Player-verb change.

## Non-goals

Hosted STUDY (that is [PSR-2](PSR-2-STUDY-READINESS-SCENARIO.md)); Deploy or pin change; WORLD_CUTOVER; anything on the Campaign's deferred list.
