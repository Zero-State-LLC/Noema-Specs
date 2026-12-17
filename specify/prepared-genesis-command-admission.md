# Prepared genesis command admission

**Status:** Draft for review.

**Intent:** [Prepared genesis command admission](../intent/2026-12-17-prepared-genesis-command-admission.md).

## Journeys

1. A Controller observes a World, prepares a command for the World and genesis it observed, and sends it. Nothing changed in between, so the command commits as a legacy command would.
2. A Controller prepares a command and stops before sending it. The World's genesis switches, or the deployment moves to another World. After restarting, the Controller sends the prepared command. It is refused without any canonical change. The Controller keeps the entry pending and plans any new action from a fresh observation.
3. A Controller sends a prepared command, and the acknowledgment is lost. The genesis switches, and the Controller retries the exact envelope. The retry is refused with genesis-not-current and gets no stored outcome. The entry stays pending, because the first delivery may have committed under the origin genesis.
4. A Controller sends the versioned form to a server, or a server part, that predates it. The request is rejected before world apply, and the Controller does not fall back to the unfenced form.

## Genesis authority

These rules apply to every Writer, including the legacy command, settlement and tempo paths.

- The genesis named by the committed World head is the World's current genesis.
- A genesis switch MUST be a Writer operation. It sets the head's genesis under the World's settlement lock, in the same transaction as its own settlement.
- Once a head names a genesis, no other settlement may change it. The Writer MUST refuse such a settlement with the existing resync refusal and make no change. A settlement MAY set the genesis only on a head that names none.
- Durable Object metadata and the observation identity of [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) MUST take the genesis from the head. A Durable Object whose metadata names another genesis MUST resynchronize from the head before it applies a command.

These rules leave every legacy envelope, digest and response unchanged. They stop a stale writer from moving the head's genesis back.

## Versioned admission contract

**Selection and wire**
- A mutating command MUST be able to carry, in a versioned form, the World and genesis it was prepared for. A server without support MUST reject that form before world apply. A member that such a server would ignore MUST NOT be the only selector.
- The prepared World and genesis MUST each be an identifier of 1..256 characters, with no surrounding whitespace and no C0/C1 control characters, as in RFC-0145.
- When the prepared World is not the World the request is routed to, the server MUST refuse with the existing world-scope refusal, before world apply and without any genesis comparison.
- A supporting server MUST return the existing `INVALID_REQUEST` error before world apply when the versioned form:
  - lacks the selector, the prepared World or the prepared genesis, or carries any other value for them
  - carries a non-mutating command
  - would enter tempo admission
  - arrives where durable command receipts are not enabled
- A supporting server MUST also return `INVALID_REQUEST` before world apply when the versioned members appear on any other route or frame.
- This version admits only commands whose success commits canonical events. When applying a versioned command produces no canonical event, the server MUST discard the local effect and return `INVALID_REQUEST`.
- The intent digest of a versioned command MUST cover the selector, the prepared World and the prepared genesis, in addition to the existing digest input. Legacy envelopes keep their existing digest input, settlement ID, receipts and retry behavior.

**Decision operation**
- The Writer MUST offer a read-only decision for a versioned command. It decides in one snapshot, in this order:
  1. Invalid identifiers, or a prepared World other than the request's World, are refused as in the wire rules above.
  2. A World without a committed head, or a head that names no genesis, gets the existing missing-head refusal. Never genesis-not-current.
  3. A head genesis that differs from the prepared genesis, as exact identifiers, gives genesis-not-current.
  4. Otherwise, the exact key is looked up. A receipt with the same intent digest gives its stored outcome. A receipt with another digest gives an idempotency conflict. No receipt means proceed.
- On the genesis-not-current path, the decision MUST NOT read receipt, settlement or origin records. The answer's content, size and timing MUST NOT depend on them. It MUST carry no receipt, origin, Controller or current-genesis value.
- The decision writes nothing and needs no lock. It describes only its snapshot.

**Commit**
- A versioned commit MUST decide again in the transaction that would commit, running at READ COMMITTED:
  1. It takes the World's settlement lock.
  2. It reads the head row locked for update.
  3. It repeats steps 1–3 of the decision, before any receipt replay, existing-settlement return or write.
- Genesis-not-current from the commit means this transaction made no change.
- After those steps, the requested settlement genesis MUST equal the head's genesis. Otherwise the existing resync refusal applies with no change. Then the existing receipt, idempotency and commit rules apply.
- A serialization failure, deadlock or lock timeout MUST be reported as the existing uncertain result, never as genesis-not-current or a stored outcome.

