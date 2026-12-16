# RFC-0154 — Bounded private resident memory and provenance-preserving compaction

## Status

**Accepted — Gate A semantic contract only (2026-12-16).** This records the principal-architect content decision after independent review and exact-head docs validation. PR #607 remains blocked and unmerged: its unresolved P1 review identifies the missing intent-first process prerequisite, and repository instructions require user review before merging an RFC change. Do not add a retrospective intent record or treat this acceptance as permission to bypass that review. Gate B implementation, measured device profiles, and isolated fault/recovery qualification remain open; Gate C longitudinal operational qualification remains open. The 500-record retrieval page limit is not a storage-retention policy.

## Intent and authority

This RFC defines retention for controller-local private memory only. It does not change canonical world history, world event retention, resident identity, institutional/project state, action settlement, or any public event contract. The authoritative runtime remains the source for world state and consequences. Orin memory remains a private projection and may be incomplete or unavailable.

It complements D-127 and the non-normative memory research synthesis. It does not promote generated summaries, beliefs, intentions, or communications into observed world facts.

## Problem

Private evidence currently distinguishes observation, settled outcome, inference, communicated claim, intention, and legacy-unclassified records and preserves append-only transitions. It has no byte or row quota, compaction, archive, or expiry policy. Legacy `Memory.compact()` bounds some fact projections, but it does not bound typed evidence or transitions. A bounded retrieval query limits model context, not database growth.

Retaining every original payload forever and imposing a finite local storage limit are incompatible. Noema must state which private material can be compacted, how provenance survives, which records remain protected, and what happens when safe reclamation is exhausted.

## Proposed memory tiers

1. **Working set.** A bounded, query-optimized projection used for resident decisions. It has deployment-configured byte and row limits. Retrieval and model-context limits remain separate budgets.
2. **Protected records.** Stable identity and role profile, active goals/commitments, and unsettled receipts. Only deterministic code rules may assign this class; residents and model output cannot pin arbitrary records. A reviewed operator pin is permitted only within a configured, measured per-resident pin quota. Active commitments become eligible for compaction only after a validated terminal outcome or explicit cancellation. Reserve the configured maximum bytes/count for open goals and unresolved receipts before a resident may create or submit them.
3. **Reconstructible world evidence.** A private cache of canonical observations and settled consequences. A record is reconstructible only when its source scope, stable source identifier, digest, and authoritative history retrieval contract have been verified. Eviction must leave a typed reference/tombstone and must never imply that private memory itself is canonical truth.
4. **Compactable private episodes.** Dated inferences, claims, intentions, and social episodes may be consolidated after their active relevance ends. A compacted summary is typed `memory_summary`, never returned as an `observed_event`, and preserves a bounded, deterministic extractive description plus sequence/time range, epistemic type counts, transition counts/final state, and a fixed-size rolling digest over the ordered source identifiers and payload digests. This summary is private recollection that can guide later retrieval or planning; it is not evidence that its narrative is true. It does not retain an unbounded list of per-source IDs. Raw payloads and per-record provenance are intentionally lost after compaction unless the class is protected or independently reconstructible; the digest proves cohort integrity only, not an individual claim. Meaningful identities, active commitments, unsettled receipts, and policy-selected high-significance episodes remain protected within configured quotas.
5. **Expired ephemeral context.** Temporary working details may be removed after expiry. Before removal, lifecycle transitions are folded into a compactable lifecycle summary containing final validity state, sequence range, per-transition-kind counts, and a rolling digest. Raw transition rows are deleted in the same atomic compaction transaction; they are not retained indefinitely.

These tiers describe retention behavior, not new world entities or authority levels.

## Retention and compaction rules

