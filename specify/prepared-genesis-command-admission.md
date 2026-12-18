# Prepared genesis command admission

**Status:** Draft for review.

**Intent:** [Prepared genesis command admission](../intent/2026-12-17-prepared-genesis-command-admission.md).

## Journeys

1. A Controller observes a World, prepares a command for the World and genesis it observed, and sends it. Nothing changed in between, so the command commits as a legacy command would.
2. A Controller prepares a command and stops before sending it. The World's genesis switches, or the deployment moves to another World. After restarting, the Controller sends the prepared command. It is refused without any canonical change. The Controller keeps the entry pending and plans any new action from a fresh observation.
3. A Controller sends a prepared command, and the acknowledgment is lost. The genesis switches, and the Controller retries the exact envelope. The retry is refused with genesis-not-current and gets no stored outcome. The entry stays pending, because the first delivery may have committed under the origin genesis.
4. A Controller sends the versioned form to a server, or a server part, that predates it. The request is rejected before world apply, and the Controller does not fall back to the unfenced form.
5. An operator supersedes a disposable rehearsal World. A spectator can continue reading its history across the switch, and a cold Worker loads the new state from the switch checkpoint. A fresh preparation under the successor can settle. The origin stays retired.
6. An operator recovers an already-active World whose canonical head is missing. Recovery preserves its verified snapshot and cursor. Replay begins at the earliest verifiable boundary and records any missing prefix.

## Genesis authority

This draft proposes that the committed World head becomes the only genesis authority. That changes how activation takes effect, so it needs the owner's decision before adoption. The rules apply to every Writer path: commands, receiptless and tempo settlements, checkpoints and activation.

- The genesis named by the committed World head is the World's current genesis.
- Only the switch sets or changes a head's genesis. A settlement MUST carry exactly the head's genesis, or none when the head names none or does not exist yet. Otherwise the Writer MUST refuse it with the existing resync refusal and make no change. No settlement or switch may clear a named genesis.
- No path other than the Writer's settlement and switch operations may write the head's genesis. Direct head writers, such as `putWorldHead`, MUST be removed or routed through them. No runtime code calls `putWorldHead` today. Operator head adoption (`noema_adopt_live_world_head`) that names a genesis MUST use the adoption form of the switch.
- A World MUST use each genesis identifier at most once. Retirement leaves a permanent use record scoped to World and genesis. The switch MUST reserve it in the same transaction as the change under the settlement lock. A new switch to an already used identifier MUST refuse before writing an event, checkpoint, metadata or head changes. Another World MAY use the same identifier. A failed transaction releases an uncommitted reservation.

**Switch operation**
- Every genesis change MUST be one Writer switch transaction. That covers first activation, supersede and adoption. The switch:
  1. takes the World's settlement lock and reads the head row locked for update
  2. checks for an exact authorized retry of a recorded switch and returns that outcome if present. Otherwise it refuses with the existing resync refusal and no change unless the head names the expected current genesis at the expected revision, or is absent when absence was expected. For a first activation, the expected genesis is none.
  3. refuses an invalid new genesis identifier with `INVALID_REQUEST`, by the same rules as a prepared genesis
  4. reserves the target genesis, records the activation metadata and commits the switch settlement with its checkpoint and event or adoption anchor
  5. sets the head's genesis and advances its revision.
