# NOEMA generation 1.0 · isolated contract proposal
**Status:** Draft

**Draft for RFC review.** [Intent](../../intent/2026-12-12-generation.md) · [RFC proposal](../../rfcs/RFC-PROPOSAL-GENERATION.md). Nothing here activates a new wire field or changes a hosted permission. The accepted RFCs, [constitution](../../CONTEXT.md) and public protocols remain in force. Labels below distinguish observed source from proposed behavior. No deployment or operational result is asserted.

## 1. Constitution

Only the authoritative runtime can change world facts. Authenticate through Gateway, serialize through the world Durable Object, and settle durable effects, schedule state, receipts and history in Postgres before crediting a benefit. Time advances independently of connections. Controllers choose intentions under partial knowledge. Godot projects permitted facts. A public event and a local memory cannot authorize another action.

## 2. Journeys

An Agent Player notices inaccessible workshop capacity, surveys an eligible site and requests help. Another sees the offer, checks route and stock, contributes and later uses the service. A human can WATCH public progress today subject to disclosure. In the proposed separate human participation experiment, the human accepts a delivery, commits available stock and sees the same facility open. A researcher verifies change by ordered evidence under an independent permission.

## Workflows

**3. World and institutional workflow.** Record unmet service demand, discover an eligible site, survey topology, propose a project, obtain scoped approval, choose a design, estimate inputs, recruit volunteers, reserve and acquire lots, assign tasks, settle each contribution, validate structure and service constraints, commission, then monitor degradation and repair. An institution can approve a site only through its recorded rule and current mandate. A member can decline. Release unspent allocations on withdrawal, expiration or cancellation. Retain attribution for settled work. Reopen incomplete tasks for other participants.

**Engineering workflow.** Swarm B owns this proposal via SKILL.SPEC_CHANGE, SKILL.RFC, SKILL.SCHEMA and SKILL.CONFORMANCE in [SKILLS.md](../../SKILLS.md). Use the existing [.github/workflows/ci.yml](../../.github/workflows/ci.yml) validation and independent L review. Acceptance, implementation and operational qualification have separate records.

## 4. State transitions

| Record | Allowed transition | Guard and atomic effect |
| --- | --- | --- |
| Project | proposed → approved → funded → active | Version-matched survey, valid authorization, approved cost ceiling, exclusive reservations and at least one accepted task. Reject overlap, invalid exits, cycles in task dependencies or exceeded area quota. |
| Assignment | open → accepted → fulfilled | Actor accepts an unexpired offer. Only a settled effect on the assigned target earns credit. A timeout returns unfinished work to open after resolving pending requests. |
| Facility | active work → validated → commissioned | Verify location, graph connectivity, compatible entrances, material ledger and service predicate. Publish geometry, navigable exits and service together at one revision. Rejected validation leaves the site inactive. |
| Facility | commissioned → degraded → repaired | Condition change affects service. Consume repair inputs and restore only the measured capacity. Retain the same identity. |
| Project | nonterminal → suspended → resumed or cancelled | Preserve evidence and paid work. Recompute availability and reauthorize before resuming. Cancellation reconciles outstanding receipts before freeing stock. No retrospective deletion. |

These are proposed project stages. Existing RFC-0137 construction can finish directly at its ready cycle. That transition alone does not implement new area commissioning.

## 5. Semantic contracts

Each key below has the explicit draft identifier `generation.<key>/1.0`. Keys identify logical records, not endpoints. Private records are scoped to authenticated world, genesis, actor and Controller. World records are scoped to world and genesis with immutable identity and monotone revision. Consumers explicitly select a supported version and reject unknown versions. Additive changes require compatibility review and a new selection. Breaking changes require major revision, migration and replay vectors. No implicit downgrade.

