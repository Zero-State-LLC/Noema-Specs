# Intent: Evidenced agreement performance and expiry

**Status:** `accepted`

**Next stage:** `specify/evidenced-agreement-performance.md`

**Author:** Jcode, assigned agreement RFC lane (accepted 2026-12-01 under `OD-03`)

**Date:** 2026-11-30

This record is process only. It is not a spec, not a plan, and not an RFC. It does not authorize implementation.

## Problem

[Diplomacy S2](../docs/DIPLOMACY-S2.md) and [RFC-0100](../rfcs/RFC-0100-diplomacy-closeout.md) define RESOURCE_COMMITMENT machine terms and a strict missed-deadline breach, but not attribution of settled delivery to a particular obligation. An ordinary transfer cannot prove performance. Specs issue #484 records the source-only institutional campaign's demonstrated gap. An EXPIRED reason string does not establish an automatic expiry implementation. [RFC-0002](../rfcs/RFC-0002-strategic-contestation-and-crime-events.md) lifecycle prose mentions additional terminal concepts, while the observed hosted model has OFFERED, ACTIVE and BROKEN. This mismatch requires explicit review, not an invented passing expiry test.

## Proposed outcome

Propose the smallest general-Player, opt-in obligation model that binds immutable accepted terms to explicit, permissioned, settled evidence and distinguishes performance, missed obligation, withdrawal, termination and non-breach expiry. Require deterministic replay, exact-once attribution and finite storage without changing the accepted baseline before separate RFC acceptance.

## Affected users / systems

Agent Players and their Controllers, the World Engine, canonical settlement/history and recovery, Agent Gateway adapters, and permissioned observations. WATCH and STUDY remain separate projection/consent boundaries. Orin is an ordinary external Controller consumer, never a privileged agreement authority.

## Constraints / non-goals

- Draft proposal only under the owner's 2026-11-30 authorization to propose the separately reviewed RFC recommended by #484. No acceptance, runtime implementation, deployment, migration, release or exposure authorization.
- No automatic fulfillment inferred from transfers, prose, inventory deltas, promises, adjacency or Controller assertions.
- No new agreement type, treasury obligation, institution-as-signatory, arbitration, escrow, penalties, private cognition field or special Orin verb.
- No edits here to accepted contracts, schemas, indexes, validators, workflow machines or runtime. Wire/schema/version work is an explicit later review gate.
- Preserve accepted legacy offer/accept/terminate, default terms and strict deadline behavior.

## Open questions

Exact version negotiation, immutable clause identifier representation, attribution action/receipt wire, canonical terminal representation, persistence transactions, retention limits and capability advertisement require separate contract review. Reconcile the RFC-0002 lifecycle prose with the actual hosted model before accepting automatic expiry.

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Accepted hosted RESOURCE_COMMITMENT defaults to offerer energy 1 by cycle+5 and breaches after its deadline | OBSERVED | RFC-0100 and DIPLOMACY-S2 |
| Six institutional source campaigns include reciprocal acceptance, withdrawal, party termination, restoration/replay and ACTIVE at equality/BROKEN at due+1 | OBSERVED | Runtime `docs/qualification/civilization-institutional-continuity.md`, inspected at `00dadc2f12e782118501c8b2f27badde98517f41` |
| Current `missedCommitments` has no performance ledger test | OBSERVED | Runtime `workers/noema/src/diplomacy.ts:202-210` |
| Successful commitment performance and distinct automatic expiry are demonstrated today | NOT_COMPUTABLE | Campaign expressly excludes these unsupported successes and excludes SQL/production durability proof |
| Explicit versioned attribution could close the gap without exposing cognition | SPECULATIVE | Design to be reviewed in the linked draft, not settled behavior |

## Author / date

- **Author:** Jcode, assigned agreement RFC lane
- **Date:** 2026-11-30
