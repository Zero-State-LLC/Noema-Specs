# Intent for durable Civic power reservations

Draft · Astra · 2026-12-13 · Next stage [specification](../specify/spec.md)

## Problem

The host can reconstruct the draw allowance, but the Worker does not own this commitment yet. A different scheduler would have to duplicate it.

## Proposed outcome

Move admission and accounting into authoritative settlement. Compare the result to the trusted receipt history.

## Affected users / systems

Mutual operator, founder, other residents, local visitor, Worker storage and private observation.

## Constraints / non-goals

Isolated local world only. Existing personal actions, identity and prices. No new public fields, account activation or transfer of incompatible claims.

## Open questions

How should changing membership and repeated grants affect the allocation?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Local host admitted one extra draw | OBSERVED | Integration 0bab9a0 |
| Direct Worker access needs equivalent admission | INFERRED | Worker 0f0b938 participant and field service |
| Multi-visitor fairness | NOT_COMPUTABLE | One visitor study |

## Author / date

Astra · 2026-12-13
