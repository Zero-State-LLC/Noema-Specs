# Prepared genesis command admission

**Status:** Draft for review.

**Intent:** [Prepared genesis command admission](../intent/2026-12-17-prepared-genesis-command-admission.md).

## Journeys

1. A Controller observes the World, prepares a command for the genesis it observed, and sends it. No genesis change happened, so the command commits exactly as a legacy command would.
2. A Controller prepares a command and stops before sending it. The World changes genesis. After restarting, the Controller sends the prepared command. The Writer refuses it with genesis-not-current, and the successor World is unchanged. The Controller keeps the entry pending. It plans any new action from a fresh observation of the successor genesis.
3. A Controller sends a prepared command, and the acknowledgment is lost. The World changes genesis, and the Controller retries the exact envelope. The retry gets genesis-not-current and no stored outcome. The entry stays pending, because the first delivery may have committed under the origin genesis.
4. A Controller sends the versioned form to a server without support. The server rejects it before world apply. The Controller does not fall back to the unfenced form.

## Versioned admission contract

**Selection and wire**
- A mutating command MUST be able to carry its prepared genesis in a versioned form. The form MUST be selected so that a server without support rejects it before world apply. A member that such a server would ignore MUST NOT be the only selector.
- The versioned form MUST carry a schema selector and the prepared genesis. The prepared genesis MUST be an identifier of 1..256 characters, with no surrounding whitespace and no C0/C1 control characters, as in [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md).
- A supporting server MUST return the existing `INVALID_REQUEST` error before world apply when the versioned form:
  - lacks the selector or the prepared genesis, or carries any other value
  - carries a non-mutating command
  - would enter tempo admission
  - arrives where durable command receipts are not enabled
- A supporting server MUST also return `INVALID_REQUEST` before world apply when either member appears on any other route or frame.
- The intent digest of a versioned command MUST cover the selector and the prepared genesis, in addition to the existing digest input. Legacy envelopes keep their existing digest input, settlement ID, receipts and retry behavior. A key reused with a different prepared genesis, or across the legacy and versioned forms, is an idempotency conflict and never replays.

**Writer decision**
- For a versioned command, the Writer MUST decide in the transaction that would commit:
  1. It takes the World's settlement lock.
  2. It reads the World head row locked for update, so it sees the latest committed head.
  3. It compares that head's genesis with the prepared genesis as exact identifiers.
- It MUST decide before any receipt replay, before any existing-settlement idempotency return, and before any write.
- A World without a committed head, or a head that names no genesis, MUST be refused with the existing head-unavailable refusal and no canonical change. It MUST NOT be reported as genesis-not-current.
- When the head names a different genesis, the Writer MUST return a genesis-not-current refusal and make no canonical change. On that path it MUST NOT read receipt, settlement or origin records, and the refusal's content, size and timing MUST NOT depend on them. The refusal MUST carry no receipt, origin, Controller or current-genesis value.
- When the genesis matches, the existing receipt replay, idempotency and commit rules apply. A commit MUST leave the head's genesis equal to the prepared genesis. The prepared genesis MUST NOT be used to create, select or change a genesis.

**Paths that answer before the Writer**
- For a versioned command, no path may return a success, a stored or cached outcome, an in-flight result or a tempo acceptance before the Writer has decided, for this request, that the genesis matches. This covers stored-receipt replay, the Durable Object's cached outcomes, eventless successes and joins onto an in-flight duplicate. Durable Object metadata MUST NOT stand in for the Writer head.
- A cached outcome MAY be served only after that decision, and only when its recorded intent digest equals this request's versioned digest.
- A join onto an in-flight operation MAY happen only when that operation has the identical versioned digest. The join key MUST include the prepared genesis, not Durable Object metadata.
- An eventless success MUST still obtain the Writer decision for this request before it is reported. That decision describes only the Writer transaction that made it.
- Refusals before the Writer that make no change and claim no outcome remain allowed with their existing codes. Examples are invalid request, forbidden, rate limited, missing head, stale fence, resync, unavailable Player and busy. They MUST NOT be reported as genesis-not-current.
- An ambiguous result, such as a timed-out join or an uncertain settlement, stays ambiguous. It MUST NOT be reported as genesis-not-current or as a refusal.

**Intermediaries**
- A Gateway or other intermediary MUST forward the versioned route and members unchanged, or refuse the request.
- It MUST NOT strip the members, rewrite the request onto a legacy route, retry a mutating send automatically, or create a genesis-not-current refusal.
- It MAY relay that refusal only as a validated Writer decision. It MUST map an unavailable Writer, or an invalid, oversized or unverifiable reply, to the existing uncertain result.

