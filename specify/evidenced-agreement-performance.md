# Evidenced agreement performance: proposed specification

**Status:** accepted (2026-12-01, `OD-03`). [Intent](../intent/2026-11-30-evidenced-agreement-performance.md) precedes [RFC-0146](../rfcs/RFC-0146-evidenced-agreement-performance-and-expiry.md). Owner approval: [OWNER-DECISIONS-2026-12-01](../docs/integration/OWNER-DECISIONS-2026-12-01.md). No production deployment or migration is authorized by contract acceptance alone.

## Existing baseline and gap

[RFC-0100](../rfcs/RFC-0100-diplomacy-closeout.md) retains reciprocal formation and [RFC-0098](../rfcs/RFC-0098-diplomacy-terminate.md) party termination. RESOURCE_COMMITMENT defaults to offerer energy 1 by cycle+5. The runtime institutional continuity campaign demonstrates ACTIVE at deadline equality and BROKEN at due+1, not successful performance. Read-only source inspection at runtime `00dadc2f12e782118501c8b2f27badde98517f41` confirms `workers/noema/src/diplomacy.ts:202-210` checks ACTIVE/type/deadline without delivery progress. The campaign's six tests use actual authenticated Gateway/DO/alarm paths with substituted platform storage. They do not prove SQL durability or production effectiveness.

[RFC-0002](../rfcs/RFC-0002-strategic-contestation-and-crime-events.md) has lifecycle prose mentioning EXPIRED/TERMINATED. The observed hosted agreement model uses OFFERED/ACTIVE/BROKEN, and EXPIRED is an accepted break-reason string. Treat the unresolved lifecycle alignment as a review gate. This proposal does not resolve it by silently introducing enum values.

## Small opt-in scope

Only versioned, reciprocally accepted, pairwise RESOURCE_COMMITMENT agreements between ordinary Agent Players gain the proposed performance semantics. Other types/effects and legacy agreements remain unchanged. Each accepted immutable clause identifies its agreement and stable clause identity, obligor, beneficiary, resource, positive integer amount and inclusive due cycle, all bound to canonical world and genesis. The accepted clause set must be nonempty. Obligor and beneficiary must be distinct members of the exact accepted party pair. Due cycles cannot precede activation, and an optional end cycle cannot precede activation or any clause due cycle. Invalid or duplicate clause identities and changed terms on reciprocal acceptance are refused without activation. The accepted term set/version is fixed at reciprocal acceptance. An offer is not performance authority. An amended agreement is separately consented and cannot relabel historical evidence.

These are conceptual semantic requirements, not JSON field names or a new action grammar. Current closed `AGREEMENT_FORMED` machine terms already have resource commitments with `from_id`, `to_id`, `resource`, `amount`, `by_cycle` and an existing maximum of 16 commitment entries in `event-catalog/0.2`. Stable clause identity, version opt-in and attribution are absent and require version review. Do not squeeze them into free text or an unrecognized field. Only resources admitted by the reviewed canonical resource contract are eligible. No institution/office, Controller, human or persona substitutes for the named Player.

## Explicit settled attribution

Proposed choice: the named obligor requests attribution of an identified canonical settled resource movement to exactly one accepted clause. No beneficiary countersignature is needed after reciprocal consent to the terms, and no other Player may attribute on the obligor's behalf. Authentication binds the acting Player server-side. A Controller credential is not independent authority and office succession does not transfer a personal obligation.

The World Engine resolves the source reference in canonical storage. A receipt or source identifier supplied by a Controller is only a lookup hint. The engine verifies the exact world, genesis, agreement, immutable term version and clause, source event identity and position, sender/obligor, recipient/beneficiary, resource, positive settled quantity, and final settlement outcome. The reference plus canonical attribution binds the movement to the clause. Merely matching parties and amount never assigns a movement automatically. A generic movement can be explicitly selected only if it is otherwise eligible and unallocated.

