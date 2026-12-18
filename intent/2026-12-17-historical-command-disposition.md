# Intent: Historical command disposition

**Status:** `draft`

**Next stage:** `specify/historical-command-disposition.md`

**Author:** Astra

**Date:** 2026-12-17

This record is process only. It is not a spec, not a plan, and not an RFC. It does not authorize implementation.

## Problem

A Controller can prepare a command for one World and genesis and send it after the genesis has switched. The drafts in [Noema-Specs #618](https://github.com/Zero-State-LLC/Noema-Specs/pull/618) refuse that send with genesis-not-current and no canonical change. The refusal does not say whether an earlier delivery of the same command committed under the origin genesis, for example when an acknowledgment was lost before the switch. Under [Noema-Specs #617](https://github.com/Zero-State-LLC/Noema-Specs/pull/617), the Controller keeps such an entry in historical custody, outside every live journal, until a separately authorized historical disposition contract decides it. No such contract exists, so a custody entry can never close.

The client cannot decide it alone:

- If it treats the entry as never executed and plans the action again, an action that did commit under the origin happens twice.
- If it treats the entry as executed, an action that never committed is lost.
- Asking the existing receipt lookup does not settle it either. A missing receipt proves nothing today, because a later commit can still write it.

A missing receipt proves nothing today because three things are true:

- Command receipts carry the World, Player, key, intent digest, settlement and outcome. They carry no Controller and no genesis.
- Only successful outcomes are stored.
- A key that has no receipt can still commit later through the legacy command path, a tempo batch, or a World that returns to an earlier genesis.

## Proposed outcome

A Controller can ask the Writer to decide a custody entry that holds a versioned prepared command from #618, once the entry's origin genesis has been retired on its World. The Writer answers from one consistent snapshot, without locking or writing anything:

- **Executed:** the exact prepared intent committed under the origin genesis. Its receipt is bound to the asking Controller, as #617 proposes. The answer carries the original outcome and receipt coordinates.
- **Not executed:** no receipt for the exact prepared intent exists, and none can ever be written.
- **Unresolved:** every other case. The entry stays in custody.

The not-executed answer is sound only under #618's rules, with three proposed additions to them:

- a settlement must carry the head's exact genesis;
- a World never returns to a genesis it has used. The addition: every path that names a genesis on a head either reserves it as the newest or names exactly the newest reserved one. Every other use-record insert, the backfill included, keeps the head's genesis newest. No restore may bring a retired genesis back either. The decision also answers only for a genesis that is no longer the newest reserved one, so an out-of-order backfill cannot make an answer false.
- the versioned commit is the only path that can write a receipt for a versioned intent, and it does so only while the head names that genesis. The addition makes the Writer enforce this:
  - it derives the digest and the genesis it gates on from one hashed input, which must have exactly its seven members, each once;
  - it stores versioned digests in a distinct form, which every other receipt writer refuses.

Together these mean that once the head names another genesis, the set of receipts for the retired origin is frozen. A read taken after the switch is final, and no disposition record has to be written.

The Controller then closes the custody entry. An executed entry closes as a historical outcome of its origin journal and does not inform the current journal. A not-executed entry closes as never executed. Not executed never authorizes resending the envelope or reusing its key: a new action needs a fresh observation, a fresh preparation and a new key, and is never automatic.

A design that writes a disposition record was considered. It would make every path that can write a versioned receipt check the record under the settlement lock. Under #618's reservation that record adds nothing. A check in the tempo peer loop would also let a Controller wedge a tempo batch into incident by disposing of a key that a slot still holds. The design stays available if the reservation is rejected.

## Affected users / systems

Orin resident Controllers and their historical custody, the official Controller SDK, the hosted Worker, and the canonical PostgreSQL Writer.

## Constraints / non-goals

- No runtime code in this repository.
- The decision is read-only. It changes no head, receipt, settlement, event, checkpoint, activation metadata or genesis use record, and invokes no reducer.
- Only custody entries that hold the exact versioned envelope of #618 can be decided. Legacy envelopes, legacy receipts and custody entries without a versioned origin stay pending. A legacy intent digest does not cover the genesis, and a legacy receipt has no origin.
- The client command wire, legacy intent digests, settlement IDs, retry behavior and the #617 lookup are unchanged.
- On its own surface, the contract amends two #617 rules:
  - the absence of the exact versioned intent's receipt establishes non-execution;
  - another Controller's receipt is distinguishable from a missing one.
- Tempo, WebSocket and MCP carriers are out of scope, as they are for the versioned form.
- The contract depends on #618's genesis authority, genesis reservation and versioned commit, and proposes three amendments to #618:
  - versioned digests that the Writer derives, together with the genesis it gates on, from one hashed input, and stores in a form other receipt writers refuse
  - a reservation order for genesis use records, kept by every insert, the backfill included
  - a head lifecycle rule: every path that names a genesis on a head either reserves it as the newest or names exactly the newest reserved one
- The executed answer also depends on #617's Controller and origin binding at settlement. Without that binding, executed intents stay unresolved.
- In production, #618 refuses a switch on a head that already names a genesis, so historical custody from a switch arises on rehearsal Worlds, or after an owner-authorized repair or adoption.
- Not decided here:
  - receipt retention
  - how long a client keeps closed custody entries
  - telemetry about dispositions

## Open questions

- Should the two #617 amendments be accepted? They change a disclosure boundary.
  - The first lets a missing receipt establish non-execution under the stated preconditions.
  - The second lets a Controller learn whether another Controller of the same Player executed an exact intent under an exact key on the retired origin. That probe needs the exact key and intent. While the origin was current, the existing command path replayed the full stored outcome for that same probe to any Controller of the same Player.
- Should #618 take the three proposed amendments: the Writer-derived versioned digest and its stored form, the reservation order, and the head lifecycle rule? Or should they live in this contract's rollout?
- If the owner rejects genesis reservation in #618, should this contract move to a written disposition record checked by every path that can write a versioned receipt, or wait?
- Should the Writer also refuse a digest input that is not in the Worker's canonical serialization? Today extra whitespace is harmless, but it gives the same intent a second identity. Refusing it needs a serialization the Writer can reproduce exactly, including numbers in the arguments.
- Should the decision be a separate route, as proposed, or a mode of the #617 lookup?
- Should the route name and identifiers proposed in the spec be registered as written, or adjusted in version review?

## Verified / assumed claims

All runtime links are pinned to Noema main `bff74635`. Draft links are pinned to #617 head `c27ff88b` and #618 head `218e4f45`.

| Claim | Label | Basis |
|---|---|---|
| A command receipt holds the World, the Player as actor, the key, the command identity over those three, the intent digest, the settlement ID and the outcome. It has no Controller or genesis column. The digest column admits only `sha256:` and 64 hex digits, and only an outcome with `ok: true` can be stored. A later migration only drops the settlement ID's uniqueness, so co-resolved tempo peers can share one settlement. | `OBSERVED` | [Receipt table](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/supabase/migrations/20261130030000_noema_command_settlement.sql#L26-L35) · [Uniqueness dropped](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/supabase/migrations/20261202010000_noema_delta_checkpoint_settlement.sql#L57-L60) |
| The receipt lookup is a `STABLE` read. It returns `null` when no row exists, raises `IDEMPOTENCY_CONFLICT` for another intent under the same key, and otherwise replays the stored outcome with its revision and sequence. The Worker calls it over REST. | `OBSERVED` | [Receipt lookup](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/supabase/migrations/20261130030000_noema_command_settlement.sql#L129-L161) · [Worker call](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/workers/noema/src/settle.ts#L724-L734) |
| The command Writer inserts the primary receipt in the settlement transaction, then a receipt for each co-resolved tempo peer. A peer whose key holds another intent raises `IDEMPOTENCY_CONFLICT` and fails the whole batch. | `OBSERVED` | [Primary and peer receipts](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/supabase/migrations/20261202030000_noema_wave3_hygiene_and_peer_binding.sql#L236-L280) |
| No migration or Worker source deletes or truncates receipt rows. The only retention deletes are of checkpoints. Disposable test fixture scripts truncate tables. | `OBSERVED` | Code search of `supabase/` and `workers/` at the pinned commit · [Checkpoint retention](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/supabase/migrations/20261202020000_noema_checkpoint_gate_retention.sql#L34) |
| The receipt actor is the authenticated Player, so the receipt keyspace is per Player, not per Controller. | `OBSERVED` | [Receipt binding call](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/workers/noema/src/world-do.ts#L2792-L2797) |
| The Worker computes the intent digest from the command, arguments, client action sequence and protocol version. The key falls back to the request ID. | `OBSERVED` | [Receipt binding](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/workers/noema/src/settle.ts#L682-L698) |
| An eventless success is bound in Durable Object state, not in a Writer receipt. | `OBSERVED` | [Eventless binding](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/workers/noema/src/world-do.ts#L3253-L3258) |
| #617 keeps a genesis-not-current entry in historical custody, with its exact envelope, origin genesis and journal ID, until a historical disposition contract decides it. It proposes that the Writer bind genesis and Controller at settlement. | `OBSERVED` | [#617 recovery contract](https://github.com/Zero-State-LLC/Noema-Specs/blob/c27ff88ba86d34c972fff3708390d542f1da0a50/specify/scoped-controller-receipt-recovery.md) |
| #618's versioned intent digest adds the selector, prepared World and prepared genesis to the existing input. The versioned form is refused for tempo admission and for eventless success. A settlement must carry the head's exact genesis, and a World uses each genesis identifier at most once. | `OBSERVED` | [#618 spec](https://github.com/Zero-State-LLC/Noema-Specs/blob/218e4f45f508ed2b63bdfa06b026d8434ad1260c/specify/prepared-genesis-command-admission.md) |
| A legacy digest input has four fixed top-level members and a versioned one has seven, so no legacy intent can match a versioned digest, short of a SHA-256 collision. | `INFERRED` | The receipt binding and the #618 digest rule above. |
| Without genesis reservation, a command refused after A → B can settle after B → A. A not-executed answer given before the switch back then becomes false. With reservation, the switch back is refused. | `OBSERVED` | #618's disposable prototype. In this draft's prototype, the `switch-accepts-used` mutant shows the change through the switch back. The `no-reservation` mutant is caught earlier: the origin stays the newest reserved genesis, so the decision answers unresolved. |
| The Writer accepts an intent digest as an opaque value from its caller. In the prototype, two calls each turned an earlier not-executed answer into unresolved: a legacy commit carrying a versioned digest under the successor genesis, and a versioned commit that gated on a genesis other than the one its digest covered. Two rules prevent this: a legacy path that refuses the versioned digest form, and a versioned commit that derives both from one hashed input. | `OBSERVED` | The legacy-path probe and resynchronized send in this draft's prototype matrix, and its `legacy-accepts-versioned` and `digest-not-derived` mutants |
| The receipt lookup, which the command Writer calls first, and the tempo peer loop each accept only `sha256:` digests. | `OBSERVED` | [Lookup check](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/supabase/migrations/20261130030000_noema_command_settlement.sql#L143-L145) · [Command Writer call](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/supabase/migrations/20261202030000_noema_wave3_hygiene_and_peer_binding.sql#L152) · [Peer check](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/supabase/migrations/20261202030000_noema_wave3_hygiene_and_peer_binding.sql#L253-L254) |
| In the prototype, a head repair that names any used genesis let a retired genesis become current again, and the answer changed from not executed. A repair that names an unused genesis without reserving it is caught by the decision itself, which then answers unresolved. | `OBSERVED` | The head lifecycle case in this draft's prototype matrix, and its `repair-any-used` and `repair-without-reservation` mutants |
| #618's backfill records every verifiable prior genesis and the head's genesis, and its repair can add missing records later. Neither fixes their order. In the prototype, use records written head first, then older, let a repair bring the older genesis back. Without the decision's newest-reserved check, an earlier not-executed answer became false. | `OBSERVED` | [#618 backfill](https://github.com/Zero-State-LLC/Noema-Specs/blob/218e4f45f508ed2b63bdfa06b026d8434ad1260c/specify/prepared-genesis-command-admission.md#L125-L129) · [#618 repair](https://github.com/Zero-State-LLC/Noema-Specs/blob/218e4f45f508ed2b63bdfa06b026d8434ad1260c/specify/prepared-genesis-command-admission.md#L222) · The backfill-order case in this draft's prototype matrix, and its `newest-not-checked` and `current-decides` mutants |
| `jsonb` keeps only the last of repeated keys. In the prototype, a digest input naming the prepared genesis twice passed the commit gate and wrote a receipt, unless the Writer counted the members. | `OBSERVED` | The member probes in this draft's prototype matrix, and its `members-unchecked` mutant |
| When the canonical head is missing, incident recovery adopts the live snapshot as the head, naming the genesis its caller supplies. | `OBSERVED` | [Incident recovery](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/workers/noema/src/incident-recover.ts#L77-L94) · [Head adoption](https://github.com/Zero-State-LLC/Noema/blob/bff746354c2da9ede380d9623747d2e5b3a6cd80/supabase/migrations/20260816023118_noema_adopt_live_world_head.sql#L5) |
| Under #618 with the three proposed amendments, once the head names another genesis, no receipt can be added for an intent prepared under the retired one. A read after the switch therefore decides it permanently, and needs no lock or record. | `INFERRED` | The claims above. A disposable PostgreSQL prototype tests the Writer part, including three races and 21 mutants. Eight of them each turn an earlier final answer false. |

## Author / date

- **Author:** Astra
- **Date:** 2026-12-17
