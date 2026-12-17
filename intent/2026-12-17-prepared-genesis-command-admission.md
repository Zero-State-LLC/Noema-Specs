# Intent: Prepared genesis command admission

**Status:** `draft`

**Next stage:** `specify/prepared-genesis-command-admission.md`

**Author:** Astra

**Date:** 2026-12-17

This record is process only. It is not a spec, not a plan, and not an RFC. It does not authorize implementation.

## Problem

A Controller can prepare a signed command, store it, and send it later, for example after a restart. If the World changes genesis in between, the command can execute in the successor World although it was planned against the old one. Nothing on the wire tells the Writer which World and genesis the Controller prepared the command for.

The command envelope has no genesis member. The Worker builds the Writer's settlement genesis from its own Durable Object metadata. The live Writer does not compare genesis at all: each settlement writes the requested genesis onto the World head, and only the revision fence stops a stale writer. An isolated fixture showed that a guard under the Writer lock can refuse a stale first send, but the comparison value came from fixture custody, not from the request.

The runtime has no single genesis authority either. Activation stores the new genesis in Durable Object metadata and records an activation event, but it does not touch the canonical head. The head takes the new genesis only at the next canonical settlement, because every settlement passes the metadata genesis. A Durable Object with stale metadata can therefore move the head back to an earlier genesis. Observation identity, in turn, reads the genesis from that metadata.

The first switch design allowed a World to reuse a retired genesis. The disposable Writer prototype showed that an unsent command refused after A → B could settle after B → A. The same prototype verified that a per-World reservation within the switch transaction prevents that sequence. Current activation initializes cycle and sequence at zero; applying that initialization to a World with canonical history would collide with its append cursor. Existing headless snapshot adoption preserves the source cycle and sequence and marks the start of the recoverable history.

Several paths also answer a send before the Writer decides anything, or after the Writer failed:

- the stored-receipt replay before a commit
- the receipt lookup and replay after any failed commit, and after the head changed between two reads
- the Durable Object's cached outcomes, committed action outcomes and read cache, including eventless successes
- the join onto an in-flight duplicate
- tempo admission, which settles later

The command Writer replays a stored receipt under the World settlement lock before the canonical settlement runs. A genesis check placed only at the final commit would miss all of these paths.

On main, the Worker ignores unknown envelope members and does not validate `protocol_version`. The Durable Object applies any request that carries a principal and an envelope, and ignores other members. Cloudflare documents that a new Worker version can call a Durable Object that still runs the previous version. A new member would therefore be dropped silently by older code, and the command would commit without the check.

## Proposed outcome

The committed World head becomes the single genesis authority. Only a Writer switch operation changes it, and Durable Object metadata and observation identity follow it.

Each World uses a genesis identifier once, with prior use recorded across retirement and recovery. A switch on a populated disposable World preserves the canonical timeline and appends a checkpoint boundary. Migration of an already-active World preserves its verified existing state and cursor. It requires separately authorized adoption when the canonical head or its genesis is missing. Replay records a missing historical prefix when evidence begins at an adopted snapshot.

A Controller can send a prepared command in a versioned form that carries the World and genesis it prepared the command for. Every outcome for that form comes from the Writer:

- a read-only decision, which compares the prepared genesis with the head before reading any receipt
- or the commit, which makes the same decision again under the settlement lock and the head row lock, before any replay or write

On a mismatch, the request makes no canonical change and gets a genesis-not-current refusal that discloses nothing else. Local caches never answer for the versioned form. A failed commit is followed only by a stored outcome or the uncertain result. Every hop that older code may serve rejects the versioned form before world apply, so the check is never skipped silently.

## Affected users / systems

Orin resident Controllers, the official Controller SDK and its prepared actions, the hosted Worker and Durable Object, the canonical PostgreSQL Writer, genesis activation, and qualification clients.

## Constraints / non-goals

- No runtime code in this repository.
- Legacy envelopes, their intent digests, settlement IDs, receipts and retry behavior stay unchanged. The spec lists the legacy behaviors that the genesis authority rules do change:
  - settlements whose genesis differs from the head's, including one that would set or clear it
  - activation, supersede and head adoption
  - where the production once-only activation rule is enforced
  - Durable Object resynchronization before settling, and tempo slots from an earlier genesis
  - the tempo response to a genesis refusal
  - legacy requests that carry the new members