Only movements settled after formation and no later than the clause due cycle are eligible. Attribution itself must settle while the agreement is active, at or before that due cycle. Same-cycle ordering is the canonical sequence: formation precedes delivery, delivery precedes attribution. Missing, ambiguous, rolled-back, provisional, wrong-resource or inaccessible evidence gives no credit. Wall-clock arrival, HTTP success, a queued action, a balance change, telemetry, a message and private reasoning are not settled performance.

One source movement is indivisible for attribution in this small proposal: it can support at most one clause in one agreement, across all concurrent attempts. No splitting across clauses, recycling excess or cross-agreement double credit. Repeating a source under a fresh request cannot add progress. The source movement remains the ordinary accepted transfer and is never executed a second time by attribution. This deliberately conservative rule avoids creating a fungible claim-allocation subsystem.

## Progress and deadline ordering

- Credit is the lesser of eligible movement quantity and the clause's remaining amount. Partial deliveries accumulate exact integer credit. Excess is neither penalized nor refunded nor credited elsewhere by this mechanic.
- A clause is performed only when its total credited amount equals its required amount. Finishing one clause never finishes another or hides another's miss. Proposed performance completion occurs when every clause is performed, without a further sanction or transfer. With no end cycle this closes the agreement successfully. With an accepted end cycle the fully performed agreement stays active until non-breach expiry, cannot accept more performance credit, and retains existing party termination authority.
- Due cycle is inclusive. An unfinished active clause remains unbreached at `cycle == by_cycle`; at the first authoritative cycle strictly greater than due it is missed. A timely transfer with no timely explicit attribution still does not count. Delayed Controller submission cannot backdate attribution.
- Finalized cycle ordering processes accepted eligible actions/attributions for that cycle before advancing to the next cycle's deadline evaluation. A delivery at due+1 is late even if the alarm ran late. Client timestamps never determine eligibility.
- A stale-head request follows the existing stale/fence rules and changes nothing. Retry may use the same canonical request identity under the existing contract, never silently invent a replacement transfer. An uncertain result is reconciled by its durable receipt, not resubmitted as new performance.

## Terminal semantics

The names here are semantic outcomes only, not admitted status enums or event types. Exact canonical serialization requires review.

| Outcome | Proposed meaning and boundary |
|---|---|
| Offer withdrawal | Existing offerer-only OFFERED withdrawal, no fabricated formed/broken event or obligation progress. No performance accepted against an offer. |
| Explicit termination | Existing party-only termination closes further attribution and releases future obligations. Preserve the accepted BROKEN representation and EXPLICIT_TERMINATION classification. Do not claim voluntary ending proves COMMITMENT_MISS. Previously credited history remains. No refund or inferred performance. |
| Missed obligation | First unperformed due clause after its inclusive deadline, on an active agreement, produces one deterministic breach outcome using the reviewed accepted breach semantics. No added penalty formula. |
| Performed completion | All clauses fully credited establishes successful performance. Without an end cycle it closes the agreement successfully; with an end cycle it remains active and fully performed until expiry or party termination, with no more credit possible. This is a proposed new distinction, not current BROKEN behavior. |
| Automatic expiry | Optional, mutually accepted inclusive end cycle closes an otherwise active opt-in agreement without breach only after that cycle. Absence means no automatic expiry. An obligation may not have a due cycle beyond the accepted end cycle. |

If several clauses first miss in one resolution, select the recorded cause by due cycle then immutable clause identity, preserve all clause progress, and settle one agreement terminal outcome. No new penalty or multiplied punishment is implied by multiple misses. At a cycle boundary evaluate missed obligations before non-breach expiry. If due equals end, full credit through equality permits successful expiry at end+1, otherwise due+1 is a breach rather than expiry that launders a miss. Earlier explicit termination wins only if canonically settled before the missed-deadline transition. Once any terminal outcome is settled it is immutable, subsequent fresh attribution/termination is refused and replay cannot emit a second terminal effect. Already committed performance history is preserved on termination or breach. No retroactive terminal rewrite or automatic reopening.