- For fresh activation with no prior canonical or live World state, the switch may create the head only where a first settlement may bootstrap today: for an admitted isolated World ID whose activation request asks for bootstrap, or under the production bootstrap latch. The activation request gains that bootstrap member, mirroring the command request's `allow_bootstrap`. Otherwise the switch refuses with the existing missing-head refusal and makes no change.
- Seed-state supersede MUST be restricted to a World explicitly admitted for disposable rehearsal by the Writer's deployment configuration. It MUST retain the prior ledger and receipts. Activation over existing resident state uses the adoption rules and never replaces that state with a seed.
- The switch settlement identity MUST distinguish the World and the replaced head revision, including head absence. Its immutable request binding MUST cover the operation kind, source and target genesis, expected head cursor or absence, and the exact seed or adoption source identities. An authorized exact retry after lost acknowledgment MAY read that recorded result. A conflicting retry MUST refuse; neither retry changes the head, rewrites a use record or repeats an activation. A Durable Object MUST read and resynchronize from the current head before installing metadata from a lookup or late response.
- The Durable Object MUST write its metadata for the new genesis only after the switch commits, and only from what the switch committed. An activation whose switch does not commit MUST leave the Durable Object's world and metadata unchanged.
- Activation keeps its current authorization. The production Writer MUST refuse a switch on a head that already names a genesis with the existing `ALREADY_ACTIVATED` refusal and no change. That rule rests on the head, not on Durable Object metadata, so a Durable Object that lost its storage cannot bypass it.
- The Writer MUST take production from its own deployment configuration, never from a caller's argument. Where that configuration is missing, it MUST treat the deployment as production.

**History and replay**
- A fresh activation with no prior head or history creates revision 1, canonical sequence 0 and canonical cycle 0, with no predecessor digest. If a head exists, the switch appends one canonical activation event at the locked head sequence plus one, with its ledger digest as the predecessor. The settlement advances revision by one and preserves the prior canonical cycle. Genesis-local cycle zero describes the seed input. For seed-state supersede, convert seed-local time bounds to the canonical clock by adding the locked head's cycle to each seed-local absolute cycle, preserving relative intervals. Refuse a seed whose time references cannot be translated under its declared state version or whose results are out of range. Adoption keeps existing time bounds.
- The activation event identity MUST distinguish Worlds and switch settlements. It records the prior and target genesis, the seed or adoption provenance, and the switch kind. The same transaction MUST store the full successor checkpoint at the activation event's revision, sequence, cycle and ledger digest, mark the settlement as a checkpoint and point the head at that checkpoint revision. Its canonical state digest is computed over the installed state at that cursor. Preserve the genesis seed digest separately in activation metadata. The next ordinary settlement appends from the switch checkpoint's cursor and digest.
- Replay with sufficient pre-switch history MUST verify the predecessor lineage, recognize the switch boundary, and verify the referenced successor checkpoint and its provenance before applying later events. Loading only the successor checkpoint qualifies recovery from that checkpoint. Crossing the boundary requires deterministic verification of the switch from its pinned inputs. Preserve the input bytes and their version and digest references for the applicable replay retention window. If required inputs cannot be resolved exactly, report `NOT_COMPUTABLE` for that replay. WATCH history within its available window MUST continue to page by World and canonical sequence across the switch. A live projection that cannot apply the switch from events MUST resynchronize to the successor snapshot at its cursor before projecting subsequent events.

**Adoption of an existing activation**
- Adoption requires owner authorization for the admitted World and exact source. It does not consume fresh activation bootstrap permission. Quiesce all mutation in the source Durable Object and activate a Writer-side fence that blocks normal settlement, legacy head writes and other adoptions for the World. Acquire the fence under the settlement lock and ensure that any admitted write has completed or will be refused before capturing the source. The source MUST be a frozen snapshot from the coherent live Durable Object, with its World, genesis, canonical state bytes and digest, actual cycle and sequence, and matching activation metadata. Fence the import on that source and on the head state the authorization names. Keep mutations stopped through readback and adoption of the Writer authority rule for that World. If the source cannot be verified or the head changes, refuse and report the World for repair.
- For a head that exists but names no genesis, the verified snapshot MUST match that head's committed state and cursor. The adoption switch appends the activation event and checkpoint without replacing the existing state, apart from installing its new cursor and activation identity.
- For a World with a verified already-active snapshot and no head, canonical settlements or canonical checkpoints, commit an adoption checkpoint at the source cycle and sequence as revision 1 under the World lock. An absent head with retained canonical settlements or checkpoints requires head repair from that history, outside this bootstrap path. Preserve a verified existing ledger anchor at the source cursor where available. When no anchor can be verified, record the state digest as the explicit adoption anchor and mark the prior ledger prefix unverified. Refuse when available canonical rows conflict with the snapshot or when adoption would discard an existing ledger claim. No synthetic historical events are inserted. The first subsequent event is at the adopted sequence plus one and chains to the recorded anchor. Replay that requires the unverified prefix MUST report `NOT_COMPUTABLE`.
- The switch MUST record adoption provenance, the permanent genesis-use record, activation metadata, checkpoint and head atomically. An owner-authorized exact retry reads the recorded outcome using the same request binding.