- The prepared World and genesis are comparison data only. They never select, create or rebind a World or genesis.
- A refusal establishes only that this delivery made no canonical change. It does not establish that the prepared action never executed, because an earlier delivery may have committed under the origin genesis.
- The versioned form in this version covers HTTP commands whose success commits canonical events. It refuses tempo admission and eventless commands.
- Supersede with seed-state replacement is limited to an operator-admitted disposable World. Recovering an existing activation keeps the adopted snapshot and source provenance.
- Not decided here:
  - historical disposition of entries left pending after a switch
  - the retention window
  - the first-class provenance record
  - tempo, WebSocket and MCP carriers

## Open questions

- The spec proposes that genesis activation, including the non-production supersede, becomes one Writer switch transaction, with the head as the only genesis authority. This changes how activation takes effect, and needs the owner's decision at review. If it is rejected, the genesis authority rules and the switch contract are withdrawn, and the fence needs another source of genesis authority.
- Review the recommendation to reserve previously used genesis IDs. Rehearsing the same deterministic seed again can use a distinct disposable World. If a World must reuse the identifier, the wire contract needs a distinct activation identity through observation, admission, receipts and custody.
- Which carrier should a later version give tempo admission, so the prepared genesis travels with an accepted slot and is checked again at settlement?
- Should the route name and identifiers proposed in the spec be registered as written, or adjusted in version review?

## Verified / assumed claims

All runtime links are pinned to Noema main `d02a02dd`.

