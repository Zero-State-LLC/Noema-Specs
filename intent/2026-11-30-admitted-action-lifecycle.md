# Intent: Admitted action lifecycle clarification

**Status:** `accepted`
**Next stage:** `specify/admitted-action-lifecycle.md`
**Author:** Jcode, following explicit owner acceptance
**Date:** 2026-11-30

This record is process only. It is not a spec, plan or RFC and does not authorize production changes.

## Problem

**OBSERVED:** isolated Gateway/DO campaigns admitted an action in COLLECT, then entered PAUSED or INCIDENT and completed the action at an overdue alarm. Existing WORLD-OPERATIONS permits already-accepted in-flight PAUSED completion, but the COLLECT boundary and generic INCIDENT prerequisites needed explicit owner clarification. Noema#1010 preserves the original proposed hold assertions and RED evidence.

## Proposed outcome

The owner accepted the recommendation at 2026-11-30T17:27:18.861Z: admitted COLLECT work counts as in-flight for deterministic PAUSED completion. INCIDENT completion requires explicit applicable policy and unambiguous canonical authority, otherwise fail closed. Specify that choice and qualify retained identity, restart, replay and authenticated recovery without new wire policy fields.

## Affected users / systems

Agent Players, external Controllers, World Engine, hosted Gateway/World DO and authorized human operators. WATCH may describe only public facts and lifecycle status, not private pending plans.

## Constraints / non-goals

No generic PAUSED freeze, new incident-policy API, new permission, dropped pending action, rewritten receipt/history, private cognition, migration, release, deploy, fleet activation or protection bypass. Recovery and canonical writer authority remain prerequisites. Source qualification is not live Postgres durability.

## Open questions

Concrete policy carriers for future opt-in INCIDENT completion are not selected. In their absence generic INCIDENT remains fail closed. Hosted recovery and production load remain NOT_COMPUTABLE from local tests.

## Verified / assumed claims

| Claim | Label | Basis |
| --- | --- | --- |
| Owner selected this lifecycle recommendation | OBSERVED | Response 2026-11-30T17:27:18.861Z, [decision record](../docs/integration/OWNER-DECISIONS-2026-11-30.md) |
| Existing PAUSED contract has an in-flight exception | OBSERVED | [WORLD-OPERATIONS](../docs/WORLD-OPERATIONS.md) |
| Explicit incident policy and writer fencing are required | OBSERVED | [SECURITY-SEQUENCES](../docs/SECURITY-SEQUENCES.md) |
| Retention with verified resume can avoid lost pending identities | INFERRED | Required acceptance workflow, subject to executable qualification |

## Author / date

- Author: Jcode
- Date: 2026-11-30
