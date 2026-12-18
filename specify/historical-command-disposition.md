# Historical command disposition

**Status:** Draft for review.

**Intent:** [Historical command disposition](../intent/2026-12-17-historical-command-disposition.md).

This proposal depends on two drafts now on the main branch.

- [Scoped Controller receipt recovery](scoped-controller-receipt-recovery.md) (#617) defines historical custody and binds receipts to a Controller.
- [Prepared genesis command admission](prepared-genesis-command-admission.md) (#618) defines the versioned form, genesis authority and reservation.

Both proposals must be adopted before this one. Merging either draft does not authorize implementation.

## Journeys

1. A Controller prepares a versioned command and stops before sending it. The World's genesis switches. After restarting, the Controller's send is refused with genesis-not-current, and it moves the entry to historical custody. It asks for a disposition and gets not executed. It closes the entry. Any new action starts from a fresh observation, with a new key.
2. A Controller sends a versioned command and the acknowledgment is lost. The genesis switches before it learns the outcome. It moves the entry to historical custody and asks for a disposition. It gets executed, with the original outcome and receipt coordinates. It closes the entry as a historical outcome of the origin journal. The outcome does not inform the current journal.
3. A Controller asks while its observation is behind and the origin genesis is still current. It gets unresolved, and follows #617: the lookup, and the entry's restore into the origin journal.
4. The Writer is unavailable when a Controller asks. It gets unresolved, keeps the entry in custody and may ask again later.

## Scope and preconditions

- A disposition decides only a historical custody entry under #617 that holds the exact versioned envelope of #618. That envelope carries the selector, the prepared World and the prepared genesis. A request that is not that versioned form gets the existing `INVALID_REQUEST` before any Writer read. Legacy custody entries stay pending.
- Such entries arise where a World's head moves to another genesis:
  - In production, #618 refuses a switch on a head that already names a genesis. So this happens on Worlds admitted for disposable rehearsal, or after an owner-authorized repair or adoption.
  - An entry whose prepared World the Controller can no longer be admitted to gets `WORLD_FORBIDDEN`, and stays in custody.
- A deployment MUST NOT serve this contract unless all of these hold for every World it serves.
  - **Genesis authority.** #618's genesis authority rule holds: a settlement carries exactly the head's genesis.
  - **Head lifecycle.** No head row is deleted. Every path that names a genesis on a head MUST, in the same transaction and under the settlement lock, do one of two things: reserve that genesis as the World's newest use, or name exactly the World's newest reserved genesis. Anything else is refused with `GENESIS_ALREADY_USED` and no change. The World's newest reserved genesis MUST always be the one its head names, or last named. The rule covers:
    - the switch
    - #618's adoption and head repair
    - incident recovery, which today adopts a missing head with the genesis its caller supplies through `noema_adopt_live_world_head`
    - any operator tool

    This needs a monotonic reservation order on the use records, and a change to `noema_adopt_live_world_head`. Both fit under the settlement lock. This is a proposed amendment to #618.

    Every other insert of a use record MUST also take the settlement lock and keep the head's genesis newest. This includes #618's backfill and the repair that records missing metadata. Such an insert records prior genesis identifiers before the one the head names. An insert that would record a prior genesis after it is refused, and the World is reported, as #618 reports incomplete provenance. #618's readback MUST check the order for every World before this contract is served for it. The decision does not depend on that order for soundness: see step 2.
  - **Genesis reservation.** #618's switch reserves its target in the same transaction and refuses a used genesis. A genesis with no use record on the World gives unresolved. So a World whose older history #618 could not show complete stays safe.
  - **Versioned receipts.** Only #618's versioned commit writes a receipt for a versioned intent. It writes one only when the head names the prepared genesis, decided under the World settlement lock and the head row lock.
    - The Writer MUST enforce this in three ways. These are proposed amendments to #618 for version review.
      - **The input binds the genesis.** The versioned commit MUST derive the intent digest, and the prepared World and genesis it gates on, from one value: the canonical digest input the Worker hashed. The Writer hashes that input itself and reads the prepared World and genesis from it. So a caller cannot pair a digest with another genesis.
        - Before any lock, the Writer MUST refuse with `INVALID_REQUEST` an input whose top level is not exactly the seven members, each once. A parser that keeps only the last of repeated keys would otherwise gate on a genesis the hashed bytes also name differently.
        - The Writer hashes the exact bytes it receives. So the Worker MUST send the bytes it hashed for the custody digest, in its canonical serialization (`stableStringify` today).
      - **A form only the versioned commit writes.** It stores the digest as `sha256-prepared:` in place of `sha256:`.
      - **Every other writer refuses that form.** The legacy command Writer, the tempo peer loop and every other receipt writer MUST refuse it with the existing `INVALID_COMMAND_RECEIPT`.
    - Today the receipt column admits only `sha256:`, and the existing functions check the same thing:
      - the receipt lookup checks it;
      - the command Writer calls the lookup first;
      - the peer loop checks it on its own.

      So the legacy and tempo paths already refuse the new form. Relaxing the column MUST keep those checks.
    - The versioned commit MUST use a split-out settlement body that is not granted to any caller. #618's decision and #617's lookup MUST accept the versioned form.
    - The Writer cannot stop a holder of its credential from settling the same command content as another intent: a legacy intent, or a versioned intent with another prepared genesis. That intent has its own identity. This contract decides it as not executed for the requested one. #618 forbids every hop to apply the versioned form through any other path, and requires the Worker to build the digest input from the validated envelope. This contract relies on both rules.
  - **No deletion.** No receipt and no genesis use record is deleted or changed. No insert may update an existing use record either, for example through `ON CONFLICT DO UPDATE`.
  - **No restore past a switch.** The Writer is not restored to a point before a switch on which a served decision relied. A restore that rolls back such a switch is an incident. The deployment MUST stop serving this contract and fence the affected Worlds against settlement until an owner-authorized repair restores the switch.
- Any future path that can write a receipt for a versioned intent MUST make the same decision under the same locks before it is deployed alongside this contract. Examples are a tempo carrier, an eventless binding and a repair tool.
- A future receipt retention policy MUST keep the command identity and intent digest of every pruned versioned receipt. Otherwise the deployment MUST stop answering not executed for the affected Worlds.
- If #618 is adopted without genesis reservation, this contract MUST NOT be served.

## Decision contract

- The surface MUST authenticate and authorize the present Controller using existing agent admission. The Player and Controller come from admission, never from the request body. The prepared World MUST be the admitted World. Otherwise the existing `WORLD_FORBIDDEN` applies.
- The Worker MUST validate the prepared envelope exactly as the versioned route validates it, without world apply. It MUST build the canonical digest input exactly as the versioned route builds it, and the decision MUST derive the digest from that input as the versioned commit does. Any validation failure returns `INVALID_REQUEST` before any Writer read.
- The Writer MUST decide in one read-only operation over one consistent committed snapshot. It takes no lock, and writes nothing. It decides in this order:
  1. It reads the World's head. When there is no head, the head names no genesis, or the head names the prepared genesis, the result is unresolved. On this path the Writer MUST NOT read receipt, settlement or origin records, as #617 requires for its genesis-not-current path.
  2. When the World has no genesis use record for the prepared genesis, or the prepared genesis is the World's newest reserved one, the result is unresolved, again without receipt reads.
     - A genesis never used on the World could still be activated there later.
     - The newest reserved genesis could still be named by a repair, whatever the head names, if the use records were written out of order.
  3. It reads the receipt for the command identity of World, Player and key. When there is none, or its intent digest differs from the request's, the result is not executed.
  4. When the receipt is bound under #617 to the requesting Controller and to the prepared genesis, the result is executed. It carries the original outcome and the receipt's settlement ID, revision and sequence.
  5. Otherwise the result is unresolved.
- Unresolved MUST be one indistinguishable result for every case above. An intermediary MUST map an unavailable Writer and an invalid or oversized reply to unresolved. An intermediary MUST NOT produce executed or not executed itself.
- Executed and not executed are final. While the preconditions hold, a later decision for the same request gives the same answer.
- The decision MUST be a private, non-cacheable read. It MUST NOT:
  - invoke a reducer
  - submit a game action
  - seed storage or repair a Durable Object projection
  - change a head, receipt, settlement, event, checkpoint, activation metadata or genesis use record

## Why not executed is sound

Suppose a snapshot shows the head naming another genesis, and a use record for the prepared genesis on this World. Then the switch away from the prepared genesis has committed.

A versioned commit of an intent prepared for that genesis gates on the genesis inside the input it hashes. It takes the same settlement lock and head row lock. So any such commit either committed before the switch, and is visible in the snapshot, or runs after it and is refused. That holds whichever genesis the sending Durable Object passes as the settlement candidate.

Nothing can make the prepared genesis current again:
- genesis reservation refuses a switch back;
- the head lifecycle rule refuses a head creation, adoption or repair that names it, because it is used and is not the newest reserved genesis. The decision checked that in the same snapshot. Use records are never deleted and their order only grows, so it can never become the newest again. That holds even if a backfill recorded genesis identifiers out of order;
- a Writer restore that undoes the switch is handled as an incident.

No other path can write a receipt for a versioned intent, because every other receipt writer refuses the versioned digest form. The versioned commit cannot write the digest of an intent prepared for one genesis while gating on another, because it reads both from one hashed input. A legacy digest input has four fixed top-level members and a versioned one has seven, so a legacy intent cannot reproduce a versioned digest, short of a SHA-256 collision. Receipts are never deleted.

The receipts for the retired origin are therefore frozen. A snapshot that lacks the exact intent's receipt lacks it permanently.

Reading the head before the receipt, and reading both from one snapshot, each keep this sound on their own. The contract requires both. Reading the head first is also what keeps the not-current path free of receipt reads. The single snapshot is a conformance requirement, which the prototype checks as a catalog property.

## Client rules

- The request MUST carry the custody entry's exact envelope, unchanged.
- **Executed:**
  - The client MAY finish the custody entry as a historical outcome of its origin journal, keeping its original sequence and marking it historical.
  - It MUST NOT apply the outcome to the current journal, or infer a current skill, reward, commitment or other effect from it.
- **Not executed:**
  - The client MAY close the entry as never executed.
  - It MUST NOT resend the envelope or reuse its key, and MUST NOT re-prepare the same intent automatically.
  - A new action needs a fresh observation, a fresh preparation, a new key and an explicit decision by its planner.
- **Any other result, including admission failures and transport errors:** the client MUST keep the entry in custody. It MAY ask again later. It MUST NOT infer anything from the result.
- An entry that is not yet decided keeps every #617 custody rule.

## Amendment to #617 and disclosure

This contract amends two #617 rules, on this surface only:

- **Absence of a receipt.** #617 says a receipt absence MUST NOT establish non-execution. On this surface, the absence of the exact versioned intent's receipt does establish non-execution, but only when the preconditions above hold and the origin is retired and reserved.
- **Foreign and missing records.** #617 requires foreign and missing records to give an indistinguishable result. On this surface, they differ:
  - another Controller's receipt for the exact intent gives unresolved;
  - a missing receipt gives not executed.

  This difference is inherent. Answering not executed to the other Controller would invite a duplicate action.

#617's own lookup is unchanged.

These amendments change a disclosure boundary. They need the owner's review through the RFC and versioning lifecycle before adoption.

For an authorized request, the result depends only on:
- whether the prepared genesis is current, or has been used, on the caller's admitted World;
- for a retired genesis, whether the caller's Player has a receipt under that key for that exact intent, and whether it is bound to the caller's Controller.

It never returns another Controller's outcome or receipt coordinates, and it never depends on another Player's records.

A Controller that already holds an exact key and intent can therefore learn whether another Controller of its Player executed that intent on the retired origin. While the origin was current, the existing command path replayed the full stored outcome for the same probe to any Controller of the same Player. Unlike that path, this probe has no side effect.

The caller also learns whether a genesis it names has been used on its own World. Observations of that World already show genesis identifiers.

## Rollout

The rollout MUST follow this order:
1. Complete #618's rollout through acceptance of the versioned form, with verified genesis use records for every World. That rollout includes the Writer-derived versioned digest and its stored form, its refusal by every other receipt writer, the reservation order, and the head lifecycle rule.
2. Bind Controller and origin genesis atomically with every versioned receipt, as #617 proposes. Without this binding, executed intents stay unresolved. Not executed does not need it.
3. Migrate the read-only Writer decision. Grant it only to the Worker's Writer credential, as the existing receipt read is granted. Show by readback that it writes nothing and reads no receipt on the not-current path.
4. Enable the route.

Rollback disables the route. Nothing is written, so nothing has to be undone. Clients keep undecided entries in custody.

## Proposed wire (for version review)

These identifiers are proposed and unregistered. Registering them follows the RFC and versioning lifecycle.

| Item | Proposal |
| --- | --- |
| Route | `POST /v1/historical-disposition`, HTTP only in this version |
| Selector | Top-level `disposition_schema`, literal `noema.historical-disposition/1` |
| Request | Top-level `prepared_request`: the custody entry's exact JSON body for `POST /v1/prepared-command` |
| Executed | `ok: true`, `disposition: "EXECUTED"`, `outcome` with the original stored outcome, and `receipt` with `settlement_id`, `revision` and `sequence` |
| Not executed | `ok: true`, `disposition: "NOT_EXECUTED"`, and no other new member |
| Unresolved | Existing error envelope with proposed code `DISPOSITION_UNRESOLVED`, `retryable: true`, and no other new member. Retrying means asking for the disposition again. Its fixed message says the entry stays in custody, and never invites resending the command. |
| Versioned digest form | Proposed amendment to #618: the Writer hashes the canonical digest input the Worker sends, and stores the digest as `sha256-prepared:` followed by 64 lowercase hex digits. The input and the digest are internal to the Worker and Writer, and are never on the client wire. |
| Other results | Existing codes `INVALID_REQUEST` and `WORLD_FORBIDDEN`. Admission failures use the existing transport boundary. |

## Acceptance

| Scenario | Required outcome |
| --- | --- |
| A command commits under the origin, the acknowledgment is lost, then the genesis switches | Executed for the committing Controller, with the original outcome and receipt coordinates. Writer state and counts are unchanged. |
| The same receipt, asked by another Controller of the same Player | Unresolved. No outcome or coordinates. |
| An executed versioned receipt without a Controller binding | Unresolved. |
| A command that was never sent, after the switch | Not executed. Writer state and counts are unchanged. |
| After not executed, these are tried: sending the envelope again; sending it after the Durable Object resynchronized to the successor; committing its versioned digest through the legacy command path; and a switch back to the origin | Genesis-not-current for both sends, `INVALID_COMMAND_RECEIPT` for the legacy commit, and `GENESIS_ALREADY_USED` for the switch. A later decision is still not executed. |
| A head creation, adoption or repair that would name a used genesis other than the newest reserved one | Refused with `GENESIS_ALREADY_USED` and no change. |
| A head repair that names a genesis the World has not used | It reserves that genesis as the newest. A later repair back to the genesis it replaced is refused, and an entry for that genesis stays not executed. |
| The prepared genesis is the World's newest reserved one while the head names another, as an out-of-order backfill leaves the use records | Unresolved, without receipt reads. The readback before serving reports the World. Entries for that genesis stay unresolved until a switch or repair reserves a newer genesis. |
| A versioned commit whose digest input repeats, omits or adds a top-level member | `INVALID_REQUEST` before any lock or write. |
| A versioned commit whose digest input names the origin genesis, sent with the successor as its settlement candidate | Genesis-not-current. The Writer gates on the genesis inside the hashed input, never on a separately supplied one. |
| After not executed, the same key is used under the successor genesis by another intent, versioned or legacy | Still not executed. |
| The key's receipt holds a different intent | Not executed for the requested intent. |
| The origin genesis is still current | Unresolved, with no receipt or settlement read. |
| A genesis never used on the World, including one another World has used | Unresolved, with no receipt read. A later activation of that genesis can still settle a command prepared for it. |
| A World with no head, or whose head names no genesis | Unresolved, with no receipt read. |
| Another World, or a padded, missing or legacy prepared identifier | `WORLD_FORBIDDEN` or `INVALID_REQUEST`, before any Writer read. |
| A commit under the origin holds the World lock while a switch waits | Unresolved during the wait. Executed after both commit. |
| A switch holds the World lock while a commit under the origin waits | Unresolved during the wait. The waiting commit is refused with genesis-not-current and writes no receipt. Not executed afterwards. |
| A decision starts while the origin is current and pauses before its first read, while a commit under the origin and then a switch complete | Unresolved or executed, never not executed. |
| The Writer is unavailable, or its reply is invalid or oversized | Unresolved from the intermediary. |
| The same request decided twice | The same answer. |

A disposable PostgreSQL 17 prototype covers the Writer part. It extends #618's revision 5 prototype with:
- its per-World genesis reservation candidate
- the proposed amendments:
  - the versioned commit deriving its digest and gate genesis from one hashed input, with the member check;
  - the `sha256-prepared:` form, refused by the legacy command path;
  - the reservation order;
  - the head lifecycle rule, in a stand-in for head repair and adoption
- the decision's check that the prepared genesis is no longer the newest reserved one
- a stand-in for #617's receipt binding

The receipt table follows Noema main `bff74635`. The prototype runs the three lock races across separate sessions at READ COMMITTED. Its matrix includes use records written out of order, and it ends by checking the order of use records on every World, as the readback would.

It does not cover:
- the intermediary row
- the request validation done in the Worker, which includes the missing and legacy prepared identifier rows

The prototype builds the canonical digest input in SQL, as `jsonb` text. The runtime builds it in the Worker with `stableStringify`.

The prototype also runs 21 mutants, and the matrix rejects each one. Thirteen give a wrong answer, or break a required property, the first time it is checked:
- skipping the genesis use check
- accepting another World's use record
- reading the receipt first
- reading the receipt first from two snapshots
- the same with the no-read assertion off, which only the paused-decision race detects
- treating another intent's receipt as executed
- ignoring the Controller binding
- accepting a receipt without one
- comparing the legacy digest
- a decision that is not `STABLE`. This is a conformance check of the catalog property: reading the head first is sound across snapshots too.
- accepting a digest input with a repeated or extra member. The repeated member then writes a receipt.
- a head repair naming an unused genesis without reserving it
- no genesis reservation in the switch

The decision's newest-reserved check catches the last two directly. It answers unresolved where the matrix expects a final answer.

Eight more mutants each turn an earlier final answer false, after the decision is asked again:
- deciding while the origin is current, on a World whose head names a genesis that is not the newest reserved one
- skipping the newest-reserved check, on use records written out of order
- the legacy path accepting the versioned digest form
- the versioned commit gating on a genesis other than the one in its hashed input
- a head repair naming any used genesis
- the switch reserving its target but no longer refusing a used one
- no commit gate, through the resynchronized send
- no genesis fence at all

It does not exercise:
- the Worker route, admission and digest input construction
- #617's binding in the real Writer
- the real `noema_adopt_live_world_head`, #618's backfill, incident recovery and Writer restore
- the tempo peer loop
- an intermediary, the SDK or Orin

Those need runtime qualification.

## Workflows

- Noema-Specs owns the proposal and adoption through `SKILL.SPEC_CHANGE`, `SKILL.RFC` and `SKILL.SCHEMA`, including the version review of the proposed identifiers.
- Noema owns:
  - the read-only Writer decision
  - the route and request validation
  - the rollout order and conformance

  Reuse the existing receipt identity, the #618 digest function and the PostgreSQL Writer. Qualify the decision on an isolated Worker and PostgreSQL clone before any release.
- The official SDK owns sending a custody entry's exact envelope. Orin owns closing custody entries by these rules.
- Reuse existing validation workflows.