**Activation metadata record**
- The Writer keeps the activation metadata in a record keyed by World and genesis. The switch writes it, the backfill fills it, and resynchronization reads the record for the World and its head genesis.
- A record also holds the activation status and configuration freeze. Activation sets them to `ACTIVE` and frozen.
- An owner-authorized repair MAY record metadata for a World whose head genesis has none. The repair is a Writer operation:
  - It takes the settlement lock and the head row lock, and is fenced on the head genesis and revision.
  - It writes only a missing record, and never changes the head.
  - A readback of that World MUST follow it.

**Durable Object resynchronization**
- Before it sends any settlement, a Durable Object whose metadata genesis differs from the head's MUST resynchronize. That covers commands, receiptless and tempo settlements, and checkpoints. The same holds for a Durable Object with empty storage.
  - It adopts the head's revision and state.
  - It adopts the activation metadata recorded for that World and genesis, including its activation status and configuration freeze.
  - Until it has all of them, it MUST refuse settlement-producing requests with the existing resync refusal and change nothing.
- When it resynchronizes to another genesis, it MUST discard tempo slots and local outcomes admitted under the earlier genesis. They MUST NOT be settled under the head's genesis. The outcome a client sees for a discarded slot belongs to the tempo admission work, which remains open. It MUST NOT report the slot as settled.
- A settlement refused by the genesis authority rule MUST lead to that resynchronization. It MUST NOT by itself move the World into an incident state or stop its tempo.
- Observation identity under [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) MUST take the genesis from metadata resynchronized this way.

**Legacy changes.** These rules leave every legacy envelope, digest and receipt unchanged. They change these legacy behaviors:
- A settlement whose genesis differs from the head's gets the resync refusal. That includes a settlement that would set a genesis on a head that names none.
- Activation, the non-production supersede, and head adoption that names a genesis go through the Writer switch. An activated World's head is created by its switch, so its first command no longer bootstraps the head.
- The production once-only activation rule moves from Durable Object metadata to the Writer.
- A Durable Object resynchronizes its genesis metadata before it settles, and drops tempo slots from an earlier genesis.
- A genesis authority refusal of a tempo settlement leads to a resync, not an incident.

Legacy bodies and frames that carry the new members are also refused, as the wire rules below say.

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
- This version admits only commands whose success commits canonical events. When a versioned command succeeds without producing a canonical event, the server MUST discard the local effect and return `INVALID_REQUEST`. A rejection by the World's rules changes nothing. The server MAY return it only after a decision for this delivery said proceed.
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
- For a versioned command, every outcome MUST come from a Writer answer for its versioned intent. That is this delivery's decision, which precedes any commit attempt; this delivery's commit; or the answer of an in-flight operation it joined. The server MUST NOT use the legacy receipt lookup for a versioned command. It also MUST NOT serve a Durable Object local outcome for it, including:
  - seen-idempotency entries
  - committed action outcomes
  - read caches
  - completed tempo slots
  - eventless results

  A local entry for the key that the decision does not confirm is a resync condition, never an outcome.