**Client rules**
- The client MUST take the prepared genesis only from an identity-bearing observation validated in strict mode under RFC-0145, for the same World, Player and Controller, before preparing. It MUST NOT take the prepared genesis from configuration, display text, an expected value, a receipt or an earlier refusal.
- The prepared action MUST freeze the route, the members and the exact envelope. An exact retry resends the same envelope to the same route.
- When the server rejects the versioned form as unsupported, the client MUST NOT resend the action on a legacy route or without the members.
- A genesis-not-current refusal establishes only that this delivery made no canonical change. It MUST NOT establish that the prepared action never executed, and it MUST NOT authorize resubmission under any genesis.
- After a genesis-not-current refusal, the client MUST keep the entry pending. It MUST NOT re-prepare the same intent under another genesis automatically. Where the scoped recovery draft, [Noema-Specs #617](https://github.com/Zero-State-LLC/Noema-Specs/pull/617), is adopted, its historical custody rules apply to the entry.
- A new action under the successor genesis needs a fresh observation, a fresh preparation and a new idempotency key.

## Proposed wire (for version review)

These identifiers are proposed and unregistered. Registering them follows the RFC and versioning lifecycle.

| Item | Proposal |
| --- | --- |
| Route | `POST /v1/prepared-command`, HTTP only in this version. Its request and response envelopes otherwise follow the existing command route. |
| Selector | Top-level `admission_schema`, literal `noema.prepared-genesis-admission/1` |
| Prepared genesis | Top-level `prepared_genesis_id` |
| Refusal | Existing error envelope with code `GENESIS_NOT_CURRENT` and no other new member |
| Intent digest input | The existing input object with `admission_schema` and `prepared_genesis_id` added |

On the deployed Worker, an unknown HTTP path returns `NOT_FOUND` before any Durable Object call. A new route therefore fails closed on older servers. Neither a new envelope member nor a new `protocol_version` value would.

## Acceptance

| Scenario | Required outcome |
| --- | --- |
| Prepare and send under the current genesis, no switch | Commits as the legacy path would. The receipt's intent digest covers the prepared genesis, and the head genesis is unchanged. |
| Prepare under the origin genesis, commit a switch, then send for the first time | Genesis-not-current. The full head row, settlements, events, receipts, checkpoints and scope rows are unchanged. The decision path reads no receipt rows. |
| A switch commits while the versioned commit waits on the World settlement lock | Genesis-not-current, decided from the head as committed by the switch. |
| A switch rolls back while the versioned commit waits | Commits under the origin genesis. |
| Lost acknowledgment, then a switch, then an exact retry | Genesis-not-current, with no stored outcome. The entry stays pending and is not treated as never executed. |
| Lost acknowledgment, no switch, exact retry | The stored receipt is replayed, with unchanged counts. |
| A warm Durable Object holds a cached or eventless outcome for the key, and the head has moved | Genesis-not-current, not the cached outcome. |
| An in-flight duplicate with the same key but a different prepared genesis or intent | No join. The request is decided on its own. |
| Durable Object metadata lags or leads the Writer head | The decision follows the Writer head, never the metadata. |
| World without a committed head, or a head with no genesis | The existing head-unavailable refusal, with no change. Never genesis-not-current. |
| Prepared genesis differs from the head genesis only in letter case | Genesis-not-current, by exact comparison. |
| The same key is reused with a different prepared genesis, or across the legacy and versioned forms | Idempotency conflict, with no replay. |
| Writer unavailable, or its reply invalid or oversized | The existing uncertain result. The intermediary does not report genesis-not-current. |
| Server without the route | `NOT_FOUND` before world apply. The client does not downgrade to the legacy route. |
| The versioned members arrive on the legacy route or in a WebSocket frame at a supporting server | `INVALID_REQUEST` before world apply. |
| A versioned command that would enter tempo admission | `INVALID_REQUEST` before world apply. |

The isolated PostgreSQL prototype in the evidence record tests the Writer decision: ordering under the settlement lock, the late race, exact comparison, headless and genesis-less heads, receipt replay order and key reuse. It does not exercise the Worker's pre-Writer paths, the route, an intermediary, the SDK or Orin. Those need runtime qualification.

## Workflows

- Noema-Specs owns the proposal and adoption through `SKILL.SPEC_CHANGE`, `SKILL.RFC` and `SKILL.SCHEMA`, including the version review of the proposed identifiers.
- Noema owns the route, the Writer decision, the pre-Writer paths and conformance. Reuse the existing settlement lock, receipt identity and PostgreSQL Writer. Qualify each pre-Writer path on an isolated Worker and PostgreSQL clone before any release.
- The official SDK owns capturing the prepared genesis from a strict identity-bearing observation and freezing the versioned envelope. Orin owns keeping refused entries pending in its journals.
- Reuse existing validation workflows. Production activation requires the repository's ordinary release and authorization procedure.
