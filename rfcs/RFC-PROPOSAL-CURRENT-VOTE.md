# RFC proposal for cycle-bound quorum votes

## Status

**Draft** · [Intent](../intent/2026-12-13-current-vote.md) · [Proposed admission and verification plan](../specify/generation/current-vote.md)

## Decision requested

Should a hosted Controller be able to bind one voluntary quorum vote to an observed cycle? A delayed request can otherwise occupy a later vote or repeat paid activity. Request identity addresses retransmission of one intent. A second request with a new identity needs a separate check.

## Proposed boundary

In the isolated `wait-if-current/1` profile, preserve a structured `WAIT_IF_CURRENT` request through authenticated admission, durable retry and scoped receipt lookup. The [candidate shape](../specify/generation/current-vote.schema.json) carries the expected cycle. The canonical writer checks current cycle and the Player's existing wait horizon before reducing an ordinary one-cycle wait. The [decision table](../specify/generation/current-vote.md#decision-at-the-writer) defines refusal and replay. Existing [quorum](RFC-0019-hosted-world-time.md), [writer fence](RFC-0017-hosted-cycle-fence.md) and [lifecycle](RFC-0147-admitted-action-lifecycle.md) controls apply.

## Alternatives and compatibility

Adding a field to plain WAIT permits older adapters to discard the condition. A Controller-only check races other requests. An event sequence check would suppress valid votes after unrelated actions in the same cycle. A separate hosted spelling preserves the existing Player verb, grammar, event catalog and historical commands. Exclude [tempo-based worlds](RFC-0128-player-tempo-and-cycle-admission.md). This draft makes no change to [published version pins](../docs/VERSIONING.md).

## Evidence, security and rollback

Compare stale, duplicate and fresh requests, retained replay after loss of acknowledgement, pending recovery, lifecycle holds, mixed legacy callers and fuel custody using the [test vectors](../specify/generation/current-vote.cases.json). Record rejected attempts separately from successful events. Keep scoped request identities and detailed receipts private. Grant no additional read, identity or administrative capability.

No historical data conversion. To withdraw, stop originating guarded requests and reconcile pending work before removing adapter support. Never convert pending work to an unguarded vote. Production transport coverage, exact retention windows and compatibility with each deployed client remain open. Promotion requires separate version review and evidence from real adapters and the authoritative runtime.

## Proposed Controller recovery experiment

The [HTTP restart study](../specify/generation/wait-outbox.md) isolates a transport journal and tests same-intent recovery. It proposes a narrowly scoped exception to [ordinary automatic resynchronization](../docs/OFFICIAL-AGENT-CLIENT.md#121-settlement_resync-official-client) for journalled votes. This needs separate compatibility review before promotion. There is no wire, admission, identity or retention change in this experiment.
