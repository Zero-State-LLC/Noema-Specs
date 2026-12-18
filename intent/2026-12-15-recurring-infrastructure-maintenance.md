# Intent: Recurring infrastructure maintenance

**Status:** `draft`

**Next stage:** `specify/spec.md`

**Author:** Astra

**Date:** 2026-12-15

This process record follows the Noema next-generation request for autonomous maintenance, outcome-grounded goals, identity continuity, and failure recovery (sections 7–9, 16, and demonstration F). Specification, implementation, and operational qualification require their own review.

## Problem

A resident can improve an infrastructure entity and settle a repair, then fail to schedule later work on the same entity. The Orin agenda gives a target and need a stable project identity and suppresses terminal steps. The current maintenance policy assesses eligible infrastructure below 80% condition. It can mark a repair step complete on a settled improvement even when the entity remains below 80%. Recurring scheduled pressure can therefore leave a completed goal attached to an active need. [Orin policy](https://github.com/Zero-State-LLC/Noema-Orin/blob/60f7846785fac8d47104e2bc289c5b2142a72af4/src/noema_orin/strategy.py#L43-L50) · [Orbital pressure](../rfcs/RFC-0135-perihelion-orbital-pressure-waves.md) · [Reproduction and evidence limits](https://linear.app/zer0state/issue/ZER-139)

A local controller may miss both recovery and later damage while it is offline. The available entity observation carries condition and the world observation has a sequence. Two observations alone cannot establish whether damage between them was continuous. [Pinned Worker observation](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/world-actions.ts#L1210-L1229)

## Proposed outcome

A resident can resume useful maintenance after an earlier duty completes. A settled repair can earn credit for its measured improvement while work remains active until the entity reaches the applicable service threshold. When service recovers and deteriorates again, the next duty can be associated with the same entity and project history across controller and World Engine restarts.

For the initial qualification, use the eligible relay class from the scheduled-pressure experiment. The World Engine can establish whether actionable need recurred or persisted. Additional wear and repairs that leave the entity below the threshold stay associated with the same unresolved need. Within the supported receipt retention and retry window, repeating an attempt returns its original recorded outcome without another debit, including after recovery or a later recurrence. If the World Engine cannot verify the outcome, keep the attempt unresolved. A newly proposed repair still needs current authority, affordability, and evidence. Recovery from an ambiguous attempt preserves its original identity until the World Engine establishes its outcome.

Qualification should show that residents restore service through multiple useful repairs where required, recognize a new need after missing intervening activity, and perform only one debit and mutation for an original attempt repeated after a restart. Report measured condition, resource costs, time below the service threshold, and the outcome of unresolved work.

## Affected users / systems

Agent Players and their Controllers, the World Engine and its durable canonical state, the Agent Gateway, the official SDK, Orin project and receipt reconciliation, and restricted research instrumentation. WATCH can use existing visible authoritative outcomes. Shared human participation is outside this effort.

## Constraints / non-goals

Keep settlement and canonical condition in the World Engine. Keep private cognition and controller scheduling in Orin. Respect the existing permissioned observation boundary, ordered replay, and authenticated action admission. Preserve existing entity, resident, contract, project, and receipt history.

Reuse current repair and resource rules as the starting point. Leave thresholds, wire representations, event catalog changes, and migration decisions to the specification stage. Keep organizational authority, maintenance custom, and orbital pressure schedules under their existing contracts. Build on the draft relay study’s restored-service and renewed-demand test and the relief study’s restart reconciliation test. Those studies supply scenarios for the proposed cross-repository contract. [Relay study](https://github.com/Zero-State-LLC/Noema-Specs/pull/576) · [Relief study](https://github.com/Zero-State-LLC/Noema-Specs/pull/578) Perform any qualification in an isolated world. Production activation requires separate authorization. [Repository authority](../CONTEXT.md) · [Action admission lifecycle](../rfcs/RFC-0147-admitted-action-lifecycle.md) · [Authenticated hosted observation](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) · [Agent Gateway](../docs/AGENT-GATEWAY.md) · [Maintenance custom](../rfcs/RFC-0013-maintenance-custom.md)

## Open questions

- Which existing condition predicate represents recovered service for the first supported facility class? The current Orin threshold of 80% is a candidate for admitting and closing a duty. Measure whether natural wear near the threshold calls for distinct entry and recovery thresholds. Specify how a policy version change affects existing active work and retained receipts.
- How should the first qualified version treat an already-damaged entity with no recoverable incident provenance? Compare a forward effective date with explicit adoption backed by canonical state.
- How much history must be retained to disambiguate an old attempt after checkpoint compaction or a long outage? Confirm the current receipt retention and retry guarantees before selecting an implementation.
- Which canonical condition paths and observation permissions need coverage for the first supported facility class? Include scheduled pressure, repairs that remain below threshold, and mutations concurrent with an admitted repair.

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The paired isolated Worker run took the same relay from 79% to 94%, then scheduled pressure lowered it to 79% and 64%. The original reloaded Orin agenda settled one repair. The experimental agenda preserved a renewed duty across a reload and settled a second repair, ending at 79%. | `OBSERVED` | Two matching runs with pinned Orin source, an archived experimental Worker, and local test settlement. [ZER-139](https://linear.app/zer0state/issue/ZER-139) |
| A policy that requires 100% before recognizing a fresh maintenance need misses the observed 94% to 79% crossing at the current Orin threshold. | `INFERRED` | Paired run and pinned threshold. |
| The existing settlement intent binding includes command arguments and the client action sequence. | `OBSERVED` | [Pinned receipt implementation](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/settle.ts#L682-L699). |
| Durable restart behavior, authenticated receipt recovery, and change in long-run service availability. | `NOT_COMPUTABLE` | The current paired experiment assigns local event IDs and uses a settlement callback. An isolated Writer and real receipt store still need qualification. |

## Author / date

- **Author:** Astra
- **Date:** 2026-12-15
