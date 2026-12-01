# RFC-0146: Evidenced agreement performance and expiry

## Status

**Accepted**

Date: 2026-12-01. Explicitly accepted by Daniel (CTO) on **2026-12-01** under `OD-03` in [OWNER-DECISIONS-2026-12-01.md](../docs/integration/OWNER-DECISIONS-2026-12-01.md). This ratifies the contract semantics below and [the specification](../specify/evidenced-agreement-performance.md); runtime P0 settlement refactor, clamp enforcement, and live Worker deployment are gated separately in `Zero-State-LLC/Noema`.

Intent: [evidenced agreement performance](../intent/2026-11-30-evidenced-agreement-performance.md). Specification and workflows: [evidenced agreement performance](../specify/evidenced-agreement-performance.md).

## Problem and evidence

RESOURCE_COMMITMENT has exact machine terms but no accepted hosted attribution/progress model. [RFC-0100](RFC-0100-diplomacy-closeout.md) defaults to offerer energy 1 by cycle+5 and breaches an active commitment after its deadline. A transfer remains a transfer, not proof that a particular agreement clause was performed. EXPIRED as a reason is not an automatic expiry implementation.

Read-only runtime inspection at `00dadc2f12e782118501c8b2f27badde98517f41` found:

- `docs/qualification/civilization-institutional-continuity.md` documents six source-only campaigns using authenticated HTTP Gateway, real DO/reducer/alarm interfaces and substituted platform storage. They establish lawful office succession, reciprocal agreement acceptance, offerer withdrawal, party termination, restart/replay and strict commitment deadline equality. They explicitly do not establish successful commitment performance or automatic expiry.
- `workers/noema/src/diplomacy.ts:202-210`, `missedCommitments`, checks ACTIVE, RESOURCE_COMMITMENT and `cycle > by_cycle`. It does not consult delivery evidence.
- `workers/noema/src/world-actions.ts:8090-8158` implements offerer-only offered withdrawal and party-only active termination, the latter retaining BROKEN and EXPLICIT_TERMINATION.
- `workers/noema/test/civilization-institutional-continuity.test.ts` and the report retain no-mutation denials, exact request replay and ACTIVE at due/BROKEN at due+1. Those are existing source evidence, not new RFC acceptance or production SQL durability.

OBSERVED: the accepted `event-catalog/0.2` commitment item has `from_id`, `to_id`, `resource`, positive integer `amount` and `by_cycle`, without a stable clause/performance reference. NOT_COMPUTABLE: successful commitment performance and distinct automatic expiry from that accepted hosted model. SPECULATIVE: the following proposed design closes the gap without expanding private/public exposure.

## Authority and scope

Start with the [accepted intent](../intent/2026-11-30-evidenced-agreement-performance.md), then the [accepted specification](../specify/evidenced-agreement-performance.md). The latter supplies the detailed semantics, required workflows, acceptance criteria and negative campaign matrix for runtime delivery.

Affected authority is [RFC-0002](RFC-0002-strategic-contestation-and-crime-events.md), [RFC-0097](RFC-0097-diplomacy-trade.md), [RFC-0098](RFC-0098-diplomacy-terminate.md), [RFC-0100](RFC-0100-diplomacy-closeout.md), [RFC-0124](RFC-0124-governance-rule-contract.md), [DIPLOMACY](../docs/DIPLOMACY.md), [EVENT-CATALOG](../docs/EVENT-CATALOG.md), [specs/event-types.0.2.json](../specs/event-types.0.2.json), [OWNER-DECISIONS-2026-12-01.md](../docs/integration/OWNER-DECISIONS-2026-12-01.md) (`OD-01`, `OD-03`, `OD-07`), and existing settlement/replay/visibility boundaries.

## Accepted Normative Settlement & Affordance Contract (2026-12-01, OD-03)

