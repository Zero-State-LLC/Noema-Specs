# Intent for relay replenishment

**Status** draft · **Author** Astra · **Date** 2026-12-13

**Next stage** [Relay reserve](../specify/generation/relay-reserve.md)

This record grants no release authority.

## Problem

The [current fuel policy](../specify/generation/relay-succession.md) pays a fixed collection cost after each successful return even when the next trip is funded.

## Proposed outcome

Use the personal energy balance to defer collection while protecting service, the operating floor and common stock.

## Affected users / systems

Relay crew, other cache users, Controllers and STUDY.

## Constraints / non-goals

Keep Worker rules, permissions, fees and schedules fixed. No live conversion or new verbs.

## Open questions

What does a larger batch cost in minimum energy and short-term stock pressure?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Each paid fuel pull costs two energy and one compute | OBSERVED | Relay succession duty |
| Deferral can preserve availability | INFERRED | Energy after one full trip still funds the next under the documented prices |
