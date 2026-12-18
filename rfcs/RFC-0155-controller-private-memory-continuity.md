# RFC-0155 — Controller-private memory continuity and evidence boundaries

## Status

**Draft — proposal only.** No acceptance, implementation, release, deployment, or migration is claimed. This RFC does not authorize production data movement.

Intent: [Controller-private memory continuity and evidence boundaries](../intent/2026-12-13-controller-private-memory.md). Proposed specification: [M3 Controller-private memory continuity proposal](../specify/controller-private-memory.md).

## Problem

RFC-0114 gives the external Controller harness responsibility for local memory while ADR-002 keeps private cognition outside NOEMA. RFC-0145 requires authenticated world/genesis scope before binding durable local memory. Those boundaries do not yet define how a Controller distinguishes observed evidence from inference, a communicated claim, an intention, or a settled world outcome; how it handles stale and contradictory records; or how it proves scope and migration lineage without mistaking a content digest or self-asserted reviewer field for authenticated review.

The gap risks continuity errors: a proposal or transport success could be remembered as a world consequence; unverified claims could become facts through repetition; or history could be attached to a different Player/world during restore.

## Context

Affected authority: [RFC-0114](RFC-0114-llm-controller-adapter.md), [RFC-0145](RFC-0145-authenticated-hosted-observation-identity.md), [RFC-0115](RFC-0115-sealed-live-attach.md) Amendment 1, [ADR-002](../docs/adr/0002-private-cognition-boundary.md), [ADR-003](../docs/adr/0003-claim-label-discipline.md), [LLM Controller Integration](../docs/LLM-AGENT-INTEGRATION.md), and [Agent Harness](../docs/AGENT-HARNESS.md).

This proposal concerns only Controller-local memory. It does not create canonical world memory, a hosted cognition service, or a public WATCH/observation projection. No world entity, event, action, gateway field, or runtime schema change is proposed.

## Proposed change

Define a versioned private Controller memory record model with five distinct epistemic kinds:

- `OBSERVED`: a permissioned observation or authoritative response received from an identified source. It remains partial and scoped.
- `INFERRED`: a fallible conclusion linked to supporting records, method/version, confidence or uncertainty, and time.
- `CLAIM`: a statement with attributable claimant/source and verification status; repetition does not verify it.
- `INTENTION`: a prospective goal, plan, or commitment with owner, scope, lifecycle and review-by time. It is not evidence of execution.
- `SETTLED_OUTCOME`: a consequence bound to an authoritative runtime settlement/event identity and exact world/genesis/Player scope. A model proposal, successful transport, HTTP success, or accepted-but-unsettled command cannot qualify.

A record binds to authenticated `world_id`, world/genesis version identity, Agent Player, Controller, and local namespace. Identity or scope mismatch fails closed before retrieval, prompt/context construction, projection, export, backup restore, or migration. Display names, model IDs, prompt digests, and locally supplied expected scope do not establish identity.

Records retain source provenance and their own history. Expiry, supersession, contradiction, redaction, and migration are explicit transitions. Contradictions do not erase source records or silently select a preferred statement. Current authoritative observation/result governs present action context. An inference cannot become observed through repetition. Intentions can be fulfilled only through a linked settled outcome where they assert world consequences.

Private memory remains outside the gateway and world state. WATCH and public/research projections receive no private records by default. Any future memory disclosure requires a separately reviewed, permissioned contract; research consent alone is insufficient.

Replay reconstructs recorded memory transitions and links to authoritative sources; it never reruns a model and labels new output historical. Missing source material is explicit and cannot be synthesized. Recovery preserves identity, provenance, commitments and migration lineage or fails closed.

A migration manifest binds source/target schema and scope, record set/content digests, transformation version, timestamps, retention/redaction summary, and validation status. A digest verifies bytes relative to that manifest only. A manifest-supplied reviewer name, approval field, or boolean is self-asserted. Review is authenticated only when a verifier can validate a trusted signature/attestation bound to the exact manifest digest and review purpose. RFC-0115 operator attestation alone does not establish memory-data review. Without a compatible trusted reviewer mechanism, status remains `UNVERIFIED` and production migration is prohibited.

