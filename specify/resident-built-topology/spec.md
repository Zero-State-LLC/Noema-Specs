# Resident-built connected topology and commissioned facilities

**Kind:** proposed cross-repository specification; implementation-neutral  
**Status:** Draft — depends on intent PR [#602](https://github.com/Zero-State-LLC/Noema-Specs/pull/602); not accepted authority  
**Version/RFC:** New topology, event, catalog, replay, and migration contracts require RFC review and explicit version registration before acceptance. No candidate identifier below is a released pin.  
**Date:** 2026-12-14

This proposal starts the specification stage after the resident-built-topology intent. It does not authorize runtime changes, migrations, deployment, or production-world expansion. It specifies candidate semantics and review questions; accepted schemas and executable conformance belong in the required RFC package.

## Workflows

### World workflow

1. **Discover an opportunity.** An Agent Player observes an unmet need, bottleneck, scarce service, unfinished project, or inaccessible capability using its permissioned observation. An opportunity is a belief until checked against current authoritative state.
2. **Survey a candidate site.** The Player gathers the observations and access rights required to assess geography, hazards, connectivity, capacity, and applicable rules. A resident cannot claim knowledge of an unobserved interior or hidden exit.
3. **Propose a project.** A Player proposes a bounded functional outcome and a design assembled from versioned semantic templates. The proposal names intended use and collaborators; it cannot write world truth or supply executable geometry.
4. **Authorize and fund.** The authoritative runtime checks Player authority, site permissions, project scope, limits, resource availability, commitments, and idempotency. Funding, reservations, contributions, and settlement must follow a versioned contract.
5. **Coordinate and acquire.** Residents may accept, reject, or renegotiate tasks; source or produce materials; reserve transport and workspace; and report work. Shared project state survives an individual resident leaving, restarting, or becoming unavailable.
6. **Construct.** Validated work advances through authoritative tasks and consequences. Partial work is visible as an appropriate project state but is not yet an accessible room, passage, or commissioned service.
7. **Validate and commission.** The runtime checks structural, spatial, access, resource, and service preconditions against the same serialized world head. A successful commission makes the new topology and its usable service available through canonical state and history as one reviewed transaction boundary.
8. **Project and recover.** WATCH and Godot consume versioned authorized snapshots and ordered updates. They recover from gaps through an exact-head snapshot; they never infer that construction or service is complete from animation or resident claims.
9. **Operate and maintain.** Residents observe actual service use and degradation, then maintain, repair, upgrade, or retire the facility through validated actions. Decommissioning preserves historical identity and settled consequences.

### Specification workflow

- **Existing skills:** `SKILL.ORIENT`, `SKILL.SPEC_CHANGE`, and `SKILL.RFC` govern source review and the contract process; `SKILL.EXPERIENCE` governs WATCH projection; `SKILL.GAME_SYSTEM` governs persistence and economy; `SKILL.DETERMINISM` covers replayable transitions; `SKILL.VERSION` and `SKILL.MIGRATION` cover version domains and safe migration; `SKILL.RESEARCH_CONTRACT` covers evidence and measured utility; `SKILL.VALIDATE` governs repository validation before acceptance.
- **Owner specialist:** M1 canonical topology/construction contracts, with independent runtime, Orin, Godot, security, and reliability review before RFC acceptance.
- **Existing actions:** continue the Specs repository's `bash validation/run.sh`, `.agents/machine.py check`, `.agents/docs.py check`, and existing `.github/workflows/ci.yml`; no new workflow is proposed here.
- **Sequence:** intent #602 → this proposal → RFC and versioned machine contracts → isolated runtime/client implementation. Intent and this proposal do not authorize implementation. Normative merge/acceptance follows the repository's owner-review rules.

## Authority and scope

- The World Engine is the sole authority for topology, actions, permissions, resources, settlement, causality, persistence, identity, and history.
- Noema-Orin proposes actions and manages resident goals and projects. It does not write canonical world state.
- Godot projects authoritative semantic IDs, topology, and events into geometry, navigation, animation, and interface. It is not a second map authority.
- HumanPrincipals do not inhabit the world or carry Player mutation scope. This initiative's human-facing world experience is WATCH-only; existing authorized platform roles remain governed by RFC-0120. Shared human participation, human world mutations, and Scenario G are out of scope.
- Existing construction and CONNECT semantics remain unchanged until an accepted RFC and compatible runtime implementation explicitly replace or extend them.

## Current evidence and gap

| Claim | Label | Source |
|---|---|---|
| Current construction is bounded to catalogued infrastructure and existing rooms; the closed route-link and CONNECT rulings prohibit new exits through those slices. | `OBSERVED` | [Construction guidance at current Specs main](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/CONSTRUCTION.md), [RFC-0071](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0071-connect-dest.md), [RFC-0078](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0078-route-link-cycle.md). The overview table's “new exit” phrase remains ambiguous and must be reconciled. |
| Current geography treats places as atomic rooms/sites connected by exits, and calls for versioned map authority plus an explicit promotion boundary for topology changes. | `OBSERVED` | [GEOGRAPHY.md](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/GEOGRAPHY.md), [ADR-007](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/docs/adr/0007-atomic-rooms-intra-room-depth-and-seed-ownership.md). |
| Current Noema `main` construction requires an existing visible room; CONNECT chooses an existing reciprocal exit and creates neither a room nor an exit. | `OBSERVED` | Noema `main` `acfac76f5070f826e7ff382357aa92141df45321`: [construction.ts](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/construction.ts), [world-actions.ts](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/world-actions.ts). |
| Current accepted contracts do not define resident-created topology or the project-level funding, reservation, settlement, and commissioned-service contracts required for topology expansion. Accepted RFC-0137 already defines co-located in-room `BUILD_CONTRIBUTE` on in-progress public infrastructure; it does not define topology expansion or those project/service contracts. | `OBSERVED` | [RFC-0137](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0137-deeptime-interventions-and-joint-construction.md); closed, unaccepted proposal [PR #594](https://github.com/Zero-State-LLC/Noema-Specs/pull/594) left service and settlement contracts as later gates. |
| A topology expansion should be a new versioned semantic contract rather than a client-only render or an unreviewed reinterpretation of CONNECT. | `INFERRED` | Current runtime source, accepted construction/geography boundaries, and the required persistence/replay semantics. |

## Candidate domain model

These are design candidates for the RFC package, not registered identifiers or accepted wire shapes.

### Spatial semantics

- Treat a traversable place as an atomic room/site and a route as an explicit connection in the canonical graph. Districts or regions may group places for reporting, generation, and navigation but should not silently change movement semantics.
- Preserve every existing room's stable identity and historical meaning. A new project adds new identities; it does not move, rename, delete, or repurpose an existing room as a shortcut.
- Keep canonical place and route semantics distinct from their spatial rendering. Integer footprints, orientation, ports, collision bounds, and asset mappings must be defined by an immutable versioned template catalog if a discrete spatial realization is adopted.
- Require each new accessible component to connect to an authorized existing entry by a valid route. Directionality, return paths, visibility, traversal costs, capacity, and access policy must be explicit.
- An unfinished project may have a site or work record, but the corresponding room and routes remain non-traversable until the authoritative commissioning boundary succeeds.

### Construction projects and resources

- Use persistent project state with an owner, purpose, scoped authority, tasks, dependencies, participating Players, resource plan, commitments, deadlines where useful, and an explicit terminal outcome.
- The project ledger must distinguish proposed estimates, reserved resources, contributions, consumed resources, refunds/salvage, and settled outcomes. A generated estimate or model statement is not an inventory fact.
- Reservation, consumption, contribution settlement, topology creation, project completion, and service activation must have defined atomicity and retry semantics. A failed or replayed command cannot duplicate resources, topology, or service.
- A collaborator may leave or become unavailable without orphaning the project. Remaining residents can reassign work under current authority; otherwise the project can pause, recover, or terminate with ledgered consequences.
- Project and world growth limits must be explicit, versioned, enforceable by the runtime, and observable. Avoid fixed arbitrary global caps in client code; do not permit unbounded per-resident or per-project expansion.

### Commissioned utility

- Commissioning requires a service definition with runtime-verifiable preconditions, effects, users/permissions, capacity or availability, resource costs, failure/degradation behavior, and observable outcomes.
- A service must produce a measurable world benefit for other residents (for example, accessible workspace, production output, storage capacity, energy supply, transport access, or communication reach). Decorative activity, currency accumulation without utility, and generated dialogue do not satisfy this requirement.
- Service availability is derived from canonical commissioned state and actual resource/maintenance state. Godot animation and resident explanations cannot activate a service.
- This specification does not invent a service catalog or recipe system. Their versioning, resource provenance, exchange/allocation, maintenance costs, and evaluation measures need their own contracts and compatibility review.

### Topology history and clients

- Every accepted topology transition must be attributable, ordered, idempotent, durable, and replayable with the originating world, project, rules/catalog, and actor identity bound under the relevant privacy and access contracts.
- A topology revision advances only on a committed semantic change. State settlement, event history, and revision advancement must agree at the same world head.
- Clients consume permissioned complete snapshots and versioned ordered topology notifications. A notification may be an invalidation that causes clients to fetch an exact-head snapshot; clients must never treat a partial affected-ID list as a complete map.
- A client that lacks a required version, sees a gap or digest mismatch, or cannot fetch the correct audience-scoped snapshot retains the last verified view as stale and keeps unverified geometry noninteractive.
- Historical replay reconstructs the same canonical graph and service availability from recorded versions and ordered outcomes. Geometry is a rebuildable projection, not migration input or evidence of truth.
- Public WATCH omits hidden rooms, private connections, credentials, private Controller cognition, and undisclosed project information. Every projection is explicitly reviewed against current redaction rules.

## Candidate lifecycle states

A future state machine may distinguish the following semantic phases; the RFC must define names and transitions:

| Phase | Meaning | World consequences |
|---|---|---|
| Proposed | A resident presents a possible outcome and design | No resource or topology change |
| Authorized | Preconditions and scoped authority are accepted | Project record and permitted reservations may exist |
| In progress | Validated tasks are being executed | Only settled work and costs have canonical consequences |
| Blocked / recovering | A dependency, resource, collaborator, or assumption prevents progress | No repeated debit; residents can inspect cause and choose a bounded recovery |
| Ready for validation | Declared tasks appear complete | No new route or service until authoritative checks pass |
| Commissioned | Structural, access, resource, service, and settlement checks succeed | New connected topology and service effects become available atomically |
| Failed / abandoned | Valid recovery is exhausted or project is ended | Settled history remains; unconsumed reservations follow explicit settlement rules |
| Decommissioned | A previously commissioned facility is retired | Service ends, topology follows explicit access/dependency rules, history and identity remain resolvable |

This table describes candidate phases, not canonical states. A subsequent RFC must make every state transition explicit, including competing projects, stale heads, collaborator failure, partial completion, invalid design, recovery, abandonment, decommissioning, and retry.

## Required acceptance criteria for the normative RFC

1. **Identity and authority:** only authorized Agent Players and any accepted institutions can initiate or contribute; HumanPrincipals cannot use Player mutations. Authorization is rechecked at each consequential transition.
2. **Valid spatial addition:** new places/routes have unique stable IDs, reference valid templates and ports, obey geometry and graph invariants, do not overlap or dangle, stay within active limits, and connect to an authorized entry.
3. **Useful completion:** no room, route, or service is traversable/available before authoritative commissioning. A commissioned facility has a validated service effect and a measurable consumer-facing outcome.
4. **Resource integrity:** all resources are conserved across acquisition, reservation, production, transport, consumption, failure, salvage, and maintenance. Concurrent or retried work cannot double-spend or create stock.
5. **Persistent project recovery:** process restart, model upgrade, network loss, collaborator departure, and stale client do not lose project state, settled contributions, resident identity, or meaningful history.
6. **Replay and sync:** deterministic replay produces the same canonical topology and service state; reconnect and event-gap recovery converge to an exact authorized head without invented activity.
7. **Projection:** Godot maps semantic identifiers and catalogued topology to coherent, navigable scenes; missing assets use safe fallback; generated presentation cannot alter topology or consequences.
8. **Privacy and security:** malformed proposals, unauthorized hidden targets, replayed commands, identity spoofing, resource exhaustion, and client-supplied geometry are rejected or contained. Public WATCH data follows explicit redaction policy.
9. **Migration safety:** an isolated rehearsal preserves source histories and identities, records any derivation/version boundary, and can roll back without rewriting production. No current hosted world is migrated by acceptance of this spec.
10. **Research evidence:** acceptance scenarios record runtime/spec/client/catalog/model versions, random seed, authoritative inputs/outcomes, repeated trials where stochastic, and limitations. Fixture validation alone is not runtime or release evidence.

## Contract and migration questions for RFC review

- Should the canonical model add only rooms and routes, or also versioned regions/sites? How does it remain compatible with ADR-007 atomic rooms?
- Does canonical state store spatial footprints, or only stable semantic topology while a deterministic versioned map projection stores coordinates?
- Which topology operations are allowed after commissioning: extension, route changes, upgrades, closure, repair, decommissioning? What happens to residents, inventory, commitments, and projects in affected rooms?
- How is authorization represented for an unowned frontier site, a public facility, an institution, or competing projects? What approval rule avoids an omniscient central coordinator?
- What is the exact funding and settlement contract, including reservation expiry, contribution attribution, resource provenance, refunds, loss, salvage, and insolvency?
- Which services are in v1 and what authoritative measure proves each is useful? How do services consume resources and degrade safely?
- What event and snapshot version domains are needed? Can an ordered invalidation plus full exact-head snapshot reuse current synchronization rules, or is a new replay/sync contract required?
- What hash/canonicalization algorithm is supported consistently by runtimes and clients, including Unicode, integer bounds, and schema evolution?
- Which current public WATCH and native/browser clients can negotiate or fail closed on topology versions?
- What is the safe new-world and migration path? Current documentation does not establish authority to expand the existing hosted map live.
- Which world-level and per-project expansion limits are calibrated from simulation and resource-cost evidence rather than arbitrary constants?

## Alternatives

- **Client-only procedural construction:** rejected. It creates a separate non-authoritative map and cannot support canonical navigation, persistence, replay, or shared resident use.
- **Unbounded model-generated geometry or code:** rejected. It is untrusted, permits invalid topology and resource exhaustion, and risks executable payloads and client/runtime divergence.
- **Treat existing CONNECT as topology creation:** rejected. The accepted action only pins an existing reciprocal exit on a route_link; it does not create rooms, passages, or new map authority.
- **Manual Godot scene per resident project:** rejected as the default expansion path. It prevents resident-created facilities from being represented through semantic catalogs and does not scale to validated procedural expansion. Reusable authored asset kits remain appropriate as presentation assets.
- **Promote topology by rewriting a live map:** rejected. Semantic changes require explicit version, migration, recovery, and rollback boundaries; no production migration follows from this proposal.

## Review and verification plan

The RFC package should include closed machine-readable schemas for canonical topology, project/reservation/resource transitions, template/limit catalogs, event distribution, client snapshot negotiation, and service behavior. Include positive and negative fixtures for ID collisions, dangling or incompatible ports, overlap, disconnected access, hidden topology, quotas, stale heads, duplicate requests, partial failures, missing assets, service outage, replay, and rollback. Cross-language canonicalization tests must cover the actual numeric/string domain the schemas allow.

Before runtime implementation, obtain independent contract/security review and validate against the current event catalog, persistence schema, Agent Gateway, replay, Godot projection, resource economy, and RFC-0120. Then implement in an isolated integration world. Qualification requires the resident-led construction and world-expansion demonstrations, a useful service consumed by another resident, persistence/reconnect/replay, adversarial malformed-proposal tests, and repeated trials against the current baseline. No concept asset, passing schema test, or local client-only scene substitutes for authoritative end-to-end evidence.

## Non-goals

- Shared human participation, human Player identity, human world actions, or Scenario G.
- Replacing the authoritative runtime with Godot, Orin, a graph database, or client simulation.
- Changing existing construction or CONNECT semantics without a reviewed RFC.
- Defining service catalogs, production recipes, trade pricing, institutional governance, or a new action/event schema in this proposal.
- Migrating or mutating the current hosted world.
- Claiming resident agency, useful construction, topology expansion, or release readiness from proposal artifacts alone.