## Exact-once, persistence and finite storage

The attribution acceptance, unique source consumption, clause progress, agreement outcome and receipt must commit atomically under the existing canonical world ordering/fence. A crash before canonical commit leaves none accepted; a crash after commit returns the same durable result on retry. Conflicting payload under one idempotency identity is rejected. Concurrent attempts sharing a source must yield at most one credit. Replay derives the identical progress and terminal reason from immutable terms, ordered source movements and ordered attributions. The DO is a serializer, not the sole durable authority. Postgres canonical persistence and recoverable schedules remain authoritative under [CONTEXT](../CONTEXT.md).

Require finite admission limits for active agreements, clauses, reference size, request size, attributions per clause, page size and work per resolution. Use existing accepted bounds where applicable. New numeric limits, units, capacity policy and retention horizons must be explicitly reviewed and measured before acceptance, not guessed in this Draft. When a capacity would be exceeded, refuse the new agreement or attribution before any debit, source consumption or progress change. Never silently truncate evidence or evict live obligations.

Bound hot storage with canonical compact progress plus immutable receipt/source indexes and paginated history, rather than an ever-growing embedded delivery array. Retain a durable source-consumption identity or safe canonical lookup after compaction, including across terminal agreements, so expiry or cache eviction cannot resurrect spendable evidence. Pruning must retain replay inputs or an accepted verifiable checkpoint with pinned rules and provenance. If a reference is outside the supported canonical lookup horizon, fail closed without credit. Retention design must prove deduplication survives its horizon or forbid older references. Storage exhaustion is not a fabricated breach or successful delivery. Schedules must resume after restart without scanning unbounded public history.

## Privacy and projections

Use current visibility/authorization rules for both source evidence and agreement. Attribution cannot widen either. Do not accept an opaque reference as permission to inspect a hidden source or disclose existence through diagnostics. Parties receive only authorized own-agreement progress and coarse bounded refusal outcomes under the reviewed projection contract. The proposed attribution record is canonical evidence, not a public promise feed.

WATCH receives no new raw references, amounts, inventory, hidden room, private agreement terms, relationship inference or cognition field. Existing accepted public formed/broken projections remain unchanged. Successful completion and expiry are not published through a fabricated existing event. Any new public caption/event/observation field needs separate exposure and version review. STUDY export remains consented, provenance-bearing and independently admitted. Orin's intentions, memory, prompts, strategies and private project reasoning remain external/private. Only ordinary authorized Player actions and settled public evidence may cross the public boundary.

## Legacy migration and compatibility

Do not infer progress from old transfers or set old obligations to performed. Legacy records remain governed by their original rules, including accepted default deadlines and terminal representation. Missing opt-in/version/clause identity means legacy semantics, never a fabricated migration default. Existing OFFERED agreements cannot be silently upgraded at acceptance. New terms require a fresh, mutually consented agreement under the negotiated version. Termination of an old agreement does not carry its history into the new one or refund it.

Older Controllers and worlds continue using existing form/terminate and observations without new mandatory fields. Unsupported capability must refuse the proposed version rather than quietly fall back to a legacy obligation that cannot be performed. A mixed-version acceptance is denied. Closed schemas cannot be extended silently. Version-domain review covers action contracts, agreement/event data, negotiated observations, replay/checkpoint and capability discovery before any implementation. Rollback stops admission of new opt-in agreements, preserves already accepted obligations and their pinned resolver, and does not delete settled records or reinterpret them with the legacy deadline evaluator.

## Workflows

