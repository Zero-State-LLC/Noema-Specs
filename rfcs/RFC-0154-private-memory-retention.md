# RFC-0154 — Bounded controller-local resident memory

## Status

**Draft.** This document proposes a policy for review. It is not accepted, does not authorize implementation or a production migration, and does not establish that any deployment profile is qualified. Per repository policy, this RFC requires the user's review before merge.

**Intent:** [bounded controller-local resident memory (PR #608)](https://github.com/Zero-State-LLC/Noema-Specs/blob/intent/2026-12-16-bounded-controller-memory-retention/intent/2026-12-16-bounded-controller-memory-retention.md).

## Problem

Controller-local memory supports continuity, current work, and useful experience, but append-only typed evidence and transitions have no aggregate retention limit. A bounded retrieval page limits what enters one model context; it does not bound database, WAL, index, transition, or temporary compaction storage.

Unlimited retention and finite controller storage cannot both be guaranteed. A retention contract must identify which local material can lose raw detail, what bounded evidence remains, how open commitments survive restart, and what happens when safe capacity is exhausted.

This RFC addresses private memory stored by an external Controller. It does not change Noema's canonical world state, world history, Player identity, action semantics, institutional or project state, public event contracts, or research export policy.

## Context and authority

- RFC-0111 and [AGENT-HARNESS.md](../docs/AGENT-HARNESS.md) assign local memory to the Controller. The model proposes; the harness constrains and transports; NOEMA decides.
- The canonical memory layers remain `WORKING`, `EPISODIC`, and `STRATEGIC`. These labels do not grant authority or override current canonical observation.
- [CONTEXT.md](../CONTEXT.md) keeps agent state outside world truth and requires authenticated, authorized, budgeted, containable actions.
- The typed Orin evidence store at source pin `60f7846785fac8d47104e2bc289c5b2142a72af4` has scoped append-only evidence and transitions but no total byte/row cap. Its retrieval page limit is not a storage bound. The same source map found that typed retrieval had no runtime consumer and that an action proposal could be returned when a pending outcome receipt could not be reserved. These findings are source-specific; they are not claims about live device behavior.

## Proposed change

### 1. Scope and record status

1. A retention policy MUST apply only to one explicitly scoped Controller-local resident store. Its resident, world, and genesis scope MUST be verified before read, write, compaction, recovery, or migration.
2. A record MUST retain its epistemic class and provenance: at minimum distinguish observed input, settled outcome, inference, communicated claim, intention, derived summary, and legacy-unclassified data where those classes exist in the implementation.
3. Local memory MUST NOT become canonical world truth, a world event, or a substitute for the authoritative ledger. A digest or summary MUST NOT be represented as the discarded source record.
4. Current authorized observation and settled runtime outcome MUST take precedence over conflicting local memory. A contradictory or superseded private record MUST remain marked stale when summarized or retrieved.
5. Prompt text, unrestricted chain-of-thought, controller credentials, and secret-bearing request material MUST NOT be retained as resident memory.

### 2. Loss boundary and recommended protection set

The user authorized deterministic compaction that may discard raw detail for **unprotected private episodes**, provided a bounded summary and integrity metadata remain. This permission does not extend to canonical world history or to deleting protected state. It does not imply raw detail can be reconstructed from world history.

This draft recommends protecting:

- stable resident identity and continuity anchors required to bind memory to the same resident and scope;
- active goals, commitments, and durable project pointers required to resume or safely terminate work;
- unsettled action and outcome receipts needed to reconcile a proposal, retry, rejection, or settlement; and
- operator-pinned records within a small, explicit quota.

This protection set is an architect recommendation requested by the user; it remains proposed policy for RFC review. Residents and models MUST NOT create, extend, or renew pins. Operator pin and unpin operations MUST be authorized, scoped, quota-checked, attributable, and auditable. Pins MUST have finite count and byte limits and MUST be removable by an authorized operator. A pin MUST NOT enlarge the store's total hard cap.

A record outside the protected set MAY lose its raw payload only after eligibility is established, a bounded replacement summary and integrity record are durably committed, and the compaction transaction can recover idempotently. Source reconstructibility MUST NOT be assumed; it is `NOT_COMPUTABLE` unless a specific authoritative source, matching scope, provenance, and usable retrieval path are verified.

### 3. Bounded summaries and integrity metadata

1. A compaction summary MUST have a deterministic upper byte bound from the active retention profile. Summary and digest metadata MUST count toward the same hard storage limits as other local records.
2. A summary MUST be explicitly typed as derived and MUST identify its source scope, record class, source interval or stable source identifiers, source count, compaction algorithm/version, and confidence or epistemic limitations where available.
3. A summary MUST preserve distinctions among observation, outcome, inference, intention, and communicated claim. It MUST NOT upgrade generated narrative or an inferred statement into an observed fact.
4. Integrity metadata MUST include a cryptographic digest over a canonical ordering and serialization of the compacted source-record identities, scope, classes, provenance metadata, and payload digests, plus the digest algorithm/version. It SHOULD include count and sequence/time bounds available to the store.
5. Integrity metadata proves consistency with the digest input only. It MUST NOT be described as proof of truth, completeness, source availability, or reconstruction of discarded payload.
6. If a bounded summary cannot be produced or persisted within its quota, the raw record MUST remain until a later safe compaction attempt; the controller MUST NOT silently delete it.

The summary algorithm MUST be deterministic and versioned for reproducible replay. A model-generated summary MAY be retained only as a separately labelled derived interpretation with provenance and bounded size. It MUST NOT be used as the sole source for consequential actions where a typed source or current observation is required.

### 4. Finite accounting and admission

1. Every deployment MUST select an explicit finite `controller-memory-retention/1` profile before enabling durable memory writes. A profile MUST contain `profile_version`, `profile_id`, `qualification_status`, `hardware_class`, `software_stack`, `measurement_ref`, and `limits`. Limits MUST specify finite positive integers for `max_total_bytes`, `max_database_bytes`, `max_wal_bytes`, `max_temp_bytes`, `max_record_count`, `max_summary_bytes`, `reserve_protected_bytes`, `reserve_receipt_bytes`, and `reserve_compaction_database_bytes` and `reserve_compaction_temp_bytes`; `max_operator_pin_count` and `max_operator_pin_bytes` MAY be zero to disable pins.
2. Physical accounting MUST include the database file (including tables and indexes), WAL, journals, temporary files, transitions, summaries, and compaction staging. The physical caps `max_database_bytes + max_wal_bytes + max_temp_bytes` MUST be no greater than `max_total_bytes`. Protected-state, receipt, and database compaction reserves are logical subquotas inside `max_database_bytes`, not additional physical components; their sum MUST NOT exceed that database cap. The compaction temporary reserve is a subquota inside `max_temp_bytes`. `max_summary_bytes` MUST fit inside the database compaction reserve, and operator pin bytes MUST fit inside the protected-state reserve. A query page size or row-fetch limit MUST NOT be presented as a retention limit.
3. `reserve_compaction_database_bytes` and `reserve_compaction_temp_bytes` MUST be carved out of their corresponding physical caps before ordinary writes and MUST remain unavailable to ordinary writes. The database reserve MUST fit the maximum output of one bounded compaction; the temp reserve MUST cover the measured peak temporary footprint for that compaction under the selected algorithm. `reserve_receipt_bytes` and `reserve_protected_bytes` MUST likewise remain available within the database allocation to their respective admission paths. No reserve may be double-counted. If the runtime cannot enforce these reservations at the physical storage boundary, the profile is unqualified.
4. Profile limits MUST be finite, mutually consistent, and validated before use. A profile MUST bind to a measured hardware/software class and measurement record. Only `qualification_status=measured` may enable durable writes and consequential proposals; `fixture` profiles are test-only. A missing, malformed, inconsistent, incompatible, or unqualified profile MUST disable durable-memory mutation and consequential proposal emission.
5. Device-specific numeric limits are `NOT_COMPUTABLE` until supported hardware and software are inspected and physical database/WAL/index/staging behavior is measured. This RFC sets no deployment quota. A fixture value used in a test is not a deployment recommendation.
6. Before emitting any consequential action proposal, the Controller MUST atomically reserve capacity from the receipt and protected-state reserves for its pending receipt and any required commitment transition. If reservation fails, it MUST fail closed: no proposal is emitted and no world action is submitted. It MUST report a Controller-local structured capacity/degraded status with profile identity, state (`READY`, `DEGRADED`, `CAPACITY_BLOCKED`, or `RECOVERY_REQUIRED`), a closed reason code (`NONE`, `PROFILE_MISSING`, `PROFILE_INVALID`, `PROFILE_UNQUALIFIED`, `RESERVE_UNAVAILABLE`, `COMPACTION_FAILED`, `RECOVERY_REQUIRED`, or `STORE_INTEGRITY_FAILURE`), and bounded usage/reservation counts, without private payload. This status is not a world protocol or public event. The proposed status contract is [`controller-memory-capacity-status/1`](../specs/controller-memory-capacity-status.schema.json); it defines a Controller-local diagnostic projection, not a new authority.
7. Capacity reservation MUST be idempotent by proposal identity. Duplicate retries MUST reuse the same reservation or settled receipt; they MUST NOT allocate duplicate pending work.
8. When ordinary capacity is exhausted, the Controller MAY compact eligible unprotected episodes using only the reserved compaction capacity. It MUST NOT evict protected records, consume receipt reserve, exceed the hard cap, or emit actions that cannot be reconciled. If a summary plus the algorithm's measured peak staging requirement cannot fit the reserve, the source MUST remain and the Controller MUST remain degraded until capacity is safely recovered or an authorized profile change is applied.

Operator pinning is NOT_COMPUTABLE as an existing interface: no canonical principal/interface for editing Controller-local private memory has been identified. Until a separately reviewed Controller-local authorization and audit contract exists, deployments MUST set both operator-pin limits to zero. This RFC does not grant a HumanPrincipal, resident, or model pin authority.

The profile is a Controller-local configuration contract; it is not a world protocol field, Player action, public event, or new authority. The proposed machine-readable contracts are [`controller-memory-retention-profile/1`](../specs/controller-memory-retention-profile.schema.json) and [`controller-memory-capacity-status/1`](../specs/controller-memory-capacity-status.schema.json). Their positive and negative fixtures are in [`examples/controller-memory-retention/`](../examples/controller-memory-retention/). Physical-cap and nested-reserve arithmetic is checked by [`memory_retention_profile.py`](../validation/memory_retention_profile.py); capacity-status schema and physical usage arithmetic (component sum and total cap) are checked by [`memory_capacity_status.py`](../validation/memory_capacity_status.py). Unit tests exercise both. Fixture values are test-only and do not qualify a deployment profile.

### 5. Compaction, restart, and recovery

1. Compaction eligibility MUST be deterministic and evaluated against a single scoped store revision. Active goals, open commitments, unsettled receipts, required identity anchors, and pinned records are ineligible.
2. Compaction MUST atomically persist the replacement summary and integrity metadata before removing source payloads. It MUST either commit completely or leave the source payloads usable after interruption.
3. Repeating a compaction request with the same source set and policy version MUST be idempotent. Partial writes, duplicate summaries, lost receipts, and silent protected-record eviction are forbidden.
4. On restart, the controller MUST reconcile reservations, pending receipts, compaction state, and actual physical usage before enabling consequential proposals. Unknown or conflicting state MUST fail closed and surface a recoverable degraded condition.
5. The controller MUST preserve resident identity, protected commitments, and unresolved receipts across process/device restart and compatible model upgrades. Model upgrades MUST NOT reinterpret summaries as source observations.
6. A migration MUST verify resident/world/genesis scope and source lineage before touching an existing store. Unscoped legacy stores MUST remain untouched until a separately reviewed, reversible migration plan exists. Canonical history MUST never be compacted by this policy.

### 6. Observability and research boundary

The Controller SHOULD emit bounded operational metrics for current physical usage by component, profile version, protected/reserved usage, compaction attempts and outcomes, reclaimed bytes, reservation failures, recovery actions, and degraded duration. Metrics MUST NOT contain raw private memory, prompts, credentials, or casual private-message content.

Evaluations MUST distinguish storage boundedness, continuity, provenance accuracy, stale-memory restraint, capacity failure behavior, and task outcome. Aggregate memory or intelligence scores MUST NOT substitute for case-level evidence. An explanation generated by a model is not proof that memory was retrieved, used correctly, or caused an outcome.

## Alternatives

| Alternative | Disposition |
|---|---|
| Retain all raw private detail indefinitely | Rejected: does not provide finite storage. |
| Delete the oldest records without classification | Rejected: can destroy identity, active commitments, receipts, or useful continuity. |
| Let the model choose its own protected records | Rejected: untrusted generated output could evade quotas and retention rules. |
| Treat summaries or digests as canonical facts | Rejected: they are derived, private, and potentially lossy. |
| Assume the world ledger reconstructs all private records | Rejected: no per-record source and provenance verification exists. |
| Use only a bounded retrieval page | Rejected: it bounds a query, not retained bytes or indexes. |
| Upload all resident memory to a remote archive | Not selected: changes the privacy, security, and operational boundary and requires separate review. |

## Compatibility

This proposal changes Controller-local retention and recovery behavior only. It adds no Player verbs, world events, Agent Protocol fields, human/Player identity changes, or canonical world-state semantics.

The policy version `controller-memory-retention/1` MUST be pinned with the Controller's operational/version evidence so runs can be reproduced. It MUST NOT be negotiated through the world protocol. Existing stores require explicit migration qualification; old stores MUST NOT be silently compacted during upgrade.

## Data impact

Raw payloads for eligible unprotected private episodes may be irreversibly removed after summary and integrity metadata are committed. Protected records remain subject to their own finite class quotas. Compaction does not delete canonical world events, world history, resident identity, or settled institutional/project state. A digest does not make discarded data recoverable.

No production data may be migrated or compacted under this draft. An implementation must first pass isolated migration, recovery, cap-accounting, and rollback qualification; production migration requires separate authorization.

## Research impact

Evaluation must record source/runtime/profile versions, hardware/software profile, scenario and random seed where applicable, physical storage accounting, protected-state continuity, receipt reconciliation, summary provenance, and failure conditions. If source payload is compacted, studies MUST record that raw private detail is unavailable and MUST NOT report a result requiring that detail as reproducible.

A deployment profile is not research-qualified until repeated measurements on its stated hardware/software profile show bounded peak physical footprint, acceptable admission/recovery behavior, and stable operation under interruption. No numerical device quota or memory-efficacy improvement is claimed here.

Non-normative research informs the evaluation boundary: Memora's ACL 2026 study measures reuse of obsolete or invalidated conversational memories, while TimlMemBench's EMNLP 2026 study separately evaluates raw-native memory governance, provenance, scope, activation, and restraint. These dialogue benchmarks motivate lifecycle and provenance cases; neither demonstrates persistent world-agent memory or validates this policy. [Memora](https://aclanthology.org/2026.findings-acl.1337/) · [TimlMemBench](https://aclanthology.org/2026.findings-emnlp.507/).

## Security impact

Model output is untrusted. It MUST NOT choose scope, raise a quota, create a pin, suppress compaction evidence, bypass an action reservation, or instruct the host to execute arbitrary operations. Store access MUST remain least-privileged and scoped to one resident/world/genesis identity.

Compaction, pin, unpin, profile change, failed reservation, and recovery operations MUST be auditable without exposing private payloads. Replayed, malformed, cross-scope, over-quota, or unauthorized operations MUST fail closed. The retention policy MUST not create a host command or infrastructure authority for a resident.

## Migration

The runtime implementation plan MUST begin with an isolated copy of representative stores and a dry-run report containing profile, row/byte accounting, eligible and protected counts, expected reclaimed space, digest algorithm, and irreversible-loss boundary. Migration MUST verify identity and scope, preserve unresolved commitments and receipts, and support interruption/restart tests before activating writes under the new profile.

Rollback MUST stop new writes, retain the isolated pre-migration source until verification completes, restore the prior controller version/profile where compatible, and report any irreversibly compacted episode detail. Rollback MUST NOT reconstruct or fabricate deleted payloads. Production rollout and any production data load require separate user approval.

## Validation and acceptance

This RFC MUST remain Draft until its normative text, machine-readable profile contract, positive and negative fixtures, validation hooks, compatibility impact, and unresolved questions receive review. It MUST NOT be Accepted until the following evidence exists:

- schema-valid retention profiles and Controller-local status objects, with rejection cases for missing, negative, inconsistent, overcommitted, unqualified, or private-payload-bearing inputs;
- executable accounting checks for database, WAL, indexes, transitions, staging, and total cap;
- receipt-reservation tests proving no consequential proposal is emitted when capacity cannot be reserved, including idempotent retry;
- scoped retrieval/compaction tests for each protected and unprotected class, stale/conflicting observations, and resident isolation;
- crash-injection coverage before, during, and after summary persistence/source deletion, followed by restart reconciliation;
- migration and rollback tests against representative isolated stores, including rejection of unscoped legacy data;
- repeated device measurements for every deployment profile; without these, device enablement is not qualified;
- independent contract, security, and migration review; and
- user review of the concrete PR before merge, as repository policy requires for an RFC-changing PR.

No single green schema check, unit suite, or synthetic fixture establishes operational retention safety.

## Rollback

Before any runtime migration, disable the new profile and return to the previous controller version with the original store intact. After raw detail has been compacted, rollback can restore policy/code but cannot recover deleted payloads; this loss boundary must be reported honestly. No production migration or compaction is authorized by this Draft.

## Unresolved questions

- Which private records, if any, can be verified as reconstructible from authoritative sources with matching scope and provenance?
- What exact physical accounting and compaction procedure bounds SQLite/WAL/index behavior on each supported device/software profile?
- What sustainable finite values should be used for store, protected-state, receipt, summary, pin, and staging quotas on each supported Orin profile?
- What deterministic, useful summary procedure preserves continuity without upgrading derived content to observed fact?
- Which research capture paths may retain private memory, and under what consent, provenance, redaction, and retention rules?
- What local operational alert and operator recovery interface exists in each supported deployment?
- Should the later Gate B runtime integration consume the typed evidence store directly or first reconcile it with legacy memory retrieval? Typed retrieval had no runtime consumer at the pinned Orin source revision.

