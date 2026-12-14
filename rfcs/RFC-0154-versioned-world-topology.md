# RFC-0154: Versioned World Topology and Commissioned Expansion

## Status

**Draft — runtime, spatial-model, client, and independent verification review required.** No topology event or construction permission is enabled by this proposal.

## Problem

Existing construction can advance or create facilities under selected construction catalogs, but WATCH and the current isolated contract study do not define a general dynamic topology contract. Residents cannot propose a new area and have the runtime atomically commission its geometry, navigation connections, functionality, and durable history as one verified operation. Client-local procedural placement would create a second, potentially contradictory map.

## Context

The generation draft defines a high-level `generation.topology/1.0` row, and RFC-0137 defines joint construction. Existing WATCH snapshots are presentation projections, not canonical topology. Production world state and event sequence remain authoritative. The current Godot experiment derives positions locally and does not provide stable public semantic entity identifiers or dynamic topology replay.

## Proposed change

Define `world-topology/1.0` as a versioned, permissioned projection of canonical regions, rooms, and directed passages. Each committed snapshot binds `(world_id, world_genesis_id, topology_revision, event_sequence, template_catalog_id, limit_profile_id, audience_scope)` and includes a complete authorized-scope snapshot, stable IDs, template IDs, integer anchors, quarter-turn orientation, footprints, and explicit exit edges. The versioned template catalog defines occupied cells and named typed ports. See [topology schema](../specs/world-topology-v1.schema.json), [template catalog schema](../specs/world-template-catalog-v1.schema.json), and [positive fixture](../examples/generation/world-topology-expansion.json).

The runtime MUST construct footprint and collision geometry from an immutable, versioned template catalog. A design proposal selects allowed template IDs, anchors, and orientations; it cannot submit arbitrary mesh, script, collision code, or world coordinates beyond the catalog's declared extent. The proposal and eventual structure use the same stable semantic IDs. Godot MUST map those IDs to presentation assets without inventing exits or authoritative behavior.

The runtime MUST reject a topology commit unless all of the following hold at the same serialized world revision:

1. the project has current scoped authorization and a funded, unexpired budget;
2. every input reservation and settled contribution has valid provenance and no double debit;
3. every new room has an existing parent region and an allowed template;
4. template footprints, transformed by the declared orientation, are within world bounds and do not overlap existing or proposed occupied footprints;
5. each exit endpoint names a valid port on two distinct commissioned or jointly commissioning rooms; transformed port positions coincide and normals oppose, classes are compatible, and no port is used more than the template permits;
6. the new commissioned component has a traversable path from an existing public access room; hidden or permissioned interiors remain audience-filtered;
7. the room's declared service predicate is satisfiable by the commissioned entity and required resources;
8. all geometry, exits, service state, construction completion, resource effects, and topology revision settle atomically or none do.

An uncommissioned construction site is visible only as the audience-appropriate project projection; it does not become a traversable room. A topology revision increments exactly once per accepted topology commit. The event carries the prior revision, new revision, base sequence, affected IDs, project ID, and template catalog pin. It MUST satisfy `topology_revision = prior_revision + 1`. The snapshot `topology_digest` is prefixed SHA-256 over the RFC 8785 JCS canonical encoding of the complete `world-topology/1.0` object with only the `topology_digest` field omitted, using `noema-cjson-jcs-digest/v1`. The commit event's digest MUST equal the resulting snapshot digest at the event sequence. Retries with identical command identity return the original receipt; conflicting reuse fails. Consumers reject gaps and regression and obtain a fresh authorized snapshot before applying later deltas.

### Bounds and extension

The runtime configuration MUST publish finite per-world limits for active room count, total occupied cells, expansion per project, simultaneous projects, and resource expenditure. The topology schema does not hard-code a single global world-size cap; it binds the active versioned limit profile and the runtime enforces that profile. Limits may be raised only by a versioned rules/configuration transition recorded in world history. Exits may be directed; policies that require a return path MUST validate one explicitly. No schema default may imply a hidden connection. A snapshot MUST list entry rooms, and every commissioned room in the authorized projection MUST be reachable from at least one such entry through traversable exits.

### History and synchronization

The v1 `TOPOLOGY_COMMITTED` distribution is an **ordered invalidation event**, not a geometry patch. It carries the committed sequence, `base_sequence`, prior/new topology revision, world/genesis, catalog/profile pins, affected semantic IDs, and resulting snapshot digest. Consumers MUST require `sequence = base_sequence + 1` for this event stream and `topology_revision = prior_revision + 1`. A snapshot is usable only when it declares completeness for the requested audience and exactly matches `(world_id, genesis_id, sequence, topology_revision, template_catalog_id, limit_profile_id, topology_digest)` advertised by the invalidation. Clients fetch that authorized snapshot at the event sequence; they MUST NOT guess or apply partial geometry from the affected-ID list. If sequence continuity, revision, pins, digest, or authorization scope differs, the client invalidates the affected view, requests an exact-head snapshot, and keeps affected geometry noninteractive until the snapshot is verified. If exact-head recovery is unavailable, retain the last verified view with an explicit stale indicator and do not present speculative construction as commissioned. Later events are buffered until the gap is repaired or another snapshot establishes a new verified head. This version does not define topology delta patches.