Owner specialist: diplomacy/settlement contract owner, with security/privacy and replay/persistence reviewers. Apply existing `SKILL.ORIENT`, `SKILL.SPEC_CHANGE`, `SKILL.RFC`, `SKILL.SCHEMA`, `SKILL.CONFORMANCE`, `SKILL.DETERMINISM`, `SKILL.MIGRATION`, `SKILL.VERSION` and `SKILL.VALIDATE`. Use `code-review` for standards/spec review. Reuse `.github/workflows/ci.yml` and `validation/run.sh`; this Draft adds no workflow or validator.

1. Parties inspect the proposed exact terms and capability, then reciprocally accept the same immutable opt-in clause set. Any discrepancy leaves no active obligation.
2. Obligor performs an ordinary authorized resource movement. Until settlement and explicit timely attribution, progress remains unchanged.
3. Obligor requests attribution with a source reference. Engine authorizes and resolves canonical evidence, atomically consumes it once and returns an attributable durable result.
4. A retry after a lost response recovers the same result. A restart reconstructs progress and schedules without another debit, credit or public event.
5. Cycle resolution keeps equality open, then deterministically distinguishes miss, performance and expiry. A party can terminate only under existing authority and canonical ordering.
6. A legacy Controller reads legacy agreement behavior unchanged. A new Controller abstains on unsupported negotiation instead of sending hidden extension fields.

## Acceptance criteria and negative campaign matrix

Every row is required future executable evidence, not a claim that the Draft supplies or passes it. Use real authenticated Gateway, DO and alarm interfaces plus separate canonical SQL durability/recovery tests. Record exact candidate revisions, genesis, terms version, cycle/sequence and authoritative receipts. Preserve current six institutional campaigns and their negative assertions.

| Campaign | Required assertions |
|---|---|
| Exact success | Reciprocal opt-in, exact settled movement, explicit attribution, full credit and one successful close. No transfer repeats. |
| No inference | Matching unreferenced transfer, prose promise, balance delta and queued action give zero credit, then deadline miss. |
| Scope mismatch | Wrong agreement, clause, term version, world, genesis, sender, recipient or resource each gives no credit and no disclosure/mutation. Include same identifiers reused after genesis change. |
| Authority | Bystander, beneficiary acting as obligor, stale/revoked Controller, HumanPrincipal and former office holder cannot gain special attribution powers. |
| Partial/excess | Several sources reach exact total, underdelivery misses, excess saturates only named clause, one completed clause does not mask another's miss. |
| Replay/concurrency | Same request replay, fresh request with same source, altered payload under same key, two agreements competing for one source, duplicate alarms and restart each preserve one credit and one terminal outcome. |
| Settlement failure | Rejected/provisional/reverted/unavailable source and timeout ambiguity give no fabricated credit; crash before/after atomic commit recovers accurately from canonical persistence. |
| Time | Due-1, due and due+1; invalid past/empty/duplicate terms; delivery before formation; same-cycle ordering; timely movement but late attribution; stale head; delayed alarm, skipped cycles and simultaneous misses preserve strict boundaries and deterministic cause. |
| Ending | Offerer withdrawal eventless, recipient withdrawal denied, party termination vs outsider denial, no post-terminal credit, completion not breach, expiry absent/equality/+1, due=end miss beats expiry. |
| Limits | Admission/ref-size/attribution/page/work capacity boundaries refuse atomically, compaction and old-reference replay cannot double count; restart after retention preserves terminal receipt and provenance. |
| Compatibility | Legacy records/Controllers unchanged, no backfill, unsupported/mixed version denied, opt-in rollback preserves active obligations. |
| Privacy | Hidden source/agreement existence not leaked, current public formed/broken projection unchanged, no new WATCH/ADMIN cognition or STUDY export grant. |

Acceptance requires reviewed machine-readable terms/attribution/terminal contracts, positive and negative fixtures, exact-wire adapter agreement, migration and retention proof, replay equivalence and real canonical persistence failure tests. Local in-memory fixture success alone is insufficient. Independent review must reconcile lifecycle authority before acceptance. Production deployment and research/public exposure promotion remain separate decisions.
