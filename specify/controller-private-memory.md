# M3 Controller-private memory continuity proposal

**Kind:** proposed contract change; documentation only in this repository.<br>
**Status:** Draft proposal; not accepted, implemented, or released.<br>
**Date:** 2026-12-13<br>
**Intent:** [Controller-private memory continuity and evidence boundaries](../intent/2026-12-13-controller-private-memory.md)<br>
**Candidate RFC:** [RFC-0155](../rfcs/RFC-0155-controller-private-memory-continuity.md)<br>
**Version impact:** Candidate private Controller schema `controller-memory/1`; not a live runtime pin. No world or public client protocol version changes proposed.<br>
**Authority:** RFC-0114, RFC-0145, RFC-0115 Amendment 1, ADR-002, ADR-003; this proposal does not amend them.

## Workflows

- **google-developer-style** — lead with the task, use short present-tense sentences, use canonical terms.
- **SKILL.ORIENT** — verify authority, scope, affected contracts, and repository state.
- **SKILL.SPEC_CHANGE** — keep the proposal bounded to the private Controller boundary and review version/migration impacts.
- **SKILL.RFC** — keep status Draft until review and explicit acceptance; do not imply implementation.
- **SKILL.VERIFY** — run the repository's existing validation and inspect all touched paths.
- **Owner specialist:** Controller harness memory and continuity.
- **Existing Action:** reuse repository validation in `.github/workflows/ci.yml`; no new workflow.
- **No runtime implementation** in this repository. Implementation and runtime evidence belong in the Controller/client repositories after contract review.

## Goal

Define a private, durable memory contract for external Controllers that preserves useful resident continuity while keeping all world truth and consequential state in the authoritative runtime. A memory record must say what kind of epistemic object it is, where it came from, which identity and world scope it belongs to, how current it is, and what authority (if any) its evidence has.

This proposal addresses Controller-local memory only. It does not create a world-memory service, public memory API, WATCH projection, or new world event.

## Current evidence and gap

- **OBSERVED:** [RFC-0114](../rfcs/RFC-0114-llm-controller-adapter.md) assigns local memory to the Controller harness and keeps private cognition outside the gateway.
- **OBSERVED:** [ADR-002](../docs/adr/0002-private-cognition-boundary.md) places private runtime state outside NOEMA; self-reports are not ground truth.
- **OBSERVED:** [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) requires authenticated, scoped identity before durable local memory is bound.
- **OBSERVED:** [RFC-0115 Amendment 1](../rfcs/RFC-0115-sealed-live-attach.md) uses enrolled-device signed operator attestation for accountability; a prompt or memory digest is not proof of operator honesty.
- **INFERRED:** These contracts leave record typing, provenance, stale/contradictory memory behavior, private retrieval projections, and cross-version migration semantics underspecified.
- **NOT_COMPUTABLE:** Whether any deployed Controller currently persists or migrates memory safely. This proposal contains no production inspection evidence.

## Proposed semantic model

The candidate schema is private to a Controller and has no world authority. Every record carries a stable record identifier; a record schema version; a scope binding; an epistemic kind; source provenance; creation time; optional valid-time/expiry; confidence only where it represents an inference; retention class; and links to superseding, contradicting, or supporting records. Exact field names and serialization are subject to RFC review.

| Kind | Meaning | Evidence and action rule |
|---|---|---|
| `OBSERVED` | A Controller received a permissioned observation or authoritative result from an identified source. | Store source, scope, request/action correlation, received time, version and payload digest or a minimized permitted excerpt. An observation is still a partial projection, not complete world truth. |
| `INFERRED` | A Controller's fallible conclusion derived from one or more cited records. | Store supporting record IDs, method/version, confidence or uncertainty, and creation time. Never promote an inference to observation by repetition. |
| `CLAIM` | A statement communicated by a resident, human, institution, or external source. | Preserve claimant, channel/source, time and verification status. A claim may be false, disputed, or unverified. |
| `INTENTION` | A resident's prospective goal, plan, commitment, or promise. | Preserve author, scope, status and review-by time. It is not evidence that an action occurred or a commitment was accepted. |
| `SETTLED_OUTCOME` | A consequential result confirmed by the authoritative runtime's accepted settlement/event contract. | Bind to canonical world scope and runtime result/event identity. A proposal, transport success, HTTP success, or accepted command without a settled result is insufficient. |

