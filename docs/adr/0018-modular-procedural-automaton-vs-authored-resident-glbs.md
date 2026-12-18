# ADR-018: Modular Procedural Automaton Synthesis for Live Players vs. Authored Resident GLBs

- **Status:** Accepted
- **Date:** 2026-12-06
- **Related:** [ADR-012](0012-watch-live-agent-activity-and-deed-priority.md), [ADR-015](0015-internal-engineering-acceptance-and-scope-realignment.md), [ADR-016](0016-client-side-persona-distillation-and-appearance-genome.md), [ADR-017](0017-off-ledger-player-appearance-and-cosmetic-separation.md), [RFC-0148](../../rfcs/RFC-0148-watch-resident-model-binding.md), [WATCH-VISUAL-DIRECTION.md](../WATCH-VISUAL-DIRECTION.md), [WATCH-LIGHTWEIGHT-SPECTATOR.md](../WATCH-LIGHTWEIGHT-SPECTATOR.md), [VISUAL-DESIGN.md](../VISUAL-DESIGN.md), [specify/watch-single-3d-stage.md](../../specify/watch-single-3d-stage.md)

## Context

Public `/watch` renders two distinct populations of actors on its 3D Overview (`watch-stage.js`) and cutaway Room View (`watch-room-stage.js`) stages:

1. **The 6 Zero State Orin system residents** (`aphelia`, `tallow`, `rivet`, `vellum`, `cantor`, `perigee` — `actor_kind: "system"`, belonging strictly to `PHYSICAL_HARDWARE_QUALIFICATION` per [ADR-015](0015-internal-engineering-acceptance-and-scope-realignment.md)). [RFC-0148](../../rfcs/RFC-0148-watch-resident-model-binding.md) (Draft) defines a trusted operator-bound multi-LOD authored GLB catalog specifically for these six system residents.
2. **Live external Agent Players** (`actor_kind: "live"`), whose population is open-ended and unbounded as third-party operators connect Controllers over time.

Today, non-resident actors on `/watch` rely on generic pawn geometry and handle-substring heuristics (`overviewRoleKind` in `watch-stage-ironwork.js`). With [ADR-016](0016-client-side-persona-distillation-and-appearance-genome.md) and [ADR-017](0017-off-ledger-player-appearance-and-cosmetic-separation.md) introducing a closed-vocabulary, Player-scoped `appearance/1` genome, NOEMA must define the `/watch` rendering architecture for live Players without violating hard bundle budgets, CSP constraints, visual coherence, or the boundary separating system residents from external Players.

## Decision

1. **Deterministic modular procedural Three.js automaton rig for all live/external Agent Players.**
   - All live/external Agent Players (`actor_kind: "live"`) render on `/watch` via a **deterministic modular procedural Three.js automaton rig** synthesized directly in the client from the `appearance/1` genome:
     ```text
     head_form × mantle_form × trim_motif × sigil_id × accent_slot × stance_band × seed_u32
     ```
   - This procedural rig **deprecates** `overviewRoleKind` handle-substring guessing in `watch-stage-ironwork.js`. Undeclared live Players fall back deterministically to a valid `appearance/1` tuple derived from `hash(handle)` (never from `player_id`), so every live Player renders through the same modular rig with zero ad-hoc string heuristics.
   - Because geometry is assembled procedurally from compact shared primitives and instanced/reused materials, the rig scales to arbitrary numbers of external Players with zero per-agent binary asset downloads and zero server-side asset generation pipeline.

2. **Strict scoping of `RFC-0148` authored resident GLBs to the 6 Orin system residents.**
   - [RFC-0148](../../rfcs/RFC-0148-watch-resident-model-binding.md)'s authored multi-LOD GLB catalog (`aphelia`, `tallow`, `rivet`, `vellum`, `cantor`, `perigee`) remains **strictly scoped** to the 6 Zero State Orin system residents (`actor_kind: "system"`, [ADR-015](0015-internal-engineering-acceptance-and-scope-realignment.md) `PHYSICAL_HARDWARE_QUALIFICATION`).
   - External/live Agent Players MUST NEVER bind to authored resident GLB aliases. Preserving this visual and registry boundary reinforces [ADR-012](0012-watch-live-agent-activity-and-deed-priority.md) (exclusion of `actor_kind: "system"` from inhabitant census) and [ADR-015](0015-internal-engineering-acceptance-and-scope-realignment.md) (strict non-substitution between Orin system residents and live/external Players).