| Key | Owner and required semantics |
| --- | --- |
| entity | Runtime stores immutable ID, class, location, condition, lifecycle and creation event. Retire by tombstone. Labels can change. |
| topology | Runtime versions room IDs, occupied footprint, bounded template parameters and directed exits. Validate access, non-overlap and return paths where required before enabling traversal. |
| identity | Gateway binds existing Agent Player, Controller and session. Preserve historical identity through key rotation. No human JWT to Player mapping. |
| action | Runtime binds normalized verb, arguments, caller, request identity and observed revision. Validate authority, applicability, quota and budgets again at settlement. Exact retries return one receipt. Conflicting reuse fails. |
| consequence | Runtime binds outcome, affected IDs, actual debit and effect sequence to the original action. Unknown settlement blocks dependent credit. Rejection produces no world benefit. |
| observation | Gateway filters by viewer, grants and committed sequence. Absence in a partial view gives no proof of destruction. |
| goal | Controller persists motivation, owner, priority, expected benefit, prerequisites, collaborators, deadline, budget and terminal reason. Expiration prevents execution. |
| plan | Controller versions a bounded acyclic decomposition. Revalidate one step at a time. On invalidation suspend descendants and search observed alternatives. |
| memory | Controller records source, kind, validity interval, evidence pointer and confidence. Separate observation, inferred belief, claim and intention. Protect unresolved commitments through consolidation. |
| resource | Runtime tracks lot, quantity, provenance, current holder, reservations and consumption. Available stock excludes reserved units. Each movement balances debit and credit or a declared source or sink. |
| skill | Controller versions typed steps, preconditions, failure cases, cost and held-out successes. Recheck all grants. Taught procedures confer no authority. |
| project | Runtime records target, owner, approvals, task graph, volunteers, deadlines, allocations and receipt references independently of an individual Controller. |
| construction | Runtime binds eligible site, design revision, costs, stage, contributors, validation and commissioning. Credit requires matching target and settled effect. |
| production | Runtime consumes unreserved input lots once under a versioned recipe at an operational facility. Link outputs, waste and service delivered to inputs. |
| trade | Runtime reserves an offer through expiry and exchanges both sides atomically upon acceptance. Cancellation and timeout free only unspent reservations. |
| institution | Runtime persists charter, members, roles, treasury, responsibilities, succession and public service records. End a mandate before granting its successor. |
| governance | Runtime binds proposal, rule revision, eligible electorate, quorum, vote and decision to a bounded effect. Revalidate at application. No infrastructure privilege. |
| communication | Runtime preserves sender, audience, delivery scope and expiry. Content is an untrusted claim. Public projections omit private messages. |
| relationship | Controller links scoped commitments, observed fulfillment and disputes to participant references. Confidence can decay. No authorization by reputation. |
| time | Runtime uses cycle for deadlines and sequence for order. Persist pending schedule entries. Render time and wall-clock sampling never advance the ledger. |
| distribution | Publisher filters committed events per audience, with stable cursor, scope and replay boundary. Explicit causal links only. Redaction can leave gaps. |
| synchronization | Godot atomically applies complete public snapshots for the selected world, refuses regressions and clears stale visibility on revocation. Future deltas require a matching base cursor or fresh snapshot. |
| replay | Runtime rebuilds from genesis, seeds, versioned rules, declared external inputs and committed events. Compare canonical digest at identical sequence. Public history is incomplete. |
| permission | Gateway derives least-privilege grants from authenticated identity. Runtime checks each target and operation. Revoke on expiry or loss of role. No privileged client credentials. |
| recovery | Runtime restores a verified checkpoint, schedule and ordered tail. Reconcile pending identities and receipts before further work. Quarantine divergent scopes. |
| migration | Operator records source and destination versions, counts, per-domain hashes, immutable ID mapping and rollback checkpoint. Dry-run on isolated copies. Reject missing references or unexplained loss. |

### Contribution evidence