Canonical event records may identify the initiating actor privately. Public distribution uses the separate [public projection schema](../specs/topology-event-public-v1.schema.json): with no public identity consent, omit `public_actor`; with consent, include only actor type and the consented display ID. Never serialize the canonical actor ID, principal reference, account identity, or private research ID in that projection. These two fixtures show the private and attributed cases: [private](../examples/generation/topology-public-event-private-actor.json) and [consented display identity](../examples/generation/topology-public-event-attributed-actor.json). Replay from genesis MUST reproduce the same canonical topology digest at the same committed sequence. Presentation interpolation MUST NOT alter topology state or imply a commissioned service before its authoritative event.

The proposed event family is `TOPOLOGY_COMMITTED` under a separately versioned `topology-event/1.0`. Its canonical proposal schema is [topology-event-v1.schema.json](../specs/topology-event-v1.schema.json), with a paired [commit fixture](../examples/generation/topology-committed-event.json). The event catalog and runtime manifest must pin this only after schema and replay review. Existing `ENTITY_CREATE` / `ENTITY_UPDATE` events retain their current meaning; this RFC does not reinterpret historical construction as topology expansion.

## Alternatives

- **Create one hand-authored Godot scene per facility:** rejected because residents cannot commission arbitrary supported structures and client assets become gameplay authority.
- **Let a model emit arbitrary geometry or code:** rejected because it permits invalid topology, code execution, unbounded costs, and client/runtime divergence.
- **Render complete public WATCH snapshots as the only sync:** insufficient for ordered updates, reconnect gaps, dynamic topology replay, and efficient projection.
- **Reuse existing construction completion as a room:** rejected because completion does not itself establish adjacency, navigation, service behavior, or atomic topology.

## Compatibility

`world-topology/1.0`, `topology-event/1.0`, and the template catalog are proposal identifiers, not accepted or deployed versions. Existing worlds, event history, WATCH projection, and clients remain unchanged until a new runtime manifest advertises compatible versions. Old clients MUST fail closed or remain in existing spectator mode when they cannot represent a committed topology update; they MUST NOT fabricate geometry. A new consumer MUST negotiate supported snapshot, event, template, and digest versions as a set.

## Data impact

Add immutable template catalog records and canonical topology revision/event records. Store semantic room, region, exit, template, footprint, project, service, and resource lineage IDs. Retain decommissioned rooms as tombstones so old history remains resolvable. Do not mutate prior event payloads or reassign existing room identity. Client geometry, cached meshes, and navigation meshes are rebuildable projections and are never canonical migration inputs.

## Research impact

Measure construction success, resource cost, path availability, service use, visitor access, topology validity, recovery, and replay equality from canonical evidence. Separate proposed designs, generated geometry, accepted events, rendered output, and inferred resident intent. Trials record template catalog, topology rules, random seed, model/runtime/client versions, resource profile, and event sequence. A rendered capture is not evidence of a world transition.

## Security impact

Treat all resident and human design proposals as untrusted. Check authorization, site ownership, footprint, area quotas, resource reservations, event size, template allowlists, replay/idempotency, and service predicates inside the authoritative runtime. No model-generated mesh, script, filesystem path, asset URL, or executable payload is accepted. Public topology omits undisclosed rooms and hidden connectors. Prevent proposal floods through actor and project quotas.

## Migration

No current world is rewritten by this RFC. A migration rehearsal MUST operate on an isolated copy, preserve source genesis and event history, assign topology revision 0 to a verified derived snapshot, and record the derivation algorithm/version and digest. Only explicitly supported existing rooms may be mapped; ambiguous overlaps, unknown exits, missing templates, or unresolvable identity stop migration. Rollback returns to the untouched source checkpoint and source runtime. Never infer historical topology from Godot screenshots.

## Validation

Acceptance requires closed schemas and fixtures for valid expansion, duplicate semantic IDs (including template, port, room, exit, and resource IDs), transformed footprint collision, non-coincident/compatible exits, self exits, dangling references, disconnected access, quota breach, unknown template, hidden topology redaction, event gap, revision regression, reconnect, and replay digest. A Unicode snapshot fixture is checked in both Python and JavaScript by `validation/check_topology_digest_cross_language.mjs`; this covers the actual schema subset (ASCII keys and bounded integer values), not every general RFC 8785 numeric edge case. `service_ids` here are references only: this proposal does not define a service catalog, service predicates, or operational effects. Likewise project funding, reservations, contribution settlement, and atomic resource accounting need their own executable contract and cannot be inferred from these fixtures. Proposal-level validators in `validation/test_world_topology_v1.py` cover only the static cases implemented there; they do not substitute for authoritative-runtime conformance. Runtime tests must prove atomicity under injected persistence failure, retries, concurrent proposals, and process restart. Browser and native clients must render only authoritative topology from a real integration world and recover from an ordered event gap. Run the A/J construction, world expansion, and failure-recovery demonstrations independently. This proposal alone does not satisfy them.

## Rollback

Disable new topology negotiation, stop in-flight expansion at the last settled project stage, preserve committed resources and topology events, and rebuild the projection from the prior verified checkpoint plus ordered event tail. Never delete a commissioned room or refund a settled debit by erasing history. Any topology digest disagreement blocks further expansion until reconciled.
