# Resident-built connected topology and commissioned facilities

**Kind:** cross-repository semantic specification  
**Status:** Accepted semantic contract; Gate A passed 2026-12-16 by the delegated principal architect  
**Contract:** `resident-built-topology/1` (accepted specification; not a released runtime capability)  
**Catalog boundary:** `event-catalog/0.3` remains reserved/unregistered; candidate `event-catalog/0.4` is defined by the accepted contract but remains unregistered and unavailable for runtime pinning pending Gate B  
**Authority:** World Engine only. Godot/WATCH are projections. No human shared participation.

This specification gives concrete workflows for the intent record (#602) and workflow (#603). It does not assert implementation. Existing topology is not migrated or modified. Accepted RFC-0071, RFC-0077 and RFC-0078 remain controlling: `BUILD.CONNECT` stamps a destination on an existing public reciprocal route_link; it never creates an exit.

## Workflows

### Resident project workflow

1. Observe a need using permissioned world observation; record it as a belief, not fact.
2. Survey candidate parent area and site. Only observed or reliably reported information may inform the proposal; access is checked separately from knowledge.
3. Propose a bounded project with references to the closed `topology-template-catalog/1` and `topology-cost-catalog/1` profiles, graph delta, facilities, roles, resource estimate, tasks, collaborators, and expected service outcome. The catalog records define executable bounds for review; their `DRAFT_UNACCEPTED` status prevents runtime use.
4. Authoritative admission authenticates the Agent Player, validates permissions and current revisions, enforces finite quotas and idempotency, and creates a durable project.
5. Funding reserves the pinned resource requirements atomically. Unavailable or already-reserved resources block/reject without partial reservation.
6. Players accept/decline assigned tasks. Valid work advances authoritative project progress and may consume the referenced materials. Partial topology remains a non-traversable, non-functional shell.
7. Validation checks graph integrity, connectivity, access, capacity, collisions, world-rule and template-profile limits, permissions, reservations, and facility service references against current authoritative revisions. Profiles remain unusable by runtime until Gate B.
8. Commission compares expected revisions and atomically activates the full graph/facilities with a CommissionRecord and ordered event(s), or activates none.
9. Runtime commits the resulting state and ledger. Godot/WATCH update from those committed events. HumanPrincipal can observe according to existing WATCH policy but gets no world mutation action from this contract.
10. Project failure, cancellation, blocked permission, resource loss, or collaborator unavailability enters a durable state; remaining collaborators may replan using existing authorized actions. Reservation settlement occurs exactly once under the pinned cost profile.

### Client synchronization workflow

1. Negotiate declared contract, event catalog, projection, and snapshot versions.
2. Apply a permissioned snapshot at ledger sequence N.
3. Apply ordered events N+1 onward, deduplicating event IDs and requiring contiguous sequence.
4. On a gap, conflicting digest, or reconnect, stop consequential projection updates and request authoritative resnapshot/replay. On an unsupported catalog/version, fail closed; resume only after negotiating an explicitly compatible projection, otherwise refuse synchronization.
5. Keep proposed/in-progress geometry visually distinct from active topology. Only `TOPOLOGY_COMMISSIONED` makes topology navigable/rendered as canonical.
6. Unknown assets use a labeled fallback keyed by canonical entity ID; client visuals cannot add exits, capabilities, or service.

## Normative contract summary

The normative requirements are in RFC-0153. The [candidate composed catalog schema](../../specs/event-catalog-0.4.schema.json) and [event bindings](../../specs/event-types.0.4.json) compose the `world-event/1.0` envelope with the 32 unchanged v0.2 types and six topology types. [resident-built-topology.schema.json](../../specs/resident-built-topology.schema.json) references the same topology-event subset to prevent divergent payload definitions. The registry marks 0.4 unregistered and unavailable for runtime pinning; 0.3 remains reserved/unregistered. Accepted RFC-0077/78 remain unchanged, and accepted RFC-0153 defines topology event types in candidate `event-catalog/0.4`; it makes no compatibility claim for `0.3`. Schema-valid positive and exact-code negative cases are in [conformance](../../conformance/topology-commissioning/README.md). Spatial and replay digests use RFC 8785 JCS UTF-8 bytes and the Replay-required `sha256:` + 64 lowercase hex form; immutable source snapshot bytes and proposal/design canonical bytes are retained for replay.

### Topology model

Areas are atomic nodes with deterministic spatial footprints; ports and directed edges are explicit. Bidirectionality is two explicit reciprocal directed edges. No edge is inferred from proximity, geometry, route_link, or a client. Commissioned ordinary expansion must be reachable from existing public topology; sealed special locations require a specifically pinned template and access policy. No dangling endpoint, self-edge, duplicate ID, implicit reciprocity, or hidden endpoint disclosure is valid.

### Project lifecycle

`PROPOSED → AUTHORIZED → FUNDED → IN_PROGRESS → VALIDATING`; only atomic `TOPOLOGY_COMMISSIONED` may move `VALIDATING → COMMISSIONED`. The exact allowed transition pairs and guards are the closed table in RFC-0153 and the machine-enforced `event-types.0.4.json` schema. `BLOCKED` stores the exact stage to resume; generic commission, skipped stages, regressions, self-transitions, terminal-state changes, or mismatched resume stages are rejected. Project revisions and expected topology revision prevent stale commission.

### Security and permissions

Player action authority is required for each distinct scope: project, site, topology, funding, collaboration, template use, and commissioning. Existing HumanPrincipal / RFC-0120 boundaries remain. Generated plan text and client-supplied identity/ownership are untrusted.

### Costs and facilities

The candidate cost catalog defines bounded integer reservation lines, task settlement caps, and release of unconsumed amounts; `max_lines` must be at least the number of declared lines and no greater than 32. Its profiles are content-addressed and closed. Draft conformance exercises reserve, partial consumption, duplicate settlement retry, terminal cancellation/failure, release, and conservation in a deterministic fixture oracle. That oracle is not reducer or runtime evidence. The catalog remains `DRAFT_UNACCEPTED`, so no runtime reservation or settlement is authorized. Facility operating services are separately pinned; the candidate repair service reuses existing item-catalog values. A facility declares `FUNCTIONAL` or `NONFUNCTIONAL`; functional facilities require an admitted service contract ID and digest, while nonfunctional structures carry no service claim. Candidate `service.portable-item-repair:1` is specified against existing Noema `REPAIR` behavior and has a deterministic example effect; it remains unaccepted/unadmitted, and topology runtime integration is not implemented. Admission plus an authoritative end-to-end effect remain release blockers.

### Events and replay

The proposed event family is candidate catalog 0.4 (`event-catalog/0.3` is reserved/unregistered). The candidate has closed bindings in `event-types.0.4.json` and a composed ledger schema; neither can admit runtime events until separate Gate B registry admission. Each event binds actor/system provenance, ordered sequence, project/entity identity, revisions, and content digests/pins. Historical ledgers are never rewritten. Missing historical input means replay not computable, not fallback to a current catalog.

### Growth and compatibility

Every world opts into finite limits for areas, edges, entities, projects, resources, and projection payloads. Limits are enforced before reservation and at commission. Existing worlds remain on current pins until an explicit staged migration; IDs, memories, events, commitments and permissions remain intact.

## Acceptance scope and remaining contract dependencies

Gate A was accepted on 2026-12-16 as a semantic contract only. Gate B remains unpassed: catalogs are not registered/admitted and no runtime operation is enabled. The RFC and machine-readable `topology-template-catalog/1` and `topology-cost-catalog/1` drafts define closed, bounded profile semantics and JCS digest rules for review. Their profile records are not accepted runtime policy. Gate B still requires owner acceptance and registry admission before any profile or runtime operation is usable. No draft reference is usable by the current runtime.

## Decisions and implementation follow-ups

The action envelope and capability matrix are closed in `topology-operation/1`; proposal creation uses server-bound `project_id` and expected project revision 0, while later writes bind the current revision. `spatial-grid/1` is the integer 4 m grid with explicit placements bound to an immutable authoritative source snapshot, fixed world-frame boundary ports, half-open footprint collision, and exact mapped edge/exit relationships. The closed template/cost catalogs set finite geometry, capacity, line-count, integer amount, task consumption, and release bounds. Replay digests follow RFC 8785 JCS and the `sha256:` + 64 lowercase hex form. Each topology event has one shared closed payload schema; candidate 0.4 contains 38 types (the 32 unchanged v0.2 bindings plus six topology events). The durable project revision event is `TOPOLOGY_PROJECT_REVISED` and carries the complete snapshot plus common topology/template/cost pins.

Implementation qualification still needs separate Gate B catalog acceptance and registry admission, measured world quotas, authoritative reserve/settle/release reducer conformance across retries and failures, atomic persistence evidence, service adapter evidence, and deployed-client migration negotiation tests. Schema and fixture-oracle conformance do not satisfy runtime admission, and these implementation gaps remain unpassed Gate B/C requirements.

## Workflows used

- `SKILL.SPEC_CHANGE` — align authority and document the change.
- `SKILL.RFC` — contract review and versioning.
- `SKILL.DETERMINISM` — replay and canonical ordering.
- `SKILL.VERSION` — pin compatibility.
- `SKILL.MIGRATION` — staged continuity and rollback.
- `SKILL.VALIDATE` — repository validation.
- `SKILL.GAME_SYSTEM` — meaningful spatial and facility function.
- `SKILL.EXPERIENCE` — distinguish canonical activity from projection.
