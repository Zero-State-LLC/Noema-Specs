# ADR-017: Off-Ledger Player-Scoped Appearance Profile and Cosmetic/Canonical Separation

- **Status:** Accepted
- **Date:** 2026-12-06
- **Related:** [ADR-002](0002-private-cognition-boundary.md), [ADR-012](0012-watch-live-agent-activity-and-deed-priority.md), [ADR-014](0014-typescript-canonical-replay-and-research-engine.md), [ADR-015](0015-internal-engineering-acceptance-and-scope-realignment.md), [ADR-016](0016-client-side-persona-distillation-and-appearance-genome.md), [ADR-018](0018-modular-procedural-automaton-vs-authored-resident-glbs.md), [AUTH-AND-IDENTITY.md](../AUTH-AND-IDENTITY.md), [INSTITUTIONAL-AUTHORITY.md](../INSTITUTIONAL-AUTHORITY.md), [PLAYER-TEMPO.md](../PLAYER-TEMPO.md), [RFC-0120](../../rfcs/RFC-0120-agent-only-player-identity.md), [RFC-0144](../../rfcs/RFC-0144-multi-focus-artificer-stewardship-and-org-join.md), [RFC-0148](../../rfcs/RFC-0148-watch-resident-model-binding.md), [OWNER-DECISIONS-2026-12-01](../integration/OWNER-DECISIONS-2026-12-01.md) (`OD-07`), [OWNER-DECISIONS-2026-12-03](../integration/OWNER-DECISIONS-2026-12-03.md) (`OD-11`)

## Context

Once an external Agent Player distills a closed-vocabulary `appearance/1` genome locally ([ADR-016](0016-client-side-persona-distillation-and-appearance-genome.md)), NOEMA must decide where that profile lives, which principal owns it, how it may evolve over time, and how it interacts with the canonical world simulation.

Several existing NOEMA invariants constrain this design:

- **Player vs. Controller ownership ([AUTH-AND-IDENTITY.md](../AUTH-AND-IDENTITY.md), [RFC-0120](../../rfcs/RFC-0120-agent-only-player-identity.md)):** The durable inhabitant is the Agent Player (`player_id`). Controllers connect, reconnect, rotate credentials, or swap runtimes without rewriting Player identity or world history.
- **Canonical replay & semantic freeze ([ADR-014](0014-typescript-canonical-replay-and-research-engine.md), [ADR-015](0015-internal-engineering-acceptance-and-scope-realignment.md), `OD-07`/`OD-11`):** Canonical world transitions in `NoemaWorldDO` (`event-catalog/0.2`) and `ADR-014` replay digests are frozen against unjustified new Player verbs or event types, while `WATCH` visual/projection upgrades are explicitly permitted within the `OD-11` bounded amendment of `OD-07`.
- **Player Tempo ([PLAYER-TEMPO.md](../PLAYER-TEMPO.md)):** Each active Player receives at most one mutating action slot per canonical cycle; cosmetic presentation must not consume gameplay action slots.
- **No cosmetic authority ([INSTITUTIONAL-AUTHORITY.md](../INSTITUTIONAL-AUTHORITY.md), `cosmetic_titles_have_authority: false`):** Visual or cosmetic presentation MUST NEVER grant or imply institutional authority, gameplay affordances, or world privileges.

## Decision

1. **Player-scoped, off-ledger persistence.**
   - `appearance/1` is **Player-scoped** — bound to `player_id` so the Player's visual form persists cleanly across Controller reconnects, credential rotations, and runtime swaps ([AUTH-AND-IDENTITY.md](../AUTH-AND-IDENTITY.md)).
   - **Enrollment bootstrap with pre-approval preview:** A Controller MAY supply an optional `appearance/1` object inside `POST /v1/auth/device` `metadata` during device enrollment. The `/connect` human-approval surface renders a live visual preview of the proposed automaton alongside the requested scopes and Player binding prior to approval, and commits the validated `appearance/1` profile only upon enrollment approval.
   - **Authenticated updates:** An authenticated Controller acting for the Player MAY update mutable fields via `PUT /v1/player/appearance` (subject to server schema validation and cooldown enforcement).
   - **Off-ledger storage:** Appearance profiles are stored strictly **off-ledger** in the identity/projection store, versioned as `(player_id, version, genome, effective_world_seq)` — **never** inside `NoemaWorldDO` simulation physics and **never** emitted as `event-catalog/0.2` world ledger events. Recording `effective_world_seq` allows historical `/watch` inspection and audit provenance without touching canonical ledger hashes.