| Claim | Label | Basis |
|---|---|---|
| The hosted command envelope has no genesis member. The Worker reads the body with a type cast and does not reject unknown members. | `OBSERVED` | [Envelope type](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/types.ts#L133-L147) · [Command route](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/index.ts#L1345-L1358) |
| `protocol_version` is not validated. It only enters the intent digest, and the settlement ID covers World, Player and key. | `OBSERVED` | [Receipt binding](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/settle.ts#L682-L698) |
| An unknown HTTP path returns `NOT_FOUND` from the Worker before any Durable Object call. | `OBSERVED` | [Router fallthrough](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/index.ts#L1640) |
| Any POST that reaches the Durable Object's command handler with `principal` and `envelope` is applied, and other members are ignored. | `OBSERVED` | [Durable Object command handler](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2261-L2279) |
| A request can reach a new Worker version that calls a Durable Object still running the previous version. | `OBSERVED` | [Cloudflare: Durable Objects known issues, code updates](https://developers.cloudflare.com/durable-objects/platform/known-issues/#code-updates) |
| WebSocket action frames are rebuilt into an envelope from selected members, so other frame members are dropped. | `OBSERVED` | [Frame mapping](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/protocol-ws.ts#L246-L263) |
| The Worker replays a stored receipt, serves cached outcomes, and joins an in-flight duplicate keyed on its own metadata genesis. Each can return before the Writer runs. | `OBSERVED` | [In-flight join](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2921-L2956) · [Receipt replay](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2974-L2976) · [Cached outcomes](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L3051-L3068) · [Committed outcomes and read cache](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L3112-L3136) |
| After any failed commit other than an idempotency conflict, and when the head changed between two reads, the Worker looks up the receipt and replays it. | `OBSERVED` | [Head changed](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2834-L2845) · [Failed commit](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2882-L2893) |
| Eventless mutating successes are bound locally and folded into the next checkpoint, not committed on their own. | `OBSERVED` | [Eventless binding](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L3235-L3244) |
| The command Writer takes the World settlement lock, then replays an existing receipt before it calls the canonical settlement, and raises `SETTLEMENT_CONFLICT` when that returns an existing settlement. | `OBSERVED` | [Command Writer](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/supabase/migrations/20261202030000_noema_wave3_hygiene_and_peer_binding.sql#L151-L201) |
| The canonical settlement returns an existing settlement before it locks the head row, and otherwise writes the requested genesis onto the head without comparing it. Its own lock is per settlement ID. The World lock is taken in its wrapper. | `OBSERVED` | [Canonical settlement](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/supabase/migrations/20261202010000_noema_delta_checkpoint_settlement.sql#L118-L204) · [Wrapper lock](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/supabase/migrations/20261201020000_noema_settlement_payload_opt.sql#L198) |
| Activation stores the new genesis in Durable Object metadata and records an activation event without touching the head. Production refuses a second activation, and only non-production may supersede one. Every settlement path passes the metadata genesis. | `OBSERVED` | [Activation](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2116-L2204) · [Activation event](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/settle.ts#L273-L313) · Settlement genesis: [command](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2861), [receiptless](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L3274), [tempo](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L3533) |
| A tempo settlement refused with any code other than a contention code moves the World to `INCIDENT` and stops the tempo alarm. `SETTLEMENT_RESYNC` is not a contention code. | `OBSERVED` | [Contention codes](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/settle-fence.ts#L9-L15) · [Failure plan](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/settle-fence.ts#L136-L144) · [Incident](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L3573-L3592) · [Alarm](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L3451-L3456) |
| A direct head writer, `putWorldHead`, exists. No runtime code calls it; a unit test does. | `OBSERVED` | [Head writer](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/settle.ts#L368-L399) · [Test caller](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/test/settle-head.test.ts#L124) |
| The `GENESIS_ACTIVATED` event carries the genesis, cycle-0 digest, World seed, profile and story seeds. Its settlement ID is `settlement.<genesis>`. Activation completes, and records whether the event settled, even when it did not. | `OBSERVED` | [Activation event](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/settle.ts#L284-L313) · [Activation result](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2188-L2201) |
| The once-only activation check reads Durable Object metadata. A Durable Object with empty storage loads unactivated `DEMO_SEED` metadata. | `OBSERVED` | [Activation check](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2119-L2133) · [Default metadata](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2423) |
| Operator head adoption creates a first head that names a caller-supplied genesis. | `OBSERVED` | [Head adoption](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/supabase/migrations/20260816023118_noema_adopt_live_world_head.sql#L49-L57) |
| Settled events are upserted on their event ID with duplicate merging, so a later `GENESIS_ACTIVATED` row for the same genesis on another World replaces the earlier one. Activation sets status `ACTIVE` and freezes the configuration, but the event payload carries neither. | `OBSERVED` | [Event upsert](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/settle.ts#L249-L257) · [Activation metadata](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2168-L2176) |
| On a World with no head, the first command bootstraps the head with the metadata genesis, but only when the request asks for bootstrap on an admitted isolated World ID, or under the production bootstrap latch. | `OBSERVED` | [Bootstrap admission](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2320) · [First-command bootstrap](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2847-L2870) |
| The genesis ID is computed from claim-bearing content that excludes the World ID. | `OBSERVED` | [Genesis ID](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/genesis.ts#L905-L922) |
| Two Worlds can therefore share a genesis ID, so the prepared World must travel with the prepared genesis. | `INFERRED` | The genesis ID claim above. |
| In an isolated fixture, a guard under the Writer lock refused a stale prepared first send after a genesis-pointer change, with no canonical change. The expected genesis came from fixture custody. | `OBSERVED` | [Hosted receipt job](https://github.com/Zero-State-LLC/Noema/actions/runs/49958813229/job/153988653951) · [Noema #1208](https://github.com/Zero-State-LLC/Noema/pull/1208) |
| That guard compares the head with the prepared genesis first, then refuses a candidate genesis other than the prepared one. The hosted log does not show the candidate refusal being exercised. | `OBSERVED` | [Guard source on the #1208 branch](https://github.com/Zero-State-LLC/Noema/blob/49b61bdb31d0acdca77586ce253b45942333c456/workers/noema/scripts/prepared-genesis-fence.sql#L21-L29) |
| Accepted observation identity takes `genesis_id` from loaded WorldMeta and treats an expected genesis as comparison data only. | `OBSERVED` | [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) |
| A head-authoritative genesis, a Writer decision before any receipt read, and a versioned form that every older hop rejects close the first-send gap. Existing Worlds first need their activation metadata backfilled, because no current head got its genesis from a switch. Legacy envelopes are unchanged. | `INFERRED` | The observations above. A disposable PostgreSQL prototype tests the Writer part. The Worker, Durable Object and rollout paths need runtime qualification. |

## Author / date

- **Author:** Astra
- **Date:** 2026-12-17