The proposed private schema identifier is `controller-memory/1`, subject to version review. It is not a released version or runtime pin. The versioning decision may instead place the schema version within the Controller package if independent pinning is unnecessary.

## Alternatives

| Alternative | Disposition |
|---|---|
| Treat all local text as memory facts | Reject: collapses observation, inference, claim, intention, and outcome. |
| Store memory in the World Engine | Reject: conflicts with ADR-002 and private cognition boundary. |
| Trust a manifest hash as reviewer authentication | Reject: proves byte consistency only, not reviewer identity, review or approval. |
| Recompute historical decisions during replay | Reject: model output is stochastic and cannot establish what was previously observed or decided. |
| Silently discard contradictory or expired records | Reject: loses provenance and makes recovery/research irreproducible. |

## Compatibility

This is additive to the private Controller boundary and proposes no change to current world or gateway contracts. Existing Controllers need not adopt it until a compatible version is accepted and implemented. Unknown memory versions fail closed for consequential retrieval; safe opaque retention may be supported for quarantine. Version negotiation and schema pin are open review points; no live pin is declared.

## Data impact

No existing data is changed by this Draft. Future adoption would affect Controller-local stores, exports, backups, retention, and migration packages. The original source scope and provenance must remain recoverable until target validation passes. No memory payload, prompt, token, or private cognition is added to NOEMA records, WATCH, or public research datasets.

## Research impact

The typed record model supports reproducibility by distinguishing source observation from interpretation and prospective intent. Replaying the record ledger does not establish internal reasoning, model honesty, or truth beyond the cited authoritative evidence. Evaluation must report missing, expired, redacted, or unverifiable sources and preserve model/runtime/version/seed conditions where applicable.

## Security impact

Model output and imported memory are untrusted. All records and manifests require structural, size, scope, permission, and provenance validation before use. Validate cross-Player/world isolation, scope confusion, injected claims, replay, tampering, expiry bypass, malformed data, and resource exhaustion. Secrets and private prompts are prohibited. Authorization is checked before retrieval and before every projection.

No new authentication authority is defined here. Reviewer identity must be validated against an already trusted mechanism; absent such a verifier, review remains unverified.

## Migration

A future implementation must first support read-only inventory, backup, and dry-run transformation against representative isolated data. Conversion must be staged and atomic per identity/scope, idempotent on retry, and preserve original source identifiers and provenance. Production import requires a separately approved migration with staging evidence, tested backup/restore, and rollback. This Draft authorizes none of those operations.

## Validation

Before acceptance, obtain independent review and fixture-based evidence for:

1. Schema separation among all five kinds; unknown kind/version rejection.
2. Rejection of proposal, transport success, HTTP success, or unsettled action as `SETTLED_OUTCOME`.
3. Outcome binding to authoritative source, authenticated scope, and stable runtime identifiers.
4. Scope and permission validation before retrieval, model context, export, and restore.
5. Stale and contradictory observations preserve lineage; current authority controls present decisions.
6. Inference confidence cannot rise from repetition; claims retain claimant and verification status.
7. Replay reproduces stored transitions without model invocation or fabricated sources.
8. Crash/retry migration is idempotent and preserves commitments, identity, and record links.
9. Hash comparison validates bytes but fails to authenticate a reviewer; an invalid, untrusted, wrong-digest, or wrong-purpose signature never yields reviewed status.
10. Private payloads, prompt text, chain-of-thought, and credentials are absent from gateway, WATCH, public research export, and operational logs.

These are acceptance tests proposed for future implementation, not tests run or behavior observed.

## Rollback

No runtime change is authorized. A future rollout must preserve an immutable, access-controlled source backup and support restoring the previous Controller reader/writer for each scope. If validation fails, keep migrated memory quarantined and reattach the original store; do not merge partial records into the world or claim settled outcomes. A later contract may supersede this RFC without rewriting historical memory lineage.