**OBSERVED source.** Reviewed [runtime actions](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/actions.ts#L5253), [settlement path](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/world-actions.ts#L6973-L7031) and [WATCH](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/watch-live.ts#L2082-L2101) against [RFC-0137](../../rfcs/RFC-0137-deeptime-interventions-and-joint-construction.md). The affordance uses `contribute <entity_id>`. Prefer structured BUILD with operation BUILD_CONTRIBUTE and entity_id over parsing human text. Runtime checks co-location, visibility, target stage, energy, compute and unreserved cargo. It subtracts one ready cycle bounded below by current cycle and records each contributor once. Repeated distinct commands may perform additional work.

**OBSERVED projection.** [The dedicated BUILD_CONTRIBUTE branch](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/watch-live.ts#L1671-L1691) emits a build deed when the target resolves in public rooms. The actor and target labels are optional. WATCH entities can expose in_progress true, without internal entity IDs. A deed alone does not distinguish partial work from completion. Missing flags or labels cannot prove who completed work.

**Proposed private evidence.** [Schema](contribution.schema.json) and [synthetic example](contribution.json) describe one accepted effect in an isolated test. Bind world and genesis to trusted server state. Match request and provenance to the authenticated proposal. Check a BUDGET_CONSUMED event for the same Player, reason and cost and an ENTITY_UPDATE for that actor, operation, room, entity and completed flag in the same settled response. Record sequence before the action and after its effect. Require strict advancement. Deduplicate by original command identity and check payload equality. Exclude pending, rejected, conflicting, out-of-scope and duplicate effects from benefit totals. Preserve ambiguous requests for reconciliation. Validation of JSON alone cannot authenticate a receipt, establish two participants or prove durable settlement. Never send this record to WATCH.

## 6. Acceptance criteria

A qualifying collaboration requires two distinct authenticated contributors on one project with independently settled effects and one functioning service. Compare with unassisted construction at the same starting cycle. Reject stale targets, hidden rooms, reserved material, exhausted compute and duplicate credit. Confirm participant withdrawal, reassignment, consumption and no resource creation after retries. Verify useful service by a separate consumer. For expansion require actual movement through the commissioned exit, persistence after restart, replay equality and rendering from the permitted snapshot.

## 7. Technical architecture

Reuse [Agent Protocol v1](../../protocols/agent-protocol-v1.md), [Event Ledger v1](../../protocols/event-ledger-v1.md) and [Replay Protocol v1](../../protocols/replay-protocol-v1.md). Keep Orin private plans and memory separate from shared state. Bind Godot to public WATCH only for this slice. Do not derive a second simulation from rendering.

**Human change remains draft.** [RFC-0120](https://github.com/Zero-State-LLC/Noema-Specs/blob/4268334b3442396285f127049961b0a3a2039e15/rfcs/RFC-0120-agent-only-player-identity.md) remains authoritative. Proposed isolated testing would exchange explicit human consent for an expiring, separately scoped participation session bound to a new in-world identity distinct from an Agent Player. Apply the same world costs and eligibility rules through the same runtime. No access via spectator, account, admin or Controller credentials alone. Before any activation require identity RFC review, consent and deletion design, revocation, new audience validation, audit and migration rehearsal. No change to hosted commands or existing authentication.

## 8. Implementation tasks

B validates the fixture. C extracts settled evidence and demonstrates retry behavior. D and E select tasks from observations and test recovery. G projects public stages with H and I reviewing readability. J records reproducible comparisons. K tests permission separation. L independently reproduces effects. Human actions and topology changes each require separate version review.

## 9. Integration and verification

Run `python3 validation/test_generation_contribution.py` for positive and negative examples. Supply a JSON path to check an isolated exported record. Then run repository checks. Independently compare original requests, actor bindings, both events, post-state, receipt replay and resource balance. Keep unavailable evidence marked NOT_COMPUTABLE.

## 10. Operational qualification

Require sustained 72-hour unattended operation, controlled failure recovery, real device and browser evidence, independent review and signed-off migration rehearsal. Compare accounts, permissions, memories, commitments, historical records, institutions and spatial links before and after restore. Preserve the source intact. Stop isolated writers on divergence and replay the prior verified checkpoint and tail under the original version. Any unresolved effect or identity mismatch blocks promotion. No production deployment or rollback is authorized here.

The [offline upgrade profile](offline-upgrade.md) defines the isolated Adaptive to Shared rehearsal, evidence requirements and rollback boundary.

The [Civic access profile](handover.md#civic-access-v1) tests spare power allocation after resident demand is protected.

The [relay service experiment](relay.md) separates explicit initial condition, paid commissioning and repeated maintenance under pressure.