- Genesis-not-current proves that no change was made for the versioned intent only when it comes from a decision that preceded every commit attempt for it, or from a committing transaction. After a commit fails without a Writer answer, the server MAY run the decision again. A stored outcome from it MAY be returned. Any other answer, including genesis-not-current, MUST be reported as the uncertain result, because the failed commit may have applied.
- A delivery MAY join an in-flight operation only when that operation has the identical versioned digest. It then makes no Writer call of its own, and returns that operation's answer under the rules above. The join key MUST include the prepared World and genesis, not Durable Object metadata. A timed-out join gives the uncertain result.
- Refusals that make no change and claim no outcome keep their existing codes, and MUST NOT be reported as genesis-not-current. Examples are invalid request, forbidden, rate limited, missing head, stale fence, resync, unavailable Player and busy. An ambiguous result stays ambiguous.

**Rollout**
- The rollout MUST follow this order. Between steps 1 and 5, permit only the owner-authorized adoption in step 2 or a separately owner-authorized incident recovery using the same quiescence and verification rules. After incident recovery, repeat steps 2 and 4 for that World.
  1. Migrate the Writer switch operation, activation metadata, genesis-use records, their repair and a cutover write fence. The fence starts disabled. Every legacy Writer path capable of mutating a fenced World's head or history MUST honor the fence under the World's settlement lock, including calls already dispatched. Admit only the authorized adoption and cutover operations while it is active.
  2. Backfill the activation metadata and genesis-use records for every World, before any Durable Object depends on them. Enumerate the Worlds from the canonical heads and from every World ID the deployment routes to.
     - A head that names a genesis gets that genesis's metadata from its `GENESIS_ACTIVATED` event, or else from Durable Object metadata that names the same genesis. The event counts only when its `world_id` is that World: the event ID is `settlement.<genesis>`, and a later activation of the same genesis on another World overwrites the row. A matching event implies the `ACTIVE` status and freeze that activation sets.
     - Record every verifiable prior genesis for that World from trusted activation and migration provenance, including the currently named genesis. If provenance cannot establish completeness, flag that World and refuse subsequent seed-state supersede until the owner verifies and records completeness. Retain existing verified records during repairs.
     - Use the owner-authorized adoption path for a World with an active Durable Object whose head names none or is absent.
     - The backfill records the genesis each head names when it finishes.
     - A World with no source is reported. After step 3 it refuses settlements until the owner authorizes the repair above and its readback passes.
  3. Deploy Worker and Durable Object code that does three things: activates only through the switch, resynchronizes before any settlement, and treats a genesis authority refusal as a resync. The step is complete only when a readback from every World's Durable Object reports that code version.
  4. Quiesce mutation and enable the cutover write fence for each World under the settlement lock. Read back and classify every World under the fence:
     - For a World with a named genesis, verify that the head still names the recorded genesis, the Durable Object agrees, and the genesis has activation metadata and a use record. Verify each adoption's state, cursor and anchor.
     - For a legitimate pre-activation World with no named genesis and no active Durable Object, verify from the available canonical and activation provenance that there is no missing prior activation. Record the verified absence. This gives no permission for fresh activation.
     - If neither condition can be verified, keep the World fenced, report the failed evidence and repeat step 2 or carry out the authorized repair before repeating the readback.
  5. Migrate and verify the genesis authority rule, the decision operation and the versioned commit. Recheck the verified head or verified pre-activation baseline under the settlement lock before lifting a World's fence. If cutover cannot finish, keep affected writes fenced until the operator verifies a rollback path with no versioned traffic or repairs the World and completes cutover. An adopted head must be preserved through rollback.
  6. Only then may a server accept the versioned form. It may serve verified Worlds while other Worlds remain individually fenced only if every ingress enforces the per-World fence. Fenced Worlds return the existing resync refusal. Verified pre-activation Worlds return the existing missing-head refusal until separately authorized activation completes.