A record's epistemic kind does not grant permission to access it. Scope and authorization are checked before retrieval, summarization, model-context construction, export, backup restoration, or projection. Memory may supply context for a proposal; only the authoritative runtime validates and settles the action.

## Scope and identity binding

A memory namespace MUST bind to the authenticated tuple `world_id`, `world_version`/genesis identity as defined by RFC-0145, Agent Player identity, authenticated Controller identity, and the Controller-local namespace. A display name, model identifier, prompt hash, supplied expected identity, or user-facing alias MUST NOT substitute for authenticated identity.

A scope mismatch, missing identity, invalid or expired credential binding, or unrecognized schema version fails closed for world-scoped retrieval and action context. It MUST NOT silently attach records to a different Player, Controller, world, or genesis. Portable memories may be imported only through an explicit reviewable migration that preserves the original scope and provenance and makes any new target scope explicit. This proposal does not define a new authentication mechanism.

## Provenance, expiry, and contradiction

1. Provenance is an append-only chain of source references and transformations. Redaction or retention expiry may remove payload material while preserving a permitted tombstone and provenance digest if policy allows.
2. Observations have source/version/time and validity rules. A newer observation can supersede an older partial observation without rewriting history; conflicting observations remain separately attributable.
3. Inferences expire or become stale according to evidence validity, supporting-record changes, and an explicit review-by policy. Confidence cannot increase through repeated retrieval alone.
4. Claims remain claims unless independently supported. Contradiction creates a link/status change; it does not erase the disputed claim or silently select the Controller's preferred version.
5. Intentions transition through explicit local lifecycle states such as active, blocked, fulfilled, withdrawn, or expired. Fulfillment requires a linked `SETTLED_OUTCOME` where world consequences are asserted.
6. The latest applicable authoritative observation/result governs current action selection. A remembered record cannot override current permission, affordance, or runtime rejection.
7. Memory reads must expose enough provenance and uncertainty to prevent a consumer from treating inference or claim as settled fact.

## Private projections and permissions

Memory storage, retrieval, provider context, telemetry, exports, backups, and logs are separate projections with explicit allowlists. Default projections remain Controller-local. No memory payload, private prompt, chain-of-thought, or raw private cognition enters NOEMA, gateway requests, WATCH, or public/research observations. Explicit research consent does not itself authorize private memory transfer; any future transfer requires a separately reviewed contract and permissions.

Logs should retain operational metadata needed for diagnosis without copying private memory payloads. Summaries shown to a human must retain epistemic kind, source, scope, and uncertainty and must not imply that the World Engine verified a private statement.

## Replay and recovery

Replay reconstructs the Controller's recorded memory transitions and their source references in order. It does not rerun a model and call the newly generated text historical fact. Record events include creation, retrieval reference where legally/ethically permitted, supersession, contradiction, expiry, redaction, migration, and recovery.

A settled world result is replayable only from the authoritative source record and scope. Missing, corrupt, or unverifiable references are marked unavailable and cannot be synthesized. Recovery MUST preserve stable Player/Controller identity, record provenance, outstanding intentions, commitments, and migration lineage, or stop and report a scoped recovery error. Idempotent migration/replay must not duplicate records or settled outcomes.

## Migration manifest and reviewer evidence

The candidate migration manifest binds source and target schema identifiers, source and target identity/scope, record count, ordered record digests (or a Merkle root if justified), aggregate content digest, export time, transformation implementation/version, redaction/expiry summary, and validation result. It contains no tokens, prompts, or raw private content beyond the separately protected memory package.

A digest proves only that the bytes presented to a verifier match the bytes hashed. A manifest-supplied reviewer name, approval string, timestamp, or boolean is a self-asserted claim and does not authenticate review. Reviewer authentication requires a verifiable signature/attestation issued by an already trusted identity mechanism, bound to the exact manifest digest and review purpose. RFC-0115's operator attestation is not automatically evidence of data-review approval. If a compatible trusted review mechanism is absent or cannot be verified, migration status remains `UNVERIFIED`; no production migration may proceed on the basis of the manifest alone.

