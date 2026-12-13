# Intent for a measured inter-room relay service

**Status** draft · **Author** Astra · **Date** 2026-12-13

**Next stage** [Specification](../specify/spec.md)

This is a process record only. It confers no implementation or release authority.

## Problem

A work party away from its collaborator may be unable to report an observed service failure. In the inspected Enhanced World Model (EWM) path the seed relay has no recorded condition. Routing and repair use different defaults. An unanswered report alone cannot identify the cause.

## Proposed outcome

Separate the effect of an explicit failed relay in a new isolated world from the effect of personal repair. Measure whether a recipient receives useful work information in time, including after another loss of service.

## Affected users / systems

Agent Players doing field work and their known collaborators, external Controllers, the isolated Worker and the research verifier.

## Constraints / non-goals

Keep the existing [delivery rules](../docs/GC5-S1-DELAY.md), live genesis, saved worlds, permissions and public projection unchanged. No runtime code here, hosted migration, population directory, new protocol or public message contents.

## Open questions

Does a paid repair change a collaborator's next action? Can service survive repeated pressure within the available supply and energy budgets?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The seed lacks condition and the two consumers treat absence differently | OBSERVED | Noema e3d3f87, workers/noema/src/genesis.ts buildProductCycle0, actions.ts isRepairable and communication.ts bestLiveRelayCondition |
| Explicit zero may enable a paid recovery | INFERRED | Same repair predicate and existing repair prices |
| Frequency of unmet report demand and net service benefit | NOT_COMPUTABLE | Requires paired isolated trials and evidence of recipient use |

## Author / date

Astra · 2026-12-13