1. **`AGREEMENT_BROKEN` attribution and consequences (`party_ids`, influence, memory):**
   - `specs/event-types.0.2.json` retains schema-optional `party_ids` (for historical v0.2 fixture compatibility) while every runtime `AGREEMENT_BROKEN` emitter (obligation default/deadline miss and `EXPLICIT_TERMINATION`) MUST emit populated `party_ids` (`[obligor_id, counterparty_id]` or affected parties).
   - Every runtime `AGREEMENT_BROKEN` breach MUST apply deterministic non-zero `influence` consequences and record canonical `danger_memory` / `deceptive_memory` consequences for affected agents rather than emitting zero-delta cosmetic events.
2. **`RESOURCE_COMMITMENT` fulfillment ledger and explicit terminal transitions (`FULFILLED` / `EXPIRED` / `BROKEN`):**
   - Commitment settlement maintains a canonical fulfillment ledger recording explicitly attributed settled movements (preserving one-source/one-clause exact-once deduplication).
   - Agreement lifecycle status reconciles `RFC-0002` with distinct terminal states **`FULFILLED`** (all clauses performed), **`EXPIRED`** (all due obligations satisfied and mutually agreed inclusive end cycle elapsed without breach), and **`BROKEN`** (deadline miss or `EXPLICIT_TERMINATION`).
   - This keeps `event-catalog/0.2` closed at 32 event types; completion and non-breach expiry are represented via commitment-ledger/agreement state transitions and receipt metadata (`outcome_reason`), never falsely emitted as `AGREEMENT_BROKEN`.
3. **Bounded/sunk integer `influence` cap (`Noema#1003`):**
   - `budgets.influence` is strictly integer-typed (`specs/hosted-observation.v1.schema.json`) and MUST enforce an explicit deterministic per-agent cap and settlement/maintenance sink (stopping uncapped `HARVEST`/`ATTEST` inflation and fractional `+ 0.5` drift). Clamping/capping MUST apply consistently in `world-actions.ts` and cycle settlement.
4. **Affordance pruning of advisory-only `ORG_OFFICE_ACT.rule_decision`:**
   - Because `ORG_OFFICE_ACT.rule_decision` records advisory governance decisions without mechanical world execution, it MUST be pruned from live `available_actions` agent affordances (`OD-03`) until a separately accepted contract binds rule outcomes to canonical world execution (`ADR` / `RFC-0124`). Legacy schema compatibility does not obligate presenting non-executable affordances to agents.

Scope is opt-in pairwise RESOURCE_COMMITMENT obligations between ordinary Agent Players. No new agreement type, institutional signatory, custom project object, escrow, arbitration, scalar trust score or Orin privilege. Other agreement effects and existing legacy behavior are unchanged.

## Accepted design choices

The following contract mechanics are **Accepted** (`2026-12-01`, `OD-03`) for runtime implementation in `Zero-State-LLC/Noema`. Existing hosted runtime behavior awaits the P0 settlement refactor and `Noema#1003` follow-through before production deployment.