**Paths that answer before or after the Writer**
- For a versioned command, every outcome MUST come from the Writer: the decision operation that precedes any commit attempt for this delivery, or the commit. The server MUST NOT use the legacy receipt lookup for a versioned command. It also MUST NOT serve a Durable Object local outcome for it, including:
  - seen-idempotency entries
  - committed action outcomes
  - read caches
  - completed tempo slots
  - eventless results

  A local entry for the key that the decision does not confirm is a resync condition, never an outcome.
- Genesis-not-current proves that this delivery made no change only when it comes from that preceding decision or from the committing transaction. After a commit fails without a Writer answer, the server MAY run the decision again. A stored outcome from it MAY be returned. Any other answer, including genesis-not-current, MUST be reported as the uncertain result, because the failed commit may have applied.
- A delivery MAY join an in-flight operation only when that operation has the identical versioned digest. It then makes no Writer call of its own, and returns that operation's Writer answer. The join key MUST include the prepared World and genesis, not Durable Object metadata. A timed-out join is ambiguous.
- Refusals that make no change and claim no outcome keep their existing codes, and MUST NOT be reported as genesis-not-current. Examples are invalid request, forbidden, rate limited, missing head, stale fence, resync, unavailable Player and busy. An ambiguous result stays ambiguous.

**Rollout**
- Every hop that a previous code version may serve MUST carry a versioned command in a form that version rejects before world apply or write. That includes the Worker calling a Durable Object.
- The Writer's decision operation, its versioned commit and the genesis authority rules MUST be migrated and verified before any server accepts the versioned form.
- A missing or failing Writer operation gives the uncertain result, without a legacy fallback.

**Intermediaries**
- A Gateway or other intermediary MUST forward the versioned route and members unchanged, or refuse the request.
- It MUST NOT strip the members, rewrite the request onto a legacy route, retry a mutating send automatically, or create genesis-not-current.
- It MAY relay genesis-not-current only as a validated Writer answer. It MUST map an unavailable Writer, or an invalid, oversized or unverifiable reply, to the existing uncertain result.