- Retention class, expiry, and protection state are versioned metadata. Importance scores from models are untrusted and cannot authorize deletion or pinning. Deterministic rules classify eligible record kinds; policy-specific quotas bound protected records. Operator pins are authenticated, auditable, and count against a fixed pin quota.
- Exact duplicate elimination is allowed only when source identity and payload digest match. Equal text from different sources remains distinct.
- Compaction is deterministic for a fixed policy version, scope, source set, and sequence boundary. It is idempotent and restartable.
- A compaction unit commits atomically: write the fixed-schema summary and lifecycle accumulator, verify counts and digests, then remove eligible payload and transition rows. Recovery either completes the unit or restores the pre-unit view. Rollup merges replace their child summaries atomically, so the number of summary rows remains bounded by a finite, configured per-scope maximum. The summary description is generated extractively and deterministically from the source fields; no free-form model-generated summary is trusted or allowed to pin a record.
- Contradiction, supersession, invalidation, and reaffirmation remain available at the configured granularity while raw records are retained. After compaction, preserve aggregate counts, sequence range, final validity state, and cohort digest; individual transition details may be lost for compactable records. Equal-sequence ambiguous transitions fail closed.
- Summaries cannot satisfy action preconditions or prove settlement. Consequential actions still require fresh canonical observations and authoritative receipts.
- Per-resident quotas include payload, indexes, transition rows, reservation records, summary text, and compaction metadata; report actual bytes as well as row counts. The summary schema is closed: summary text is at most 512 UTF-8 bytes; at most four actor identifiers of at most 64 bytes each are retained; epistemic and transition counters are fixed-size vectors; sequence fields are fixed-width integers; state/type fields are closed enums; policy version has a fixed-width identifier; and every digest is exactly 32 bytes (SHA-256). The number of summary rows and total metadata bytes have explicit finite profile limits; therefore the summary layer cannot grow beyond its quota.
- Before creating an open goal/commitment or submitting a consequential proposal, reserve its maximum bounded bytes and row slots in the same scoped SQLite transaction as the admission decision. A reservation has a stable id, bounded maximum, purpose, creation sequence, and state (`reserved`, `committed`, or `released`). Persisting the goal/receipt atomically commits the reservation. A proven pre-submission failure releases it; an unresolved action keeps its reservation until settlement/reconciliation. On restart, reconcile reservations against the goal and receipt rows; missing or ambiguous matches remain reserved and fail closed. Reservation release is idempotent.
- When quotas approach exhaustion, compact eligible records in deterministic order by retention class, expiry, recency, and stable source-ID tie-break. If a new goal or action cannot reserve the required protected bytes/slots, the controller does not enqueue that goal or submit that consequential proposal; it keeps reads and observation available and reports a durable `memory_capacity` degraded state. It does not evict protected records or mislabel a write refusal as evidence. Recovery requires a successful compaction/integrity pass and reserved capacity before clearing the degraded state.
- No compaction or retention operation may cross PersistenceScope boundaries or mutate canonical world history.

## Parameters and device profiles

This draft sets no universal byte values or expiry windows. Each supported Orin/software profile must provide finite, versioned hard limits for total bytes/rows, working-set limits, protected-goal slots/bytes, unresolved-receipt reserve, operator pin quota, per-class age windows, and maximum summary rows. Limits cover payloads, indexes, transitions, manifests, and metadata. Benchmarks must measure realistic peak sizes/growth, compaction and restart cost, retrieval accuracy, task outcomes, and CPU/RAM/storage pressure. A profile without measured limits and a verified reserve for protected records is not qualified for bounded-retention claims.

## Required evaluation

Use isolated temporary stores and deterministic fixtures. Test:

- quota boundary and exact byte accounting, including indexes and transitions;
- eligible eviction versus protected identity, active commitments, and unsettled receipts;
- concurrent reservation admission, atomic commit/release, failed submission cleanup, settled receipt cleanup, and restart reconciliation of unresolved reservations;
- deterministic extractive summaries on known multi-event fixtures, idempotent compaction, provenance digest verification, fixed-schema summary bounds, total metadata quotas, and restart recovery;
- compacted summaries preserve relevant identity/commitment context while remaining explicitly private recollection rather than observed evidence;
- process interruption before, during, and after compaction commit;
- contradiction/supersession history before and after consolidation;
- summaries never entering observation/action evidence paths;
- cross-scope retrieval, compaction, and archive denial;
- storage exhaustion, write refusal, observable degraded state, and recovery after reclamation;
- reconstruction only from an independently validated authoritative history source;
- comparison of retrieval accuracy, useful task outcomes, and memory cost before and after compaction.

Do not claim retained factual knowledge from summary text alone. Report lost detail, unavailable source history, or capacity refusal explicitly.

## Security and migration

Treat all resident-produced content and summary text as untrusted. Validate identity scope, source sequence, type, size, and digest before writes or reads. Compaction metadata and archive locators cannot grant permissions. No production migration is allowed under this RFC draft. Any later migration requires a versioned schema, temporary-copy rehearsal, rollback proof, and independent security/data-loss review.

## Accepted Gate A decision

Gate A accepts this loss boundary: raw detail and per-record transition histories may be discarded for unprotected private episodes after deterministic compaction. A bounded extractive summary preserves useful narrative context and cohort integrity metadata, but is private recollection rather than evidence of individual claims. Identity, active goals/commitments, unsettled receipts, and quota-limited operator-pinned memories are protected. Residents and models cannot self-pin. Consequential proposals require capacity reservations before submission.

Gate A does not establish that current Orin implements this policy, that any device profile has adequate measured quotas, or that authenticated canonical-history reconstruction is available.

## Gate B and Gate C

Gate B requires implementation of reservations, deterministic extractive compaction, bounded summary rollups, protected-record refusal, restart recovery, and isolated fault-injection tests. It also requires measured per-device quotas and verification of any authoritative-history source before data is classified as reconstructible.

Gate C requires measured long-duration storage growth, useful resident-task outcomes, and recovery on supported hardware profiles.