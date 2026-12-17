# Intent: Scoped Controller receipt recovery

**Status:** `draft`

**Next stage:** `specify/spec.md`

**Author:** Astra

**Date:** 2026-12-16

This intent records the desired outcome and evidence for the later contract work.

## Problem

Durable SDK commands and Orin journals survive a Controller restart. Today a restarted process retaining the original Controller identity must submit the command again to obtain its outcome through the public command path, or retain an unresolved action. An exact replay can settle an action if the Writer has no receipt. A fresh read-only observation establishes the current genesis at the time of the read. It does not establish which genesis produced a historical receipt. The existing Writer receipt lookup matches World, Player, idempotency key and intent digest. Its result does not prove genesis or Controller custody to a separately authorized recovery client.

## Proposed outcome

An authenticated Controller can recover an already committed outcome for an exact pending command through the canonical Writer without submitting the command. Recovery binds World, genesis, Player, Controller and exact intent. A verified outcome may close the matching private journal entry. A lookup without sufficient evidence preserves an unresolved entry and confers no permission to execute or retry. A lookup naming a genesis that is no longer current says so without disclosing receipts. The Controller can then move the entry to historical custody instead of waiting indefinitely in its current journal. Repeated lookup preserves the authoritative state and all receipt and event counts.

## Affected users / systems

Orin resident Controllers, the official Controller SDK, the hosted Gateway and Worker, the canonical PostgreSQL Writer, and qualification clients. The surface is private to the authorized Controller scope.

## Constraints / non-goals

Keep the existing action envelope, settlement fingerprint, historical receipt bytes and retry behavior compatible. Retain any additional provenance with the original settlement. Legacy rows without positive scope evidence remain historically readable under their existing contracts. Recovery authorizes no game action or new world mutation. Distinguish confirmed, unresolved, genesis-not-current and access failures without leaking another Controller's receipt or receipt existence. Keep secrets and raw private state out of public WATCH. A server-side mutation fence for a fresh command and the retention window for historical lookup require separate contract decisions.

## Open questions

Which first-class Writer record should carry immutable receipt genesis and Controller provenance? The investigation should compare additive receipt metadata and a separate atomic companion record on the current migration path. How long should recovery metadata remain available? Incident and retirement behavior must be specified before a public capability is admitted. A bounded prototype can handle positively retained committed outcomes first.

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The SDK can freeze and restore exact HTTP envelopes under World, Player, Controller and endpoint scope. | `OBSERVED` | [noema-client #106 exact merge](https://github.com/Zero-State-LLC/noema-client/commit/8a8465c03e8196261c0c4ab67b299891005b544d) |
| The Writer's current lookup uses World, Player, key and digest. The canonical settlement table has a writer generation column and no stored genesis column. | `OBSERVED` | [Command-receipt RPC](https://github.com/Zero-State-LLC/Noema/blob/805c3bea20ce69269abcc10ef1610b91426a7615/supabase/migrations/20261130030000_noema_command_settlement.sql#L129) · [Settlement table](https://github.com/Zero-State-LLC/Noema/blob/805c3bea20ce69269abcc10ef1610b91426a7615/supabase/migrations/20260813233000_noema_atomic_canonical_settlement.sql#L18) |
| The hosted test recovered six forced Controller exits after an authoritative commit and preserved receipt counts on replay. | `OBSERVED` | [Hosted Workerd and Writer receipt](https://github.com/Zero-State-LLC/Noema/actions/runs/49881225748/job/153717062182) |
| Current Orin journals leave orphaned actions unresolved on a new session. | `OBSERVED` | [Orin source on exact main](https://github.com/Zero-State-LLC/Noema-Orin/blob/a89f3b059a9f3d3a8f4ad982a6c6627de01a5aba/src/noema_orin/players.py#L450) |
| The accepted observation identity contract takes `genesis_id` from loaded WorldMeta. Contract acceptance is not deployed support. | `OBSERVED` | [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) · [Observation identity schema](../specs/observation-identity.v1.schema.json) |
| After a disposable genesis-pointer change, the fixture lookup for the formerly valid genesis returns the same unresolved result as a missing receipt. | `OBSERVED` | [Hosted receipt job](https://github.com/Zero-State-LLC/Noema/actions/runs/49958813229/job/153988653951) · [Assertion](https://github.com/Zero-State-LLC/Noema/blob/8bf76b88c8f3c5d6232193fb4e7660aeebac623a/workers/noema/scripts/prepared-genesis-verification.mjs#L177) |
| The fixture Gateway maps an unavailable Writer and invalid or oversized replies to the unresolved result. | `OBSERVED` | [Fixture route](https://github.com/Zero-State-LLC/Noema/blob/8bf76b88c8f3c5d6232193fb4e7660aeebac623a/workers/noema/scripts/gateway-route.mjs#L175-L240) |
| Once loaded WorldMeta reflects the Writer head, a result decided only from that head and the requested genesis discloses no more than read-only observation to a caller also admitted to observe that World. During a switch it can report the change before observation does. It lets a Controller stop waiting on a formerly valid genesis. | `INFERRED` | The observation contract above and the receipt-independent decision rule. |
| Scope-aware retained provenance can support committed-outcome resolution without interpreting absence as a terminal result. | `INFERRED` | Current Writer receipt data and the bounded isolated renewal recovery evidence support prototyping. |

## Author / date

- **Author:** Astra
- **Date:** 2026-12-16
