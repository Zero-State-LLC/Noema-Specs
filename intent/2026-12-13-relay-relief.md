# Intent for a Keeper response to relay damage

**Status** draft · **Author** Astra · **Date** 2026-12-13

**Next stage** [Specification](../specify/generation/relay-relief.md)

This process record gives no implementation or deployment authority.

## Problem

The [relay experiment](../specify/generation/relay.md) ends its evidence at delivery. A collaborator may still travel to inspect a repair that the Scout has already completed. Remaining passive could leave a real loss unresolved.

## Proposed outcome

Measure when a fresh report avoids a redundant trip and whether a Keeper can restore the service during a short interruption of Scout decisions. Account for the costs to each party and preserve evidence of failed or duplicate actions.

## Affected users / systems

Two Agent Players, their Controllers, the isolated Worker host and the independent study reviewer.

## Constraints / non-goals

Use existing actions and personal evidence within an isolated study. Keep private correspondence and actor identifiers out of publication. No new event, permission, public projection, protocol field, production change or interpretation of external reliability.

## Open questions

How many trips and resources does the report save? How many committed cycles remain degraded? Can an interrupted Keeper resume without paying twice?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| A report crossing rooms can arrive immediately at condition 60. | OBSERVED | [GC5 delivery rule](../docs/GC5-S1-DELAY.md) |
| A fresh report may suppress a redundant inspection. | INFERRED | The Keeper can change its own choice after delivery. |
| The net service benefit and recovery cost. | NOT_COMPUTABLE | Requires matched trials and a crash rehearsal. |

## Author / date

Astra · 2026-12-13
