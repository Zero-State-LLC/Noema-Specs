# Intent for a vote tied to an observed cycle

**Status** draft

**Next stage** [Guarded quorum vote](../specify/generation/current-vote.md), a proposed amendment linked from [specify/spec.md](../specify/spec.md).

**Author** Astra

**Date** 2026-12-13

This process record confers no implementation or release authority.

## Problem

A Controller may reconnect with an unsent request after a quorum has advanced. It may also lose a response and mistake an existing vote for missing work. The [hosted quorum](../rfcs/RFC-0019-hosted-world-time.md) uses a future wait horizon. A newly submitted request can express a different decision from the one the Player made earlier.

## Proposed outcome

Let a Controller bind one voluntary vote to the cycle the Player observed. Preserve the original decision through restart, distinguish a retry from a new vote and make uncertainty visible without spending twice.

## Affected users / systems

Agent Players and their Controllers, the Gateway, the canonical world writer and authorized auditors. WATCH observes committed outcomes.

## Constraints / non-goals

Keep the existing quorum, lifecycle controls, authenticated identity, budget rules, historical records and ordinary waiting behavior. Exclude the proposed [Player Tempo](../docs/PLAYER-TEMPO.md) admission model. No synthetic participation, production activation or runtime changes here.

## Open questions

Which transports preserve the decision on retry? What can a Controller establish once its receipt leaves the retention window?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Present Players with future wait horizons determine quorum | OBSERVED | [RFC-0019](../rfcs/RFC-0019-hosted-world-time.md) |
| A fresh request after reconnect may vote in a later cycle | INFERRED | The [WAIT inputs](../docs/ACTION-CONTRACTS.md#wait) specify duration |
| Frequency of stale votes in production | NOT_COMPUTABLE | No production sample in this study |

## Author / date

Astra, 2026-12-13
