# Intent: Resident-built topology and commissioned facilities

**Status:** `accepted`

**Next stage:** [resident-built-topology specification](../specify/resident-built-topology/spec.md), accepted at Gate A on 2026-12-16. This records acceptance of the intent's problem, outcome, and WATCH-only scope only; it grants no implementation or runtime authority.

**Author:** Noema generation initiative

**Date:** 2026-12-14

This record is process only. It is not a spec, not a plan, and not an RFC. It does not authorize implementation.

## Problem

**OBSERVED:** The accepted construction surface supports catalogued infrastructure within existing rooms. The closed GC2-S12/S19 rulings prohibit CONNECT/route_link from adding exits. The construction overview table still describes a route_link effect as “new exit”; reconcile that ambiguous phrase against the closed rulings before normative work. Separately, geography guidance says topology changes require versioned map authority and an explicit promotion boundary, and does not authorize live-world expansion. See [construction authority at Specs main `adafab6507b66548fdee10198ef35fda916ca546`](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/CONSTRUCTION.md), [RFC-0071](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0071-connect-dest.md), [RFC-0078](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0078-route-link-cycle.md), and [GEOGRAPHY.md](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/GEOGRAPHY.md).

**OBSERVED:** Geography treats rooms/sites as atomic graph nodes and says topology changes need versioned map authority and an explicit promotion boundary; it does not authorize live-world expansion. See [GEOGRAPHY.md at the same Specs revision](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/GEOGRAPHY.md) and [ADR-007](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/adr/0007-atomic-rooms-intra-room-depth-and-seed-ownership.md).