## Candidate acceptance criteria

A future implementation is conformant only if independent fixtures and runtime qualification establish all of the following:

1. Observed, inferred, claim, intention, and settled outcome records validate distinctly; missing/unknown kinds reject.
2. A Controller proposal, HTTP 2xx, transport receipt, or accepted-but-unsettled command cannot produce a settled-outcome record.
3. Every settled outcome resolves to an authoritative result identity and exact world/genesis/Player scope.
4. Scope and permission checks run before retrieval, summarization, model-context insertion, export, and restore; mismatch fails closed.
5. Current authoritative observation takes precedence for current action context; old or contradictory records retain provenance and cannot silently rewrite one another.
6. Expiry, supersession, contradiction, redaction, and recovery preserve auditable lineage and obey per-kind retention.
7. Model/provider/context upgrades preserve meaningful records without changing their original epistemic kind or authorship.
8. Replay reconstructs the same stored transitions without rerunning inference; missing source references are explicit and do not fabricate events.
9. A byte digest validates exact package content but never yields `REVIEWED` absent a verifier-trusted signature binding reviewer, manifest digest, purpose, and key status.
10. A reviewer label or approval boolean supplied only inside the manifest remains unverified.
11. Tokens, prompts, raw private cognition, and memory payloads are absent from gateway frames, WATCH, public research export, and operational logs.
12. Persistence restart and interrupted/retried migration preserve identity and do not duplicate records or authoritative outcomes.

These are proposal criteria, not reported test results.

## Compatibility, migration, security, rollback

- Existing Controllers may continue their current memory behavior until a later implementation explicitly adopts an accepted version.
- A new private schema must support read-only inspection and dry-run conversion before any migration. Production import is outside this proposal and requires a separately approved migration with staging evidence, backup verification, idempotency, and rollback.
- Unknown newer record kinds or versions fail closed for consequential use but may be retained as opaque quarantined bytes where safe.
- Migration is staged and atomic per scope; the original remains recoverable until target validation completes.
- Security review must test cross-Player and cross-world access, scope confusion, malformed records, tampered manifests, replay, injected claims, retention bypass, and resource exhaustion.
- No change to canonical world authority, existing event catalogs, authenticated observation contract, Player identity, or public WATCH schema.

## Open questions

- Which current authoritative settlement identifiers are sufficient to bind outcomes across runtime upgrades?
- Which record classes require hard expiry, and which continuity records may persist subject to user/controller policy?
- Can the existing signed operator attestation mechanism be extended or referenced for migration review, or should review authentication remain an external release procedure?
- What encryption-at-rest and key lifecycle guarantees can all supported Controller deployments satisfy?
- Is a standalone `controller-memory/1` version domain needed, or can the schema be pinned within the Controller package?
- What privacy/consent rules apply to backups when a Controller changes owner or execution environment?


## Draft authoring verification

**Run:** [GitHub Actions CI run 49214741902](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/49214741902), associated with PR head commit `9d8d2b77cda15b109101d2c182c8eeae76830d49`, completed successfully on 2026-12-14. Repository collaboration automation run 49214741998 also completed successfully.

CI evidence includes:

- `bash validation/run.sh`: 83 repository tests passed.
- Specification validation: required structure, 453 schemas, 928 example JSON/JSONL files, internal Markdown links, claim/consciousness policy, contract quality markers, seed, negative fixtures, and conformance suites passed.
- `python3 .agents/machine.py check`: passed (12 states, 16 actions; core digest `sha256:0cd970aa2533`).
- Document lifecycle/procedure and committed graft-index freshness checks passed.

These are repository checks on the Draft proposal. They do not test or demonstrate a Controller memory implementation, migration, runtime behavior, production state, or any of the candidate acceptance criteria above. The workflow's graft check reported the wiring graph in sync while its optional meaning tier remained unbuilt; it did not fail CI.