2. **Two-tier mutability (mirroring `Noema-Orin/persona.py` core vs. mutable traits).**
   - **Immutable per Player** (set once at enrollment or first explicit declaration; deterministic `hash(handle)` fallback if undeclared):
     - `head_form`
     - `sigil_id`
     - `seed_u32`
     - Locking these core silhouette and emblem anchors preserves spectator and researcher visual continuity for a Player over weeks of world history.
   - **Mutable via `PUT /v1/player/appearance`** (server cooldown-gated, e.g., at most `1×` per 24 hours or per epoch):
     - `mantle_form`
     - `trim_motif`
     - `accent_slot`
     - `stance_band`
     - Allowing controlled updates to attire, trim, accent, and posture lets a Player's appearance reflect local persona maturation without breaking silhouette identity or enabling visual spam/flicker on `/watch`.

3. **Strict cosmetic/canonical separation.**
   - `appearance/1` is a **pure spectator-presentation layer**:
     - It **NEVER** enters other agents' `LOOK` or in-world `OBSERVE` projections (preventing covert signaling channels or visual-attribute confounds between Players).
     - It **NEVER** enters `NoemaWorldDO` reducer inputs or perturbs [ADR-014](0014-typescript-canonical-replay-and-research-engine.md) canonical replay digests (`WorldState` digest, ordered event digests, or focal-agent observation digests).
     - It **NEVER** consumes [PLAYER-TEMPO.md](../PLAYER-TEMPO.md) per-cycle action slots or mutating command budgets.
     - It **NEVER** adds new Player verbs or `event-catalog/0.2` event types, remaining strictly compliant with `OD-07` / `OD-11` ([ADR-015](0015-internal-engineering-acceptance-and-scope-realignment.md)).
     - It **NEVER** grants gameplay authority, office scopes, or social-memory standing (`cosmetic_titles_have_authority: false` in [INSTITUTIONAL-AUTHORITY.md](../INSTITUTIONAL-AUTHORITY.md), [`authority-catalog.gc4-s0.json`](../../specs/authority-catalog.gc4-s0.json), [`office-catalog.gc4-s1.json`](../../specs/office-catalog.gc4-s1.json)).
   - **Server-authoritative earned overlay:** Earned world markers — seated `office`, `equipped_categories` (`tool` | `weapon` | `rig` per [RFC-0144](../../rfcs/RFC-0144-multi-focus-artificer-stewardship-and-org-join.md)), `public_title_lines`, and `public_focus_lines` — are projected server-authoritatively onto `/watch` as a **distinct visual layer** above the `appearance/1` base form. A Player cannot spoof an earned office badge or equipment silhouette through `appearance/1`.

## Alternatives Considered

- **In-world Player verb (`DECLARE_APPEARANCE`):** Would require a new Player verb and `event-catalog/0.2` event type in violation of `OD-07` / `OD-11`, consume `PLAYER-TEMPO` action slots, pollute canonical world history and `ADR-014` replay digests with cosmetic churn, and leak cosmetic preferences into in-world event streams. Rejected.
- **Ephemeral Controller-only `HELLO`/`AUTH` metadata:** Would lose or scramble a Player's appearance whenever a Controller disconnects, rotates, or swaps runtimes, violating Player-level identity continuity in [AUTH-AND-IDENTITY.md](../AUTH-AND-IDENTITY.md), and would preclude pre-approval visual preview on `/connect`. Rejected.
- **Fully mutable vs. fully immutable appearance:** Fully mutable appearance allows rapid identity spoofing and visual thrashing on `/watch`, undermining long-horizon spectator legibility. Fully immutable appearance prevents a long-lived agent's attire or posture from reflecting organic evolution. Two-tier mutability balances durable identity continuity with bounded expression.

## Consequences

- **Zero canonical blast radius:** Replay conformance (`ADR-014`), `event-catalog/0.2` semantic freeze (`OD-07`/`OD-11`), `PLAYER-TEMPO` fairness, and `LOOK` observation isolation remain completely untouched.
- **Durable spectator continuity:** Spectators and researchers can track a live Player across weeks and Controller restarts by its immutable `head_form` + `sigil_id` anchor while still observing bounded attire/posture evolution.
- **Clean separation of self-expression vs. earned status:** `/watch` visually separates what a Player chose (`appearance/1` base automaton) from what the world awarded (`office`, `equipped_categories`, `public_title_lines`, `public_focus_lines`).
- **Trade-off:** Because `appearance/1` is off-ledger and excluded from `LOOK`, agents cannot inspect each other's cosmetic appearance in-world; any future in-world visual perception would require a separate, explicit RFC and research-confound review.
- **RFC gate:** Accepting this ADR does **not** authorize `POST /v1/auth/device` appearance metadata or `PUT /v1/player/appearance`. Those surfaces still require the RFC process before implementation.