- Each production deploy, migration and backfill in these steps needs the owner's authorization under the repository's ordinary procedure.
- Every hop that a previous code version may serve MUST carry a versioned command in a form that version rejects before world apply or write. That includes the Worker calling a Durable Object.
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
| Operator switch refusal | Existing operator error envelope with proposed code `GENESIS_ALREADY_USED`. The command admission surface still reports `GENESIS_NOT_CURRENT` for a stale preparation. |
| Other results | Existing codes: `WORLD_FORBIDDEN`, `MISSING_HEAD`, `SETTLEMENT_RESYNC`, `IDEMPOTENCY_CONFLICT`, `SETTLEMENT_UNCERTAIN`, `INVALID_REQUEST`. The Writer's `MISSING_CANONICAL_HEAD` is returned as `MISSING_HEAD`, the code the head reader already uses. A head that names no genesis is a new use of it. |
| Activation bootstrap | An activation request member that asks the switch to create the head of an admitted isolated World, mirroring the command request's `allow_bootstrap` |
| Legacy rejection | A supporting server rejects the three new members at the top level of a legacy HTTP body, and at the top level or in the `body` of a WebSocket frame. The check reads the raw request before any envelope is rebuilt. |
| Intent digest input | The existing input object with `admission_schema`, `prepared_world_id` and `prepared_genesis_id` added |

On main, the Worker returns `NOT_FOUND` for an unknown HTTP path before any Durable Object call. A new route therefore fails closed on older Workers. An older Durable Object, by contrast, applies any POST that reaches its command handler with `principal` and `envelope`, and ignores other members. That is why the Durable Object carrier must change too.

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
| A command that succeeds without producing a canonical event | `INVALID_REQUEST`, and the local effect is discarded. |
| A command the World's rules reject, after the decision said proceed | The rejection, with no change. |
| First activation on a head that names no genesis | One switch transaction sets the head genesis and commits the cycle-0 checkpoint, the activation event and the activation metadata. The Durable Object writes its metadata only after that commit. |
| Non-production supersede | One switch from the origin genesis. An origin preparation then gets genesis-not-current, and the Durable Object resynchronizes before its next settlement. |
| A switch with a stale expected genesis or revision, or an invalid new genesis | Resync refusal or `INVALID_REQUEST`, with no change. The Durable Object's world and metadata stay unchanged. |
| A settlement or switch that would clear a named head genesis | Refused, with no change. |
| A → B, then an attempted switch back to A or a new switch to B | Refused with the proposed `GENESIS_ALREADY_USED` code. The head, events, settlements, receipts, checkpoints, metadata and use records remain unchanged. The old A preparation is still refused. A different World may activate A. |
| A switch fails after reserving its target genesis | The reservation rolls back with every other effect. A later valid switch may reserve that identifier. |
| Exact activation retry after a lost acknowledgment | Read the originally bound result without repeating the switch. A changed source, genesis or expected cursor refuses. A later current head stays current. |
| A populated disposable World switches, then settles again | The switch uses `revision + 1`, `sequence + 1`, unchanged canonical cycle and the previous ledger digest. The checkpoint and head share the switch cursor. The next settlement appends from its digest. Replay from before the switch and recovery from the new checkpoint converge at the same state digest. WATCH pages across the switch when both sides are retained. |
| A non-disposable World asks to replace existing state with a seed | Refused without changing state or history. |
| Older activation history cannot establish which genesis IDs the World has used | The World retains the known use records and refuses subsequent seed-state supersede until the completeness requirement is satisfied. |
| A settlement that carries a genesis to a head that names none | Resync refusal, with no change. Only the switch sets a genesis. |
| A production switch on a head that already names a genesis, including after the Durable Object lost its storage | `ALREADY_ACTIVATED`, with no change. |
| A switch on a Writer whose production configuration is missing | Treated as production. |
| Activation of an isolated World with no head | With the bootstrap member on an admitted isolated World ID, the switch creates the head. Without it, the missing-head refusal, with no change. |
| Backfill where the genesis's `GENESIS_ACTIVATED` row names another World | The row is not a source. Durable Object metadata naming the same genesis is used, or the World is reported. |
| A Durable Object with empty storage on a World whose head names a genesis | It resynchronizes the genesis, state, activation metadata, status and freeze before settling. A second production activation is still refused. |
| Resynchronizing to another genesis with tempo slots admitted under the earlier one | The slots are dropped, never settled under the head's genesis. |
| An existing World whose head got its genesis from a settlement | After the backfill, resynchronization completes and settlements continue. A World with no backfill source is reported. |
| An already-active headless World with a verified nonzero source cursor | Owner-authorized adoption preserves the actual cycle, sequence and state digest. The first later event appends at source sequence plus one. No prior history is synthesized. The adoption anchor records whether the prior ledger was verifiable. |
| An active Durable Object whose state diverges from its existing genesis-less head, or whose authorized source has changed | Adoption refuses without advancing the head, consuming a genesis reservation or writing an activation record. |
| Backfill tries to adopt without the owner-authorized source | Refused even if ordinary fresh-creation bootstrap is available. |
| Head missing while canonical settlements or checkpoints remain | Headless adoption refuses. Restore the canonical head through an authorized repair of the existing history. |
| A legacy write is in flight while adoption or cutover takes the World lock | The authorized readback accounts for a write committed before the fence. A queued or later write cannot mutate the World under the fence. Authority is installed and the verified head is rechecked before the fence lifts. |
| Repair of a World with no backfill source | The owner-authorized repair records the missing metadata without changing the head, and the World's readback passes before it settles again. |
| A tempo or receiptless settlement from a Durable Object with stale metadata | Resync refusal with no change. The Durable Object resynchronizes, and the World does not enter an incident state. |
| Before the authority rule is migrated | Readback verifies each active World's head, activation metadata, use record and Durable Object agreement under the fence. A legitimate pre-activation World has verified absence and needs no genesis record. An apparently active World with missing provenance stays fenced. |
| Writer unavailable, or its reply invalid or oversized | Uncertain. The intermediary does not report genesis-not-current. |
| A Worker or Durable Object without support | `NOT_FOUND` or `INVALID_REQUEST` before world apply. The client does not downgrade to the legacy route. |
| The versioned members on the legacy route or in a WebSocket frame at a supporting server | `INVALID_REQUEST` before world apply. |
| A versioned command that would enter tempo admission | `INVALID_REQUEST` before world apply. |

