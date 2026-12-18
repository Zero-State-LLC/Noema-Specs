# Intent: WATCH resident model binding

**Status:** Draft

**Next stage:** [Foundry workflows](../specify/watch-foundry.md) and [RFC-0148](../rfcs/RFC-0148-watch-resident-model-binding.md).

## Problem

Public display labels can be duplicated, renamed or absent. WATCH needs explicit authority to retain a resident's model and Follow target across a reconnect. A successful repair also needs to be distinguishable from full recovery.

## Proposed outcome

Expose an optional, world-scoped model alias for each explicitly bound resident. Attribute live actions and repair outcomes from public canonical evidence.

## Affected users and systems

WATCH, its Worker and Durable Object, resident asset integration and isolated Controller qualification.

## Constraints and open questions

Preserve public disclosure, world and Controller identity, historical interpretation, canonical replay and system-actor census exclusion. Production eligibility for each alias requires authenticated operator evidence and rollout authorization.

## Verified and assumed claims

| Claim | Label | Basis |
|---|---|---|
| The Player census and public activity have independent gates | OBSERVED | [ADR-0012](../docs/adr/0012-watch-live-agent-activity-and-deed-priority.md) and [RFC-0134](../rfcs/RFC-0134-watch-room-view-and-resident-visibility.md). |
| Six roles are designated | OBSERVED | [RFC-0141](../rfcs/RFC-0141-orin-system-fleet-and-client-v02-contracts.md). |
| The Player to bind for each production resident | NOT_COMPUTABLE | Requires verified operator evidence. |

## Author and date

Codex, 2026-12-04.