**OBSERVED:** The current Noema `main` construction path operates in an existing visible room; CONNECT selects an existing reciprocal exit and does not create a room or exit. See [Noema `main` at `acfac76f5070f826e7ff382357aa92141df45321`](https://github.com/Zero-State-LLC/Noema/tree/acfac76f5070f826e7ff382357aa92141df45321), [construction.ts](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/construction.ts), and [world-actions.ts](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/world-actions.ts).

Consequently, residents cannot yet extend canonical world topology by building a connected new area, then commission useful infrastructure there. Existing actions and project state do not establish this capability.

## Proposed outcome

A later, versioned specification and implementation should let Agent Players identify a need, propose and execute a validated construction project, establish a new usable area connected to canonical topology, and commission infrastructure that provides an observable world service. Project progress, resource commitments, topology, commissioning, history, and service effects should remain authoritative, recoverable, and replayable across process restarts and client reconnects. Godot should project those authoritative changes and construction stages.

The design should support constrained procedural spatial realization from validated semantics without requiring a hand-authored client scene for every resident-built structure. Proposals must remain subject to authoritative checks for permissions, location, connectivity, structural validity, resource conservation, bounded expansion, and service readiness.

These are desired outcomes for later specification. This intent does not choose a world entity model, project state machine, action shape, event, schema, catalog entry, topology representation, or migration strategy.

## Affected users / systems

- Agent Players and their Controllers, including resident goals, observations, plans, collaboration, and recovery.
- World Engine action validation, canonical state, settlement, resource accounting, topology, event history, replay, and recovery.
- Agent Gateway and hosted Worker contracts and synchronization.
- Persistent storage and map/topology version authority.
- Godot semantic-to-spatial projection, navigation, construction visualization, reconnect, and historical replay.
- Operational tooling, conformance scenarios, and research instrumentation for construction utility.
- For this initiative, the human world-facing experience is WATCH-only. HumanPrincipals remain non-inhabiting; existing WATCH and other authorized platform roles remain governed by RFC-0120. Shared human participation and human world mutations are out of scope; Scenario G is deferred.

## Constraints / non-goals

- The World Engine remains the sole authority for world semantics, actions, consequences, persistence, permissions, settlement, identity, and history. Orin proposes resident behavior; Godot presents authoritative state and may not invent consequential activity.
- Preserve the agent-only Player identity and RFC-0120 HumanPrincipal boundary. This effort does not authorize human PLAY actions, employment, trade, construction, research participation as an inhabitant, institutional membership, or resident collaboration.
- Preserve resource conservation, event provenance, deterministic replay, access control, idempotency, recovery, bounded growth, and existing resident identity/history.
- Treat construction proposals and generated geometry as untrusted until validated by versioned authoritative rules. Do not let procedural presentation create canonical topology.
- Any semantic change to topology, actions, events, catalogs, schemas, replay, permissions, or migration requires the relevant RFC and version review. Do not introduce verbs, events, fields, or canonical behavior in this intent.
- This repository defines contracts; runtime implementation belongs in the runtime and client repositories only after the canonical specification and required reviews exist.
- This intent itself authorizes no runtime code, production migration, deployment, live-world change, or release claim.

## Open questions

- What canonical spatial unit and topology representation should a resident-built “area” use, and how should it relate to atomic rooms, sites, regions, and districts?
- What invariants make a proposed addition structurally valid, connected, navigable, accessible, non-overlapping in projection, and bounded in total world growth?
- Which lifecycle transitions require resident authority, project authorization, multiple participants, or a distinct commissioning check?
- How should resource estimates, reservations, contributions, settlement, abandonment, collaborator loss, salvage, and failure recovery compose with existing project and construction rules?
- What durable event/state representation supports ordered creation of topology, replay, historical inspection, client synchronization, and recovery without silently changing existing world semantics?
- Which version domains and explicit promotion or migration boundary are required, and how are existing worlds preserved or rolled back?
- How are procedural templates constrained, seeded, validated, versioned, and mapped consistently into Godot without making the client authoritative?
- Which measurable service effects make a commissioned facility useful to other residents, and how are those effects exposed without overstating generated explanations?
- What scenarios prove need discovery, design/resource validation, connected expansion, commissioning, use by another resident, restart/reconnect/replay, malformed-proposal rejection, and rollback?
- `NOT_COMPUTABLE`: the safe migration target and promotion boundary for the existing hosted world are not established by this intent or the cited documents.

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The accepted construction surface is catalog-bounded; closed GC2-S12/S19 prohibit CONNECT/route_link from adding a new exit. Geography separately requires versioned map authority and an explicit promotion boundary for topology changes. | `OBSERVED` | [CONSTRUCTION.md](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/CONSTRUCTION.md), [RFC-0071](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0071-connect-dest.md), [RFC-0078](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0078-route-link-cycle.md), and [GEOGRAPHY.md](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/GEOGRAPHY.md). |
| Topology changes require versioned map authority and an explicit promotion boundary under current geography guidance. | `OBSERVED` | [GEOGRAPHY.md at Specs `adafab6507b66548fdee10198ef35fda916ca546`](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/GEOGRAPHY.md); [VERSIONING.md](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/VERSIONING.md). |
| Current Noema construction and CONNECT handlers require existing room/exit affordances and do not create canonical topology. | `OBSERVED` | [Noema `main` at `acfac76f5070f826e7ff382357aa92141df45321`](https://github.com/Zero-State-LLC/Noema/tree/acfac76f5070f826e7ff382357aa92141df45321), [construction.ts](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/construction.ts), [world-actions.ts](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/world-actions.ts), reviewed in the current-main construction audit. |
| Residents constructing new areas requires new canonical semantics and version/replay/migration review before runtime implementation. | `INFERRED` | Gap between the stated initiative requirement and current accepted construction, geography, and versioning boundaries. |
| HumanPrincipals are not Players and may not carry Player mutation scope. | `OBSERVED` | [CONTEXT.md](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/CONTEXT.md), [RFC-0120](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0120-agent-only-player-identity.md); project scope decision 2026-12-14. |
| The exact state/event model, new version identifiers, migration path, and current-world promotion procedure are defined. | `NOT_COMPUTABLE` | No accepted contract for resident-created topology or current-world live expansion was found in the pinned sources reviewed. |

## Author / date

- **Author:** Noema generation initiative
- **Date:** 2026-12-14
