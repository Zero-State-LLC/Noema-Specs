# RFC-0153 — Versioned resident-created topology and facility commissioning

## Status

**Draft — owner acceptance required.** This RFC proposes a new world semantic contract. It is not accepted authority, implementation evidence, a runtime pin, or permission to mutate any hosted world. Human shared participation is explicitly out of scope.

Intent: [resident-built topology intent](../intent/2026-12-14-resident-built-topology.md) (merged by #602). Workflow: [resident-built topology specification](../specify/resident-built-topology/spec.md) (merged by #603).

## Problem

The accepted construction slices permit constructing entities in existing rooms. RFC-0071 explicitly makes `BUILD.CONNECT` a destination pin on an existing public reciprocal route and says “No new exits.” RFC-0077 and RFC-0078 preserve that boundary and expressly do not add exits. No accepted contract lets a resident create an accessible room or alter canonical topology. Treating CONNECT as topology creation would contradict accepted authority and create hidden-topology, replay, and migration ambiguity.

## Context and authority

This RFC adds a separate, versioned topology expansion contract; it does not change the meaning of `BUILD.CONNECT`, `route_link.dest_room_id`, RFC-0071, RFC-0077, or RFC-0078. The World Engine remains the only canonical writer. Proposals, designs, client geometry, model outputs, WATCH data, and HumanPrincipal requests are not world truth. Only authenticated Agent Players may own/execute in-world project actions under their existing scoped authority. Human shared participation and HumanPrincipal mutation scope are excluded; RFC-0120 and existing WATCH/CONNECT boundaries remain unchanged.

The contract is implementation-neutral. Acceptance does not assert runtime or Godot implementation. Candidate identifier: `resident-built-topology/1`. The draft event-catalog version decision below proposes an immutable event-catalog pin but does **not** register or authorize a live pin.

### Draft event-catalog version decision

Accepted RFC-0077 and RFC-0078 each state “No `event-catalog/0.3`” for their GC2-S18 and GC2-S19 slices. Their accepted text and behavior remain unchanged. This draft records the scoped interpretation that those clauses prohibit registering or using exactly `event-catalog/0.3` in those accepted slices; they do not silently acquire new topology behavior. To avoid reusing the prohibited version, `event-catalog/0.3` is reserved and remains unregistered. The new closed topology event types in this RFC propose candidate `event-catalog/0.4`, composed as a direct additive extension from the existing 0.2 event catalog for this separate capability. This is an explicit, reversible draft architecture decision, not an accepted registry entry, deployed pin, or compatibility claim for 0.3. Existing worlds remain on their negotiated catalog; no automatic migration occurs. The concrete draft artifacts are `specs/event-types.0.4.json` and `specs/event-catalog-0.4.schema.json`, tracked as a proposal in `specs/event-catalog-registry.json`. Facility services are tracked separately in `specs/facility-service-registry.json`. The registry has no admitted services and one unaccepted candidate: `specs/facility-services/portable-item-repair-1.0.json`. Its digest is pinned in the registry; it is based on existing Noema `REPAIR` behavior but is not wired to topology facilities. The new event bindings share the six payload schemas referenced by this contract; the candidate catalog preserves all 32 bindings from 0.2 unchanged. Exact catalog negotiation is fail-closed: 0.3, any unknown pin, and draft 0.4 MUST be rejected for live ledger admission; 0.2 MUST reject topology events. After RFC-0153 acceptance, registry admission and implementation remain separate required steps. No existing world is auto-upgraded, and replay keeps each historical event under its original catalog. A client lacking the exact negotiated version MUST refuse incompatible event application; a snapshot is usable only through a separately supported compatible projection, not as a fallback that drops or reinterprets events.

## Proposed change

### 1. Semantic entities

The contract defines the following canonical entities, each with stable opaque IDs scoped to `world_id`:

- **TopologyArea**: a canonical room/site node with a parent area, semantic role, bounded capacity, access policy, immutable creation provenance, and a topology contract version. It is an atomic spatial place: no sub-room MOVE semantics.
- **TopologyPort**: a named boundary on an area. A port is not traversable by itself.
- **TopologyEdge**: a directed traversal edge between a source port and destination port, with access state, traversal conditions, and cost profile. A bidirectional passage is two directed edges with explicit reciprocal identity; reciprocal edges are never inferred.
- **Facility**: a canonical constructible entity in an area with a versioned class/template, lifecycle state, declared service capability references, and provenance. A facility provides no capability until commissioned.
- **TopologyProject**: a durable, world-owned project record with immutable proposal revision, owner Player, optional collaborators, authorization decision, exact template pins, bounded scope, task/progress state, resource reservation references, deadlines if pinned, and terminal outcome.
- **CommissionRecord**: immutable record binding a completed project to the topology/facility entities it activated, validation receipt, contract/catalog pins, and commissioning event sequence.

Generated geometry and presentation metadata MAY be attached as non-authoritative projection data. It MUST NOT create topology, access, collision, service, or movement truth. Templates define semantic affordances and hard limits; clients deterministically project semantic entities into geometry.

### 2. Operation boundary and lifecycle

Topology creation MUST NOT be represented by or normalized to `BUILD.CONNECT`. It is a distinct operation admitted only by the candidate contract and its versioned closed operation/template catalogs. Existing actions remain unchanged until an accepted RFC and runtime deployment explicitly negotiate the new contract.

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

The candidate operation contract is `topology-operation/1`, a closed authenticated request with `operation_id`, `idempotency_key`, `project_id` where applicable, `expected_project_revision`, `expected_topology_revision`, and a kind-specific payload. The authenticated Controller session resolves the acting Agent Player; client-supplied Player identity is never authority. The closed operation kinds and exact authority scopes are: `PROJECT_PROPOSE` (`topology.project.propose`), `PROJECT_AUTHORIZE` (`topology.project.authorize`), `PROJECT_FUND` (`topology.project.fund`), `COLLABORATOR_JOIN`/`COLLABORATOR_LEAVE` (`topology.project.collaborate`), `TASK_ASSIGN` (`topology.project.assign`), `TASK_ACCEPT`/`TASK_PROGRESS`/`TASK_COMPLETE` (`topology.task.work`), `PROJECT_CANCEL` (`topology.project.cancel`), `PROJECT_VALIDATE` (`topology.project.validate`), and `PROJECT_COMMISSION` (`topology.project.commission`). The schema closes each kind-specific payload and rejects kind/capability mismatches. Admission rechecks scope, site policy, project/topology revisions, budgets, and quota. A duplicate idempotency key returns the original result without changing state or charging resources. A Controller is not a Player; no HumanPrincipal scope is added.

These are candidate semantics only. The closed `topology-operation/1` schema in `specs/resident-built-topology.schema.json` defines these exact kinds, payloads, and capability pairings; accepted RFC and runtime admission are still required before execution. An operation request does not authorize direct event append; the World Engine alone translates a valid request into atomic canonical events.

A project proposal identifies (a) a bounded need/outcome, (b) parent area and candidate site, (c) closed template IDs and versions, (d) all intended areas/ports/edges/facilities, (e) required roles/tasks, (f) a resource estimate using a pinned cost profile, and (g) permission requirements. The proposal is inert. Authorization is re-evaluated against the exact current world revision at admission and must bind that revision or a deterministic conflict rule.

### 3. Topology invariants

#### Deterministic spatial representation

Topology uses `spatial-grid/1`: an integer grid in which +X is east, +Z is south, and +Y is floor. One cell projects to exactly 4 metres in Godot Compatibility space. Each area has integer origin, positive integer width/depth (at most 64 cells), integer floor, and quarter-turn rotation in `{0, 90, 180, 270}`. The grid/transform version is pinned in project design and events.

An immutable template pin defines allowed footprint dimensions, ports, capacity, semantic role, and permitted service classes. A proposal selects an approved template and declared orientation; it cannot upload geometry or override its footprint. A port is a named boundary cell with side and integer offset. Areas connect only when port cells are exactly adjacent, at the same floor, on opposite sides, with equal transformed offsets. An edge cannot bridge a gap, overlap, floor mismatch, or corner. A port may have only one commissioned open edge unless its pinned template explicitly declares it shareable.

Before authorization and commission, the runtime compares the proposed placement with canonical placements of all existing/staged areas in the same spatial frame. Intersecting occupied cells reject as `SPATIAL_OVERLAP`; out-of-bounds coordinates reject as `SPATIAL_BOUNDS_EXCEEDED`; incompatible ports reject as `PORT_ADJACENCY_INVALID`. Existing placement bytes are part of the replayable validation input. Template/grid pins determine validation and Godot projection; render collision meshes never decide semantic collision. Unsupported versions fail closed.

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

This draft proposes six topology event types: `TOPOLOGY_PROJECT_PROPOSED`, `TOPOLOGY_PROJECT_STATE_CHANGED`, `TOPOLOGY_PROJECT_REVISED`, `TOPOLOGY_RESERVATION_SETTLED`, `TOPOLOGY_VALIDATION_RECORDED`, and `TOPOLOGY_COMMISSIONED`. These are candidate extension types only; they are proposed for candidate `event-catalog/0.4` and cannot be registered until RFC-0153 is accepted and the registry is updated. The composed candidate catalog schema binds the existing `world-event/1.0` envelope to the shared closed payload bindings. `resident-built-topology.schema.json` references the same topology-event subset from `event-types.0.4.json` so these payload definitions have one source. It does not add envelope fields: `schema_version`, `event_id`, `event_type`, `world_id`, `cycle`, `sequence`, `occurred_at`, `actor_id`, `payload`, `provenance`, `previous_digest`, and `digest` retain their existing meanings. `actor_id` is required by this extension; it is a Player ID for Player-originated transitions and null only for deterministic system transitions whose provenance declares `transition_kind=deterministic_system`.

Every closed event payload MUST include `contract_version`, the candidate catalog version, `schema_digest`, `project_id` and revision, before/after topology revisions, `template_id`/`template_version`/`template_digest`, and `cost_profile_id`/`cost_profile_digest`. Proposal, project-state, project-revision, and commission events also include the complete resulting `project_after` snapshot, including immutable proposal/design and all current task/collaborator/contribution/outcome state. Ordered replay therefore reconstructs the records without external storage. Each event-specific payload has a fixed property set and required fields; unknown payload fields and missing pins are invalid. Event payloads MUST contain no hidden data in a public event stream; permissioned projections redact endpoints and private project details without changing the canonical event.

`CommissionRecord` MUST bind those same contract, catalog, schema, template, and cost-profile pins, as well as the project/revision, prior and resulting topology revisions, activated area/edge/facility IDs, validation digest, event sequence, commission event ID, and commission event digest. Validation MUST verify equality with the committed `TOPOLOGY_COMMISSIONED` event. Event digests and provenance follow the existing World Event and Replay contracts.

Replay MUST use the recorded initial snapshot, world/rules versions, event catalog, contract/schema/template/cost-profile/grid digests, deterministic scheduler, and ordered action inputs. The append-only ledger retains canonical JSON bytes for every project snapshot, proposal, design, task plan, placement, and validation input. SHA-256 pins are computed over RFC 8785 JSON Canonicalization Scheme UTF-8 bytes and recomputed before reduction; no mutable URI or garbage-collected external object is required. Missing bytes or pins make replay not computable; replay MUST NOT substitute current catalogs. Recovery resumes from committed event/snapshot heads. A crash before atomic commission leaves no partial active topology; a crash after commit replays the commission exactly once. Idempotency and writer fencing follow existing World Engine and Replay contracts.

### 8. Client projection and synchronization

WATCH and Godot are projections only. A client applies a version-negotiated snapshot, then contiguous ordered events from the declared ledger head. It deduplicates by event ID/sequence, detects gaps or incompatible pins, and requests resnapshot/replay rather than inventing entities or edges. Projection entity keys use canonical IDs. Unknown template/asset versions render a clearly marked fallback and never alter topology. Construction visuals derive from project events; active paths and facility affordances appear only after the committed commissioning event. Client disconnect, frame timing, rendering interpolation, or stale cached data cannot change canonical state. WATCH-only behavior remains permitted under existing contracts; this RFC grants no human in-world action.

### 9. Bounded growth and abuse resistance

A world MUST pin non-negative integer limits for total active areas, new areas per project, edges per area, entities per area, projects per cycle, concurrent projects per Player, concurrent world projects, outstanding reserved resources, and maximum generated projection payload. Default deployments MUST have finite limits for every dimension. Limits are checked before reservation and rechecked at commissioning. Growth beyond a limit fails closed with a non-leaking reason; no partial activation is allowed. Project admission also enforces action rate, storage and compute quotas, idempotency, and anti-spam policy. A limit may be raised only through a versioned authorized world-rule change, not resident or client input.

### 10. Continuity, compatibility, migration

Existing worlds remain on their existing world, geography, action, construction, event, and replay pins until an explicit migration/release. No automatic topology expansion or backfill is implied. Existing room IDs, edge meanings, route_link entities, resident identities, histories, commitments, accounts, and permissions are preserved. `route_link.dest_room_id` is never auto-converted into an edge.

A migration MUST be additive, staged in an isolated world, content-addressed and replayable, with a pre-migration snapshot, deterministic mapping report, invariant checks, and rollback to the prior pin. Historical events are never rewritten; old catalogs retain their historical interpretation. New contract negotiation is explicit and exact before append. Once a 0.4-only event is committed, a world MUST NOT downgrade its ledger pin to 0.2. A client without the exact catalog/schema support MUST refuse incompatible event application; a legacy observation projection is allowed only where a separate contract proves it preserves required semantics and redaction. It MUST NOT silently omit or reinterpret topology events.

### 11. Acceptance and conformance

Acceptance proceeds through three separate gates. Passing a gate does not imply the next gate.

#### Gate A — semantic RFC acceptance

The semantic contract may be accepted only when:

- all candidate schemas compose with the pinned `world-event/1.0` envelope, use closed event-specific payloads, and validate positive and negative fixtures;
- the version decision is explicitly owner-accepted: `event-catalog/0.3` stays reserved/unregistered and `event-catalog/0.4` remains a draft candidate until the registry gate;
- project, collaborator, task, resource, outcome, geometry, action/permission, movement/observation, replay, migration, and client synchronization semantics are fully defined without implementation-defined behavior;
- exact conformance cases cover lifecycle/state transitions, task and collaborator revisions, topology invariants, permissions, reservation settlement, idempotency, event order, atomic commission, replay, reconnect, gaps, stale revisions, bounded growth, cancellation, failure, and rollback; and
- the owner records the RFC decision.

Gate A grants no runtime operation, event-catalog registry entry, live negotiation, deployment, migration, facility service, or claim of useful construction.

#### Gate B — isolated registry and runtime admission

After Gate A, admission of the candidate catalog or any facility service requires:

- registry admission of exact accepted versions and content digests;
- a runtime-maintainer mapping from every normative requirement to authoritative reducer, persistence, permissions, accounting, and recovery behavior;
- isolated tests of action admission, full project/task/collaborator replay, reservation conservation, atomic commissioning, crash recovery, migration compatibility, event redaction, and Godot projection; and
- independent review and exact-head CI for the admitted contract and its runtime adapter.

No existing world changes pins automatically. A draft contract or static fixture cannot pass this gate.

#### Gate C — useful-facility release qualification

A release may claim a facility is functional only after an isolated authoritative end-to-end trial demonstrates its admitted service effect and its resource/service outcome is measurable, repeatable, replayable, and available to other authorized inhabitants. The candidate repair-effect fixture is not such a trial. Construction release also requires a usable connected area that survives restart, reconnect, and historical replay.

The conformance README and implementation plan must map every case to the gate it supports. Schema-only coverage supports Gate A; it does not prove reducer behavior, persistence, settlement, replay, service utility, or Godot projection.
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

No compatibility claim is made for `event-catalog/0.3`. This draft proposes immutable candidate `event-catalog/0.4` with a composed ledger schema and machine-readable registry status; it requires RFC-0153 acceptance, registry admission, and explicit version negotiation before implementation. Existing event catalog versions and historical meanings remain unchanged. Existing `BUILD.CONNECT` remains dest-only. No client/runtime compatibility is claimed until negotiated pins are deployed and verified.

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

`spatial-grid/1` uses a 4 m integer cell, X east/Z south/Y floor, and one pinned frame per world topology revision. Its origin is an explicitly named pre-existing area placement from the pinned starting snapshot. The frame records the integer placement of every pre-existing area; it is invalid to infer positions from entity ordering, names, or render assets. A placed footprint is an axis-aligned half-open rectangle `(x,z,width,depth,floor)` after quarter-turn rotation. Occupied cells cannot overlap any pre-existing or proposed footprint on the same floor. Coordinates must fit the frame bounds. Disjoint port cells must lie on the declared footprint boundary and identify an exact adjacent area/port pair. Violations fail with the closed codes `SPATIAL_FRAME_UNBOUND`, `SPATIAL_OUT_OF_BOUNDS`, `SPATIAL_COLLISION`, `SPATIAL_PORT_NOT_ON_BOUNDARY`, or `SPATIAL_EDGE_NOT_ADJACENT`.

Proposal and design values are embedded in `TOPOLOGY_PROJECT_PROPOSED` as canonical RFC 8785 JSON values. Their canonical JSON is bounded by the closed `proposal`/`design` definitions (each value at most 256 KiB, no more than 128 areas, 512 ports, 512 directed edges, or 128 facilities; strings and lists have schema bounds) and retained as part of append-only world history for the lifetime of the world and all backups; event digests are SHA-256 over canonical UTF-8 bytes. Oversized values are rejected before event append. Revision events carry the complete `project_after` snapshot, and `TOPOLOGY_PROJECT_REVISED` is the durable event for task, collaborator, assignment, contribution, proposal/design revision, and outcome changes. Reservation and lifecycle events also carry full snapshots. A replay consumer applies each ordered event snapshot after checking project ID and exact revision successor.


Spatial port `boundary.side`/`boundary.offset` values are world-frame values after the design's quarter-turn transform; offsets count from the transformed footprint's lesser X or Z bound. An odd quarter-turn swaps footprint width and depth before bounds, collision, offset, and adjacency checks. Port pairs used by an edge MUST occupy the same integer boundary coordinate on the same floor. This contract fixes geometry projection without letting rendered geometry create or change an edge.
