# M1 Shared Inhabitation and World Expansion Contracts

**Status:** review draft. These proposals do not change accepted runtime authority.

This package advances the next-generation initiative from the broad [generation intent](../../intent/2026-12-14-shared-inhabitation-and-world-expansion.md) into two independently reviewable contract proposals:

- [RFC-0153](../../rfcs/RFC-0153-human-world-actors.md) proposes a consented human world actor with identity distinct from an Agent Player, versioned capability grants, closed argument schemas, revocation, and research-export separation.
- [RFC-0154](../../rfcs/RFC-0154-versioned-world-topology.md) proposes bounded runtime-authoritative spatial expansion, template-derived footprints, typed exits, privacy-safe topology events, exact-head snapshot recovery, and replayable topology digests.

Schemas and examples in `specs/` and `examples/generation/` are candidate contracts. The `validation/test_human_world_actor_v1.py` and `validation/test_world_topology_v1.py` suites check the proposal's schema and selected semantics; they are not runtime conformance. The Unicode topology digest fixture is also checked by `node validation/check_topology_digest_cross_language.mjs examples/generation/world-topology-expansion.json`.

These proposals leave service catalogs, operational service predicates, project escrow, material reservation, atomic contribution settlement, authoritative implementation, browser/native synchronization, migration, and the mandatory end-to-end demonstrations as subsequent gates. No human action, topology mutation, or production deployment is authorized by this package.
