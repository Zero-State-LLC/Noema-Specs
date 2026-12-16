# RFC-0154 — Bounded private resident memory and provenance-preserving compaction

## Status

**Draft — Gate A proposal.** No runtime authority, deployment setting, data migration, or retention parameter is approved by this draft. It proposes a policy boundary for review because current typed private evidence is append-only and unbounded. The 500-record retrieval page limit is not a storage-retention policy.

## Intent and authority

This RFC defines retention for controller-local private memory only. It does not change canonical world history, world event retention, resident identity, institutional/project state, action settlement, or any public event contract. The authoritative runtime remains the source for world state and consequences. Orin memory remains a private projection and may be incomplete or unavailable.

It complements D-127 and the non-normative memory research synthesis. It does not promote generated summaries, beliefs, intentions, or communications into observed world facts.

## Problem

Private evidence currently distinguishes observation, settled outcome, inference, communicated claim, intention, and legacy-unclassified records and preserves append-only transitions. It has no byte or row quota, compaction, archive, or expiry policy. Legacy `Memory.compact()` bounds some fact projections, but it does not bound typed evidence or transitions. A bounded retrieval query limits model context, not database growth.

Retaining every original payload forever and imposing a finite local storage limit are incompatible. Noema must state which private material can be compacted, how provenance survives, which records remain protected, and what happens when safe reclamation is exhausted.

## Proposed memory tiers

1. **Working set.** A bounded, query-optimized projection used for resident decisions. It has deployment-configured byte and row limits. Retrieval and model-context limits remain separate budgets.
2. **Protected records.** Stable identity and role profile, active goals and commitments, unsettled receipts, and explicitly protected high-significance memories. These cannot be evicted while active. A commitment becomes eligible for compaction only after a validated terminal outcome or explicit cancellation.
3. **Reconstructible world evidence.** A private cache of canonical observations and settled consequences. A record is reconstructible only when its source scope, stable source identifier, digest, and authoritative history retrieval contract have been verified. Eviction must leave a typed reference/tombstone and must never imply that private memory itself is canonical truth.
4. **Compactable private episodes.** Dated inferences, claims, intentions, and social episodes may be consolidated under policy after their active relevance ends. A compacted summary is explicitly typed `memory_summary`, carries policy version, sequence/time range, source record IDs and digests, epistemic type counts, confidence/provenance links, and is never returned as an `observed_event`.
5. **Expired ephemeral context.** Temporary working details may be removed after their declared expiry. Expiry is represented by an append-only lifecycle transition before payload removal or compaction.

These tiers describe retention behavior, not new world entities or authority levels.

## Retention and compaction rules

- Retention class, importance, expiry, and protection state are versioned metadata. Model-generated metadata is untrusted; only deterministic policy or a validated, bounded operator configuration can protect or expire a record.
- Exact duplicate elimination is allowed only when source identity and payload digest match. Equal text from different sources remains distinct.
- Compaction is deterministic for a fixed policy version, scope, source set, and sequence boundary. It is idempotent and restartable.
- A compaction unit commits atomically: write summary/reference and provenance links, verify row counts and digests, then remove eligible working-set payloads. Recovery either completes the unit or restores the pre-unit view.
- Contradiction, supersession, invalidation, and reaffirmation history remains available at the chosen retention granularity. Equal-sequence ambiguous transitions fail closed.
- Summaries cannot satisfy action preconditions or prove settlement. Consequential actions still require fresh canonical observations and authoritative receipts.
- Per-resident quotas include payload, indexes, transition rows, and compaction metadata; report actual bytes as well as row counts.
- When quotas approach exhaustion, compact eligible records in deterministic order by explicit protection, validated importance class, recency, and policy-defined tie-break. If protected data still exceeds the hard quota, refuse new private-memory writes with an observable capacity state and preserve the existing data. The world action path must not silently treat that refusal as an observed memory fact.
- No compaction or retention operation may cross PersistenceScope boundaries or mutate canonical world history.

## Parameters and device profiles

This draft deliberately sets no universal byte limits, age windows, or summary ratios. They must be measured on each supported Orin/software profile and recorded as versioned configuration. Benchmarks must include row and byte growth, retrieval hit/accuracy, restart cost, compaction latency, CPU/RAM/storage pressure, and the effect on settled resident tasks. A profile without measured, enforceable limits is not qualified for bounded-retention claims.

## Required evaluation

Use isolated temporary stores and deterministic fixtures. Test:

- quota boundary and exact byte accounting, including indexes and transitions;
- eligible eviction versus protected identity, active commitments, and unsettled receipts;
- deterministic compaction, idempotent replay, provenance digest verification, and restart recovery;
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

## Open decisions for Gate A

1. Which semantic classes may lose raw payload after compaction, and which classes are protected?
2. Is authoritative historical reconstruction available to Orin under a stable, authenticated, scoped contract? If not, which canonical observations must remain privately archived?
3. What operator-controlled settings define byte/row quotas and per-class horizons for each measured device profile?
4. Which capacity-failure behavior best preserves resident identity and useful operation when protected records alone exceed quota?
5. What representation is acceptable for compacted social memory while preserving source attribution and correction rights?

Gate A remains open until these decisions have reviewed answers. Gate B requires implementation and isolated fault-injection evidence. Gate C requires measured long-duration memory growth and resident-task comparisons.