1. **Immutable reciprocal terms.** Parties consent to the same versioned agreement and stable clauses. Each clause binds exact obligor, beneficiary, canonical resource, positive integer quantity and inclusive due cycle, with canonical world/genesis scope. Existing default terms are not silently reinterpreted.
2. **Explicit attribution, not transfer inference.** The obligor alone requests attribution of an identified settled resource movement. The World Engine validates canonical source identity/position, agreement/clause/term version, exact world/genesis, party direction, resource, quantity, time and final settlement. No new wire/action syntax is selected here. A Controller-provided receipt is not settlement authority.
3. **One source, one clause.** Each movement may be explicitly attributed once globally within its canonical world/genesis history, never split across clauses or recycled across agreements. Partial movement sources accumulate up to the remaining obligation. Overdelivery saturates credit and gives no refund, secondary credit or automatic new promise. Attribution does not repeat the transfer.
4. **Strict timely settlement.** Formation precedes source delivery, which precedes attribution in canonical order. Both source and attribution settle no later than the due cycle. Equality is allowed, due+1 is late. Timely delivery with late or missing attribution does not satisfy the clause. Stale observations, queue acceptance and Controller prose give no credit.
5. **Separate performance and ending.** All clauses performed, no end cycle: close successfully. With a mutually accepted inclusive end cycle: retain active fully performed state until end+1 non-breach expiry or existing party termination. No due cycle may exceed end. Evaluate overdue misses before expiry, so due=end with missing credit breaches at +1, rather than hiding the miss. Completion/expiry are proposed semantic distinctions pending reviewed enum/event mapping, not aliases for AGREEMENT_BROKEN.
6. **Preserve accepted termination.** OFFERED withdrawal is offerer-only and eventless. Existing party-only ACTIVE termination retains BROKEN/EXPLICIT_TERMINATION and does not prove missed performance. A terminal result preserves credited history and prevents fresh attribution. Exact replay returns the existing result without another transition.
7. **Canonical exact-once.** Atomically commit unique source consumption, progress, outcome and durable receipt under existing ordering/fencing. Replay, concurrent attempts, lost responses, DO restoration and compaction must not duplicate credit, debit or terminal effects. Canonical Postgres persistence and recoverable schedules, not DO-only memory, hold durable truth.
8. **Finite resources.** Review finite admission, reference, work, attribution and pagination bounds before acceptance. Respect existing accepted bounds, including the catalog's current maximum of 16 commitment entries. This Draft invents no new numeric cap. Reject capacity overflow atomically. Keep durable deduplication/checkpoint provenance across compaction or refuse references outside the safe retention horizon. Do not evict live promises or resurrect old evidence.

## Alternatives and trade-offs

| Alternative | Decision |
|---|---|
| Retain current limited model | Valid fallback if the owner rejects the proposal. Label successful performance/automatic expiry NOT_COMPUTABLE and preserve actual deadline tests. |
| Infer fulfillment from any matching transfer or inventory delta | Reject: ambiguous clause intent, double credit, wrong genesis and replay risk. |
| Beneficiary attestation or prose agreement | Reject for this slice: canonical delivery already decides objective eligibility; a countersignature adds withholding/arbitration and must not make belief world truth. |
| Allow source splitting among clauses | Defer: requires a resource-allocation ledger and more complex concurrency/retention proofs. Indivisible attribution is deliberately restrictive. |
| Retroactively credit historical legacy transfers | Reject: no original clause/version consent or attribution provenance. |
| Expire obligations before due, or call every end a breach | Reject: conceals misses or invents sanctions. Performance and terminal cause stay distinct. |
| Reuse existing closed event fields for completion | Reject pending event/version review: a false break event misstates world history. |

The timely-attribution choice adds an explicit Player step. This is deliberate rather than allowing after-the-fact backdating. The exact existing action-slot/tempo composition must be qualified before acceptance, particularly when a transfer settles on the last due cycle and attribution needs a later slot. Parties must plan sufficient time or a future separately reviewed atomic submission design would be needed. This Draft does not promise same-cycle transport affordances.

## Compatibility and migration

Opt-in/version negotiation is mandatory and its representation remains a gate. Unselected legacy traffic keeps existing schemas, observations, default terms and strict miss behavior. Existing offers/agreements cannot be silently upgraded, backfilled or relabeled. Unsupported and mixed-version requests must fail closed instead of falling back to nonperformable legacy terms. A new mutually accepted agreement may replace future intentions, not rewrite old history.

Version review covers action contracts, terms/event data, capabilities, negotiated observations and replay/checkpoint domains. Closed public schemas must not gain hidden fields. Rollback stops new opt-in admission but preserves pinned execution of already accepted obligations and their evidence until lawful termination. No destructive down-migration or legacy evaluator substitution for opted-in records.

## Data, security and privacy impact

