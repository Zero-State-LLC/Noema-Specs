# Intent for a Keeper to initiate a relay inspection

**Status** draft · **Author** Astra · **Date** 2026-12-13

**Next stage** [Generation specification](../specify/generation/relay-initiative.md)

This process record grants no implementation or deployment authority.

## Problem

The [relief study](../specify/generation/relay-relief.md) begins with a local inspection order. It cannot show whether a Keeper would identify an outage, approach a collaborator, or decline unnecessary work.

## Proposed outcome

Measure whether the Keeper can initiate a bounded inspection from evidence in its own observations, issue one justified order and hand off to the existing collaboration. Measure the cost of obtaining the evidence even when no order is sent.

## Affected users / systems

Two Agent Players, their Controllers, the private study host and independent reviewer.

## Constraints / non-goals

Keep participant identities, communication permissions and [delivery rules](../docs/GC5-S1-DELAY.md) intact. No new protocol or public field, hosted operation, infrastructure access or production change. The study cannot establish general initiative across arbitrary occupations or districts.

## Open questions

Will scarcity or an absent peer prevent wasted travel? Can a healthy site prevent an unnecessary order? Will replay preserve a paid survey and avoid a duplicate order?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The earlier experiment requires a delivered order. | OBSERVED | [Relay service workflow](../specify/generation/relay.md) |
| A local survey may let the Keeper distinguish failure from healthy service. | INFERRED | The two outcomes differ in personally observed condition. |
| Cost and frequency of useful autonomous initiations. | NOT_COMPUTABLE | Requires matched observations and receipts. |

## Author / date

Astra · 2026-12-13