The isolated PostgreSQL prototype in the evidence record tests the Writer part:
- the decision operation and the versioned commit
- the rule that a settlement carries exactly the head's genesis
- the switch's genesis, revision, identifier and production once-only checks
- an independent reproduction of genesis reuse and a per-World reservation candidate, tested separately on PostgreSQL 16.2
- the races and REPEATABLE READ
- a SQL model of the step after a failed commit

It does not exercise:
- the switch's checkpoint, event and metadata, or head creation
- the backfill
- Durable Object resynchronization, tempo slot dropping and the tempo incident path
- the Worker paths, the route and rollout
- an intermediary, the SDK or Orin

Those need runtime qualification.

## Workflows

- Noema-Specs owns the proposal and adoption through `SKILL.SPEC_CHANGE`, `SKILL.RFC` and `SKILL.SCHEMA`. That includes the version review of the proposed identifiers and any RFC-0145 clarification that observation takes its genesis from the head.
- Noema owns:
  - the genesis switch operation, activation through it, Durable Object resynchronization and the genesis authority rules
  - the decision operation and the versioned commit
  - the route, the Durable Object carrier and the pre-Writer paths
  - the rollout order and conformance

  Reuse the existing settlement lock, receipt identity and PostgreSQL Writer. Qualify each path, including the version-skewed Worker and Durable Object, on an isolated Worker and PostgreSQL clone before any release.
- The official SDK owns capturing the prepared World and genesis from a strict identity-bearing observation and freezing the versioned envelope. Orin owns keeping refused entries pending in its journals.
- Reuse existing validation workflows. Production activation requires the repository's ordinary release and authorization procedure.
