# Recovering one HTTP quorum vote after restart

**Draft** · [Intent](../../intent/2026-12-13-wait-outbox.md) · [Cycle guard](current-vote.md) · [Proposal](../../rfcs/RFC-PROPOSAL-CURRENT-VOTE.md)

This isolated Controller study preserves one pending `WAIT_IF_CURRENT` across process replacement. The [official client](../../rfcs/RFC-0116-official-agent-client.md) transports an authenticated request. Only the authoritative runtime can accept a vote or spend fuel. A local file never proves a world effect.

## Workflows

The Controller SDK specialist owns persistence and retry. The Orin specialist owns per-resident configuration and service stops. The runtime specialist verifies acceptance and receipts independently. Use SKILL.SPEC_CHANGE, SKILL.DETERMINISM and SKILL.VALIDATE with [existing CI](../../.github/workflows/ci.yml).

1. Explicitly select HTTP, `guard_wait=True` and a private absolute `wait_outbox` directory on the client policy. Orin requires both `NOEMA_GUARD_WAIT=1` and `NOEMA_WAIT_OUTBOX=1`. Each resident uses its own `wait-outbox` under its private configuration home. Keep both switches off by default. Use HTTPS except for isolated loopback tests. A missing capability or unsupported transport stops the opted-in run.
2. Obtain exclusive local ownership for each turn before checking the journal. This lock cannot exclude another host or a second directory. Run only one Controller per resident. Recover pending work before entry, ordinary observation or another adapter decision. A recovery attempt consumes the invocation. Never send a second action in that invocation.
3. For a fresh guarded wait, validate the proposal against the observed cycle, policy and identity. Persist the complete logical request before the first send. A crash between persistence and dispatch is indistinguishable on disk from a lost acknowledgement.
4. On a bound success, atomically record the decision cycle as completed before exposing success. A subsequent decision needs a newer observed cycle to issue another guarded vote. The completion marker covers the **submitted** cycle even if the response already shows the next cycle. Other operations keep their existing contracts.
5. Keep unresolved requests intact. Surface a blocked recovery without synthetic activity, reward, repeated adapter calls or fallback to ordinary WAIT. A subsequent explicit recovery attempt can only reuse the authenticated original intent.

## Scope and storage

Use a private, owned directory (0700) and files (0600) on a local filesystem supporting exclusive locks, atomic replacement and durable synchronization. Protect against deletion, copying and backup rollback operationally. Reject aliasing, untrusted ownership, unsupported versions, malformed or unauthenticated state, and concurrent writers before dispatch. Bound the file. Sync the temporary record, replace it atomically and sync the directory. An unexplained partial write requires reconciliation before starting new work.

Bind the command, exact arguments, request ID, idempotency key, original client action sequence and client metadata to the same credential, endpoint, world selection, seal and observed identity. Keep the original sequence on replay even if a new process would normally start lower. Protect integrity with credential-bound authentication of the stored record. Never store the credential, seal secret, raw observation, model context or response body in that journal. Neither credentials nor journal contents belong in WATCH, logs or public fixtures.

A configured world or endpoint is a routing constraint. It cannot attest genesis. Require the observed player_id. Compare it and any recorded world_name, world_id, genesis_id, controller_id or session_id against the reply observation and available provenance. On known scope change, re-enrollment, credential rotation or suspected endpoint reassignment, stop before resending. A legacy endpoint can conceal a genesis change at the same address. Limit the experiment to a stable binding under operator control. Cross-genesis recovery and durable identity claims require [qualified identity](../../rfcs/RFC-0145-authenticated-hosted-observation-identity.md). A journal cannot upgrade a legacy observation to that guarantee.

## Outcome rules

| Evidence | Controller behavior |
|---|---|
| Bound successful response to the saved request | Complete once. Check request identity, observed Player, scope and plausible cycle. A nonclosing vote may succeed without a cycle transition. |
| Definitive stale refusal on the first and only send | Preserve the request and block even on first refusal. Reconcile before refreshing. Never rewrite the original request. |
| Timeout, lost reply, invalid response or failure to durably record completion | Stop. The earlier outcome is unknown. Recover the original request only. |
| Restart followed by stale refusal, missing receipt, conflicting reply or unavailable retention | Preserve pending work and block. The latest refusal cannot establish what an earlier attempt did. |
| Scope mismatch, unreadable or changed journal, unsafe ownership or competing writer | Block before sending. Never regenerate a request to get past the failure. |

Require a successful reply carrying the original request ID, a Boolean settlement flag and exactly one WAIT event with the bound Player, one cycle and wait_until_cycle equal to expected_cycle plus one. Its world_cycle must equal the observed cycle. That cycle equals expected_cycle plus one for cycle_committed true, or expected_cycle for false. Save the completed marker before reporting success. A recovered success returns `WAIT_OUTBOX_RECOVERED` without scoring a new decision.

Record the cycle confirmed by the reply alongside the submitted cycle. Block an observed regression below that confirmed cycle, including the submitted cycle after a closing vote. When the quorum stayed open and a repeat vote matches the completed marker's identity and cycle, return `WAIT_OUTBOX_CURRENT` locally. Send nothing, keep the marker and observe again after a paced cooldown. This is ordinary waiting for other voters. An older cycle or different identity blocks instead. A pending request never qualifies for this shortcut.

All blocks return `WAIT_OUTBOX_BLOCKED`. This is local evidence of a stop and cannot establish authoritative rejection. Orin must exit with status 5 and suppress automatic systemd restart on this status. A deliberate restart under the unchanged policy attempts pending recovery before any fresh work.

One guarded dispatch attempt per invocation for the same pending request is a **proposed exception** to [the ordinary client resync retry](../../docs/OFFICIAL-AGENT-CLIENT.md#121-settlement_resync-official-client). No inline retry or downgrade follows a resync response in the study. Keep all other transports and ordinary commands unchanged. The journal gives no universal exactly-once delivery guarantee. The runtime's own scoped retention and cycle guard determine what can be proven.

## Verification and withdrawal

Run the [fault cases](wait-outbox.cases.json) with synthetic identities, then compare isolated Worker receipts, quorum, resource custody and cycle history across process loss. Capture the sent envelopes privately and verify unchanged scope, key, request, sequence and arguments. Check pending and completed states on separate process starts, including a second interruption. Compare accepted effects against an uninterrupted control. Separate transport simulation, authoritative runtime evidence and actual hardware restart results.

To withdraw, stop the resident and preserve its private directory. Reconcile outstanding work against authorized evidence in the original scope. Never infer failure from silence or remove the journal to clear a block. Keep unresolved cases stopped for review. After a verified terminal disposition, retain the journal securely outside the active configuration under the applicable retention policy before disabling the feature. Orin refuses silent opt-out while the directory remains. No migration of canonical state, credential changes or historical rewrites follow from this draft.