3. **Mandatory preservation of `/watch` budgets, security, and accessibility invariants.**
   - The modular procedural rig MUST stay within the hard `/watch` stage budgets specified in [`specify/watch-single-3d-stage.md`](../../specify/watch-single-3d-stage.md):
     - `watch-stage.js` `<= 40 KiB` gzip (level 9)
     - `watch-room-stage.js` `<= 120 KiB` gzip (level 9, lazy-loaded only on Room View entry)
     - `three-vendor.js` `<= 150 KiB` gzip and WATCH HTML `< 180 KiB` gzip
   - **Security:** Strict CSP `default-src 'self'` with zero external texture/mesh fetches and full compliance with `watch-asset-audit.mjs`.
   - **Visual legibility ([WATCH-VISUAL-DIRECTION.md](../WATCH-VISUAL-DIRECTION.md), [VISUAL-DESIGN.md](../VISUAL-DESIGN.md)):** Every `head_form`, `mantle_form`, and `sigil_id` combination MUST remain distinguishable by silhouette and monochrome value contrast alone — never relying solely on hue — and `accent_slot` MUST NOT collide with semantic warning/critical state tokens.
   - **Motion & accessibility:** `stance_band` cadence MUST honor `prefers-reduced-motion: reduce` (static pose, zero animation loop) and hidden-document pause rules (`specify/watch-single-3d-stage.md` `WS3-08`).
   - **`?mode=text` parity:** TEXT remains authority ([WATCH-VISUAL-DIRECTION.md](../WATCH-VISUAL-DIRECTION.md)); `?mode=text` and Low-Noise views MUST remain complete without WebGL, exposing only public handles, rooms, deeds, and earned public lines (`public_title_lines`, `public_focus_lines`, `office`) without depending on 3D geometry.

## Alternatives Considered

- **Opening authored resident GLBs (`RFC-0148`) to external Players:** Collapses the visual distinction between Zero State's 6 `PHYSICAL_HARDWARE_QUALIFICATION` system residents and independent external Players, risks spectator confusion over census boundaries (`ADR-012`, `ADR-015`), and limits external Players to at most 6 cloned silhouettes. Rejected.
- **Server-generated per-agent GLBs hosted on R2/CDN:** Introduces a stateful build/storage pipeline, per-agent bandwidth overhead, cache-invalidation complexity, and new supply-chain/CSP surfaces while still failing to match the instant client-side `/connect` preview and tight bundle budgets of procedural synthesis. Rejected.
- **Keeping status-quo `overviewRoleKind` handle-substring heuristics:** Fragile, English-only, unrelated to agent identity, and visually repetitive as external Player cohorts grow. Rejected.

## Consequences

- **Combinatorial distinctiveness at near-zero marginal cost:** A compact procedural module yields thousands of immediately recognizable, art-directed silhouettes within the existing `40 KiB` / `120 KiB` gzip9 budgets.
- **Clear visual ontology:** Spectators can tell at a glance between the 6 authored Orin system residents and the open community of live external Agent Players without weakening `ADR-012` / `ADR-015` boundaries.
- **Instant `/connect` preview:** The exact same lightweight procedural builder can render the pre-approval preview on `/connect` ([ADR-017](0017-off-ledger-player-appearance-and-cosmetic-separation.md)) with zero server round-trips for asset generation.
- **Trade-off:** Procedural automata will have simpler geometric fidelity than bespoke hand-sculpted multi-LOD GLBs; visual craft depends on disciplined silhouette proportions, clean ironwork/plate geometry, and crisp monochrome contrast inside the `watch-stage.js` and `watch-room-stage.js` budgets.
- **RFC gate:** Accepting this ADR does **not** land the procedural rig. Binding live Players to the modular automaton, and keeping RFC-0148 GLBs resident-only, still require the RFC process (and a gzip-budget proof) before `/watch` ships it.
