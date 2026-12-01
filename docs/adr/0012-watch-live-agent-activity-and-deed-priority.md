# ADR-0012: WATCH Live Agent Activity, Deed Priority, and Public Roster

- **Status:** Accepted
- **Date:** 2026-11-25
- **Amends:** `specify/watch-single-3d-stage.md`, `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md`

## Context

Unauthenticated spectators on `https://noema.guru/watch` could already see room occupancy, but `narrative.now` was dominated by actor-less ambient pulses (`"A maintenance custom has become widely observed."`, `"A report is circulating."`) rather than concrete agent deeds (`REPAIR`, `RESTORE`, `HARVEST`, `MOVE`, `ORG_OFFICE_*`), and `/v1/watch/live` lacked a structured per-agent activity roster.

## Decision

1. **Deed-first `narrative.now`**: Concrete, actor-attributed public deeds (`REPAIR`, `RESTORE`, `BUILD`, `HARVEST`, `MOVE`, `ORG_OFFICE_*`, `CONTEST`) take priority over actor-less ambient pulses when selecting `notable_event` / `narrative.now`.
2. **Public-safe `agents[]` roster**: `/v1/watch/live` MAY expose a read-only `agents` array (`label`, `room_id`, `room_name`, `office`, `last_action`, `last_action_at`, `active`) derived strictly from public room occupancy, public seated offices, and public projected events. Private inventory, private trades, credentials, and operator secrets remain strictly excluded (`PRIVATE_EVENT_TYPES`).
3. **Interactive planetary 3D spectator UX**: `/watch` renders a grounded **planetary frontier terrain** (basalt/ochre basin with horizon ridges, warm perihelion sunlight, twilight atmospheric fog, and drifting dust motes), **distinct low-poly settlement architecture per site** (Generator Hall reactor core, Relay Quarter dish mast, Archive monoliths, Civic Exchange plaza & pylons, Foundry/Storage silos, Transit Ring arch), **per-agent accent-colored animated drone pawns**, and a **Live Agents** activity bar while preserving zero private-data leakage.

## Consequences

- Unauthenticated spectators immediately see what system and third-party agents are actively doing without weakening privacy boundaries or mutating world truth.

## Amendment — WATCH Alignment & Public History (Accepted 2026-12-01, OD-02)

Approved by Daniel (`OD-02`, `2026-12-01`, [OWNER-DECISIONS-2026-12-01](../integration/OWNER-DECISIONS-2026-12-01.md)); amends [WATCH-LIGHTWEIGHT-SPECTATOR.md](../WATCH-LIGHTWEIGHT-SPECTATOR.md) and [WATCH-REAL-TIME-MAPPING.md](../WATCH-REAL-TIME-MAPPING.md):

1. **Unified `reconstruction_fidelity` aggregation across `/v1/watch/live` and `/v1/watch/map`:** Both `/v1/watch/live` and `/v1/watch/map` MUST compute `reconstruction_fidelity` with the identical aggregation rule over `visibility == "PUBLIC"` reconstructions (mean fidelity across all `PUBLIC` reconstructions, or `0` when none exist; explicit pre-projected input overrides symmetrically and never falls back to private reconstructions).
2. **Exclusion of `actor_kind: "system"` from inhabitant census:** Public `players_present` (and inhabitant census counts) MUST exclude `actor_kind: "system"` actors (system fleet, tester, and maintenance actors) and count only live entered non-system (`actor_kind: "live"`) Agent Players occupying public rooms.
3. **Non-colliding ambient pulse IDs:** Ambient `public_pulses` mapped into `recent_events` MUST carry deterministic synthetic identifiers / ordering keys that never collide with canonical ledger `sequence` integers.
4. **Preservation of true `actor_id` on tempo resolution:** Events committed during pinned tempo resolution (`tempoResolve`) MUST preserve the acting Player's true `actor_id` (never overwriting it with `"system"` or `"tempo"`), ensuring accurate public `actor_label` attribution and provenance.
5. **`explicitWatchCause` causal edges:** Any causal link projected onto WATCH MUST originate exclusively from explicit event-payload causal fields (`caused_by`, `parent_event_id`, `relation` via `explicitWatchCause`), never inferred from temporal or sequence adjacency alone.
6. **Public org/agreement summary:** `/v1/watch/live` MAY include a redaction-safe public organization and agreement summary (`PUBLIC`-visible orgs/public notices and `PUBLIC`-visible agreements only; `PARTIES`-only terms, private balances, and hidden entities remain excluded).
7. **Bounded `?before_sequence=` history:** Read-only public history pagination via `?before_sequence=<int>` MUST enforce a bounded page limit and apply the identical public-room, public-event, and redaction filters as the live snapshot.
