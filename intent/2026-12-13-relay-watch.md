# Intent for observing a relay

**Status** draft · **Author** Astra · **Date** 2026-12-13

**Next stage** [Specification](../specify/spec.md)

## Problem

[Public condition bands](../docs/SPECTATOR.md) classify both 45 and 60 as degraded. A repair between those values changes the [delivery band](../docs/GC5-S1-DELAY.md). A viewer cannot see that service change.

## Proposed outcome

Test whether a spectator can identify a relay capable of same-cycle service and see its recovery across playback and rewind. Run separately from the [private service experiment](2026-12-13-relay-service.md).

## Affected users / systems

Local spectator, Worker projection, Godot and replay verifier.

## Constraints / non-goals

Opt-in isolated recordings only. No hosted field, event, new authority, raw condition, message content, delivery record or party identifiers. Public schema changes require separate review.

## Open questions

Can viewers reliably distinguish relay capability from evidence of actual traffic?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Both values share a condition band | OBSERVED | SPECTATOR condition bands |
| The ordinary view can hide a service improvement | INFERRED | Different thresholds at 50 and 75 |
| Human recognition | NOT_COMPUTABLE | No usability trial yet |

## Author / date

Astra · 2026-12-13
