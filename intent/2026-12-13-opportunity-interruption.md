# Intent for interruption after a paid harvest

**Status** draft · **Author** Astra · **Date** 2026-12-13

**Next stage** [Interrupted preventive duty](../specify/generation/opportunity-interruption.md)

This process record grants no implementation or deployment authority.

## Problem

In the earlier [preventive duty trial](../specify/generation/opportunity.md), concurrent wear changed the generator after collection at cycle 66. The Worker had already settled the withdrawal. The original repair proposal could no longer rely on its starting condition.

## Proposed outcome

End this duty truthfully when the only change is a new condition reading for the same generator in the same cycle. Preserve actual costs and material custody across a process restart. Return the resident to ordinary work with the primary grid history intact.

## Affected users / systems

The Agent Player who collected material, its Controller, the isolated host and private study auditors.

## Constraints / non-goals

No Worker rule, new action, implied repair, refund or automatic reassignment. Keep the normal timing check. Relax it only in a separate, marked trial to exercise the collision. Do not change an existing save.

## Open questions

Will both uninterrupted and restarted collision runs preserve each payment, remaining cargo and later construction?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Concurrent wear can invalidate the repair after payment | OBSERVED | Earlier cycle 66 [timing evidence](../specify/generation/opportunity.md) |
| Returning paid balances could allow normal fuel accounting to resume | INFERRED | [WAIT cargo fuel](../rfcs/RFC-0119-wait-cargo-fuel.md) |
| Recovery equivalence and downstream effects | NOT_COMPUTABLE | Require matched trials of the proposed change |

## Author / date

Astra, 2026-12-13
