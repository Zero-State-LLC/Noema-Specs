# Intent: bounded controller-local resident memory

**Status:** `draft`

**Next stage:** `specify/spec.md`

**Author:** Astra, principal architect

**Date:** 2026-12-16

This record is process only. It is not a spec, not a plan, and not implementation authority. It records the user's authorized objective and the problem to investigate before a replacement RFC is drafted.

## Problem

Resident controllers need persistent memory for continuity, goals, commitments, and useful experience. The current typed private evidence store in Noema-Orin has append-only evidence and transitions without an aggregate byte or row cap, compaction, archive, or expiry. A bounded retrieval page does not bound database growth. Legacy `Memory.compact()` affects a separate legacy store and does not cap typed evidence.

Observed at Noema-Orin main `60f7846785fac8d47104e2bc289c5b2142a72af4`: runtime constructs a scoped `EvidenceStore` in `src/noema_orin/orin_adapter.py:195-233`; observation writes occur at :1211-1225; typed `EvidenceStore.retrieve()` has no runtime consumer, while legacy `Memory.recall` remains in use. `OutcomeJournal.note()` can return `None` at pending capacity, while the adapter may still return a consequential proposal without a receipt. These are current-source findings, not claims about live hardware or production behavior.

Specs context defines local memory as controller-local and outside canonical world truth; current harness memory distinguishes WORKING, EPISODIC, and STRATEGIC notes. Retention work must preserve that boundary. It must not replace, expire, or rewrite canonical world history.

## Proposed outcome

A later specification should establish a finite, recoverable storage policy for controller-local resident memory. The user authorizes deterministic compaction that may discard raw detail for unprotected private episodes while retaining bounded summaries and integrity metadata. Recommended protection set for the later specification: stable identity and continuity anchors; active goals, commitments, and durable project pointers needed to resume; unsettled action/outcome receipts; and a small quota-limited operator-pinned set. The user asked me to recommend a solution; this set is my recommendation for RFC review, not adopted policy. Residents and models must not self-pin. Residents and models must not self-pin.

The later work should define how evidence is classified, summaries remain distinct from observed facts, quotas and reservations fail closed, interrupted compaction recovers, and memory remains correctly scoped. It should establish how runtime cognition reads validated typed memory before claiming that memory improves behavior. It should use measured hardware profiles for device-specific quota values.

This proposed outcome does not claim that raw private detail is recoverable from canonical history. Any reconstruction path must be verified per record and provenance before it is relied upon.

## Affected users / systems

- Agent Players acting through external Controllers, whose continuity depends on controller-local memory.
- Noema-Orin memory evidence, retrieval, agenda, outcome journal, and proposal admission paths.
- Noema-Specs memory terminology, agent harness constraints, RFC lifecycle, and future implementation handoff.
- Noema canonical history and world semantics, which remain authoritative and unchanged.
- Operators responsible for bounded local storage, recovery, and measured device profiles.

## Constraints / non-goals

- This intent does not authorize an RFC, runtime change, production migration, deployment, or device-specific quota.
- Keep controller-local private memory distinct from world truth, canonical evidence, and public telemetry.
- Preserve resident identity and meaningful continuity within finite storage through protected classes and bounded summaries defined by the successor specification. The protection set above is an architect recommendation requested by the user, not an already approved policy.
- Do not assume canonical history can reconstruct a private memory item unless a valid source and retrieval path are demonstrated.
- Treat model-generated text as untrusted; it cannot grant itself pin authority, permissions, storage quota, or runtime capabilities.
- Human shared participation is out of scope for this work.
- No changes to human/Player identity, world verbs, canonical event retention, or world history.
- No unrestricted chain-of-thought or prompt retention.
- No arbitrary quota values without reproducible device measurements.
- Keep implementation in runtime repositories, not Noema-Specs.

## Open questions

- Which memory records can be independently verified as reconstructible from an authoritative source, with matching scope and provenance? Until verified, NOT_COMPUTABLE.
- What is the complete protected state needed for open goals, project commitments, and delayed receipts across restart and device loss?
- What quota dimensions and admission reservations are needed to bound the actual database footprint, including SQLite pages, WAL, indexes, and transition rows?
- Which hardware/software profiles are in supported deployment, and what sustainable quotas/latencies do measurements justify? NOT_COMPUTABLE until hardware inspection and benchmark.
- What deterministic summary can preserve useful continuity without presenting inference or generated narrative as observed fact?
- How should operator pins be authorized, audited, and bounded without creating an unbounded protected tier?
- How should full-capacity behavior pause, backpressure, or reject consequential actions without losing a receipt or creating duplicate work?
- Which research capture paths, if any, may retain private memory, and what consent, provenance, and redaction rules apply?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The typed private evidence store is append-only and has no aggregate row/byte retention policy at the pinned Orin main SHA. | `OBSERVED` | Noema-Orin source map at `60f7846785fac8d47104e2bc289c5b2142a72af4`; `src/noema_orin/memory_evidence.py`, summarized in issue [#591](https://github.com/Zero-State-LLC/Noema-Orin/issues/591). |
| Runtime construction binds one scoped EvidenceStore; typed retrieval has no runtime consumer in that source revision. | `OBSERVED` | Independent source map at `60f7846785fac8d47104e2bc289c5b2142a72af4`; `src/noema_orin/orin_adapter.py` and `src/noema_orin/memory_evidence.py`. |
| A consequential proposal may be returned when OutcomeJournal.note() returns None at capacity. | `OBSERVED` | Independent source map at `60f7846785fac8d47104e2bc289c5b2142a72af4`; `orin_adapter.py:1633-1651` and `outcome_memory.py:704`. |
| Current Specs terminology defines local memory as controller-local, not world authority; current memory taxonomy is WORKING / EPISODIC / STRATEGIC. | `OBSERVED` | Noema-Specs main `8b41b77951f1bc42206811fa743153ebf6dcba62`, `GLOSSARY.md` and `docs/AGENT-HARNESS.md`. |
| A narrow protection set covering identity, active commitments, unsettled receipts, and quota-limited operator pins balances continuity and boundedness. | `INFERRED` | Architect recommendation; the user has not explicitly selected the protection set. |
| Raw private memories may be recoverable from canonical world history. | `NOT_COMPUTABLE` | No per-record authoritative-source verification has been completed. |

## Author / date

- **Author:** Astra, principal architect
- **Date:** 2026-12-16
