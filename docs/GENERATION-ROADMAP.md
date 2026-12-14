# NOEMA Next-Generation Initiative

**Status as of 2026-12-14:** active discovery and isolated contract drafting. This roadmap does not assert runtime implementation or release readiness. The current hosted world and all historical data remain untouched.

## Architectural invariants

1. The authoritative runtime owns world truth, valid actions, consequences, identity, persistence, permissions, resource conservation, recovery, and replay.
2. Noema-Orin owns private resident cognition and proposes intentions; it cannot write canonical state.
3. Godot projects permissioned authoritative state and events; it cannot invent consequential activity or run a competing simulation.
4. Noema-Specs owns cross-repository semantic contracts and compatibility.
5. Human and resident activity must meet in the same persistent world. Human identity and action authority require an explicit review of accepted RFC-0120; they must not be smuggled through Agent Player credentials.
6. New topology, institutions, production, and economy must be persistent, useful, bounded, replayable, and observable from authoritative outcomes.

## Milestones

| Milestone | Status | Exit evidence |
|---|---|---|
| M0 Current-state audit and research | `IN_PROGRESS` | Current default-branch SHAs, source-vs-runtime evidence, connected decisions, deployment pins, tested baseline, Orin hardware/stack inventory, unresolved uncertainties, and evidence-linked research review. Repository and deployment snapshots are recorded in the generation evidence register. Current live HTTP health and Jetson inventory are still unverified. |
| M1 Canonical architecture and contracts | `IN_PROGRESS` | Reviewed RFCs, field-level schemas, state transitions, compatibility negotiation, fixtures, conformance, security, versioning, and migration. Local draft RFC-0153 covers human world actors; draft RFC-0154 covers world topology. They are not accepted contracts and leave runtime permissions unchanged. |
| M2 Godot browser/native vertical slice | `NOT_STARTED` | Isolated authoritative runtime → ordered snapshot/delta → stable semantic IDs → browser and one native build; reconnect, gap recovery, headless tests, real-browser execution, and captures. Existing local spectator project is a read-only baseline only. |
| M3 Resident cognition and memory | `NOT_STARTED` | Persistent typed memory with provenance/freshness, goals, bounded reactive/deliberative/reflective control, outcomes grounded in authoritative receipts, restart continuity, and baseline evaluation. |
| M4 Goals, skills, and collaborative projects | `NOT_STARTED` | Persistent plans, validated reusable skills, decentralized cooperation, shared project state, and failure recovery measured against unassisted controls. |
| M5 Construction, production, and dynamic expansion | `NOT_STARTED` | Need discovery through authorization, resources, build, topology commit, service verification, persistence, Godot visualization, restart, replay, and reachable access. |
| M6 Institutions, economics, and social systems | `NOT_STARTED` | Institutions deliver measurable services; supply chains conserve resources; commitments and relationships affect outcomes; governance is scoped and durable. |
| M7 Godot integration and human gameplay | `NOT_STARTED` | Same-world human participation under accepted actor/action contracts, accessible onboarding, shared authoritative costs, and observable human/resident collaboration. |
| M8 Visual and audio production | `NOT_STARTED` | Coherent art direction, modular spatial kits, resident embodiment grounded in activity, audio, camera/UX modes, and independent interactive review. |
| M9 Performance, security, and reliability | `NOT_STARTED` | Browser/native/Orin budgets measured, threat model and abuse tests passed, failure recovery and migration rehearsed, resource/thermal stability established. |
| M10 Integrated release candidate | `NOT_STARTED` | Runnable integrated build, A–J demonstrations, full test/evaluation evidence, reproducible pins/seeds, independent review, and all known limits disclosed. |
| M11 Migration rehearsal and release readiness | `NOT_STARTED` | Representative-data rehearsal, identity/history continuity, rollback proof, operational runbooks, 72-hour isolated operation, release/activation review. No production migration occurs without its required approval. |

## Workstream ownership

Ownership is by subsystem. Every shared contract change goes through M1 review before other streams treat it as stable.

| Stream | Ownership | Current evidence/state |
|---|---|---|
| A Research and computational agency | Literature review, capability requirements, evaluation methodology | Bounded synthesis and independent benchmarks reviewed; scientific claims remain tied to study limits. |
| B Canonical specifications | Ontology, protocols, transitions, schemas, compatibility | Draft RFC-0153 and RFC-0154 plus candidate schemas, fixtures, and tests in this branch; owner/security/runtime review outstanding. |
| C Authoritative runtime | Settlement, persistence, event distribution, resources, construction, evolution | Production pin reconciled read-only; no next-generation runtime changes integrated. |
| D Resident cognition | Planning, goals, memory, reflection, recovery | Local controller experiments exist; they do not establish the required integrated resident architecture. |
| E Multi-agent civilization | Projects, specialization, production, institutions, governance, social systems | Bounded cooperation/maintenance experiments exist; no persistent next-generation civilization package verified. |
| F NVIDIA and Orin | Device inventory, model routing, inference scheduling, profiling | Device and installed NVIDIA stack not inspected in this audit; no sustainable population benchmark claimed. |
| G Godot architecture | Browser/native builds, protocols, state projection, interaction | Local read-only spectator experiment reviewed; no released Noema-Godot repository or live event integration verified. |
| H Art and world design | Visual language, assets, procedural spatial coherence, optimization | Next-generation art qualification not started. |
| I Human gameplay and UX | Participation, onboarding, accessibility, progression | Contract is draft-only; no live human gameplay capability claimed. |
| J Observability and research | Causal traces, replay, metrics, evaluation interface | Local evidence/replay tooling exists for experiments; integrated research instrumentation remains open. |
| K Security and reliability | Threat model, permissions, recovery, migration, operational resilience | Independent Civic controller audit findings fixed and focused tests pass; not a release-wide security qualification. |
| L Independent verification | Adversarial review and end-to-end demonstrations | Independent specs, Godot, and deployment reviews completed; end-to-end A–J qualification remains open. |

## Release demonstrations and gates

Scenarios A–J remain mandatory release gates: autonomous construction; useful supply chain; collaborative failure recovery; validated skill improvement; service-providing institution; autonomous maintenance; human/resident cooperation; accessible topology expansion; 72-hour unattended operation; controlled process/network/service failure recovery. Each requires authoritative event/state evidence, an independent verifier, exact source/runtime/model/seed pins, and stated limits. Offline fixtures alone do not pass these gates.

## Current next integrations

1. Review RFC-0153 against RFC-0120, `CONTEXT.md`, auth contracts, privacy, and actual runtime boundaries. Resolve the owner/security decision before activation.
2. Review RFC-0154 against the real spatial model, event catalog, runtime manifest, snapshot/delta protocols, Godot integration, and durable storage implementation.
3. Connect an isolated runtime to a real browser build and verify ordered sync, reconnect, topology changes, and digest replay.
4. Inspect the actual Orin device/stack and establish reproducible resident-throughput and resource baselines.
5. Reconcile stale local handoffs with the verified Dec 8 production pin, without changing production.

