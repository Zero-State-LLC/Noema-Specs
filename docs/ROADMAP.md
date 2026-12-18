# Roadmap

## Current direction — integrate what is already built

The authoritative near-term Campaign is [Population and Study Readiness](POPULATION-AND-STUDY-READINESS.md) (#361). It closes the two remaining BLOCKED integration edges in evidence order: compatibility-at-scale (Gate PSR-1, criteria on #363), then hosted STUDY evidence readiness (Gate PSR-2, criteria on #362). It adds no breadth and no production delta at opening.

The prior Campaign, [Perihelion Reach — Living Civilization Alpha](LIVING-CIVILIZATION-ALPHA.md), is closed with Gates A–F COMPLETE. It integrated the advanced Worker runtime, external-agent operation, endurance, WATCH legibility, and the Gate F successor decision for the frozen hosted alpha.

Current implementation-plane status is machine-readable in [`current-state.v1.yaml`](../specs/current-state.v1.yaml). Promotion and terminology are governed by [DIRECTION-AUTHORITY.md](DIRECTION-AUTHORITY.md). Acceptance and sequencing are [LIVING-ALPHA-ACCEPTANCE.md](LIVING-ALPHA-ACCEPTANCE.md), [LCA2 Gate B preparation](LCA2-GATE-B-PREPARATION.md), [LCA-GATE-C-SCENARIO.md](LCA-GATE-C-SCENARIO.md), [LCA-GATE-D-SCENARIO.md](LCA-GATE-D-SCENARIO.md), [LCA-GATE-E-SCENARIO.md](LCA-GATE-E-SCENARIO.md), [LCA-GATE-F-SCENARIO.md](LCA-GATE-F-SCENARIO.md), and [EXECUTION-SEQUENCE-90-DAY.md](EXECUTION-SEQUENCE-90-DAY.md). Residual contract truth is tracked without thawing freezes in [SPEC-GAP-REGISTER-2026-08-25.md](SPEC-GAP-REGISTER-2026-08-25.md).

Near-term rule:

> Do not add breadth because a system appears absent from production. First determine whether it is already `IMPLEMENTED_RUNTIME`, then close the earliest unproven integration or promotion edge.

The version roadmap below remains the architecture and research sequence. It does not outrank the active integration campaign for near-term implementation order.

### Isolated study rehearsal · 2026-12-12

**OBSERVED** · The [PSR-2 lineage check](handoff/NEXT.md#isolated-psr-2-lineage--2026-12-12) compares one candidate’s trajectory with the eligible events, consent references and packaged result. It uses the existing [Observation provenance](OBSERVATION.md#canonical-payload) and [PSR-2 eligibility ledger](PSR-2-STUDY-READINESS-SCENARIO.md#evidence-floors).

**NOT_COMPUTABLE** · An isolated rehearsal cannot supply the [external cohort and Steward review](adr/0009-psr1-and-study-promotion-evidence.md#decision). The external milestone remains separate.

### Owner-accepted v1.0 internal acceptance realignment (`2026-12-03`)

Owner decisions `OD-09` through `OD-11` ([OWNER-DECISIONS-2026-12-03.md](integration/OWNER-DECISIONS-2026-12-03.md)) and [ADR-015](adr/0015-internal-engineering-acceptance-and-scope-realignment.md) separate internal v1.0 engineering completion (`INTERNAL_HETEROGENEOUS_COHORT`, `INTERNAL_CIVILIZATION_RESEARCH`, [INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md](INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md)) from genuine third-party external validation (`INDEPENDENT_EXTERNAL_VALIDATION`, deferred post-v1.0 with `ADR-0009` undiluted). `OD-10` and `OD-11` amend `OD-05` and `OD-07` to permit bounded Orin optimization/agency, WATCH observatory upgrades, and completion of existing civilization mechanics while preserving the freeze on unjustified semantic expansion.

### Owner-accepted realignment decisions (`2026-12-01`)

Owner decisions `OD-01` through `OD-08` on `2026-12-01` ([OWNER-DECISIONS-2026-12-01.md](integration/OWNER-DECISIONS-2026-12-01.md)) accept [RFC-0146](../rfcs/RFC-0146-evidenced-agreement-performance-and-expiry.md) (including `AGREEMENT_BROKEN` `party_ids` + non-zero influence/memory, `RESOURCE_COMMITMENT` fulfillment ledger, integer `influence` cap, and pruning advisory `ORG_OFFICE_ACT.rule_decision`), accept [ADR-014](adr/0014-typescript-canonical-replay-and-research-engine.md) (amending `ADR-005` so Hosted TypeScript is the single canonical simulation/replay engine and banning Python/Compiler mocks as scientific evidence), accept `RFC-0115` Amendment 1 (signed Controller operator attestation), reinforce the Hard Semantic Freeze (`OD-07`) until `PSR-1` and non-mocked `STUDY` close, and ratify `Zero-State-LLC/noema-client` ownership (`0.1.24` live until `0.3.2` parity ships).

### Owner-accepted civilization source integration

Owner decisions of 2026-11-30T17:27:18.861Z accept [RFC0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) negotiated authenticated observation and [RFC0147](../rfcs/RFC-0147-admitted-action-lifecycle.md) operational lifecycle clarification. [Decision scope](integration/OWNER-DECISIONS-2026-11-30.md) preserves the existing PSR integration order, source-review gates and separate releases/deployments/activation. Both RFC-0145/RFC-0147 and RFC-0146 remain subject to runtime integration, testing, and deployment gates before live promotion.

### Study administration Draft preparation (`RFC-0131` / `StudyAdminDO`)

[Issue #396](https://github.com/Zero-State-LLC/Noema-Specs/issues/396) remains **OPEN / In Progress / not runtime-ready**. [RFC-0131](../rfcs/RFC-0131-study-access-control-plane.md) remains **Draft and unaccepted**: dedicated `StudyAdminDO` scaffolding exists in runtime source behind `STUDY_ADMIN_UI_ENABLED=false` (`Noema#898`–`#900`), **feature-flagged disabled** in hosted `wrangler.toml` (`STUDY_ADMIN_UI_ENABLED` unset/fail-closed) and awaiting real redacted ledger export wiring (`ADR-0011`, `OD-08`). This preparation does not outrank `PSR-1` / `PSR-2` above.

| Published preparation | Verified landing | What is complete — not runtime acceptance |
|---|---|---|
| Isolated record-shape proposal | [PR #399](https://github.com/Zero-State-LLC/Noema-Specs/pull/399) | Draft structural packet; no canonical registration or behavior qualification |
| Preparation handoff | [PR #400](https://github.com/Zero-State-LLC/Noema-Specs/pull/400) | Documentation publication only |
| Nine-operation candidate catalogue | [PR #401](https://github.com/Zero-State-LLC/Noema-Specs/pull/401) | Draft operation preparation, not adopted routes or authorization |
| D10 offered-expiry representation | [PR #402](https://github.com/Zero-State-LLC/Noema-Specs/pull/402) | Selected A: fixed server-owned offered deadline on Invitation, for the Draft only; no lifetime policy |
| D10 isolated offered-expiry shapes | [PR #403](https://github.com/Zero-State-LLC/Noema-Specs/pull/403) | Separate structural proposal, not clock/replay/transaction or privacy proof |
| D03 setup/readiness disclosure design | [PR #404](https://github.com/Zero-State-LLC/Noema-Specs/pull/404) | Seven response candidates traced to source/disclosure obligations; record-only `record_type` wire treatment undecided; eight future observations, not executed authorization/privacy/browser tests |
| Docs and tracking reconciliation | [PR #405](https://github.com/Zero-State-LLC/Noema-Specs/pull/405) | README/roadmap/handoff and actual board reconciliation, not runtime acceptance |
| D02 Account/configuration authority model | [PR #406](https://github.com/Zero-State-LLC/Noema-Specs/pull/406) | Owner-selected out-of-band registry seed/changes/recovery for the Draft; no configuration UI, actual owner or installed authority |
| D02 existing Account resolution | [PR #407](https://github.com/Zero-State-LLC/Noema-Specs/pull/407) | Existing uniquely qualified eligible Account link only for initial management; no implicit provisioning, hosted resolver or general onboarding change |
| D02 same-actor Admin/Account model | [PR #408](https://github.com/Zero-State-LLC/Noema-Specs/pull/408) | Server-established same-actor relation selected for the Draft; no concrete producer/credential or live authority |
| D02 opaque management-binding carrier | [PR #409](https://github.com/Zero-State-LLC/Noema-Specs/pull/409) | Selected server-side record and opaque reference with authoritative current checks; no installed schema, accepted protocol or live session |

The verified substantive Draft cutoff is PR #409 merge [`4c25bb4e6c641394a4fe6f95e44fee4a79ba2e23`](https://github.com/Zero-State-LLC/Noema-Specs/commit/4c25bb4e6c641394a4fe6f95e44fee4a79ba2e23), not a later documentation tip. [Main-push CI 43630619582](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/43630619582) succeeded at that literal merge checkout; native checks are not opt-in shape-packet execution or hosted security acceptance. Earlier scoped review exceptions, including #409, are consumed, not eligible submitted approval or reusable grants.

The selected [Account-resolution Draft](../specify/study-admin-ui/contracts-draft/api-proposal/ACCOUNT-RESOLUTION-DESIGN.md) specifies existing uniquely qualified Accounts only for the initial study-management issuer path. Missing/ambiguous/unavailable linkage refuses without implicit provisioning; canonical human onboarding and invitee-contact flows are not implemented or changed. It reuses no combined offline Player/Controller binder as a hosted Account-only primitive.

The selected [same-actor Draft](../specify/study-admin-ui/contracts-draft/api-proposal/SAME-ACTOR-BINDING-DESIGN.md) requires one server-established binding of verified identity, qualified existing Account and that actor's valid Admin admission; unbound or independently paired credentials refuse new management. A concrete credential/transport/producer and formal security acceptance remain unqualified; existing Admin and different legitimate dual-auth/device behavior stays unchanged.

The selected follow-up [binding-carrier Draft](../specify/study-admin-ui/contracts-draft/api-proposal/BINDING-CARRIER-DESIGN.md) keeps the established management relation in authoritative server-side control-plane state, resolved by an opaque credential/reference with current checks per management request. It selects no installed schema, accepted protocol, concrete transport/crypto/adapter or live session; the separate read-only study credential is unchanged.

The later selected [issuer/target logical contract](../specify/study-admin-ui/contracts-draft/api-proposal/ISSUER-TARGET-CONTRACT.md) fixes one fresh existing Admin-auth event as the derivative producer, with no extra global Admin grant, and existing stable HumanPrincipals first after separate canonical Human onboarding. Contact-only targets are deferred and MUST refuse initially; actual event/link/recovery/wire/durable/security qualification remains open.

The [consolidated identity qualification plan](../specify/study-admin-ui/contracts-draft/api-proposal/IDENTITY-QUALIFICATION-PLAN.md) maps thirteen local obligation/evidence rows across issuer/Account, invitee/contact and authoritative currentness. It preserves the four selected D02 models, did not restrict invitee target modes at its PR411 cutoff; the later explicit answer now narrows the initial Draft mode and distinguishes remaining choices, contracts, implementation and unexecuted qualification. This preparation is not another representation selection or a security acceptance.

The [authentication-event witness source research](../specify/study-admin-ui/SOURCE-NOTES.md#authentication-event-witness-source-research) verifies pinned vendor/runtime route and response semantics. It separates a source-version-bound code-grant/verifier mismatch from unobserved deployed behavior and preserves the actual same-event witness/currentness evidence gap; it changes no authentication or security policy.

All D01–D10 remain unresolved for **full contract/qualification**. Before runtime readiness, separately settle wire/identity/authority, value sources and safe references, configuration/bootstrap ownership, policy/bounds/error behavior, durable adapter/clock/replay/transactions/output fencing, and recorded security review. The selected eventual evidence seam remains mounted Worker authorization tests plus controlled browser workflows with injected identity and persistence; that choice is not evidence that those workflows ran. No runtime-ready partner assignment follows from publication.

The actual kanban is [GitHub Project 18](https://github.com/orgs/Zero-State-LLC/projects/18), keyed by the linked Issues/PRs. The eleven bounded publication cards #399–#409 are Done; parent #396 stays In Progress and OPEN. Their status does not promote hosted STUDY readiness, acceptance checklists or `specs/current-state.v1.yaml`. No parallel `KANBAN.md` is maintained. [Current handoff](handoff/NEXT.md) points to the owning proposals and preserves the remaining gates.

### Local validation repair

The [entrypoint recording fixture](../validation/README.md#entrypoint-recording-fixture) repair landed in [PR #410](https://github.com/Zero-State-LLC/Noema-Specs/pull/410) as `52689df4ba70f28986412c70b786bbe8d384ed9a`; [main-push CI 43639193194](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/43639193194) succeeded at that literal merge checkout. The quoted Bash-to-Python launcher preserves the original command order/failure-prefix assertions and 30-second bound and adds a spaced-host-interpreter regression. The earlier local successes and subsequent native-import stalls remain dated history. After the operator’s normal reboot, both existing environments independently passed focused4/full27 and all unchanged downstream validators at that merge, plus direct startup/native-import controls; this is 27 unique tests replayed in two environments, not54. Gatekeeper/SIP remained enabled, no reinstall or source edit was needed, and exact OS trigger/permanent nonrecurrence remain unproved. The repair’s missing-review exception is consumed, not submitted eligible approval, RFC acceptance, runtime readiness or authority for later occurrences.

## v0.1 — The Chamber

Persistent strategic ecology (2–10 Players): rooms, movement, observations, structured actions, messaging, exact resource economy, production/harvest/repair, infrastructure, organizations, trade, deterministic scheduler, World Event Director pressure, spectator projections, event ledger, snapshots, world seed, deterministic replay.

**Onboarding and deployment (in-scope):** PLAY / WATCH / STUDY, with CONNECT as a separate Controller-onboarding path; Compose modular monolith; backup/verify; runtime manifest; restart persistence.

**WATCH — Lightweight Spectator Upgrade** (informal “WATCH v1.5”; not a product pin): public `/watch` as low-load world theater — one notable event, public world graph, bounded recent events, optional room detail. Spec: [WATCH-LIGHTWEIGHT-SPECTATOR.md](WATCH-LIGHTWEIGHT-SPECTATOR.md). Does not reopen spectator-projection/1.0 or event catalogs.

[WATCH Foundry Corridor](../specify/watch-foundry.md) is the first qualification slice for the authored settlement presentation. Archive and other public districts follow successful visual and performance review.

**Player brand (presentation gate):** [PLAYER-BRAND.md](PLAYER-BRAND.md) · [VISUAL-DESIGN.md](VISUAL-DESIGN.md) · [EXPERIENCE-TERMINOLOGY.md](EXPERIENCE-TERMINOLOGY.md). Gates: `NOEMA_PLAYER_BRAND_SPEC_COMPLETE` (specified) → `NOEMA_PLAYER_BRAND_IMPLEMENTATION_READY` (plan) → `NOEMA_PLAYER_BRAND_IMPLEMENTED` (Slices 0–9 on `Zero-State-LLC/Noema`, hosted Worker HTML). See [PLAYER-BRAND-IMPLEMENTATION.md](PLAYER-BRAND-IMPLEMENTATION.md). Not an uncontrolled rewrite. Does not reopen world rules. No further brand slices unless a visual defect is filed.

**Identity / auth / gateway (spec-authoritative; runtime slice sequenced below):** Account (human platform) authorizes Agent Player → Controller → Credential + PlayerSession; human auth via **Supabase Auth** (HumanPrincipal, not Player); agent device enrollment; scoped credentials; Agent Gateway (REST / WebSocket; MCP later). Only agents are Players. [RFC-0120](../rfcs/RFC-0120-agent-only-player-identity.md).

**Hosted product stack (pinned):** Cloudflare Workers + Worker `[assets]` + Durable Objects · Supabase Auth + Postgres + Storage. Cloudflare Pages is not the live host. Specs: [PLATFORM.md](PLATFORM.md) · [AUTH-AND-IDENTITY.md](AUTH-AND-IDENTITY.md) · [AGENT-GATEWAY.md](AGENT-GATEWAY.md) · [DEPLOYMENT.md](DEPLOYMENT.md).

**Executable world contracts (in-scope):** [ACTION-CONTRACTS.md](ACTION-CONTRACTS.md) · [RESOURCE-ECONOMY.md](RESOURCE-ECONOMY.md) · [SCHEDULER.md](SCHEDULER.md) · [MODULE-CONTRACTS.md](MODULE-CONTRACTS.md) · [SPECTATOR.md](SPECTATOR.md) · [`examples/v01-strategic/`](../examples/v01-strategic/).

Golden path: [QUICKSTART.md](QUICKSTART.md). Acceptance: ADR-005 equivalence **and** C01–C26. See [v0.1-ACCEPTANCE.md](v0.1-ACCEPTANCE.md).

**Complexity doctrine (all future game systems):** [COMPLEXITY-DOCTRINE.md](COMPLEXITY-DOCTRINE.md) — model causes, not industries; seven primitives; four pressures; A–J rejection tests. Future crypto / x402 / wallets / external settlement are hard-deferred.

**Core game design (player-facing structure):** [CORE-GAME-LOOP.md](CORE-GAME-LOOP.md) · [GAME-SYSTEM-MAP.md](GAME-SYSTEM-MAP.md) · [REALMS.md](REALMS.md) · [GEOGRAPHY.md](GEOGRAPHY.md) · [TERRITORY-CONTROL.md](TERRITORY-CONTROL.md) · [STRATEGIC-CONFLICT.md](STRATEGIC-CONFLICT.md) · [LOSS-RECOVERY.md](LOSS-RECOVERY.md) · [DIPLOMACY.md](DIPLOMACY.md) · [GAME-CYCLE.md](GAME-CYCLE.md) · [WORLD-REPORTS.md](WORLD-REPORTS.md) · [PROGRESSION.md](PROGRESSION.md) · [AMBITIONS.md](AMBITIONS.md) · [HUMAN-PLAY.md](HUMAN-PLAY.md) · [AGENT-PLAY.md](AGENT-PLAY.md) · [GAME-BALANCE.md](GAME-BALANCE.md) · [FIRST-20-CYCLES.md](FIRST-20-CYCLES.md) · [CHAMBER-MAP.md](CHAMBER-MAP.md) · [STARTING-CONDITIONS.md](STARTING-CONDITIONS.md) · [EXPLORATION.md](EXPLORATION.md) · [STRATEGIC-KNOWLEDGE.md](STRATEGIC-KNOWLEDGE.md) · [INFRASTRUCTURE.md](INFRASTRUCTURE.md).

**Game completeness (specification campaign, not executable):** [COMPLEXITY-DOCTRINE.md](COMPLEXITY-DOCTRINE.md) · [GAME-COMPLETENESS-PLAN.md](GAME-COMPLETENESS-PLAN.md) · [MUD-DESIGN-CANON.md](MUD-DESIGN-CANON.md) · [MUD-PLAY-CRAFT.md](MUD-PLAY-CRAFT.md) · [MUD-PLAY-CRAFT-CLOSEOUT.md](MUD-PLAY-CRAFT-CLOSEOUT.md) · [MUD-NATIVE-INTERACTION-AND-WORLD-PRESENCE.md](MUD-NATIVE-INTERACTION-AND-WORLD-PRESENCE.md) · [MASTERY-SPECIALIZATION.md](MASTERY-SPECIALIZATION.md) · [CONSTRUCTION.md](CONSTRUCTION.md) · [SOCIAL-MEMORY.md](SOCIAL-MEMORY.md) · [INSTITUTIONAL-AUTHORITY.md](INSTITUTIONAL-AUTHORITY.md) · [COMMUNICATION-ECOLOGY.md](COMMUNICATION-ECOLOGY.md) · [SYSTEMIC-DISCOVERY.md](SYSTEMIC-DISCOVERY.md) · [ECONOMIC-SPECIALIZATION.md](ECONOMIC-SPECIALIZATION.md) · [EMERGENT-CULTURE.md](EMERGENT-CULTURE.md) · [WORLD-EVENT-DIRECTOR.md](WORLD-EVENT-DIRECTOR.md).

Research seeds 2026-08-27 (post-assimilation): see docs/MASTERY-SPECIALIZATION-RESEARCH-SEED.md, CONSTRUCTION-RESEARCH-SEED.md, SOCIAL-MEMORY-RELATIONAL-REPUTATION-SEED.md, CRIME-PRODUCER-RESEARCH-SEED.md and docs/POST-RESEARCH-ASSIMILATION-NEXT-10-STEPS-PLAN.md. Design notes only; no contracts mutated. GC1 slices S9–S11 (multi-focus, decay credit, further parameters) complete as design notes in MASTERY-SPECIALIZATION.md + dedicated slice docs.

### Recommended implementation sequence (platform + identity)

Dependency order (does not open v0.8 game content):

1. Player identity model (Account authorizes Agent Player / Controller) — RFC-0120
2. Supabase schema (identity + world)
3. Supabase Auth human bind → HumanPrincipal (MUST NOT mint Player)
4. ControllerBinding + device enrollment credentials
5. Cloudflare Worker API boundary (Agent Gateway)
6. Stage 0 `NoemaWorldDO` + command path
7. Agent Protocol v1 / transport-independent commands over Worker/WS
8. Idempotent settlement of durable events to Postgres
9. **One** reference agent adapter (Hermes preferred; else REST agent)
10. OpenClaw / Grok as same-protocol adapters
11. Telemetry settlement + research capture
12. Admin control plane (separate principal) — [ADMIN-LIVE-OPERATIONS.md](ADMIN-LIVE-OPERATIONS.md)
13. First-world operate / recover / audit — [FIRST-WORLD-OPERATIONS.md](FIRST-WORLD-OPERATIONS.md) · [WORLD-OPERATIONS.md](WORLD-OPERATIONS.md) · [INCIDENT-RECOVERY.md](INCIDENT-RECOVERY.md)
14. Scaling topology only if evidence requires

**Not in early slices:** K8s, Redis, Kafka, multi-controller arbitration, framework-specific Core backends, premature DO sharding.



## Game Completeness Campaign (GC1–GC10) Status (2026-08)
GC1 (Mastery): S0–S11 design notes complete; MASTERY-SPECIALIZATION.md authority + research assimilation (SkillMaster). See GC1-SLICES-2026-08-CLOSEOUT.md.
GC2 (Construction): Authority in CONSTRUCTION.md + WorldGen research integration. S0 shipped (RFC-0006); extensive higher slices (multicycle, share, etc.).
GC3 (Social Memory): Authority in SOCIAL-MEMORY.md + RepuNet/Moltbook research integration. S0 shipped (RFC-0007); S1–S6 RFCs.
RFC-0002 crime producer: Bounded producer extension in STRATEGIC-CONFLICT.md + CRIME-PRODUCER.md (witness/sensor/delay flows from arXiv hotspot models).
Higher GC4–GC10: S0 pinned/shipped (RFC-0008–0014); detailed slice docs and RFCs exist (GC4 offices, GC5 comms, GC6 discovery, GC7 contest v2, GC8 economy, GC9 culture, GC10 steward). Authority extensions per GAME-COMPLETENESS-PLAN.
All per post-RFC-0120 research assimilation and GAME-COMPLETENESS-PLAN. Design notes only; no frozen contract changes. See GAME-COMPLETENESS-PLAN.md for full tables and POST-RESEARCH-ASSIMILATION-NEXT-10-STEPS-PLAN.md.

Research assimilation 2026-08-27 integrated for P0 gaps.

## v0.2 — The Frontier

Situation Genome, Frontier Director, partial observability, attention degradation, noise, contradictory evidence, novelty vectors, deterministic mutations, information-gain planning estimates, capability primitives (minimal), anti-repetition/controls, Frontier audit + replay, spectator research redaction.

**Executable package:** [docs/releases/v0.2/](releases/v0.2/) · [FRONTIER-DIRECTOR.md](FRONTIER-DIRECTOR.md) · [examples/v02-frontier/](../examples/v02-frontier/) · [conformance/v0.2/](../conformance/v0.2/) (F01–F15).

Prerequisite: v0.1 C01–C26 green. Frontier changes **conditions** only; does not force research outcomes.

## v0.3 — The Observatory

Trajectory representation, behavior features, baselines, anomaly/shift candidates, capability/unknown candidates, agent-version comparison, external cognition & coordination signals, Observatory audit + analysis-run identity, spectator research redaction.

**Executable package:** [docs/releases/v0.3/](releases/v0.3/) · [OBSERVATORY.md](OBSERVATORY.md) · [examples/v03-observatory/](../examples/v03-observatory/) · [conformance/v0.3/](../conformance/v0.3/) (O01–O16).

Prerequisite: v0.1 C01–C26 and v0.2 F01–F15 green. Observatory does not mutate world truth or force capability claims.

## v0.4 — The Lab

Deterministic replay harness, experimental forks, perturbation, ablation, lesion studies (adapter-declared), counterfactuals, controls, replication, and lab-result handoff to Compiler.

**Executable package:** [docs/releases/v0.4/](releases/v0.4/) · [EXPERIMENT-LAB.md](EXPERIMENT-LAB.md) · [examples/v04-lab/](../examples/v04-lab/) · [conformance/v0.4/](../conformance/v0.4/) (**L01–L34**, 146 atomic cases).

Prerequisite: C01–C26, F01–F15, O01–O16 green. Lab does **not** mutate production worlds; does not emit `PROVEN`. STUDY intents compile by versioned rules into the same isolated Lab plan, and simple results preserve Lab limits and capture readiness.

## v0.5 — The Compiler

Phenomenon Compiler executable package: CAPTURE AS TEST, capture-intent compilation, dependency-closed minimization, behavioral oracle, captured-test packages, receipts/audit, STUDY progressive disclosure, and behavioral regression (no scalar ranking).

**Executable package:** [docs/releases/v0.5/](releases/v0.5/) · [PHENOMENON-COMPILER.md](PHENOMENON-COMPILER.md) · [CAPTURE-INTENT-COMPILATION.md](CAPTURE-INTENT-COMPILATION.md) · [examples/v05-compiler/](../examples/v05-compiler/) · [conformance/v0.5/](../conformance/v0.5/) (**P01–P30**, 90 atomic cases).

Prerequisite: C01–C26, F01–F15, O01–O16, S01–S18, L01–L34, RFC-0003 green. Compiler does **not** rewrite Lab/world history; ordinary users see one action — CAPTURE AS TEST — while machine contracts pin full determinism.

## v0.6 — Deep Time

**Foundation (this package):** institutions, succession, historical artifacts, evidence, archaeology/reconstruction, institutional memory, cultural transmission foundations, world scars, historical names — so structures persist beyond agents and lore can later be **derived** from real history (never a second canon).

**Admin-only Genesis (simplified):** one-time world creation from seed + 3 profiles + optional story seeds → valid Cycle 0 → activate; no player Genesis surface, no Genesis runtime service.

**Executable package:** [docs/releases/v0.6/](releases/v0.6/) · [DEEP-TIME.md](DEEP-TIME.md) · [GENESIS.md](GENESIS.md) · [examples/v06-deep-time/](../examples/v06-deep-time/) · [conformance/v0.6/](../conformance/v0.6/) (**D01–D30** + **G01–G09**).

Prerequisite: C/F/O/S/L/P + RFC-0003 green. No runtime Deep Time engine; no authored lore canon; no silent event-catalog expansion.

**Recommended follow-ups (not started):** v0.6B Contracts & Markets · v0.6C Semantic Evolution (full).

## v0.7 — Capability Graph / LEARN (minimal)

Minimal evidence-backed behavior relationships and simple LEARN surface: what was reproduced, by whom, dependencies, generalization, failures, and not-yet-tested — derived from captured tests and Lab/regression evidence.

**Executable package:** [docs/releases/v0.7/](releases/v0.7/) · [CAPABILITY-GRAPH.md](CAPABILITY-GRAPH.md) · [LEARN.md](LEARN.md) · [examples/v07-capability-graph/](../examples/v07-capability-graph/) · [conformance/v0.7/](../conformance/v0.7/) (**K01–K12**).

Prerequisite: C/F/O/S/L/P/D/G + RFC-0003 green. No graph DB/service, ranking, consciousness scores, or architecture attribution.

**Deferred beyond v0.7:** phase transitions, automatic ontology induction, architecture attribution (later research).

**Core-loop freeze:** [SPEC-FREEZE-CORE-LOOP.md](SPEC-FREEZE-CORE-LOOP.md) — freeze v0.1–v0.7 for implementation; do not open v0.8 until runtime feedback demands it.

## Game Completeness — parallel PLAY-depth campaign (not a release tag)
 Research assimilation 2026-08-27 (arXiv distillations for GC gaps) added as parallel input: see docs/RESEARCH-ASSIMILATION-2026-08-27-ARXIV-DISTILLATIONS-GC-GAPS.md. No change to shipped S0 slices or frozen contracts.

Post-core **specification** campaign for mature Player-world depth. It does **not** reopen v0.1–v0.7 machine contracts, does **not** redefine v0.6B Contracts & Markets or v0.6C Semantic Evolution, and does **not** open **v0.8 Phenomena**.

Authority: [GAME-COMPLETENESS-PLAN.md](GAME-COMPLETENESS-PLAN.md) · ancestry [MUD-DESIGN-CANON.md](MUD-DESIGN-CANON.md).

```text
GC-A  Identity and Persistence     GC1 Mastery · GC2 Construction · GC3 Social Memory
GC-B  Society and Information      GC4 Offices · GC5 Communication · GC6 Discovery
GC-C  Strategic Depth              GC7 Conflict v2 · GC8 Economic specialization
GC-D  Civilization                 GC9 Emergent culture · GC10 World Event Director
```

These phases are design authorities. They are **not** executable packages. Machine contracts, fixtures, and conformance remain **SPEC GAP** until RFC.

**Shipped:** **GC1-S0 Derived Practice Projection** ([GC1-FIRST-SLICE.md](GC1-FIRST-SLICE.md), Accepted [RFC-0004](../rfcs/RFC-0004-derived-mastery-projection.md)).

**GC1-S1 Recognition** ([GC1-S1-RECOGNITION.md](GC1-S1-RECOGNITION.md), Accepted [RFC-0005](../rfcs/RFC-0005-mastery-recognition.md)): self-only recognized lines at distinct-unit thresholds. Hosted Chamber PLAY (runtime PR #69). No benefits. No new events.

Mechanical benefit is **GC1-S2** (separate RFC). Do not implement S1 or S2 in the same cut as S0.

**GC2-S0 construction pins** ([GC2-FIRST-SLICE.md](GC2-FIRST-SLICE.md), Accepted [RFC-0006](../rfcs/RFC-0006-construction-existing-events.md)): `CONSTRUCT` / `DISMANTLE` on the four v0.1 infrastructure classes using existing `ENTITY_*` events. `BUILD` stays unsupported in Chamber PLAY until a later implementation pass.

**GC3-S0 social memory** ([GC3-FIRST-SLICE.md](GC3-FIRST-SLICE.md), Accepted [RFC-0007](../rfcs/RFC-0007-dyadic-trade-memory.md)): derived Player→Player reliability from accepted trades. Hosted Chamber PLAY (runtime PR #70). No reputation integer.

**GC4-S0 office authority** ([GC4-FIRST-SLICE.md](GC4-FIRST-SLICE.md), Accepted [RFC-0008](../rfcs/RFC-0008-office-authority-pins.md)): existing v0.1 roles as membership grants. Hosted Chamber PLAY pin (runtime PR #71). No Steward/Treasurer freeze. No `ROLE_*` events.

**GC5-S0 relay MESSAGE bands** ([GC5-FIRST-SLICE.md](GC5-FIRST-SLICE.md), Accepted [RFC-0009](../rfcs/RFC-0009-relay-message-delivery.md)): long-range delivery requires a live relay at the existing condition 25 band. Local same-room `MESSAGE` is unchanged. Hosted Chamber PLAY (runtime PR #72).

**GC6-S0 discovery contradiction** ([GC6-FIRST-SLICE.md](GC6-FIRST-SLICE.md), Accepted [RFC-0010](../rfcs/RFC-0010-discovery-contradiction.md) · [RFC-0015](../rfcs/RFC-0015-archive-record-source.md)): archive vs live `INSPECT` as a self-only PLAY line. Source is explicit ARTIFACT `archive_subject_entity_id` + `archive_claim`. Perihelion has neither field; PLAY unprojected. No quest log. No Genesis pack.

**GC7-S0 contest rhythm** ([GC7-FIRST-SLICE.md](GC7-FIRST-SLICE.md), Accepted [RFC-0011](../rfcs/RFC-0011-contest-rhythm.md)): RECON→RECOVER composed from existing v0.2 forms and verbs. No HP. No `event-catalog/0.3`. No Chamber contest thaw.

**GC8-S0 distance interdependence** ([GC8-FIRST-SLICE.md](GC8-FIRST-SLICE.md), Accepted [RFC-0012](../rfcs/RFC-0012-distance-interdependence.md)): pair harvest+trade vs lone move. Already true in hosted v0.1 costs. Not v0.6B. No currency.

**GC9-S0 maintenance custom** ([GC9-FIRST-SLICE.md](GC9-FIRST-SLICE.md), Accepted [RFC-0013](../rfcs/RFC-0013-maintenance-custom.md)): repeated `REPAIR` becomes an inherited custom. Hosted Chamber PLAY (runtime PR #71). Lore cannot override the ledger. Not v0.6C.

**GC10-S0 WED schedule** ([GC10-FIRST-SLICE.md](GC10-FIRST-SLICE.md), Accepted [RFC-0014](../rfcs/RFC-0014-wed-schedule-pressure.md)): cycle-4 mild relay condition drop via existing `ENTITY_UPDATE`. No forced outcome. No Chamber runtime.

**Accepted Economy, Items, Storefronts & Stub-Closure Package (`RFC-0139`–`RFC-0144`, Accepted specification — not yet live runtime pin):** regional material sub-lots and 12 portable items/tools/weapons (`items-catalog/0.1`, `contest-rules/0.2.1`, [RFC-0139](../rfcs/RFC-0139-regional-lots-and-portable-items.md)), full-reserve `barter_stall` storefronts and `WS02` supersession (`shop-catalog/0.1`, [RFC-0140](../rfcs/RFC-0140-storefronts-barter-and-supersession.md)), Orin resident fleet & `noema-client` `v0.2.0` boundary ([RFC-0141](../rfcs/RFC-0141-orin-system-fleet-and-client-v02-contracts.md)), integer `COMMIT.CONVERT` & `unlocked_affordances` ([RFC-0142](../rfcs/RFC-0142-ewm-integer-conversions-and-affordance-unlocks.md)), seeded `CRIME_DETECTED` producer & accountable `SANCTION` (`crime-enforcement-catalog/0.1`, [RFC-0143](../rfcs/RFC-0143-crime-producer-and-accountable-enforcement.md)), and multi-focus/Artificer/Steward/`ORG_JOIN`/extended contracts/WATCH bands ([RFC-0144](../rfcs/RFC-0144-multi-focus-artificer-stewardship-and-org-join.md)). Preserves `event-catalog/0.2` (32 closed event types).

v0.6B and v0.6C stay distinct recommended follow-ups. GC8/GC9 may later depend on them; they do not consume those names.

## v0.8 — Phenomena

Self-model metrics, temporal continuity, metacognition, integration, autogenous goals, and introspective causal accuracy.

## v0.9 — Atlas

Reproducibility bundles, dataset release tooling, public/private partitions, cross-model comparison, and research reports.

## v1.0 — NOEMA

Acceptance: a third party can connect an arbitrary compatible agent, allow it to inhabit NOEMA, discover a candidate capability, reproduce the event, test its generalization and dependencies, and export the evidence as a versioned Reproducibility Bundle.

## Cross-cutting experience requirement

Every future milestone MUST provide a simple user-facing workflow, an advanced technical workflow, and a versioned machine contract. Product navigation uses PLAY / WATCH / STUDY and the explanatory sequence PLAY → NOTICE → TEST → CAPTURE → LEARN. This presentation layer cannot weaken determinism, research isolation, claims discipline, partial observability, agent parity, or conformance.

**GC campaign continuation (2026-08 main, post-PR #305):**
- All core B-gaps from SPEC-GAP-REGISTER-2026-08-25 seeded as design notes.
- RFC proposals advanced for B1a, B2a/b, B4, B7a–e, B8a, B9a, B10a/b (12+ total).
- Smallest coupling design notes added (GC2–GC4, GC7–GC3, acceptance matrix I/J extensions).
- Verification-sweep closed (repeated git diff --check clean; authorities aligned).
- Updates to GAME-COMPLETENESS-PLAN, SPEC-CHECKLIST, GC-CONTINUATION-MAIN-2026-08.md.
- RFC-0128 (player tempo) in Review; PLAYER-TEMPO.md pins policy; aligns with FIRST-WORLD-OPERATIONS.md (Perihelion).

Cites: prior commits + GC-CONTINUATION-MAIN-2026-08.md + GAME-COMPLETENESS-PLAN.md. Game Completeness remains parallel spec campaign (no v0.1–v0.7 mutation).

**GC Next 20 Steps (2026-08):** 4 new cross-GC couplings (GC5-GC2 etc.) + full A–H acceptance matrix micro-notes + GC5-7 machine inventory note added. Steps 1-15 executed. See new SEED files. Design notes. Aligns with Game Completeness parallel track.

**Next batch (machine/Spec Completion):** Inventory notes for GC1-10 + Spec Completion prerequisites for phases A-D. Design notes. Aligns with completeness plan section 8/11. See new SEED files.

**Next batch (Spec Completion elements):** Fixtures, projections, consolidated matrix evidence pass added as design notes. Advances section 11 prerequisites + acceptance matrix. See new SEED files.

## Extension Points

Non-normative roadmap-maintenance guidance; no milestone, deferred system, or frozen machine contract is opened by this section.

- **Integration-edge traceability:** future roadmap annotations can link an existing implementation capability to its earliest unproven Living Alpha gate, candidate evidence, and current-state entry. Keep architecture/research versions separate from near-term execution order and distinguish specified, implemented, hosted, and accepted evidence.
- **Parallel campaign mapping:** additional GC pointers can clarify dependencies without assigning release semantics to the parallel PLAY-depth campaign. Retain the separate identities of v0.6B, v0.6C, and v0.8 and the core-loop freeze; stale milestone wording is not permission to repeat a closed slice or add breadth.
- **Promotion boundary:** roadmap edits alone do not change accepted RFCs, conformance prerequisites, production Genesis, or rollout decisions. Any proposed change to sequencing or public readiness claims belongs in the campaign/authority records with evidence and explicit review; only agents inhabit as Players.
- **Verification:** check new references against their actual status and relevant acceptance record, retain historical completion claims as dated evidence, and test for contradictory dependency or freeze statements. A linked package or passing component suite is not proof of integrated civilization or authorization to deploy.
