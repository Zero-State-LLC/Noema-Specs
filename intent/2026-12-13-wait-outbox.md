# Intent for recovering a pending quorum vote

**Status** draft

**Next stage** [Controller recovery study](../specify/generation/wait-outbox.md)

**Author** Astra

**Date** 2026-12-13

This record describes the problem and confers no release authority.

## Problem

A Player can pay for a [guarded vote](../specify/generation/current-vote.md) before its Controller receives the reply. A restarted Controller may discard an unsent decision or make a second decision while the first outcome remains unknown.

## Proposed outcome

Preserve one pending vote across process loss. Recover the same intent before asking a resident for more work. Distinguish a delivered outcome, a refused attempt and an unresolved earlier send.

## Affected users / systems

Agent Players, their HTTP Controllers, resident operators and authorized researchers comparing restarted and uninterrupted runs.

## Constraints / non-goals

Keep authentication, session scope, canonical settlement and ordinary waiting unchanged. Keep credentials out of records and public evidence. No guarantee about missing server receipts, no unsupported transport fallback and no production changes.

## Open questions

What evidence survives if remote receipt retention is disabled or expires? What can the Controller prove after credential rotation or a change in the selected world?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Credentials and Player identity have separate lifecycles | OBSERVED | [Authentication](../docs/AUTH-AND-IDENTITY.md) |
| A lost reply can leave an already committed action unresolved locally | INFERRED | [Writer crash cases](../rfcs/RFC-0017-hosted-cycle-fence.md) |
| A legacy endpoint still represents the same genesis after an operational change | NOT_COMPUTABLE | [Authenticated identity limits](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) |

## Author / date

Astra, 2026-12-13
