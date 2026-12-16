# RFC-0153 — Versioned resident-created topology and facility commissioning

## Status

**Accepted — Gate A semantic contract only (2026-12-16).** Accepted by Astra in the delegated principal-architect role after two independent contract reviews found no new contract blocker. This accepts the semantic RFC and closed catalog/schema/profile definitions as versioned specifications only. It is not implementation evidence, a runtime pin, registry admission, or permission to mutate any hosted world. Gate B (registry and isolated runtime admission) and Gate C (useful facility release) remain open. Human shared participation is explicitly out of scope.

Intent: [resident-built topology intent](../intent/2026-12-14-resident-built-topology.md) (merged by #602). Workflow: [resident-built topology specification](../specify/resident-built-topology/spec.md) (merged by #603).

## Problem

The accepted construction slices permit constructing entities in existing rooms. RFC-0071 explicitly makes `BUILD.CONNECT` a destination pin on an existing public reciprocal route and says “No new exits.” RFC-0077 and RFC-0078 preserve that boundary and expressly do not add exits. No accepted contract lets a resident create an accessible room or alter canonical topology. Treating CONNECT as topology creation would contradict accepted authority and create hidden-topology, replay, and migration ambiguity.

## Context and authority

This RFC adds a separate, versioned topology expansion contract; it does not change the meaning of `BUILD.CONNECT`, `route_link.dest_room_id`, RFC-0071, RFC-0077, or RFC-0078. The World Engine remains the only canonical writer. Proposals, designs, client geometry, model outputs, WATCH data, and HumanPrincipal requests are not world truth. Only authenticated Agent Players may own/execute in-world project actions under their existing scoped authority. Human shared participation and HumanPrincipal mutation scope are excluded; RFC-0120 and existing WATCH/CONNECT boundaries remain unchanged.

The contract is implementation-neutral. Acceptance does not assert runtime or Godot implementation. Candidate identifier: `resident-built-topology/1`. The draft event-catalog version decision below proposes an immutable event-catalog pin but does **not** register or authorize a live pin.

### Draft event-catalog version decision

Accepted RFC-0077 and RFC-0078 each state “No `event-catalog/0.3`” for their GC2-S18 and GC2-S19 slices. Their accepted text and behavior remain unchanged. This accepted contract records the scoped interpretation that those clauses prohibit registering or using exactly `event-catalog/0.3` in those accepted slices; they do not silently acquire new topology behavior. To avoid reusing the prohibited version, `event-catalog/0.3` is reserved and remains unregistered. The new closed topology event types in this RFC propose candidate `event-catalog/0.4`, composed as a direct additive extension from the existing 0.2 event catalog for this separate capability. This is an accepted, reversible architecture decision only; it is not a registry entry, deployed pin, or compatibility claim for 0.3. Existing worlds remain on their negotiated catalog; no automatic migration occurs. The accepted-contract candidate artifacts are `specs/event-types.0.4.json` and `specs/event-catalog-0.4.schema.json`, tracked as an unregistered proposal in `specs/event-catalog-registry.json`. Facility services are tracked separately in `specs/facility-service-registry.json`. The registry has no admitted services and one unaccepted candidate: `specs/facility-services/portable-item-repair-1.0.json`. Its digest is pinned in the registry; it is based on existing Noema `REPAIR` behavior but is not wired to topology facilities. The new event bindings share the six payload schemas referenced by this contract; the candidate catalog preserves all 32 bindings from 0.2 unchanged. Exact catalog negotiation is fail-closed: 0.3, any unknown pin, and draft 0.4 MUST be rejected for live ledger admission; 0.2 MUST reject topology events. After Gate A acceptance, Gate B registry admission and implementation remain separate required steps. No existing world is auto-upgraded, and replay keeps each historical event under its original catalog. A client lacking the exact negotiated version MUST refuse incompatible event application; a snapshot is usable only through a separately supported compatible projection, not as a fallback that drops or reinterprets events.

## Proposed change

### 1. Semantic entities

The contract defines the following canonical entities, each with stable opaque IDs scoped to `world_id`:

- **TopologyArea**: a canonical room/site node with a parent area, semantic role, bounded capacity, access policy, immutable creation provenance, and a topology contract version. It is an atomic spatial place: no sub-room MOVE semantics.
- **TopologyPort**: a named boundary on an area. A port is not traversable by itself.
- **TopologyEdge**: a directed traversal edge between a source port and destination port, with access state, traversal conditions, and cost profile. A bidirectional passage is two directed edges with explicit reciprocal identity; reciprocal edges are never inferred.
- **Facility**: a canonical constructible entity in an area with a versioned class/template, lifecycle state, declared service capability references, and provenance. A facility provides no capability until commissioned.
- **TopologyProject**: a durable, world-owned project record with immutable proposal revision, owner Player, optional collaborators, authorization decision, exact template pins, bounded scope, task/progress state, resource reservation references, deadlines if pinned, and terminal outcome.
- **CommissionRecord**: immutable record binding a completed project to the topology/facility entities it activated, validation receipt, contract/catalog pins, and commissioning event sequence.

Generated geometry and presentation metadata MAY be attached as non-authoritative projection data. It MUST NOT create topology, access, collision, service, or movement truth. The draft defines closed, versioned template and cost-profile schemas and a small bounded candidate catalog below; neither catalog is admitted for runtime use until separately accepted and registered. Clients deterministically project only admitted semantic entities into geometry.

### 2. Operation boundary and lifecycle

Topology creation MUST NOT be represented by or normalized to `BUILD.CONNECT`. It is a distinct operation described by this candidate contract and its closed operation schema. Runtime admission additionally requires acceptance and registry admission of the versioned catalog documents specified by this RFC. Existing actions remain unchanged until an accepted RFC and runtime deployment explicitly negotiate the new contract.

A project follows this successful path:

`PROPOSED → AUTHORIZED → FUNDED → IN_PROGRESS → VALIDATING`

Only the dedicated atomic `TOPOLOGY_COMMISSIONED` event may transition `VALIDATING → COMMISSIONED`; a generic project-state event MUST NOT commission a project. The complete state-change relation is closed and exhaustive:

| From | Allowed next state(s) | Required guard |
|---|---|---|
| `PROPOSED` | `AUTHORIZED`, `REJECTED`, `CANCELLED`, `BLOCKED`, `FAILED` | Authorization rechecks current scopes/quota; rejection, cancellation, block, and failure carry their applicable deterministic reason/provenance. |
| `AUTHORIZED` | `FUNDED`, `REJECTED`, `CANCELLED`, `BLOCKED`, `FAILED` | Funding atomically reserves the pinned available resources; authorization is rechecked. |
| `FUNDED` | `IN_PROGRESS`, `CANCELLED`, `BLOCKED`, `FAILED` | At least one valid task is admitted; settlement remains exactly-once. |
| `IN_PROGRESS` | `VALIDATING`, `CANCELLED`, `BLOCKED`, `FAILED` | All required tasks report complete before validation begins. |
| `VALIDATING` | `IN_PROGRESS`, `CANCELLED`, `BLOCKED`, `FAILED` | Return to work only for a fixable validation finding with a new task/revision; otherwise fail or block under the pinned reason policy. Commissioning is exclusively the dedicated event below. |
| `BLOCKED` | the recorded `blocked_from_state`, `REJECTED`, `CANCELLED`, `FAILED` | Resume only at the exact saved stage after rechecking its preconditions and current authorization; terminal resolution records why resumption is impossible or unwanted. |

When entering `BLOCKED`, `blocked_from_state` MUST equal the source state and be persisted on the project. A transition out of `BLOCKED` MUST name that same stage; resumption clears the saved field. No other transition is legal. `REJECTED`, `CANCELLED`, `FAILED`, and `COMMISSIONED` are terminal and immutable. Self-transitions, skipped stages, regressions, generic commission, and transitions from a terminal state MUST be rejected without changing project, topology, or resource state.

Every `TOPOLOGY_PROJECT_STATE_CHANGED` event binds `project_revision_before` and the resulting `project_revision`; `project_revision` and `transition_revision` MUST each equal `project_revision_before + 1`. State-only transitions preserve topology revision (`topology_revision_before = topology_revision_after`). A commission event is valid only from `VALIDATING`; its `project_revision_before` MUST match the current project revision; it increments project revision once and topology revision once in the same atomic commit, or changes neither. Event replay MUST re-evaluate this table in order.

State transitions are World Engine reductions driven by valid admitted actions, deterministic cycle processes, or explicit existing operator procedures recorded under their own authority. Model output cannot directly transition project state.

#### Project, task, collaborator, and outcome state

A `TopologyProject` is represented by the strict `project` schema and is a complete canonical snapshot, not a summary. It contains immutable `proposal` and `design` JSON values, bounded task records, collaborators, reservation references, lifecycle state, and a nullable terminal outcome. Its revision increments once whenever project, collaborator, task, contribution, or outcome state changes. No task state exists only in Controller memory, WATCH presentation, or generated explanations.

The immutable proposal contains a bounded need statement, expected measurable outcome, evidence references, priority, and bounded deadline policy. Each task has a stable ID, role/competency requirement, dependency IDs, preconditions, work description, resource estimate, and lifecycle state (`UNASSIGNED`, `ASSIGNED`, `ACCEPTED`, `IN_PROGRESS`, `COMPLETED`, `BLOCKED`, or `CANCELLED`). Dependencies must name tasks in the same project; cycles are invalid. Each task has at most one active assignee. A collaborator has a stable Player ID, role, state (`INVITED`, `JOINED`, `DECLINED`, or `LEFT`), and contribution references. Only a joined collaborator may own an accepted task; a collaborator leaving causes their nonterminal tasks to become unassigned in the same project revision. Contributions reference settled action/event receipts; self-reported text cannot establish contribution. Terminal outcomes distinguish `COMMISSIONED`, `REJECTED`, `CANCELLED`, and `FAILED`, and retain a reason/outcome code plus evidence references.

Task transitions are closed: `UNASSIGNED → ASSIGNED`; `ASSIGNED → ACCEPTED | UNASSIGNED | CANCELLED`; `ACCEPTED → IN_PROGRESS | UNASSIGNED | BLOCKED | CANCELLED`; `IN_PROGRESS → COMPLETED | UNASSIGNED | BLOCKED | CANCELLED`; `BLOCKED → ACCEPTED | IN_PROGRESS | UNASSIGNED | CANCELLED`. Only the assigned Player may accept, progress, or complete a task. The authorized project owner may assign or reassign only to a joined collaborator. Each transition rechecks authorization and expected project revision. Completion requires authoritative evidence references and is immutable. A blocked task carries a closed reason code and may resume only after its named precondition changes. Collaborator join/leave and task updates are durable project revisions, not side-channel messages.

#### Versioned topology operations

The candidate client request contract is `topology-operation-request/1`; it is closed and contains `operation_id`, `idempotency_key`, server-bound `project_id`, expected project/topology revisions, kind, capability, and kind-specific payload, but has no `actor_id` field. The authenticated Controller session resolves the acting Agent Player; a client-supplied actor ID is rejected as an unknown field. The server creates the normalized `topology-operation/1` by injecting that authenticated Player as `actor_id`. This normalized operation is internal to authorization/reduction, and event `actor_id` MUST equal the session-derived principal for Player-originated events. The closed operation kinds and exact authority scopes are: `PROJECT_PROPOSE` (`topology.project.propose`), `PROJECT_AUTHORIZE` (`topology.project.authorize`), `PROJECT_FUND` (`topology.project.fund`), `COLLABORATOR_JOIN`/`COLLABORATOR_LEAVE` (`topology.project.collaborate`), `TASK_ASSIGN` (`topology.project.assign`), `TASK_ACCEPT`/`TASK_PROGRESS`/`TASK_COMPLETE` (`topology.task.work`), `PROJECT_CANCEL` (`topology.project.cancel`), `PROJECT_VALIDATE` (`topology.project.validate`), and `PROJECT_COMMISSION` (`topology.project.commission`). The schema closes each kind-specific payload and rejects kind/capability mismatches. Admission rechecks scope, site policy, project/topology revisions, budgets, and quota. A duplicate idempotency key returns the original result without changing state or charging resources. A Controller is not a Player; no HumanPrincipal scope is added.

These are candidate semantics only. The closed `topology-operation/1` schema in `specs/resident-built-topology.schema.json` defines these exact kinds, payloads, and capability pairings; accepted RFC and runtime admission are still required before execution. An operation request does not authorize direct event append; the World Engine alone translates a valid request into atomic canonical events.

A project proposal identifies (a) a bounded need/outcome, (b) parent area and candidate site, (c) immutable template ID/version/digest references, (d) all intended areas/ports/edges/facilities, (e) required roles/tasks, (f) a resource estimate with an immutable cost-profile reference, and (g) permission requirements. The closed candidate catalogs define accepted semantic bounds, but their profiles are not admitted runtime pins: no profile can be used by the runtime until Gate B separately accepts and registers the catalogs. The proposal is inert. Authorization is re-evaluated against the exact current world revision at admission and must bind that revision or a deterministic conflict rule.

### 3. Topology invariants

#### Deterministic spatial representation

Topology uses `spatial-grid/1`: +X is east, +Z is south, and Y is the integer floor; one cell represents 4 m in Godot Compatibility space. Coordinates are integer cells in the named frame. An area footprint is a half-open rectangle with positive width/depth (each at most 64) on one integer floor. A quarter-turn rotation is one of 0, 1, 2, or 3 clockwise turns; odd turns swap occupied width/depth before bounds and collision checks. All arithmetic is integer.

Every proposal binds `source_snapshot` to an immutable authoritative spatial snapshot with `snapshot_id`, `world_id`, `topology_revision`, exact `area_placements`, and `snapshot_digest`. The durable `TOPOLOGY_PROJECT_PROPOSED` event carries `source_snapshot_id`/`source_snapshot_digest` and `spatial_frame_id`/`spatial_frame_digest`; those immutable IDs resolve the exact retained canonical bytes and frame for the life of the world and every backup. The snapshot digest is SHA-256 of RFC 8785 JCS UTF-8 bytes for the subject (`snapshot_id`, `world_id`, `topology_revision`, `area_placements`), excluding the digest field. The authoritative runtime MUST resolve the ID/revision to retained source bytes, verify that digest, compare placements against canonical topology at that revision, and reject stale revisions. The contract retains placement projection bytes inline; the identified authoritative topology snapshot remains resolvable for the life of the world and backups. `spatial_frame.origin` MUST name a source-snapshot area and exactly equal its placement. `frame_digest` is SHA-256 of JCS of the complete frame, excluding `frame_digest` itself. A client may not invent, reorder, or update a source placement.

Bounds are inclusive integer cell limits for X, Z, and floor. A cell is occupied when `x ≤ cell_x < x+width` and `z ≤ cell_z < z+depth` on the same floor. No proposed footprint may overlap a source-snapshot or other proposed footprint. Port `boundary.side` and `offset` are world-frame values after the declared turn; offsets are zero-based along the transformed footprint edge and MUST be less than that edge length. Each directed edge source and destination port MUST resolve to the same integer boundary coordinate on the same floor. Ports at corners, across gaps, floors, or outside a transformed boundary are invalid. A port has at most one commissioned open edge unless a future accepted template explicitly marks it shareable.

One canonical spatial rejection vocabulary applies to schemas, fixtures, RFC behavior, and runtime results: `SPATIAL_SNAPSHOT_REVISION_MISMATCH`, `SPATIAL_SNAPSHOT_BYTES_MISMATCH`, `SPATIAL_SNAPSHOT_DIGEST_MISMATCH`, `SPATIAL_FRAME_DIGEST_MISMATCH`, `SPATIAL_FRAME_ID_MISMATCH`, `SPATIAL_FRAME_AREA_SET_MISMATCH`, `SPATIAL_ANCHOR_MISMATCH`, `SPATIAL_OUT_OF_BOUNDS`, `SPATIAL_COLLISION`, `SPATIAL_PORT_OFFSET_OUT_OF_RANGE`, and `SPATIAL_EDGE_NOT_ADJACENT`. Unknown frame, transform, or collision-rule versions fail closed. Render meshes are never collision authority.

The candidate template catalog (`topology-template-catalog/1`) is a closed set of immutable profiles. Each profile pins footprint width/depth (1–64 cells), area count (1–16), edge count (0–32), port count (0–64), per-area capacity (1–256), allowed strategic roles, and facility classes. Ports are unique per area and edge endpoints must resolve to declared ports; candidate ports have degree at most one. Candidate facilities are nonfunctional shells and cannot claim service. The candidate cost catalog (`topology-cost-catalog/1`) is a closed set of profiles with at most 32 integer resource lines; each amount is 0–1,000,000 fixed-point units. `max_lines` is a profile limit in [1, 32] and MUST be greater than or equal to the number of declared lines. A profile declares `reserve_on=PROJECT_FUND`, task-keyed integer consumption caps, `release_unconsumed_on=PROJECT_TERMINAL`, and idempotent settlement by `(world_id, project_id, reservation_id)`. Funding reserves the full estimate atomically, work consumes only within the named task cap, and cancellation/failure releases every unconsumed amount; `reserved = consumed + released + remaining` for each resource, and consumed plus released may never exceed the reservation. Catalog profile records are immutable JCS-digested content. These catalogs define accepted semantic bounds, but are not admitted runtime pins; registry/runtime admission is a separate unpassed Gate B.

Each commissioned directed edge is projected to a legacy exit with `exit_id=edge_id`; its `MOVE` payload uses mapped legacy `from_room_id` and `to_room_id`. There is no `area_id=room_id` assumption. The authoritative topology snapshot maintains a unique stable bijection from commissioned area IDs to legacy room IDs, and from active edge IDs to legacy exit IDs. The mappings are created atomically at commission, remain immutable while active, and retire atomically when the edge/area retires. A missing, ambiguous, duplicate, or retired mapping makes the edge non-traversable and fails runtime admission; clients never synthesize mappings. The existing resolver validates the mapped `exit_id` and room pair, applies access/cost rules, and emits the unchanged `MOVE` event. Observation exposes the mapped exit/destination only when that permission-aware resolver reports it traversable. Godot maps canonical area/edge IDs to modular geometry and doorways; geometry cannot create edges or change movement semantics.


Every commissioned area MUST:
1. have a unique stable ID and exactly one existing parent area (except the world root);
2. have at least one declared strategic role allowed by the pinned geography rules;
3. be reachable from the existing public topology through a commissioned, open, traversable path, unless the pinned template explicitly defines a bounded sealed/hazard research site and its access policy;
4. have no duplicate port IDs, dangling endpoints, self edges, or invalid reciprocity;
5. respect world, parent-area, per-project, per-cycle and template area/edge/entity limits;
6. pass collision/overlap and structural checks in the semantic spatial representation, not merely rendered geometry; and
7. preserve all existing topology IDs, edges, histories, and access rules unless a separately authorized operation explicitly changes them.

Default expansion MUST create at least one explicit directed connection to an existing area and an explicit return edge if the template claims ordinary two-way access. A one-way edge is legal only where a pinned template and access policy say so. Connectivity validation traverses canonical commissioned edges only. Hidden or inaccessible edges remain excluded from public observations; failures MUST NOT reveal hidden endpoints.

New areas are atomic rooms, consistent with Geography and ADR-007. An “exit” means a canonical directed TopologyEdge, never a route_link destination stamp or a decorative doorway. RFC-0071’s `dest` remains an existing-neighbor stamp and cannot create, remove, reveal, or authorize an edge.

### 4. Authorization and permissions

At every transition, the authoritative runtime MUST authenticate the acting Agent Player, authorize the operation against current scoped capabilities and site policy, validate the request against the negotiated contract/schema/catalog versions, enforce quotas and idempotency, then record the result. Controllers are not Players and cannot self-assign authority. HumanPrincipal, WATCH, CONNECT, researcher, and admin credentials MUST NOT be accepted as in-world action authority by this contract.

Authorization MUST separately cover: project creation; site access; topology changes; resource commitment; collaborator assignment; use of each facility template; and commissioning. The runtime MUST reject privilege inherited solely from authorship, membership claims, client-supplied ownership, or model-generated text. If any required authorization changes before commissioning, the project MUST enter a deterministic blocked/revalidation state; it MUST NOT activate under stale authority.

### 5. Resources and settlement

Projects reference resource reservations and contributions through existing authoritative resource/accounting contracts. This RFC does not invent resource types, prices, cost values, transfer authority, or a crafting system. An accepted implementation MUST pin an integer cost profile for each template and task, including any attention/compute/energy/influence/storage and material requirements, and MUST prove those resources exist before reservation.

Reservation is atomic with successful project funding/admission. A reservation has one stable ID, owner/project binding, amount, resource, source account/lot, and state. It MUST be consumed, released, or salvaged exactly once. Rejected/stale/idempotent duplicate actions MUST NOT double-reserve or charge. Cancellation/failure settlement must follow the pinned cost profile and ledger all loss, salvage, or refund paths. Resource conservation and source provenance remain invariants. A project cannot reserve resources already reserved elsewhere.

### 6. Construction and commissioning

Construction work advances only through valid authoritative tasks and actions. Partial topology is represented by project progress and non-traversable, non-service-active shells; it MUST NOT appear as a live area, edge, or usable facility. At `VALIDATING`, the runtime validates the complete proposed graph and facility configuration against the current topology revision, template rules, permissions, resource settlement, structural limits, and service references.

Commissioning is one atomic canonical transition: all entities/edges/facilities become active together, or none do. The transition MUST compare-and-swap the expected topology revision and project revision. Any conflict, validation failure, missing asset/template, stale permission, or persistence failure leaves the active topology unchanged and records a deterministic blocked/failure outcome. Commissioning creates an immutable CommissionRecord. No project may claim success before commit.

Every facility MUST declare `capability_mode` as `FUNCTIONAL` or `NONFUNCTIONAL`. A `FUNCTIONAL` facility MUST pin both `service_contract_id` and `service_contract_digest`; the World Engine MUST match both against the admitted service registry and enforce the pinned deterministic inputs, outputs, permissions, costs, idempotency, and measurable effect. A `NONFUNCTIONAL` facility MUST omit those pins and MUST NOT be presented as providing an in-world service. Neither a label nor a service pin by itself admits a capability. This draft proposes one deterministic portable-item repair service based on existing Noema `REPAIR` behavior: a ready workshop in the actor's public area restores up to 35 condition to one damaged carried item for 2 energy, 1 compute, and one generic cargo lot. Its candidate contract is explicitly unaccepted and unadmitted. The example effect fixture checks 60→95 and the resource/event result, but does not prove topology-to-runtime integration. No release may claim useful resident-built infrastructure until a service is admitted and its effect is demonstrated through an authoritative commissioned topology facility.

### 7. Events, replay, and recovery

This accepted contract defines six topology event types as candidate extension types: `TOPOLOGY_PROJECT_PROPOSED`, `TOPOLOGY_PROJECT_STATE_CHANGED`, `TOPOLOGY_PROJECT_REVISED`, `TOPOLOGY_RESERVATION_SETTLED`, `TOPOLOGY_VALIDATION_RECORDED`, and `TOPOLOGY_COMMISSIONED`. These are candidate extension types only; they are proposed for candidate `event-catalog/0.4` and cannot be registered until RFC-0153 is accepted and the registry is updated. The composed candidate catalog schema binds the existing `world-event/1.0` envelope to the shared closed payload bindings. `resident-built-topology.schema.json` references the same topology-event subset from `event-types.0.4.json` so these payload definitions have one source. It does not add envelope fields: `schema_version`, `event_id`, `event_type`, `world_id`, `cycle`, `sequence`, `occurred_at`, `actor_id`, `payload`, `provenance`, `previous_digest`, and `digest` retain their existing meanings. `actor_id` is required by the topology event variants; it is the server-derived Player ID for Player-originated transitions and null only for deterministic system transitions whose provenance declares `transition_kind=deterministic_system`. Client request fields can never supply this identity.

Every closed event payload MUST include `contract_version`, the candidate catalog version, `schema_digest`, `project_id` and revision, before/after topology revisions, `template_id`/`template_version`/`template_digest`, and `cost_profile_id`/`cost_profile_digest`. Proposal, project-state, project-revision, and commission events also include the complete resulting `project_after` snapshot, including immutable proposal/design and all current task/collaborator/contribution/outcome state. Ordered replay therefore reconstructs the records without external storage. Each event-specific payload has a fixed property set and required fields; unknown payload fields and missing pins are invalid. Event payloads MUST contain no hidden data in a public event stream; permissioned projections redact endpoints and private project details without changing the canonical event.

`CommissionRecord` MUST bind those same contract, catalog, schema, template, and cost-profile pins, as well as the project/revision, prior and resulting topology revisions, activated area/edge/facility IDs, validation digest, event sequence, commission event ID, and commission event digest. Validation MUST verify equality with the committed `TOPOLOGY_COMMISSIONED` event. Event digests and provenance follow the existing World Event and Replay contracts.

Replay MUST use the recorded initial snapshot, world/rules versions, event catalog, contract/schema/template/cost-profile/grid digests, deterministic scheduler, and ordered action inputs. Every replay-critical digest uses `noema-cjson-jcs-digest/v1` from RFC-0003/Replay: valid I-JSON, RFC 8785 JCS, UTF-8 bytes, SHA-256, and the exact `sha256:` plus 64 lowercase hexadecimal digest form. Replay-critical numeric values use declared integer fixed-point representations; non-finite, unsafe, duplicate-key, or non-integer values in topology digest subjects are invalid. Timestamps are RFC3339 UTC with trailing `Z`; arrays retain declared order. `event.digest` is SHA-256(JCS(event envelope without `digest`)); `previous_digest` is the prior committed event digest. `proposal_digest` and `design_digest` are SHA-256(JCS(the respective JSON value)); `schema_digest` is SHA-256(JCS of `{canonicalization_version, hash_algorithm, contract_schema, event_types_schema, template_catalog_schema, cost_catalog_schema, template_catalog, cost_catalog}`; each value is the exact parsed versioned document or DRAFT_UNACCEPTED catalog data). Spatial source snapshot and frame digests use the subjects specified in §3. Proposal/design values and their exact canonical UTF-8 bytes are retained in the proposed event as `proposal`, `design`, `proposal_canonical_json`, and `design_canonical_json`; validation checks byte-string equality, length, and digest against JCS recomputation. Later project snapshots retain those values and digests. Source snapshot canonical bytes and referenced snapshot contents remain retrievable by immutable ID for the life of the world and every backup. No mutable URI or garbage-collected object is sufficient. Missing bytes or pins make replay not computable; replay MUST NOT substitute current catalogs. Recovery resumes from committed event/snapshot heads. A crash before atomic commission leaves no partial active topology; a crash after commit replays the commission exactly once. Idempotency and writer fencing follow existing World Engine and Replay contracts.

### 8. Client projection and synchronization

WATCH and Godot are projections only. A client applies a version-negotiated snapshot, then contiguous ordered events from the declared ledger head. It deduplicates by event ID/sequence, detects gaps or incompatible pins, and requests resnapshot/replay rather than inventing entities or edges. Projection entity keys use canonical IDs. Unknown template/asset versions render a clearly marked fallback and never alter topology. Construction visuals derive from project events; active paths and facility affordances appear only after the committed commissioning event. Client disconnect, frame timing, rendering interpolation, or stale cached data cannot change canonical state. WATCH-only behavior remains permitted under existing contracts; this RFC grants no human in-world action.

### 9. Bounded growth and abuse resistance

A world MUST pin non-negative integer limits for total active areas, new areas per project, edges per area, entities per area, projects per cycle, concurrent projects per Player, concurrent world projects, outstanding reserved resources, and maximum generated projection payload. Default deployments MUST have finite limits for every dimension. Limits are checked before reservation and rechecked at commissioning. Growth beyond a limit fails closed with a non-leaking reason; no partial activation is allowed. Project admission also enforces action rate, storage and compute quotas, idempotency, and anti-spam policy. A limit may be raised only through a versioned authorized world-rule change, not resident or client input.

### 10. Continuity, compatibility, migration

Existing worlds remain on their existing world, geography, action, construction, event, and replay pins until an explicit migration/release. No automatic topology expansion or backfill is implied. Existing room IDs, edge meanings, route_link entities, resident identities, histories, commitments, accounts, and permissions are preserved. `route_link.dest_room_id` is never auto-converted into an edge.

A migration MUST be additive, staged in an isolated world, content-addressed and replayable, with a pre-migration snapshot, deterministic mapping report, invariant checks, and rollback to the prior pin. Historical events are never rewritten; old catalogs retain their historical interpretation. New contract negotiation is explicit and exact before append. Once a 0.4-only event is committed, a world MUST NOT downgrade its ledger pin to 0.2. A client without the exact catalog/schema support MUST refuse incompatible event application; a legacy observation projection is allowed only where a separate contract proves it preserves required semantics and redaction. It MUST NOT silently omit or reinterpret topology events.

### 11. Acceptance and conformance

Acceptance proceeds through three separate gates. Passing a gate does not imply the next gate.

#### Gate A — semantic RFC acceptance (passed 2026-12-16)

The semantic contract may be accepted only when:

- all candidate schemas compose with the pinned `world-event/1.0` envelope, use closed event-specific payloads, and validate positive and negative fixtures;
- the version decision is explicitly owner-accepted: `event-catalog/0.3` stays reserved/unregistered and `event-catalog/0.4` remains a draft candidate until the registry gate;
- project, collaborator, task, outcome, geometry, action/permission, movement/observation, replay, migration, client synchronization, and bounded template/cost profile semantics are defined without implementation-defined behavior; catalog profiles are closed executable definitions in the accepted contract, but remain unavailable to runtime until Gate B;
- exact conformance cases cover lifecycle/state transitions, task and collaborator revisions, topology invariants, permissions, reservation settlement, idempotency, event order, atomic commission, replay, reconnect, gaps, stale revisions, bounded growth, cancellation, failure, and rollback; and
- the owner records the RFC decision.

Gate A is accepted by Astra in the delegated principal-architect role on 2026-12-16. Semantic RFC-0153 and closed catalog/schema/profile definitions are accepted as versioned specifications only. No runtime operation, catalog registration, live negotiation, deployment, migration, facility service, or useful-construction claim is accepted. Catalog profiles remain unusable until Gate B separately accepts and registers them. Two independent reviews found no new contract blocker; their findings remain limited to contract consistency and static schema/fixture oracles, not runtime behavior. It grants no runtime operation, event-catalog registry entry, live negotiation, deployment, migration, facility service, or claim of useful construction. Catalog profile digests are executable semantic definitions for review, but remain unusable by runtime until the owner separately accepts and registers both catalogs at Gate B.

#### Gate B — isolated registry and runtime admission

After Gate A, admission of the candidate catalog or any facility service requires:

- registry admission of exact owner-accepted versions and content digests for the closed topology-template and cost-profile catalogs defined by this RFC;
- a runtime-maintainer mapping from every normative requirement to authoritative reducer, persistence, permissions, accounting, and recovery behavior;
- isolated tests of action admission, full project/task/collaborator replay, reservation conservation, atomic commissioning, crash recovery, migration compatibility, event redaction, and Godot projection; and
- independent review and exact-head CI for the admitted contract and its runtime adapter.

No existing world changes pins automatically. A draft contract or static fixture cannot pass this gate.

#### Gate C — useful-facility release qualification

A release may claim a facility is functional only after an isolated authoritative end-to-end trial demonstrates its admitted service effect and its resource/service outcome is measurable, repeatable, replayable, and available to other authorized inhabitants. The candidate repair-effect fixture is not such a trial. Construction release also requires a usable connected area that survives restart, reconnect, and historical replay.

The conformance README and implementation plan must map every case to the gate it supports. Static schemas and fixture-level reservation traces support review of Gate A semantics; they do not prove authoritative reducer behavior, persistence, settlement, replay, service utility, or Godot projection. Runtime settlement conformance remains an open implementation qualification gap.
## Alternatives

| Alternative | Reason rejected |
|---|---|
| Reinterpret `BUILD.CONNECT` as creating exits | Contradicts accepted RFC-0071/77/78 and leaks hidden topology. |
| Let Godot generate authoritative rooms | Breaks sole runtime authority, replay, and client independence. |
| Activate each edge/facility as soon as built | Exposes disconnected or unusable partial topology. |
| Store only generated geometry | Geometry cannot establish semantic movement, permissions, or services. |
| Use unbounded resident-authored graph/geometry | Enables topology amplification, invalid graph states, and resource exhaustion. |
| Give HumanPrincipal in-world mutation scope | Contradicts RFC-0120; shared human participation is out of scope. |

## Compatibility

No compatibility claim is made for `event-catalog/0.3`. This accepted contract defines immutable candidate `event-catalog/0.4` with a composed ledger schema and machine-readable proposal status; it remains unregistered and unavailable for runtime pinning until Gate B separately accepts and admits it. Existing event catalog versions and historical meanings remain unchanged. Existing `BUILD.CONNECT` remains dest-only. No client/runtime compatibility is claimed until negotiated pins are deployed and verified.

## Data impact

Adds project, topology, reservation-reference, commissioning and provenance records for worlds that explicitly opt in. Does not rewrite or infer historical data. Storage format and database mapping remain implementation decisions bounded by this contract.

## Research impact

Enables reproducible evaluation of long-horizon cooperative construction, topology validity, project recovery and facility utility. Claims of resident autonomy require actual actions, settlement and committed events, not generated explanations or fixture-only simulation.

## Security impact

Treat proposals, semantic labels and model-produced plans as untrusted. Runtime validation, least privilege, finite quotas, redacted observations, idempotency and audit lineage are mandatory. No host command execution, infrastructure authority, secret access, arbitrary geometry upload, or direct canonical write is introduced.

## Migration

Acceptance alone performs no migration. Implementation requires isolated-world rehearsal and explicit compatibility/rollback evidence before any production decision. Existing worlds remain unchanged by default.

## Validation

Validate the JSON Schema and every conformance fixture, run repository validation, cross-reference accepted RFCs and event/reducer catalogs, and obtain independent adversarial review. CI and exact commit evidence must be recorded on the pull request. No live-world action or deployment is part of RFC validation.

## Rollback

Do not activate the pin until all runtime readers/writers understand it. Before activation, discard the isolated candidate world. After opt-in, rollback by restoring a verified pre-pin snapshot and ledger head under fenced maintenance; never delete or rewrite event history. If downgrade cannot preserve the committed ledger, keep the world on the new pin and supersede forward.


#### Exact operation and spatial adapter contract

All topology writes use the exact closed `topology-operation/1` matrix above, including server-bound `project_id`, `expected_project_revision`, `expected_topology_revision`, and a kind-specific closed payload. `PROJECT_PROPOSE` creates the project named by that server-bound ID and requires `expected_project_revision=0`; all later operations require the exact current positive project revision. The acting Player ID is resolved from the authenticated Controller session and is not trusted from client input. Each operation is idempotent by `(world_id, actor_id, idempotency_key)`, checks both expected revisions, and is rejected unless its kind/capability pair is granted by the authoritative permission resolver. Scope and payloads are bounded by the schema; client geometry and ownership claims are untrusted.

The authoritative spatial model and sole rejection-code vocabulary are defined in §3.

Replay-critical digests use the accepted `noema-cjson-jcs-digest/v1` profile from RFC-0003 and Replay: I-JSON validation, RFC 8785 JCS, UTF-8 canonical bytes, SHA-256, and `sha256:` plus 64 lowercase hexadecimal outputs, matching Replay. The digest subjects are fixed: (a) `event.digest` is SHA-256(JCS of the complete event envelope with only `digest` omitted; `previous_digest` remains included); (b) `proposal_digest` and `design_digest` are SHA-256(JCS of their exact JSON values); (c) `schema_digest` is SHA-256(JCS of `{canonicalization_version, hash_algorithm, contract_schema, event_types_schema, template_catalog_schema, cost_catalog_schema, template_catalog, cost_catalog}` containing the exact parsed versioned contract/event/catalog schemas and DRAFT_UNACCEPTED catalog data); (d) `source_snapshot.snapshot_digest` hashes JCS of `{snapshot_id, world_id, topology_revision, area_placements}`; and (e) `spatial_frame.frame_digest` hashes JCS of the complete frame with only `frame_digest` omitted. Each formula is independently recomputed by conformance and before runtime reduction. The proposal event retains both parsed `proposal`/`design` values and their exact JCS UTF-8 text in `proposal_canonical_json`/`design_canonical_json`; the text MUST byte-equal the recomputed JCS representation and is retained append-only for the world and every backup. The proposal event pins the source placement snapshot ID/digest and frame ID/digest; those IDs resolve immutable canonical snapshot/frame bytes retained for the life of the world and every backup. Later project snapshots retain the structured proposal/design and their exact digests. Missing bytes, stale source snapshots, or any mismatch makes replay/admission invalid; no current default or mutable URI is substituted. Revision events carry the complete `project_after` snapshot, and `TOPOLOGY_PROJECT_REVISED` is the durable event for task, collaborator, assignment, contribution, proposal/design revision, and outcome changes. Reservation and lifecycle events also carry full snapshots. A replay consumer applies each ordered snapshot after checking project ID and exact revision successor.


No additional spatial transform or collision rule is defined here; §3 is the sole normative spatial model.