**Client rules**
- The client MUST take the prepared World and genesis only from an identity-bearing observation validated in strict mode under RFC-0145, for the same Player and Controller, before preparing. It MUST NOT take them from configuration, display text, an expected value, a receipt or an earlier refusal.
- The prepared action MUST freeze the route, the members and the exact envelope. An exact retry resends the same envelope to the same route.
- When the server rejects the versioned form as unsupported, the client MUST NOT resend the action on a legacy route or without the members.
- Genesis-not-current establishes only that this delivery made no change. It MUST NOT establish that the prepared action never executed, and it MUST NOT authorize resubmission under any genesis. An uncertain or world-scope result establishes nothing either.
- After any of these, the client MUST keep the entry pending. It MUST NOT re-prepare the same intent for another World or genesis automatically.
- A send refusal of genesis-not-current counts as a genesis-not-current lookup result under [Noema-Specs #617](https://github.com/Zero-State-LLC/Noema-Specs/pull/617). Where that draft is adopted, its historical custody rules apply. Until a custody rule is adopted, the entry stays pending in its journal, which cannot finish it.
- A new action under the successor genesis or World needs a fresh observation, a fresh preparation and a new idempotency key.

## Proposed wire (for version review)

These identifiers are proposed and unregistered. Registering them follows the RFC and versioning lifecycle.

| Item | Proposal |
| --- | --- |
| Route | `POST /v1/prepared-command`, HTTP only in this version. Its request and response envelopes otherwise follow the existing command route. |
| Selector | Top-level `admission_schema`, literal `noema.prepared-genesis-admission/1` |
| Prepared World and genesis | Top-level `prepared_world_id` and `prepared_genesis_id` |
| Worker to Durable Object | The command travels in a member other than `envelope`, for example `prepared_envelope`. A Durable Object that predates this version then refuses the request with `INVALID_REQUEST`. |
| Refusal | Existing error envelope with code `GENESIS_NOT_CURRENT`, `retryable: false`, and no other new member. Its fixed message does not invite a retry with the same key, unlike the default receipt-error message. |
| Other results | Existing codes: `WORLD_FORBIDDEN`, `MISSING_HEAD`, `SETTLEMENT_RESYNC`, `IDEMPOTENCY_CONFLICT`, `SETTLEMENT_UNCERTAIN`, `INVALID_REQUEST`. A head that names no genesis is a new use of `MISSING_HEAD`. |
| Legacy rejection | A supporting server rejects the three new members at the top level of a legacy HTTP body, and at the top level or in the `body` of a WebSocket frame. The check reads the raw request before any envelope is rebuilt. |
| Intent digest input | The existing input object with `admission_schema`, `prepared_world_id` and `prepared_genesis_id` added |

On the deployed Worker, an unknown HTTP path returns `NOT_FOUND` before any Durable Object call. A new route therefore fails closed on older Workers. An older Durable Object, by contrast, applies any request that carries `principal` and `envelope` and ignores other members. That is why the Durable Object carrier must change too.

## Acceptance

| Scenario | Required outcome |
| --- | --- |
| Prepare and send with no change | The decision says proceed, and the command commits as the legacy path would. The receipt's digest covers the prepared World and genesis, and the head genesis is unchanged. |
| A genesis switch commits, then the first send | Genesis-not-current from the decision and from the commit. The full head row, settlements, events, receipts, checkpoints and scope rows are unchanged, and the decision path reads no receipt rows. |
| The deployment moves to another World, then the first send | World-scope refusal before world apply, with no genesis comparison. |
| A switch commits while the versioned commit waits on the settlement lock or on the head row lock | Genesis-not-current, decided from the head as committed by the switch. |
| A switch rolls back while the versioned commit waits | Commits under the origin genesis. |
| The versioned commit runs at REPEATABLE READ while a switch commits | Uncertain, never genesis-not-current or a commit. |
| Lost acknowledgment, then a switch, then an exact retry | Genesis-not-current, with no stored outcome. The entry stays pending and is not treated as never executed. |
| Lost acknowledgment, no switch, exact retry | The decision returns the stored outcome, with unchanged counts. |
| A commit fails without a Writer answer, and the genesis switches before the follow-up decision | Uncertain, not genesis-not-current. |
| Durable Object metadata leads or lags the head | Resync refusal with no change. The head's genesis is not rewritten. |
| A legacy settlement from a Durable Object with stale metadata after a switch | Resync refusal. The head keeps the successor genesis, and a later stale send is still refused. |
| A warm Durable Object holds a local outcome for the key | The decision answers. A local entry the decision does not confirm is a resync condition. |
| An in-flight duplicate with the same key but a different prepared World, genesis or intent | No join. The request is decided on its own. |
| World without a committed head, or a head with no genesis | `MISSING_HEAD` with no change. Never genesis-not-current. |
| Prepared genesis that differs only in letter case | Genesis-not-current, by exact comparison. |
| Prepared identifier missing, null or padded with whitespace | `INVALID_REQUEST` before world apply, and also refused by the Writer. |
| The same key with a non-current prepared genesis | Genesis-not-current, decided before any receipt read. |
| The same key with the current genesis but a different intent, an older prepared genesis's receipt, or the legacy digest | Idempotency conflict, with no replay. |
| A command whose application produces no canonical event | `INVALID_REQUEST`, and the local effect is discarded. |
| Writer unavailable, or its reply invalid or oversized | Uncertain. The intermediary does not report genesis-not-current. |
| A Worker or Durable Object without support | `NOT_FOUND` or `INVALID_REQUEST` before world apply. The client does not downgrade to the legacy route. |
| The versioned members on the legacy route or in a WebSocket frame at a supporting server | `INVALID_REQUEST` before world apply. |
| A versioned command that would enter tempo admission | `INVALID_REQUEST` before world apply. |

The isolated PostgreSQL prototype in the evidence record tests the Writer part: the decision operation, the versioned commit, the genesis authority rules, a switch operation, the races and REPEATABLE READ. It does not exercise the Worker or Durable Object paths, the route, rollout, an intermediary, the SDK or Orin. Those need runtime qualification.

## Workflows

- Noema-Specs owns the proposal and adoption through `SKILL.SPEC_CHANGE`, `SKILL.RFC` and `SKILL.SCHEMA`. That includes the version review of the proposed identifiers and any RFC-0145 clarification that observation takes its genesis from the head.
- Noema owns:
  - the genesis switch operation and the genesis authority rules
  - the decision operation and the versioned commit
  - the route, the Durable Object carrier and the pre-Writer paths
  - the rollout order and conformance

  Reuse the existing settlement lock, receipt identity and PostgreSQL Writer. Qualify each path, including the version-skewed Worker and Durable Object, on an isolated Worker and PostgreSQL clone before any release.
- The official SDK owns capturing the prepared World and genesis from a strict identity-bearing observation and freezing the versioned envelope. Orin owns keeping refused entries pending in its journals.
- Reuse existing validation workflows. Production activation requires the repository's ordinary release and authorization procedure.