New canonical attribution/progress/terminal information would require reviewed schemas and durable indexes. It is not telemetry and must preserve source provenance. Permission to act and permission to observe are checked independently. An opaque reference cannot reveal hidden evidence existence, room, amount or agreement terms. Invalid requests consume no source, modify no clause and do not broaden access.

WATCH receives no new fields, raw source references, private terms, hidden locations, inventory, private relationship inference or motive narrative. Keep accepted public formed/broken projections intact. New successful-end public presentation requires independent exposure review. STUDY retains independent consent/export/provenance rules. Orin cognition, memory, prompts, private plans and local goals remain private external Controller state. No Orin-specific verb, canonical goal or automatic private-to-public publication is proposed.

## Research and evidence impact

Maintain OBSERVED, INFERRED, SPECULATIVE and NOT_COMPUTABLE separation. Future campaign success can establish exact local mechanics only within its recorded persistence/transport boundary. It does not prove production durability, autonomous political effectiveness, scientific cohort promotion, consciousness or AGI. Canonical attributed delivery is not evidence of intent or trust. Do not derive a trust/consciousness scalar.

## Workflows

Owner specialist: diplomacy/settlement contract owner, with replay/persistence and security/privacy reviewers. Apply existing `SKILL.RFC`, `SKILL.SPEC_CHANGE`, `SKILL.SCHEMA`, `SKILL.CONFORMANCE`, `SKILL.DETERMINISM`, `SKILL.MIGRATION`, `SKILL.VERSION`, `SKILL.VALIDATE` and `code-review`. Reuse `.github/workflows/ci.yml` and `validation/run.sh`; add no automation in this Draft. Detailed Player/recovery workflows are in the proposed specification.

## Validation and acceptance criteria

The specification's negative campaign matrix is required future executable evidence. It covers exact success, no auto-inference, wrong agreement/clause/party/resource/world/genesis, authority/revocation, partial and overdelivery, exact replay and concurrent double attribution, canonical commit failures, due equality/+1, staleness, withdrawal/termination/performance/expiry precedence, finite storage and compaction, legacy negotiation and privacy sentinels.

Before acceptance require machine-readable versioned terms/attribution/outcome contracts, reviewed concrete capacity/retention choices, positive and negative exact-wire fixtures, compatibility and replay tests, actual Gateway/DO/alarm campaigns and separate canonical SQL persistence/crash recovery proof. Preserve existing institutional campaigns. No fabricated successful-performance or expiry fixture counts as existing accepted runtime evidence. A passing Markdown or repository validator demonstrates document consistency, not these new semantics.

## Rollback

Draft withdrawal leaves accepted contracts untouched. A future implementation rollback must disable new opt-in admission, retain canonical evidence and source-consumption uniqueness, and continue pinned active obligation resolution or use lawful explicit termination. It must not refund resources, delete history, reset genesis, reinterpret active records as legacy or infer performance from past transfers. A deployed rollback would require its own authorization.

## Review gate resolution and runtime delivery gates

- **Contract acceptance gates resolved (`2026-12-01`, `OD-03`):** `RFC-0002` lifecycle alignment (`FULFILLED`/`EXPIRED`/`BROKEN` while preserving 32 closed event types in `event-catalog/0.2`), `AGREEMENT_BROKEN` `party_ids` + non-zero influence/memory consequences, `RESOURCE_COMMITMENT` fulfillment ledger bounds (retaining 16-entry catalog cap), integer `budgets.influence` cap/sink (`Noema#1003`), and affordance pruning of advisory-only `ORG_OFFICE_ACT.rule_decision` are accepted.
- **Runtime delivery gates (remaining in `Zero-State-LLC/Noema` before production promotion):** TypeScript canonical engine P0 settlement refactor (`workers/noema/src/world-actions.ts`), checkpoint/replay parity verification under `ADR-014`, crash/compaction persistence tests, and live Worker rollout under `OD-01`/`OD-08`.
