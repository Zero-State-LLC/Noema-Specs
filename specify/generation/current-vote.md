# Vote in the observed cycle

**Draft** · [Intent](../../intent/2026-12-13-current-vote.md) · [RFC proposal](../../rfcs/RFC-PROPOSAL-CURRENT-VOTE.md)

The isolated hosted command profile `wait-if-current/1` lets a Controller offer one ordinary quorum vote bound to an observed cycle. The canonical Player action remains `WAIT`. A request can reach the writer after the cycle changes, or after another request for the same Player has already voted.

## Workflows

The World Engine and Gateway specialists own admission. The Controller specialist owns durable retry. Apply the repository's SKILL.SPEC_CHANGE, SKILL.RFC, SKILL.DETERMINISM and SKILL.VALIDATE procedures. Reuse [CI](../../.github/workflows/ci.yml). No deployment follows from the draft.

1. Observe the authoritative cycle using the existing authenticated scope. Save the complete structured request and stable request identity before sending.
2. Submit through a supporting hosted structured adapter. A disconnect leaves the original envelope pending. Retry that exact envelope within retention. Never downgrade, strip the guard, replace the expected cycle on retry, or send plain `WAIT` as a fallback.
3. Reconcile the bound outcome. After stale refusal, refresh the observation and decide again. If retention expires, an unknown outcome stays unknown until reconciled. A displayed frame, inferred timeout or absent receipt cannot prove a vote.
4. Carry the same scope and original envelope through recovery and inspect the first committed outcome. Compare canonical state, vote horizon, paid resources, events and schedule effects.

## Request and authority

The [command fragment](current-vote.schema.json) is embedded in the existing hosted request envelope. All existing scope, request identity, authentication, limits and admission rules still apply. The schema covers the canonical uppercase fragment. An adapter accepting case variants must apply the same checks and preserve original request identity. For cycle 147 a Controller sends the following fragment.

```json
{"command":"WAIT_IF_CURRENT","arguments":{"expected_cycle":147}}
```

The arguments object has exactly one member. Its value is a JSON number representing a nonnegative safe integer through 9007199254740991. No duration, target, override, extra member, coercion or implicit default. Reject malformed guarded input with `INVALID_REQUEST`. Legacy `WAIT` retains its existing input behavior. A new argument on an old command could be silently discarded by an older adapter.

The adapter preserves the submitted command until the authoritative writer checks it. This profile adds no token to the closed [Agent Action enum](../../specs/agent-action.schema.json), [Agent Protocol v1](../../protocols/agent-protocol-v1.md) or [MUD grammar](../../protocols/mud-command-v1.md).

## Decision at the writer

Apply existing scope checks and request replay protection. Where command receipts are enabled, a retained exact retry returns its original outcome, even after cycle advance. Reusing a key with changed valid intent, including a different expected cycle or an ordinary wait, yields `IDEMPOTENCY_CONFLICT`. Preserve legacy behavior outside that receipt contract. Never compare only the reduced action for identity.

For a fresh well-formed request otherwise eligible to act, serialize these checks with ordinary waiting. Evaluate them against current authoritative state after any reload. Fail closed when writer authority is uncertain.

| Ordered condition | Result |
|---|---|
| World pinned to [Player Tempo](../../rfcs/RFC-0128-player-tempo-and-cycle-admission.md) | `FORBIDDEN`. No admission slot consumed. |
| Expected cycle differs from `World.cycle` in either direction | `STALE_HEAD` |
| This Player already has `wait_until_cycle > World.cycle`, including a carried multi-cycle wait | `STALE_HEAD` |
| Otherwise | Reduce a single ordinary one-cycle `WAIT` under [RFC-0019](../../rfcs/RFC-0019-hosted-world-time.md). |

An equal, expired or absent wait horizon does not block the vote. Another Player's vote cannot occupy this Player's place. The guard constrains this request only. It neither freezes the active set nor prevents other lawful actions. A sequence change inside the same cycle need not invalidate the request.

Refusal contributes no vote, cost, fuel burn, schedule step or successful World Event. Check the guard before refreshing presence or clearing an outstanding clarification. An unentered Player remains subject to `NOT_IN_WORLD`. Preserve ordinary rejection bookkeeping and privacy. A valid request still follows all ordinary eligibility, cost, resource and lifecycle rules. The final present vote can commit one cycle. A nonclosing vote can change the personal horizon without advancing the cycle. Preserve existing event and observation semantics. The expected cycle is neither the ledger sequence nor the durable writer revision.

## Acceptance and recovery

Run the [cases](current-vote.cases.json) through isolated authority and adapter tests. Compare each success against ordinary one-cycle waiting from equivalent state. Require a current Player and a distinct peer, a solo closer, a preexisting longer wait, stale and future inputs, changed intent, restart before submission and restart after commit before acknowledgement. Race two distinct guarded requests for one Player. At most one can take effect, including when the first closes the cycle. Check the exact receipt on retry, including any paid fuel, without assuming all votes produce ledger rows.

Keep [writer fencing](../../rfcs/RFC-0017-hosted-cycle-fence.md) and [PAUSED and INCIDENT controls](../../rfcs/RFC-0147-admitted-action-lifecycle.md). Never infer a vote for an absent Player. Keep original envelopes and outcomes private. A controller's pending request does not authorize time advancement. An older or unsupported path must fail closed for guarded requests. Roll back by stopping new guarded submissions and reconciling existing requests under their originating profile before withdrawing support. Historical ledgers retain their original interpretation.

The [HTTP journal study](wait-outbox.md) covers a single pending guarded vote across process restarts. It does not add a server receipt guarantee.
