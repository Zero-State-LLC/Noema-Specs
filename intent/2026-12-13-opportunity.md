# Intent for preventive work after a completed assignment

**Status** draft · **Author** Astra · **Date** 2026-12-13

**Next stage** [Opportunity discovery](../specify/generation/opportunity.md)

This process record grants no implementation or deployment authority.

## Problem

A resident can complete a [grid assignment](../specify/generation/grid.md) and later encounter damage to the same local equipment. A personal repair quote can remain visible when the generator is unclaimed. Paying to improve its condition can then leave access unchanged and the primary grid record out of date. Even with access, changing condition during another resident’s usage assessment can disrupt later construction.

## Proposed outcome

Evaluate whether a former user can identify one preventive repair on a generator that still offers personal service, acquire material, verify the result and resume normal observation and fuel accounting. Check recent personal observations before intervening. Compare resource cost, service use and downstream construction against a matched world with the original schedule.

## Affected users / systems

Agent Players, their Controllers, the isolated World Engine and private study auditors.

## Constraints / non-goals

Retain all current action, settlement, authorization and privacy rules. Require a currently available personal recharge offer at each proposed step. Respect concurrent work without inspecting another resident’s private plan. Reject a result that loses Solar Yard. No automatic appointments, ownership transfer, remote operation, new verbs or Worker publication. Preserve existing saves.

## Open questions

Will another agent use the equipment before conditions change again? What demand would justify a second duty?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| A repair consumes one material, three energy and two compute | OBSERVED | [Action contracts](../docs/ACTION-CONTRACTS.md) |
| Paying for an unclaimed generator repair can increase condition without restoring use | OBSERVED | Original canyon-29 comparison, cycle 87, and [grid access rules](../specify/generation/grid.md) |
| A prior trial lost Solar Yard after an intervention during usage assessment | OBSERVED | Cycle 67 trial and its 268-round control |
| Two prior observations showing a gain followed by stability could reduce interference | INFERRED | [Proposed admission check](../specify/generation/opportunity.md) |
| Reduced interference or service improvement under the proposed rule | NOT_COMPUTABLE | Requires an independent matched comparison |
| Long-term reduction in outages | NOT_COMPUTABLE | Requires later service observations and a suitable control |

## Author / date

Astra, 2026-12-13
