# Changelog

## [Unreleased]

### Changed

- **RFC-0148 and RFC-0149 in Review (2026-12-02; unaccepted; no runtime or version registration).** Owner decisions: PSR-1 Tier-3 receipts require Admin approval; device-code replay revokes the bound Controller; `ALREADY_REDEEMED`/`EXPIRED` keep HTTP `401`; approvers get no revoke rights; initial approve/deny/preview rate limits. PSR-1 Runbook and Adapter bar now match the Scenario contract's Admin-session route, and the Adapter bar's client baseline defers to `current-state.v1.yaml`. [RFC-0148](rfcs/RFC-0148-single-use-device-redeem-and-credential-custody.md) keeps device codes single-use with atomic redeem, an `ALREADY_REDEEMED` terminal error, revoke-on-replay, hash-only device-code storage and an official-client storage preflight, and rejects a redelivery window. [RFC-0149](rfcs/RFC-0149-connect-approver-eligibility-and-provenance.md) lets any `authorizer` HumanPrincipal or Admin approve, records `approver_id`/`approver_role`/`approver_amr`/`decided_at` on both approval paths, rate-limits approve/deny/preview, and asks the owner to choose the PSR-1 approver-role rule. [Specification and workflows](specify/controller-enrollment-portability.md) from the [intent](intent/2026-12-02-controller-enrollment-portability.md).
- **Controller enrollment field notes and portability intent (2026-12-02; evidence and intent only, no contract change).** A first-party Hermes-skill Controller enrolled on live Worker `d28b974a` from Windows with `noema-client==0.3.3`. [Field notes](docs/evidence/CONTROLLER-ENROLLMENT-FIELD-NOTES-2026-12-02.md) record, with claim labels: seal SHA-256 taken over raw file bytes fails on CRLF checkouts (`NoemaSealError`); a client crash after the device code is `redeemed` burns the human approval; the agent never shows the `controller_id` that `/connect` asks the human to check; and `/connect` sign-in only works in the browser that holds the tab. The [intent](intent/2026-12-02-controller-enrollment-portability.md) proposes pinned seal bytes (clarification, no change to the accepted set), single-use redeem with client storage preflight and revoke-on-replay instead of redelivery, approval binding display, approver role/method provenance, and a non-POSIX credential rule; the protocol and approver changes are subject to later RFC work. The run is first-party and is not PSR-1 Tier-3 evidence. Hygiene: the PSR-1 Quickstart, Operator Handoff and Scenario prose named the historical Worker `43ac5b4e` as live; they now match `specs/current-state.v1.yaml` (`d28b974a`).
- **NOEMA Strategic Realignment Contracts, ADRs, and Pin/Ownership Reconciliation (`2026-12-01`, `OD-01`–`OD-08`).** Recorded Daniel's explicit 2026-12-01 owner decisions in [OWNER-DECISIONS-2026-12-01.md](docs/integration/OWNER-DECISIONS-2026-12-01.md):
  - **Ratified [RFC-0146](rfcs/RFC-0146-evidenced-agreement-performance-and-expiry.md) (`Accepted`):** requires `party_ids` and non-zero influence + `danger_memory`/`deceptive_memory` on all `AGREEMENT_BROKEN` runtime emitters (`party_ids` optional in `specs/event-types.0.2.json` for historical fixtures), defines `RESOURCE_COMMITMENT` fulfillment ledger and `FULFILLED`/`EXPIRED`/`BROKEN` terminal statuses, requires bounded/sunk integer `influence` cap (`Noema#1003`), and prunes advisory-only `ORG_OFFICE_ACT.rule_decision` from agent affordances until execution-bound.
  - **Accepted [ADR-014](docs/adr/0014-typescript-canonical-replay-and-research-engine.md) (amending `ADR-005`):** establishes Hosted TypeScript as the single canonical world/replay/Lab simulation engine, demotes Python `src/noema/` to analysis/packaging CLI, and prohibits `_role_proxy` / `issubset`-only oracle mocks as scientific evidence.
  - **Amended [RFC-0115](rfcs/RFC-0115-sealed-live-attach.md) (`Amendment 1`, `Accepted`):** replaces the fixed single-hash `s0.txt` live-attach lock (`seal.ts`) with signed Controller operator attestation for heterogeneous external `PSR-1` Controllers while permitting optional `prompt_version_hash` disclosure in `STUDY` metadata (`prompt_text` strictly off-wire).
  - **Amended WATCH presentation ([ADR-0012](docs/adr/0012-watch-live-agent-activity-and-deed-priority.md), [WATCH-LIGHTWEIGHT-SPECTATOR.md](docs/WATCH-LIGHTWEIGHT-SPECTATOR.md), [WATCH-REAL-TIME-MAPPING.md](docs/WATCH-REAL-TIME-MAPPING.md)):** unifies `reconstruction_fidelity` aggregation across `/v1/watch/live` and `/v1/watch/map`, excludes `actor_kind: "system"` from inhabitant census, specifies non-colliding ambient pulse IDs, preserves true `actor_id` on tempo resolution, binds `explicitWatchCause`, adds public org/agreement summary, and bounds `?before_sequence=` history.
  - **Hard Semantic Freeze & Pin/Ownership Reconciliation:** codified `2026-12-01` Hard Semantic Freeze in [POPULATION-AND-STUDY-READINESS.md](docs/POPULATION-AND-STUDY-READINESS.md); updated active client ownership to `Zero-State-LLC/noema-client` with anti-drift guard in `validation/validate_direction.py`; reconciled `specs/current-state.v1.yaml` (`as_of: 2026-12-01`, live Worker `8f62f20f-bf98-4b6e-a600-0e40ddae9204`, `0.1.24` live until `0.3.2` ships), `OPERATOR-HANDOFF-PSR1-STUDY.md`, `PSR-1-COMPATIBILITY-AT-SCALE-SCENARIO.md`, `ROADMAP.md`, `VERSIONING.md`, `SPEC-CHECKLIST.md`, and `ADR-0011` (`StudyAdminDO` disabled behind `STUDY_ADMIN_UI_ENABLED=false` awaiting redacted ledger export wiring); changed `specs/hosted-observation.v1.schema.json` `budgets.*` from `number` to `integer`; and scrubbed remaining pre-`RFC-0120` human-Player prose in active harness/client/operations/brand docs.

- **WATCH Chamber stage D6 spectacle amend and RFC-0132 exposure decisions (owner, 2026-11-24 11:09 PM PT; presentation and transport only).** [watch-single-3d-stage.md](specify/watch-single-3d-stage.md) D6 adds event captions, named agent tokens, 3D exit lighting, transport push of the same `watch-live/1.0` snapshot with paced playback, travel along drawn public routes only, 2–4 s MAJOR moments, a tier director (NOTABLE cuts with a 4 s dwell, no interest scoring), static glow, and off-by-default local-only spectator predictions that never leave the browser (RFC-0120). WS3-08, WS3-09 and WS3-A4 are amended to match; Lightweight §14 and §18.6 carry amend notes. [RFC-0132](rfcs/RFC-0132-watch-entity-update-exposure-decisions.md) opens `RESTORE`, `VEST` (institution withheld) and `PROMOTE` on existing projection ids, and keeps `SHARE`, `CONNECT`, `CONSENT`/`CONSENSUS` and `RULE` closed for privacy, topology and duplication reasons. `validate_all.py` gains `check_rfc_0132_watch_entity_update_exposure_decisions`. No protocol, schema or version change; D5's 160 KiB budget is unchanged. [Intent](intent/2026-11-24-watch-stage-spectacle.md).
- **Authentication-event witness source research (unaccepted; no auth change).** [Pinned source evidence](specify/study-admin-ui/SOURCE-NOTES.md#authentication-event-witness-source-research) compares Noema’s code-grant/verifier request with the public Supabase Auth route, response and session contracts. It records source-only incompatibility/retention gaps, not a live production failure, new security policy, accepted version or implementation. Same-event/Account/currentness/durable/security qualification stays unresolved.
- **RFC-0131 issuer/initial-target Draft refinement (unaccepted; no runtime or version registration).** The operator selected a binding derivative of one fresh existing Admin-authentication event with no extra global Admin grant, and existing stable HumanPrincipal targets after separate canonical Human onboarding; contact-only targets are deferred. The [logical contract](specify/study-admin-ui/contracts-draft/api-proposal/ISSUER-TARGET-CONTRACT.md), [Draft RFC](rfcs/RFC-0131-study-access-control-plane.md), UI, catalogue meanings and qualification notes now use one pre-bound intended-principal acceptance rule. This moves proposed normative behavior only: all D01–D10 qualification remains unresolved; no wire/schema/version, live authority or implementation is accepted. Draft-only version/checklist dispositions are recorded in [VERSIONING](docs/VERSIONING.md#rfc-0131-draft-only-disposition) and [SPEC-CHECKLIST](SPEC-CHECKLIST.md#rfc-0131-draft-only-disposition).
- **WATCH Chamber stage D3 amended at implementation (2026-11-11; presentation only).** [watch-single-3d-stage.md](specify/watch-single-3d-stage.md) D3: the public view is per visit. `/watch` no longer reads or writes `noema.watch.mode`. Low noise is the lasting text-only preference, because no rail remains to leave a stored text view. Admin Watch keeps its TEXT / PIXEL choice in that key. Shipped in Noema #872, live Worker `0d17cab5`.
- **WATCH Chamber stage amend accepted (owner, 2026-11-10; presentation only; effective when the runtime ships it).** [watch-single-3d-stage.md](specify/watch-single-3d-stage.md) replaces the public TEXT / PIXEL / MAP rail on `/watch` with one WebGL2 Chamber stage beside the always-present semantic site list ([intent](intent/2026-11-10-watch-single-3d-stage.md)). Decisions:
  - D1: the stage is the default.
  - D2: no second graphical renderer. Failure and Low noise render the list plus the text cartogram, and Admin Watch keeps Phosphor.
  - D3: `?mode=` and `/watch/map` links keep resolving.
  - D4: bounded orbit, zoom and pan with no damping, a Reset view control, and event-born Direct-Camera within the NOTABLE pulse lifetime.
  - D5: one chunk at or under 160 KiB gzip; the measured probe is 142,802 B.

  Amend notes in WATCH-LIGHTWEIGHT-SPECTATOR, WATCH-REAL-TIME-MAPPING, WATCH-VISUAL-DIRECTION, `specify/spec.md` and `watch-fluid-modes.md` keep the shipped rail conformant until then. No protocol, schema or version change: `watch-live/1.0` and `watch-map/1.0` are unchanged.
- **PSR-1 enrollment route chosen (#383; record only; no auth change).** Outside operators enroll through the existing device-code flow with Admin-session approval (as Gate B, `approver_amr=admin_session`). Credentials go directly to the operator's runtime; out-of-band Admin token minting is not this route (it would need an RFC). Two outside operators are available, which meets the ≥2 non-first-party floor with no slack. PSR-1 stays BLOCKED until each has a retained non-secret enrollment receipt.
- **PSR-1 client pin resolved (#382; record change only).** OBSERVED: Noema `spec-compat.json` ships `noema-client==0.1.21` on `main` and at live source `565ccc15`. The Specs record was already correct. The off-pin item was Gate B's 0.1.22 cohort. PSR-1 runs on the shipped pin, and off-pin versions are marked deviations; advancing the pin is optional Noema work. Recorded as `runtimes.production_alpha.official_client_pin` and `active_campaign.psr1_client_version`. `validate_direction.py` asserts they agree. PSR-1 stays BLOCKED on third-party enrollment (#383).
- **PSR-1 and PSR-2 criteria locked (#381; evidence-contract change only; Danny human-yes on merge).** PSR-1 cohort = 6 concurrent Controllers with ≥2 on each integration path. PSR-2 window = Δcycle ≥24 with ≥3 acting independent Players and ≥2 present at the same moment; K ≥20 research-eligible Observations per participating Player and ≥60 in total; N = 1 dossier. The research and ethics steward stays TO NAME. PSR-1 stays BLOCKED on prerequisites: client-pin reconcile (#382) and third-party enrollment (#383). `validate_direction.py` asserts the PSR-1 contract has no TO LOCK and that its active Gate names the open prerequisites.
- **Gate PSR-1 and PSR-2 scenario contracts (#379; evidence contracts only; no normative semantics change).** [PSR-1](docs/PSR-1-COMPATIBILITY-AT-SCALE-SCENARIO.md) requires three integration paths including ≥1 tier-3 (non-Zero-State) Controller, scaled Gate E floors with no wall-clock floor, extended Gate B/E receipts, and the live production pin; MCP excluded. [PSR-2](docs/PSR-2-STUDY-READINESS-SCENARIO.md) is ready-to-host: a separate intervention-free natural-play window, K research-eligible Observations, ≥N offline dossiers, and a dry-run reproducibility bundle; COMPLETE moves `hosted_study_pipeline` BLOCKED → NEXT while `study_hosted` stays BLOCKED. Unevidenced values are `TO LOCK` / `TO NAME`. `validate_direction.py` gains `check_gate_contracts` (every unproven Gate has a linked contract; an active Gate can't leave BLOCKED with unlocked values).
- **Direction: Living Civilization Alpha closed; next Campaign [Population and Study Readiness](docs/POPULATION-AND-STUDY-READINESS.md) opened (#361, spec #377; governance and sequencing only; no normative semantics change; no production delta).** Gate PSR-1 compatibility-at-scale (criteria on #363) then PSR-2 hosted STUDY evidence readiness (criteria on #362); both capabilities stay BLOCKED. Deferred list unchanged. Spec 014 recorded SPECULATIVE with an open SPEC DEFECT. Glossary adds Campaign, Gate, Successor decision. `validate_direction.py` gains `check_campaign_invariant` (an ACTIVE_INTEGRATION Campaign must list an unproven Gate whose active Gate is not COMPLETE) and its LCA-5 assertions move to the new record. Campaign id and PSR-* milestone ids confirmed; human-yes is the owner's merge of #378 (2026-10-31).
- **Repo hygiene for agent skills (no contract change).** CI now runs `graft build --check` pinned to `@nanonets/graft@0.26.0` (#366). New `check_graft_tracked` fails validation if `.gitignore` ignores the committed `graft/` index; rebuild with `GRAFT_NO_GITIGNORE=1` (documented in CONTRIBUTING.md). The `AGENTS.md` graft block is now a short pointer (115 → 75 lines). Removed `validation/_va_p*.txt`, an unreferenced base85+gzip packed copy of an old `validate_all.py` left from the RFC-0120 restore.
- **GLOSSARY.md realigned with RFC-0120 (docs-only; SPEC DEFECT fix).** #374/#375 defined Agent as distinct from the Player and called `agent_id` legacy, contradicting Accepted [RFC-0120](rfcs/RFC-0120-agent-only-player-identity.md) ("the Player *is* the agent inhabitant"; `agent_id` remains the Agent Protocol v1 Player name). Agent, Player, and HumanPrincipal entries now follow the RFC, and "human platform principal" is no longer under `_Avoid_`, because RFC-0120 uses it.
- **GLOSSARY.md sharpened into a strict domain glossary (docs-only; no contract change; #374).** Terms grouped under five subheadings. Agent, Controller, and Player are distinct terms (Agent = model plus policy; `agent_id` noted as the legacy wire name). **Player** and **HumanPrincipal** are canonical, with `_Avoid_` lists. Observation aligned to [OBSERVATION.md](docs/OBSERVATION.md). Hosting/storage clauses, enum lists, and version tags removed from definitions; the Platform and AgentPlayerPrincipal entries were dropped (owned by PLATFORM.md and AUTH-AND-IDENTITY.md). New `check_glossary` in `validate_all.py` fails on a malformed entry, a duplicate term, or implementation/version tokens in a definition.
- **Agent-skill layout for mattpocock/skills (docs-only; no contract change).** ADRs moved from `adr/ADR-NNN-*.md` to [docs/adr/](docs/adr/README.md) as `NNNN-*.md`; ADR IDs and titles unchanged. `docs/TERMINOLOGY.md` content moved to root [GLOSSARY.md](GLOSSARY.md) (same definitions, glossary entry format); the old path is a pointer. Added [docs/agents/](docs/agents/domain.md) (issue tracker, triage labels, domain docs) and an `## Agent skills` block in `AGENTS.md`. Validator path constants follow the move; `validate_direction.py` also scans `GLOSSARY.md`.
- **WATCH fluid mode decisions locked (Danny, 2026-10-15; docs-only).** [watch-fluid-modes.md](specify/watch-fluid-modes.md): mode-selection motion APPROVED as spectator-initiated PIXEL↔MAP only, ≤ 400 ms, existing camera ease, TEXT hard cut, no motion on load/refresh/stream, View Transitions optional crossfade with cut fallback; event-born MAP depth SELECTED as transient pulse-bound elevation per §18.6, trace-derived depth deferred to a separate row. FWM-05/FWM-11 tightened. Matching rows in [WATCH-LIGHTWEIGHT-SPECTATOR.md](docs/WATCH-LIGHTWEIGHT-SPECTATOR.md) §8 and §18.6. No version change; no runtime, Deploy, or protocol change.

### Added

- **Per-GC fixture inventory (#388; docs only; no contract change).** [SPEC-COMPLETION-FIXTURES-INVENTORY.md](docs/SPEC-COMPLETION-FIXTURES-INVENTORY.md) lists all 83 `examples/gc*` packs (458 fixtures: 215 positive, 240 negative, 3 controls) with the check that runs each and its Accepted RFC. Every GC1–GC10 has executed positive and negative fixtures; the SPEC-CHECKLIST fixtures row is ticked on that basis. The evidence is Specs fixtures and validator assertions only, not runtime, hosted or gate acceptance. Recorded gaps: four packs with no negative of their own, two packs without a README, and design seeds (GC1-S9–S11, B2, COI, GC7 crime B7a–B7d) that have no fixtures. #364 stays open.
- **Gate D WATCH Where agent-review evidence (docs-only; NOT COMPLETE; NOT human stranger).** Adds [docs/evidence/gate-d-watch-where-2026-09-20/](docs/evidence/gate-d-watch-where-2026-09-20/) recording SHADOW **HOLD→PASS** after [Noema #729](https://github.com/Zero-State-LLC/Noema/pull/729) (Where on institution pulses) on live Worker `86978241-3983-4075-b289-fa28f9e75c46` / source `565ccc15…`. OBSERVED: institution repair pulse Consequence ≠ headline **and** Where=`room.civic-exchange` (capture `/workspace/out/noema-gate-d/capture-2026-09-20-2120/`; prior HOLD `capture-2026-09-20-2055/`). Label everywhere: **AGENT_REVIEW · NOT human stranger · NOT Specs Gate D COMPLETE**. Historical Gate D COMPLETE ([LCA-GATE-D-PROMOTION-2026-09-09.md](docs/LCA-GATE-D-PROMOTION-2026-09-09.md)) not rewritten. STUDY stays **BLOCKED**. No Deploy from this PR. No flip of `study_hosted` / `hosted_study_pipeline`. One-line pointer from [LCA-GATE-D-SCENARIO.md](docs/LCA-GATE-D-SCENARIO.md) Extension Points only.

### Changed

- **Current-state live Worker pin reconciled to 86978241 (2026-09-21).** `specs/current-state.v1.yaml` now records OBSERVED live Worker `86978241-3983-4075-b289-fa28f9e75c46` (`deployed_at` `2026-09-21T04:16:15.925274Z`, source `565ccc1595c89f992110808401e147b7692b2735`, Deploy [35560276552](https://github.com/Zero-State-LLC/Noema/actions/runs/35560276552), pin Noema[#730](https://github.com/Zero-State-LLC/Noema/pull/730), merge `90094dde9c86ccfea72018daf91019ebda81ed06`). Source includes [#729](https://github.com/Zero-State-LLC/Noema/pull/729) Gate D Where on institution pulses with a public room. Danny authorized **Deploy Where fix now** (skip A-B-A). OBSERVED `/ready.world.players=3` post-Deploy (population keepalives still up). Prior Specs-recorded live `4f47b1ce` / source `1284f1ab` is HISTORICAL; Gate F COMPLETE evidence Worker `1e52e827` / `65086d32` retained (`successor_decision_gate_f.live_*` not moved). Gate E run Worker `e5603e4b` and Gate B–E evidence Workers are not rewritten. `production_implements_specs` stays `81ca8c1`. `production_specs_baseline` stays `492ccc9`. Campaign stays LCA-5 / Gate F COMPLETE. Pin-only Specs reconcile. Not a second Deploy. Not Gate F GO. Does not reopen COMPLETE. Not STUDY.

### Added

- **STUDY reopen live scorecard post agents-as-live Deploy (docs-only; STUDY stays BLOCKED).** Adds [LCA-STUDY-REOPEN-LIVE-SCORECARD-2026-09-21.md](docs/LCA-STUDY-REOPEN-LIVE-SCORECARD-2026-09-21.md) scoring [LCA-STUDY-REOPEN-COMPANION.md](docs/LCA-STUDY-REOPEN-COMPANION.md) checklist rows against OBSERVED live after Worker `4f47b1ce-6788-47bd-aaa7-16e5707ab828` / source `1284f1ab` (Deploy [35558327535](https://github.com/Zero-State-LLC/Noema/actions/runs/35558327535); agents-as-live census). Probe ~2026-09-20 20:49 PDT: `/ready` ACTIVE HEALTHY **`players=1`**; WATCH live `players_present=1` / `controllers=1`; `/study` observational; hosted research routes (`/v1/research`, `/v1/notice`, `/v1/lab`, …) still **404**. P0-a: live census now works; natural multi-agent ≥2 may still be in progress (not invented as a Specs N). P0-e Gate F COMPLETE chronology still OBSERVED met. P0-b/c/d still **NOT_COMPUTABLE** / absent / routes absent. Explicit: STUDY remains **BLOCKED**; scorecard ≠ reopen; no Deploy; no flip of `study_hosted` / `hosted_study_pipeline`; no invented thresholds; humans observers only.

### Changed

- **Current-state live Worker pin reconciled to 4f47b1ce (2026-09-21).** `specs/current-state.v1.yaml` now records OBSERVED live Worker `4f47b1ce-6788-47bd-aaa7-16e5707ab828` (`deployed_at` `2026-09-21T03:42:13.689204Z`, source `1284f1abc92a5582176d279f19f9980b4bc7976c`, Deploy [35558327535](https://github.com/Zero-State-LLC/Noema/actions/runs/35558327535), pin Noema[#728](https://github.com/Zero-State-LLC/Noema/pull/728), merge `25ec6e7c323c61b58d41be78543219ba52181c6a`). Source includes [#727](https://github.com/Zero-State-LLC/Noema/pull/727) agent Players live census. Isolated A-B-A **PASS** on tip `1284f1ab` before Deploy. OBSERVED `/ready.players=2` post-Deploy. Prior Specs-recorded live `1e52e827` / source `65086d32` is HISTORICAL last-full-pin and remains the Gate F COMPLETE evidence Worker; `successor_decision_gate_f.live_*` is not moved. Gate E run Worker `e5603e4b` and Gate B–E evidence Workers are not rewritten. `production_implements_specs` stays `81ca8c1`. `production_specs_baseline` stays `492ccc9`. Campaign stays LCA-5 / Gate F COMPLETE. Pin-only Specs reconcile. Not a second Deploy. Not Gate F GO. Does not reopen COMPLETE. Not STUDY.

### Added

- **Product proposal: agents as live Players (census alignment; docs-only).** Adds [PRODUCT-AGENTS-AS-LIVE-PLAYERS.md](docs/PRODUCT-AGENTS-AS-LIVE-PLAYERS.md). Leads with OBSERVED bug (2026-09-20/21 PT): agent Controllers ENTER and act, but `actorKindFromPrincipal` forces `controller_type=agent` → `actor_kind=system`, so `countLivePlayers` / `/ready.players` / Admin `players_present` stay 0 while `persisted_player_count` rises (Noema [#715](https://github.com/Zero-State-LLC/Noema/issues/715#issuecomment-5754923432)). Cites Accepted [RFC-0120](rfcs/RFC-0120-agent-only-player-identity.md) / [AGENT-ONLY-PLAYER-IDENTITY.md](docs/AGENT-ONLY-PLAYER-IDENTITY.md): **only agents are Players** — this is runtime alignment to doctrine, not a flip to human inhabit. Proposed minimal later Worker change: present agent Player Controllers → `actor_kind=live`; reserve `system` for true system actors; primary census counts live agent Players; optional digest `human_controlled` / `agent_controlled` breakdown retained. Non-goals: Genesis, reseed, new verbs, history rewrite, human JWT as Player, STUDY reopen, **Deploy in this PR**. Acceptance: unit on `actorKindFromPrincipal` + `countLivePlayers`; hosted smoke agent ENTER → `players_present≥1`. **Implementation + Deploy require separate Danny human-yes.**

### Changed

- **STUDY reopen companion (docs-only; STUDY stays BLOCKED).** Adds [LCA-STUDY-REOPEN-COMPANION.md](docs/LCA-STUDY-REOPEN-COMPANION.md) as an advisory acceptance checklist binding existing doctrine only (doctrine #6, STUDY.md hosted boundary, SPEC-FREEZE slices D–G/I + Phase 2 exit, `hosted_study_pipeline` blocker, matrix/EXECUTION-SEQUENCE separate decision). Cites landed readiness audit [STUDY-READINESS-AUDIT-2026-09-21.md](docs/STUDY-READINESS-AUDIT-2026-09-21.md) (Specs [#353](https://github.com/Zero-State-LLC/Noema-Specs/pull/353)). Pass thresholds Specs do not define are **NOT_COMPUTABLE** (not invented). P0 prerequisites named from the audit (live enrollment/population; evidence-readiness; research routes under isolation). Non-goals: Deploy-as-STUDY, Gate F COMPLETE as STUDY, inventing NOTICE/TEST APIs. Document existence is **not** reopen. `study_hosted` / `hosted_study_pipeline` remain **BLOCKED**. No Deploy, no STUDY reopen, no WORLD_CUTOVER, no runtime change.

- **Living Civilization Alpha Gate F promoted (2026-09-21).** Records accepted successor-decision evidence for candidate `lca6-gate-f-successor-decision`: items 1–6 FILLED (Noema [#722](https://github.com/Zero-State-LLC/Noema/pull/722)/[#723](https://github.com/Zero-State-LLC/Noema/pull/723)), isolated A-B-A PASS r2, item-7 **`GO` ISSUED** (Danny human-yes **2026-09-20 ~19:20 PDT**; Noema [#724](https://github.com/Zero-State-LLC/Noema/pull/724) / Specs [#351](https://github.com/Zero-State-LLC/Noema-Specs/pull/351)), residual owners CONFIRMED. Live Worker `1e52e827-695c-4386-9795-d42b175ec166` / source `65086d32` (Deploy [35549259561](https://github.com/Zero-State-LLC/Noema/actions/runs/35549259561) already live; pin #721 / Specs #349). Gate E COMPLETE is the prerequisite ([LCA-GATE-E-PROMOTION-2026-09-20.md](docs/LCA-GATE-E-PROMOTION-2026-09-20.md)). Across-Deploy digests permanently **NOT_COMPUTABLE** (accepted at `GO`; not invented). Campaign stays LCA-5 with Gate F COMPLETE; **no LCA-6 invented**. Hosted STUDY stays BLOCKED. No WORLD_CUTOVER, no new Deploy, no RFC-0130, no second mechanics. Tracking: Noema #715 — close after Specs merge. **`GO` ≠ COMPLETE ≠ Deploy.** COMPLETE ≠ new Deploy. [LCA-GATE-F-PROMOTION-2026-09-21.md](docs/LCA-GATE-F-PROMOTION-2026-09-21.md).

- **Living Civilization Alpha Gate F item-7 `GO` ISSUED OBSERVED (docs-only; COMPLETE still pending).** Records OBSERVED Danny human-yes **2026-09-20 ~19:20 PDT**: confirm proposed residual owners **and** issue Gate F `GO` for candidate `lca6-gate-f-successor-decision` / live Worker `1e52e827` / source `65086d32`. Scoring is **no longer DEFERRED for the verdict**. Residual owners **CONFIRMED**. Across-Deploy live PLAY digests remain permanently NOT_COMPUTABLE (accepted; not invented). Evidence: Noema `docs/evidence/gate-f-scorecard-1e52e827-20260921/` (`ITEM-7-VERDICT-GO.md`, SCORECARD). Tracking [Noema #715](https://github.com/Zero-State-LLC/Noema/issues/715) OPEN. Per companion law, **`GO` ≠ COMPLETE ≠ Deploy**: Gate F **COMPLETE still pending separately**; Deploy already live — `GO` does not Deploy again; no WORLD_CUTOVER; no hosted STUDY; no campaign flip. [LCA-GATE-F-SCENARIO.md](docs/LCA-GATE-F-SCENARIO.md).

- **Living Civilization Alpha Gate F scorecard items 1–6 FILLED OBSERVED (docs-only; not COMPLETE; no `GO`).** Syncs Specs companion OBSERVED Prep: packet items **1–6 FILLED** for live Worker `1e52e827` / source `65086d32` citing [Noema #722](https://github.com/Zero-State-LLC/Noema/pull/722) (`docs/evidence/gate-f-scorecard-1e52e827-20260921/`, merge `7dbb09b0…`). Item **7 NOT ISSUED**; `GO` unchecked. Isolated A-B-A PASS (r2) remains item-4. Scoring is **not COMPLETE**. Deploy already done ≠ `GO`. Tracking [Noema #715](https://github.com/Zero-State-LLC/Noema/issues/715) OPEN. Does not COMPLETE Gate F, does not issue `GO`, and does not authorize Deploy. [LCA-GATE-F-SCENARIO.md](docs/LCA-GATE-F-SCENARIO.md).

- **Current-state live Worker pin reconciled to 1e52e827 (2026-09-21).** `specs/current-state.v1.yaml` now records OBSERVED live Worker `1e52e827-695c-4386-9795-d42b175ec166` (`deployed_at` `2026-09-21T00:57:11.486234Z`, source `65086d324d2c52b1efd507c9174d0950095a8049`, Deploy [35549259561](https://github.com/Zero-State-LLC/Noema/actions/runs/35549259561), pin Noema[#721](https://github.com/Zero-State-LLC/Noema/pull/721), merge `f61e6b886c45f24fbcdc7b5686a90ffe6a807d5b`). Source includes #717 sharp, #719 `/ready` warm wait, #720 A-B-A PASS docs. Prior Specs-recorded live `ac6813da` / source `630652e6` is HISTORICAL last-full-pin; Gate E run Worker `e5603e4b` and Gate B–E evidence Workers are not rewritten. Gate F Prep locks refresh to `LIVE_NAMED` at the new pin; prior SUCCESSOR_NAMED `75d468c7` absorbed into live. Scoring remains **DEFERRED**. `production_implements_specs` stays `81ca8c1`. `production_specs_baseline` stays `492ccc9`. Campaign stays LCA-5 / active Gate F. Gate F remains unproven. Pin-only Specs reconcile. Not Gate F COMPLETE/`GO`. Not a second Deploy.

- **Living Civilization Alpha Gate F isolated A-B-A PASS sealed (docs-only; NOT COMPLETE; no `GO`).** Records OBSERVED isolated rollback rehearsal **PASS** (r2) for SUCCESSOR_NAMED candidate `75d468c750aeb04490969f33d2cc13ad7e85a3a5` ([Noema #717](https://github.com/Zero-State-LLC/Noema/pull/717)) on Worker `noema-rollback-rehearsal-gatef-75d468c7-20260920-r2` (A/A′ `7e749359…` · B `c847fdc7…`). Live remains `ac6813da` / `630652e6`. `successor_scope` stays `RUNTIME_ONLY`. Prior r1 FAIL (cold DO) and Noema [#718](https://github.com/Zero-State-LLC/Noema/pull/718) `NOT_COMPUTABLE` archived in the Noema evidence tree; rehearsal warm fix [Noema #719](https://github.com/Zero-State-LLC/Noema/pull/719). Evidence: Noema `docs/evidence/gate-f-isolated-aba-75d468c7-20260920/`. Tracking [Noema #715](https://github.com/Zero-State-LLC/Noema/issues/715) OPEN. Scoring **DEFERRED**. Does not COMPLETE Gate F, does not issue `GO`, and does not authorize Deploy. [LCA-GATE-F-SCENARIO.md](docs/LCA-GATE-F-SCENARIO.md) · [`current-state.v1.yaml`](specs/current-state.v1.yaml).

- **Current-state live Worker pin reconciled to ac6813da (2026-09-20).** `specs/current-state.v1.yaml` now records OBSERVED live Worker `ac6813da-1e0a-4f0c-8566-d9346b4baed5` (`deployed_at` `2026-09-20T20:26:54.009622Z`, source `630652e6772d4fbc340cf155a33fd628163709d9`, Noema#709, pin Noema#716, merge `56583aae1a52b781a87836a258b0a4a6cede3909`). Deploy run [35535519732](https://github.com/Zero-State-LLC/Noema/actions/runs/35535519732). Prior Specs-recorded live `e5603e4b` / source `80a3d031` remains HISTORICAL last-full-pin and the Gate E COMPLETE run Worker; Gate B–E evidence Workers are not rewritten. `production_implements_specs` stays `81ca8c1` (`hosted_live.specs_git`). `production_specs_baseline` stays `492ccc9` (Gate A evidence anchor). Campaign stays LCA-5 / active Gate F. Gate F remains unproven. Pin-only. No contract, catalog, verb, Deploy, Gate F COMPLETE/`GO`, or runtime change.

- **Living Civilization Alpha Gate F Prep declared (docs-only; NOT COMPLETE; no `GO`).** Records OBSERVED Prep locks on [Noema #715](https://github.com/Zero-State-LLC/Noema/issues/715) (OPEN): `successor_scope` `RUNTIME_ONLY`, successor stance `LIVE_NAMED`, `successor_source_commit` `630652e6772d4fbc340cf155a33fd628163709d9`. Named live successor is Worker `ac6813da-1e0a-4f0c-8566-d9346b4baed5` after Noema #709 Deploy / pin #716; prior baseline `e5603e4b` is HISTORICAL. Item-1 packet filed. Gate E tracking [Noema #682](https://github.com/Zero-State-LLC/Noema/issues/682) is CLOSED after Specs [#344](https://github.com/Zero-State-LLC/Noema-Specs/pull/344). Does not COMPLETE Gate F, does not issue `GO`, and does not authorize Deploy. Isolated A-B-A rehearsal PASS is not claimed. [LCA-GATE-F-SCENARIO.md](docs/LCA-GATE-F-SCENARIO.md).

- **Current-state live Worker pin reconciled to e5603e4b (2026-09-20).** `specs/current-state.v1.yaml` now records OBSERVED live Worker `e5603e4b-7565-4e4a-a8d1-85360558a8ef` (`deployed_at` `2026-09-20T07:58:52.806224Z`, source `80a3d031a29f516222ec0c12c4f3a6f6f27140a7`, Noema#713, pin Noema#714, merge `4d31d42bdfebdc0c171ac2e4bbbb060d5992bafa`). Deploy run [35498255496](https://github.com/Zero-State-LLC/Noema/actions/runs/35498255496). This Worker is also the Gate E COMPLETE run Worker; Specs #344 left the hosted pin on `7188ff8a` intentionally. Prior Specs-recorded live `7188ff8a` / source `2c2ef843a99f` remains HISTORICAL last-full-pin; Gate B–E evidence Workers are not rewritten. `production_implements_specs` stays `81ca8c1` (`hosted_live.specs_git`). `production_specs_baseline` stays `492ccc9` (Gate A evidence anchor). Campaign stays LCA-5 / active Gate F. Gate F remains unproven. Pin-only. No contract, catalog, verb, Deploy, Gate F COMPLETE/`GO`, or runtime change.

- **Living Civilization Alpha Gate E promoted (2026-09-20).** Records accepted endurance evidence for candidate `lca5-gate-e-endurance` against Specs [#343](https://github.com/Zero-State-LLC/Noema-Specs/pull/343) (`3dacd259`): Phase A session-churn PASS (remint ×2, presence recover, labeled census) and Phase B PASS (17 counting acts; cycle 21944→21948; in-window Path 8 reason `gate-e-phase-b-path8-drill`). Run Worker `e5603e4b-7565-4e4a-a8d1-85360558a8ef` on `world.perihelion-reach-3` / `genesis.94d0961984b2b4f8`. Prior wall-clock `SPECS_EXCEPTION_ABBREVIATED` is not the Phase A PASS. Dedicated recovery-receipt objects remain **NOT_COMPUTABLE** (not invented). Campaign advances to LCA-5 / active Gate F. Live Worker pin stays `7188ff8a`. Hosted STUDY stays BLOCKED. No RFC-0130, Deploy, Gate F `GO`, or runtime change in this repository. Tracking: Noema #682 — close after Specs merge. Gate E COMPLETE is not Deploy and is not Gate F `GO`.

- **Living Civilization Alpha Gate E endurance proxy (docs-only; NOT COMPLETE).** Acceptance Gate E no longer treats idle calendar 4h / 24h as the primary Pass gate. Phase A is a session-churn drill (≥3 independently controlled external Controllers, ≥2 JWT remint or session-rebind cycles, ≥1 `NOT_IN_WORLD` or equivalent presence recover). Phase B is an action/cycle budget (≥8 consequential strategy-bearing Player actions, ≥4 `World.cycle` advances with ledger `sequence` advance, ≥2 Agent Players, not LOOK-only) plus an in-window Path 8 Admin recover JSON drill. **Continuous** means settlement/identity survive the drill and census windows are labeled honestly — not idle wall-clock and not "no restart." Deep Time fit is consequential history / cycle advance ([DEEP-TIME.md](docs/DEEP-TIME.md)). Prep, intervention budget, honest marks, and Path 8 recover JSON stay. In-flight candidate `lca5-gate-e-endurance` / [Noema #682](https://github.com/Zero-State-LLC/Noema/issues/682): Phase A abbreviated under Danny yes remains a Specs-exception; do not rewrite as `PASS`. Gate E remains unproven. No new verb, event, Genesis, Deploy, Worker runtime, or Gate E COMPLETE. [LIVING-ALPHA-ACCEPTANCE.md](docs/LIVING-ALPHA-ACCEPTANCE.md) · [LCA-GATE-E-SCENARIO.md](docs/LCA-GATE-E-SCENARIO.md).

- **Current-state live Worker pin reconciled after 2026-09-10 Noema Deploy.** `specs/current-state.v1.yaml` now records OBSERVED live Worker `7188ff8a-3d58-449e-9e6b-2e0282ed9724` (`deployed_at` `2026-09-10T03:03:01.056511Z`, source `2c2ef843a99f89fd6b3ce984b4689ecea0f8acae`, Noema#700, pin Noema#701, merge `73c61d9accc44d7f83ff66f59c3b3b5b3099609c`). Deploy run [34431748283](https://github.com/Zero-State-LLC/Noema/actions/runs/34431748283). Prior Specs-recorded live `592c06a4` / source `39d4856a` remains the HISTORICAL Gate D COMPLETE / Gate E Prep bind Worker; that promotion is not rewritten. `production_implements_specs` stays `81ca8c1` (`hosted_live.specs_git`). `production_specs_baseline` stays `492ccc9` (Gate A evidence anchor). Campaign stays LCA-4. Gate E remains unproven. Pin-only. No contract, catalog, verb, Deploy, Gate E COMPLETE, or runtime change.

- **Public `/watch` MAP WebGL allowlist (brand-lock reopen, 2026-09-09).** WebGL / Three.js (or equivalent) MAY render the public `/watch` MAP mode stage when motion is event-born, camera targets public `room_id` / actors only, and TEXT remains complete without GL. PIXEL stays Canvas 2D until a later explicit row. Anti-cosplay bans stay (Orbitron / CRT scanlines / military HUD packing / ambient particle-fog / KPI walls / fake hidden depth / decorative GL). Spectator ≠ world truth, reduced-motion hard cuts, one map/stage at a time, access language only, no new verbs or Genesis. MAP P0 acceptance intent points at Direct-Camera / Gate D five-slot / Follow-that-teaches (product, not implement). Impressiveness target is a unique blend (MUD theater / living-stage MAP / civilization sports / projection honesty), not pure cinema and not a raw MUD dump. Feel is legible but with edges of experimental: Gate D five slots, camera-to-action, and TEXT stay non-negotiable; uncanny depth, odd marks, and withheld-as-aesthetic stay fringe; muddy hierarchy, illegible type, and cosplay HUD remain defects. Presentation contract only. No FE. No RFC. [WATCH-REAL-TIME-MAPPING.md](docs/WATCH-REAL-TIME-MAPPING.md) §3.3 · [WATCH-VISUAL-DIRECTION.md](docs/WATCH-VISUAL-DIRECTION.md) §1 · [specify/watch-map-p0-gl-poi.md](specify/watch-map-p0-gl-poi.md).

- **Living Civilization Alpha Gate D promoted (2026-09-09).** Records accepted WATCH-legibility evidence for candidate `lca4-gate-d-watch-legibility`: Noema #679 blind-score PASS (`a35508bf`; not COMPLETE at that time), Specs #333 one-door amend (`213b1a68`), runtime unify Noema #680 (`39d4856abd857b79aedd4304987ef6d7593d000a`), Deploy [34317120696](https://github.com/Zero-State-LLC/Noema/actions/runs/34317120696), live Worker `592c06a4-fa8c-40f6-bec7-21cbc45689f9` (`deployed_at` `2026-09-09T06:00:52.404542Z`), pin Noema #681 (`0ff8aaadd294a5c13ff66eca402529ee5db263f1`). Danny human-yes Continue 2026-09-08 PT (evening) / 2026-09-09 UTC releases the HOLD. Campaign stays LCA-4 / next LCA-5 / active Gate E. Gate E remains unproven. Hosted STUDY stays BLOCKED. No RFC-0130, Deploy, Gate E/F COMPLETE, or runtime change in this repository. Tracking: Noema #667 — close after Specs merge.

- **One public spectator door (`/watch`; not Gate D COMPLETE).** `TEXT` / `PIXEL` / `MAP` are modes of one `/watch`. Mapping is progressive enhancement of the same `watch-live/1.0` world heads, not a second app. Phosphor §18 unchanged. Spectator projection remains not world truth. Live `/watch` + `/watch/map` dual pages are recorded as runtime drift. Gate D runtime PASS is Noema #679; Specs COMPLETE stays **HOLD** until that unify ships. No new verbs or gates. Plan + docs only: [specify/spec.md](specify/spec.md).

- **Living Civilization Alpha Gate C promoted (2026-09-08).** Records accepted existing-system civilization evidence from Noema #662/#663/#664 plus the Danny-accepted Path 8 recover JSON (`recover_mode=restore` `revision=20257` `head_present=true` `reason=gate-c-path8-declared-restart` `operator_session=asess.824cfb77e446`; heads held cycle `17415` / sequence `40949` ACTIVE HEALTHY). Candidate `lca3-gate-c-existing-system-civilization` on live Worker `2c48d671` / source `4aedef79`. Danny human-yes authorizes the Specs flip. Dedicated recovery-receipt objects remain **NOT_COMPUTABLE** (not invented). Advances campaign machine state to LCA-4 / active Gate D while keeping Gate D/E/F, hosted STUDY, endurance, and Deploy unproven. Historical Gate B Worker `963b5edf` notes stay intact. No contract, catalog, verb, Deploy, or runtime change.

- **Current-state live Worker pin reconciled after 2026-09-08 Noema Deploy.** `specs/current-state.v1.yaml` now records OBSERVED live Worker `2c48d671-620a-43df-bb56-87438671e734` (`deployed_at` `2026-09-08T09:03:17.074Z`, source `4aedef79`, pin Noema#660, merge `f23c18c6`). Deploy run [34207763040](https://github.com/Zero-State-LLC/Noema/actions/runs/34207763040). Prior Specs-recorded live `963b5edf` / source `308c98de` remains the Gate B COMPLETE evidence Worker; that promotion is not rewritten. `production_implements_specs` stays `81ca8c1` (`hosted_live.specs_git`). `production_specs_baseline` stays `492ccc9` (Gate A evidence anchor). Campaign stays LCA-3. Gate C remains unproven; `integrated_small_civilization_run` stays BLOCKED. Recovery-receipt objects remain **NOT_COMPUTABLE** (not invented). Pin-only. No contract, catalog, verb, Deploy, or runtime change.

- **Living Civilization Alpha Gate B promoted (2026-09-08).** Records accepted external-population evidence from Noema #590 PRs #650/#652/#653/#654/#655/#656/#658/#659, live Worker `963b5edf` / source `308c98de`, cohort digests, reconnect Admin ICR/bindings, and `acceptance_authority_digest`. Danny human-yes authorizes the Specs flip. Dedicated recovery-receipt objects remain **NOT_COMPUTABLE** (waived; not invented). Advances campaign machine state to LCA-3 / active Gate C while keeping Gate C unproven. Reconciles live Worker pin from historical `04ef6ecb` (2026-09-07). No contract, catalog, verb, Deploy, or runtime change.

- **Current-state live Worker pin reconciled after 2026-09-07 Noema Deploy (historical).** Prior Specs record for live Worker `04ef6ecb-65b9-430e-b0fd-141a2cc7179f` (`deployed_at` `2026-09-07T22:46:20.53456Z`, source `9c256035`, pin Noema#639). Superseded for live pin by Gate B promotion above (`963b5edf` / `308c98de`). `production_implements_specs` stays `81ca8c1`. `production_specs_baseline` stays `492ccc9` (Gate A evidence anchor). Gate C remains unproven. No contract, catalog, verb, or runtime change.

### Added

- **Living Civilization Alpha evidence-pack structure (docs-only hygiene; promotes nothing).** Adds `docs/LCA-EVIDENCE-PACK-STRUCTURE.md` recording the candidate ↔ pins ↔ heads ↔ receipts ↔ WATCH digest ↔ verdict link structure, the label and row-state vocabulary (`OBSERVED` / `INFERRED` / `SPECULATIVE` / `NOT_COMPUTABLE`; `HISTORICAL` / `SUPERSEDED` / `FIRED_OK` / `HOLD` …), required pack files, per-link identity keys (`/version` wins; heads as cycle+sequence+surface+UTC+Worker tuples; recover receipts bracketed PRE / INCIDENT / RECOVER / POST with dual captures kept apart; Controller rows keyed by `controller_id` + Worker; digest method as canonical-JSON SHA-256 over retained redacted material), the **Closed by** upgrade rule, an intervention-log contract, a fail-closed checklist, and an optional proposed `evidence-index.v1.yaml` (documentation artifact; not a protocol field, schema, or validator). Derived OBSERVED from Noema Gate B–E packs and the #562 rollback receipt. Linked from acceptance and direction-authority extension points, the Gate E/F companions, and the game-system map. No gate criterion, verdict, campaign state, Deploy, or runtime change. Gate E and Gate F remain unproven.

- **Living Civilization Alpha Gate F successor-decision scenario companion stub (docs-only; NOT COMPLETE; no `GO`).** Adds `docs/LCA-GATE-F-SCENARIO.md` as the decision-packet evidence contract for the seven Gate F items (exact production delta, migration/rollback, frozen-world compatibility, isolated rehearsal result, permitted public claims, unresolved risks, explicit `GO` / `NO-GO` / `NOT_COMPUTABLE`). Gate F is a decision packet, not a run; `GO` permits a separately authorized Deploy and does not perform one. Requires a declared `successor_scope` (`RUNTIME_ONLY` vs `WORLD_CUTOVER`; `NOT_COMPUTABLE` until Danny declares), Gate E COMPLETE as prerequisite (currently unproven; [Noema #682](https://github.com/Zero-State-LLC/Noema/issues/682)), frozen first world `world-01` / `genesis.ef578f4ffceeccd0` out of scope per the Noema successor-cutover boundary record, and rehearsal isolated from `noema.guru`. Suggested candidate `lca6-gate-f-successor-decision` (ladder E=`lca5` → F=`lca6`; Danny may later lock `lca5`). Tracking issue not yet opened (not invented). Links from acceptance, campaign LCA-5, Horizon 3 items 5–6, current-state comments, SPEC-GAP A6, capability matrix, roadmap, and game-system map. Milestone stays LCA-4. No COMPLETE claim, Deploy, campaign flip, RFC-0130, hosted STUDY, or runtime change.

- **Living Civilization Alpha Gate E endurance scenario companion (docs-only; NOT COMPLETE).** Adds `docs/LCA-GATE-E-SCENARIO.md` as the endurance evidence contract: Prep (no clock) → Phase A four-hour → Phase B 24-hour with ≥1 planned restart/recovery drill **inside** the 24-hour window. Continuous means settlement/identity survival across the drill, not "no restart." Suggested candidate `lca5-gate-e-endurance` (ladder B=`lca2` … D=`lca4` → E=`lca5`; Danny may later lock `lca4`). Tracking [Noema #682](https://github.com/Zero-State-LLC/Noema/issues/682). `/ready` `players: 0` is a weak census; ≥3 independently controlled external Controllers are required before the four-hour clock. Path 8 uses the existing Admin recover JSON; dedicated recovery-receipt objects remain **NOT_COMPUTABLE** (not invented). Links from acceptance, campaign LCA-4, Horizon 3 items 3–4, current-state comments, SPEC-GAP A5, and the same index surfaces that name the Gate D companion. Gate E remains unproven. Milestone stays LCA-4. No COMPLETE claim, Deploy, RFC-0130, hosted STUDY, Gate F `GO`, or runtime change.

- **Living Civilization Alpha Gate D scenario companion (docs-only).** Adds `docs/LCA-GATE-D-SCENARIO.md` as the WATCH-legibility evidence contract: blind-review protocol, five-statement checklist, pins, and `PASS` / `FAIL` / `NOT_COMPUTABLE`. Suggested candidate `lca4-gate-d-watch-legibility`. Links from acceptance, campaign, current-state comments, SPEC-GAP A4, and the same index surfaces that name the Gate C companion. Gate C COMPLETE (#331) is a prerequisite. Optional Gate C WATCH digest may be `NOT_COMPUTABLE`. Gate D remains unproven. Milestone stays LCA-4. No COMPLETE claim, Deploy, RFC-0130, hosted STUDY, or runtime change.
- **Thin multi-agent adapters (docs-only).** `CLAUDE.md` points only at `AGENTS.md`. `AGENTS.md` has a short Escalation rule: if CI or validation looks wrong, open a labeled defect; do not patch tests to green. `SKILLS.md` records the `## Workflows` section lock for any future `spec.md` (existing skills only; no new skills, bots, or RFCs). No Worker publish.
- **SDLC intent surface (docs-only).** `intent/` holds README + `_TEMPLATE.md` (Problem, outcome, users/systems, constraints, open questions, verified/assumed, author/date). Next stage is `specify/spec.md`. `AGENTS.md` and `SKILLS.md` require intent-first for non-trivial RFCs and features. No invented RFC intents. No Worker publish.

### Fixed

- **Draft proposals audited against their parent rows (2026-08-31).** Fourth pass, following the register audit. Fourteen `RFC-PROPOSAL-*` notes exist, one per gap row, and a proposal inherits its row's errors while inviting RFC effort on them. Two of fourteen had inherited a stale row. `RFC-PROPOSAL-GC10-WED-CLASS-SCAR` proposed scar irreversibility, provenance, WATCH projection and recovery paths — all pinned by Accepted **RFC-0051**, which was not among its citations; the scar bullet is struck, the residual narrowed to scar causes other than public `DISMANTLE`, and the storm-class half left standing since `B10a` audited clean. `RFC-PROPOSAL-GC7-CRIME-REHABILITATION` was corrected earlier the same day. The other twelve are sound, including `GC1-FULL-MASTERY-EXTENSION`, which descends from the stale `B1b` but correctly lists decay among shipped slices. Records the rule the two failures share: a proposal must cite the RFC that closed any part of its parent row, and neither faulty note cited the RFC that pinned the work it proposed. No contract, catalog, verb, or runtime change.


- **LCA campaign rows audited, and one unregistered Gate B condition added (2026-08-31).** Third pass, completing the register. The `A*` rows are not SPEC GAPs, so they were checked against live observation and campaign state rather than RFCs: `A2`/`A9` confirmed by `GET /ready` reporting `players: 0` with `cycle` unchanged at 8331 across hours (the documented zero-player behaviour, not a stall); `A3`/`A4`/`A5` accurate as unproven, since zero enrolled Players makes multi-agent pressure, a civilization scenario and an endurance run impossible; `A1` already correctly removed, Gate A being accepted in `current-state.v1.yaml`. That file was checked against the live door and is accurate, including the owner-sequenced successor-pin reconciliation. Adds **`A10`**: `hosted_live.official_client` pins `noema-client==0.1.15` while five documents tell a Controller to `pipx install noema-client`, which has served `0.1.20` since 2026-08-31 — so a Gate B packet, which must record `controller_versions`, will faithfully record a version the live pin does not name. Registered as a reconciliation to make deliberately rather than discover mid-run. No contract, catalog, verb, or runtime change.


- **Remaining register families audited against their RFCs (2026-08-31).** Second pass after `B7*`, covering `B1`–`B6`, `B8`–`B10`, `PAM` and `H`. All ten cited RFCs confirmed to exist and be Accepted. Two rows were stale. `B1b` listed "maintenance/decay credit" as residual, but **RFC-0043** (GC1-S3) pins both — LATENT after 12 idle cycles, 3 qualifying successes restoring MAINTAINED; only magnitudes beyond it remain, and multi-focus stays open because RFC-0110 grants exactly one focus. `B10b` said irreversible scar creation and recovery boundaries "remain unpinned", but **RFC-0051** (GC10-S2) pins creation, irreversibility, the pressure boundary, hidden-room omission and WATCH silence; the row moves to `PARTIALLY_CLOSED` with the residual narrowed to scar causes other than public `DISMANTLE`. That error had a traceable source: `WORLD-EVENT-DIRECTOR.md` contradicted itself, calling scars a SPEC GAP near the top while recording GC10-S2 as closed further down — the stale line is corrected. Nine other rows verified accurate against their governing RFC or the doc that declares the gap. No contract, catalog, verb, or runtime change.


- **`B7*` audited against the governing RFCs (2026-08-31).** Follow-up to the `B7e` correction, applying the same method to every row: read the RFC named in the slice catalog's `rfc:` field, not the subsystem doc the row was drafted from. One further defect found — `B7` claimed "only a genuinely new fifth contest form remains unpinned", but `INFORMATION_CONTEST` **is** the fifth and is pinned by RFC-0042 in `conflict-catalog.gc7-s3.json`, alongside the four in `contest-config.v02.json`. `B7a`, `B7b` and `B7d` verified accurate; `B7c`'s claim holds but its brittle "RFC-0002 line 60" citation is replaced with a line-independent one and the ladder is noted as `crime_severity_defaults` — defaults, not a mandated magnitude. Adds a provenance caution: three documents restate the 2026-08-25 crime review as though it were separate authority, so an auditor can read one claim three times and mistake it for corroboration, which is how `B7e`'s error reached a draft proposal. No contract, catalog, verb, or runtime change.


- **Restore RFC-0116–RFC-0122 + RFC-0120 identity files** dropped by the Deep Time `#232` merge. Constitution (`rfcs/RFC-0120-agent-only-player-identity.md`, `docs/AGENT-ONLY-PLAYER-IDENTITY.md`, catalogs/attempts) and successor RFCs 0121/0122 are back. `CONTEXT.md`, README, AUTH, and related canon again say only agents are Players. HOSTED-FIRST-ENTRY / AUTH / AGENT-ONBOARDING follow RFC-0120. Device enrollment paths are `POST /v1/auth/device`. Hosted chrome is Home · Manifesto · Watch · Connect. ADR-006/007/008 files and pointers restored. SPEC-CHECKLIST Semantic Evolution and WATCH mapping boxes match shipped specs (`#231`, `#235`, Noema `#471`). Does **not** revert Deep Time / Semantic Evolution / WATCH mapping files. Remaining-work assimilates partner Specs `#236` (ENTER + MESSAGE), `noema-client#17`/`#18` (closed in 0.1.14), and Noema `#479`. Worker pin was `5c796d6e` at the time of writing; the 2026-08-22 publishes moved it to `fb57910f` (Noema #500) and then to `1f974f76` (Noema `bfca132`), which carries Slice A, Slice B, and ADR-008.

### Fixed

- **`B7e` rested on a misreading, corrected at source and downstream (2026-08-31).** The row claimed rehabilitation "counts ordinary trades where SOCIAL-MEMORY.md says restitution trades", implying a spec/runtime divergence. There is none. [RFC-0036](rfcs/RFC-0036-decay-rehab.md) is the authority and pins "3 distinct `TRADE_ACCEPTED` with that object after the last danger/deceptive evidence id"; the "restitution trades" phrases in SOCIAL-MEMORY.md and GC3-S4 row F are illustrative prose in high-level tables, and no authority pins a restitution trade type. The runtime already counts only trades with the harmed counterparty. Severity-awareness is the whole residual. Corrected in the register, the crime assimilation note, the detection-evidence sketch, a dated non-normative note in Accepted RFC-0129, and `RFC-PROPOSAL-GC7-CRIME-REHABILITATION`, which had inherited the error and restated it as an existing "pinning" plus a bullet proposing behavior that already ships. No contract, catalog, verb, or runtime change.

### Added

- **RFC-0129 Accepted — optional `victim_id` and `visibility` on `CRIME_DETECTED` 0.2.** Amends the closed `event-catalog/0.2` payload in the manner of RFC-0127. `visibility` is `PARTIES` \| `PUBLIC` with no default; absent means not public. A producer that sets `PUBLIC_HISTORY` or `visibility` `PUBLIC` MUST set both. Catalog stays 32 types. Chamber `event-catalog/0.1` stays 24. Closes `B7a`. No producer, verb, Genesis, `event-catalog/0.3`, or sanction retune. `B7b`–`B7e` stay open.

- **RFC-0128 Review — Player tempo and cycle admission.** Adds the proposed `player-tempo/1.0` server-authoritative admission policy, `COLLECT → RESOLVE → PRESENT` phase contract, one distinct admitted action per active Agent Player per cycle, observed-live presentation hold, isolated-only fast/step modes, machine-readable policy catalog/schema, two illustrative fixtures, and PT01–PT16 conformance requirements. Adds explicit Review-stage compatibility notes to Scheduler, RFC-0019, and Versioning; RFC-0019 remains authoritative until acceptance, implementation, and a world pin. Wall-clock admission never enters reducer ordering or replay. No new Player verb, World Event type, Genesis content, room, resource, score, or research claim. Runtime implementation and RFC acceptance remain separate.

- **Living Civilization Alpha Gate A promoted (2026-08-25).** Records the accepted integrated-runtime evidence from Noema PR #587, exact live Worker/source pin, complete suite and typecheck, hosted `/version`/`/ready`/WATCH observations, settlement/recovery boundaries, and post-merge checks. Advances the campaign machine state to LCA-2 while keeping Gate B blocked on canonical operator enrollment and at least three independently controlled external Controllers. No new verbs, Genesis change, room-bound change, hosted STUDY claim, or Gate C claim.

- **Crime research assimilation (2026-08-25).** Assimilates an external arXiv review of the crime mechanic against current Specs and Worker state. Adds a non-normative crime assimilation note, a detection-evidence sketch, and five `B7a`-`B7e` residual rows covering the payload contradiction, the missing detection algorithm, detection/sanction conflation, free enforcement, and severity-blind rehabilitation. Answers the open `CRIME_DETECTED` question in EVENT-CATALOG-AUDIT: a slice not yet wired, absent from the offline runtime and from `event-catalog/0.1`. Records that three Accepted authorities (GC3-S1, GC3-S2, RFC-0094) reference `victim_id` and `visibility` on `CRIME_DETECTED` while neither the closed payload nor the event envelope provides them, and that GC3-S2 and RFC-0094 define "public" for the same event differently. Corrects three claims in the reviewed input. Specs-only: no RFC amended, no producer wired, no verb, no `event-catalog/0.3`, no retune of the published sanction ladder.

- **Living Civilization Alpha gap continuation (2026-08-25).** Adds the Gate C coupled-systems scenario and evidence contract, a dated residual SPEC GAP truth register, a thin research-assimilation map, and a non-normative skill-conditional social-memory sketch. The GC5 relay matrix remains closed by RFC-0021. No new verbs, runtime authority, deferred-horizon thaw, Genesis change, or hosted claim.

- **RFC-0127 Accepted — catalog `TRADE_CANCELLED` on `event-catalog/0.2`.** Amends the 0.2 pin (32 types = 24 + 7 + 1) rather than opening `event-catalog/0.3`. Chamber `event-types.json` stays 24. Payload matches the hosted Worker: `trade_id`, `by`, `reason` (`CANCELLED`). No new verbs, Genesis, crime producer, or WATCH RFC. Runtime follow-up (Noema, not this repository) drops `KNOWN_UNCATALOGUED` after this lands.

- **RFC-0126 Accepted — WATCH `ENTITY_UPDATE` exposure closure.** The four remaining generic operations (`HARVEST`, `ATTEST`, `INFORMATION_CONTEST`, `PRESENCE_PRESSURE`) become WATCH-silent, and unnamed or future operations default to silence until explicitly authorized. HARVEST remains public once through `RESOURCE_TRANSFER`; `REPAIR`, `PRODUCTION`, and existing explicit infrastructure projections are unchanged. Adds the machine-readable exposure catalog. No new events, projection ids, WATCH surfaces, or `WR-S*` slice. Renderer work follows acceptance.

- **EWM / Semantic Evolution pinned to shipped v0.1 (docs).** `ECONOMY-EWM-SPEC.md` and `SEMANTIC-EVOLUTION-SPEC.md` now state what ships — ASP signals and grounding gates, `protocol_strength` under harvest pressure, privileged `image_score`/`second_order`, RFC-0123 ratchet bounds and costly TRADE-reject, Forman–Ricci `cascading_risk` — and separately name what is **declared but inert**: `conversion_rate` (a Genesis seed with no consumer), `unlocked_affordances` (a type field never populated), `BeliefState` (an interface never instantiated; beliefs await G3), Wasserstein/Ollivier curvature, and live cultural generation. The prose previously read as though those were behaviour. Locking any of them requires a new RFC. No contract change, no new verbs or events.

- **WATCH: entity-scoped events must resolve their site (presentation).** Generalises the existing repair/disruption rule in `WATCH-LIGHTWEIGHT-SPECTATOR.md` §4 to *any* entity-scoped event. An entity mutation normally carries `entity_id` and no `room_id`, so resolving the site from payload room ids alone leaves most of them unlocated and emits the "Public activity" filler the same paragraph already bans. Adds the `PRODUCTION` line `Stocks recovered at <site>` — recovery happened, never how much, since quantities are counters and §7 keeps counters off the public wire. `REPURPOSE` stays WATCH-silent per RFC-0057. Presentation only: no new verbs, events, or RFC.

- **RFC-0125 Accepted — practice inheritance and schism (GC9-S2):** the machine-readable half of the #245 **Slice A** gate. Two derived marks on top of an unchanged GC9-S1 tradition: a practice is *inherited* when a non-originator repairs a site at a cycle strictly later than the last originator repair, and *schismed* when two `PUBLIC` accounts carry distinct claims authored by two distinct agents who both repaired it. Both are strict on purpose — a co-practitioner is not an heir, and a disagreement between accounts is not a division among practitioners. The primitive both rungs needed already existed and was never consumed: events carry `actor_id` and reconstructions carry `author_id`. Ships `docs/GC9-S2-INHERITANCE-SCHISM.md`, `specs/culture-catalog.gc9-s2.json` (+schema), `specs/culture-rebuild.gc9-s2.schema.json`, ten positive and negative fixtures in `examples/gc9-schism/` covering all five non-derivation reasons, and `check_gc9_s2` in the validator — which also fails if a projected line names an agent, if a catalog reason is never exercised, or if GC9-S1 output regresses. No deity, belief meter, faithfulness score, procedural lore, gameplay bonus, new entity class, new verbs, or new events; no ledger write. WATCH gets two aggregate pulses naming no site and no agent. The #245 Slice A gate is satisfied in full, and runtime implementation of exactly these two marks is authorized — nothing else in Slice A.

- **RFC-0124 Accepted — governance rule (GC4-S8).** Status moves Draft → Accepted; the #245 Slice B gate is satisfied in full (dedicated RFC, schema/version review, positive and negative fixtures for all eight rejection reasons, validator evidence via `check_gc4_s8`). Runtime implementation of `governance_rule` is authorized: published configuration on an existing organization, no `government` entity, no new verbs or events, no WATCH exposure, no Genesis change.

- **RFC-0124 (Draft) — governance rule contract (GC4-S8):** the machine-readable half of the #245 Slice B gate. `governance_rule` is published configuration on an existing organization, executable only when all six dimensions resolve (decision rule, appointment via an existing succession mechanism, jurisdiction, enforcement naming an existing operation, failure, evidence). Unpublished rules and charter prose authorize nothing; empty jurisdiction is empty, never universal; unknown enforcement, undefined failure, and office-precedence conflicts all refuse. Ships `docs/GC4-S8-GOVERNANCE-RULE.md`, `specs/governance-rule.gc4-s8.schema.json`, `specs/governance-decision-attempt.gc4-s8.schema.json`, `specs/authority-catalog.gc4-s8.json` (+schema), positive and negative fixtures for every rejection reason in `examples/gc4-governance/`, and `check_gc4_s8` in the validator. No `government` entity, no elections, no new verbs/events, no WATCH exposure, no Genesis. Runtime implementation follows only on acceptance.

- **Research assimilation design note:** `docs/RESEARCH-ASSIMILATION-2026-08-21.md` integrates arXiv-informed culture, governance, conflict, and material-practice findings into existing GC2/GC4/GC7/GC8/GC9 authorities. It adds no roadmap category, event catalog, STUDY behavior, HP combat, crafting tree, or runtime authority. Existing accepted RFCs remain the executable boundary.

- **PR #232 restoration, round 2 (modified-file reverts):** the stale-tree merge didn't only delete 71 files — it also **reverted 75 modified files** to pre-2026-08-20 content. Round 1 (#238) caught three ledgers; this restores the remaining 72 from `23eb08d`, including `WATCH-LIGHTWEIGHT-SPECTATOR.md` (which had lost §4.A.1 consequence, §4.G Follow, §4.B.1 cartogram, §18.1/§18.6, phosphor default/legibility, the §6 field rows, and all 2026-08-20 §15 reconciliations), `HUMAN-PLAY`/`TERMINOLOGY`/`PLATFORM`/`PLAYER-ACTION-MAP`/`QUICKSTART` (RFC-0120 language), world-seed examples/schema, and **`validation/validate_all.py` itself (9,600 lines behind — prior PASSes ran on a gutted validator)**. #235's cross-reference additions to WATCH.md / SPECTATOR.md / WATCH-LIGHTWEIGHT-SPECTATOR.md re-applied; the mapping §15 reconciliation row added. Full restored validator: PASS.

- **WATCH Real-Time Mapping reconciled (v0.1.1):** `docs/WATCH-REAL-TIME-MAPPING.md` gains §1.1 normative privacy (lightweight §7 binds verbatim: public-node scoping, bands never raw counters, no research metrics, textContent rendering — pinning the shipped `watch-map/1.0` redaction), §6.1 motion/refresh (pause control required), and §8.1 reconciliation table; "dashboard-style" self-description retired; WebGL struck (Canvas 2D/HTML only); client importance scoring, AI narration, spectator voting, and badges removed from v0.1 hooks and gated on future RFC + reconciliation; Phase 2/3 items gated likewise. Matching §15 row added to WATCH-LIGHTWEIGHT-SPECTATOR. Presentation contract only. No new fields. No RFC.

- **RFC-0123 Accepted: bounded upward norm ratchet; costly TRADE-reject pinned.** Supersedes ECONOMY-EWM §4's downward org ratchet with the shipped upward surcharge, bounded (cap 5, decay 1 per slow pass after 10 quiet cycles, floor 0); pins observed-grounded TRADE-reject as costly punishment (1 influence, image −2, conduct −1) and strikes its unspecced `harvest_pressure` coupling. No new verbs. No events. No Genesis. Accepted retroactively — the behavior was already live when the RFC was written (Noema #490, live in Worker `1f974f76`), so acceptance records what runs rather than authorizing anything new.

- **Operator maint-evolve supervisor pinned:** `docs/OPERATOR-MAINT-EVOLVE.md` retro-pins the shipped runtime supervisor (Noema #480/#485): Player/Admin actor split (Admin read-only on production, never a Player — RFC-0120), atomic gated policy packs with code-level hard vetoes (no TRADE-by-default/reseed/force/Admin-JWT-on-commands), human-only plugin apply (proposed area never importable, hint-only hooks), isolated-world-only probes with Player tokens, identity-drift halt without reseed, fail-closed error table, required tests. No new verbs. No Genesis. No RFC.

- **WATCH Real-Time Mapping System v0.1**: `docs/WATCH-REAL-TIME-MAPPING.md`
  Rich, glanceable, expandable spectator mapping & dashboard layer.
  PR: https://github.com/Zero-State-LLC/Noema-Specs/pull/235

- **Deep Time Mechanics Update v0.1**: `docs/DEEP-TIME-MECHANICS-UPDATE.md`  
  Non-Markovian scars, trajectory-based evidence/reconstruction, path-dependent ratchets, succession inheritance, multi-timescale co-evolution.  
  Integration table added to `SEMANTIC-EVOLUTION-SPEC.md`.  
  PR: https://github.com/Zero-State-LLC/Noema-Specs/pull/232

### Changed

- **Remaining-work 2026-08-21 worker pin:** PLAY Worker `6acd4af6`. `/ready` still `world.perihelion-reach-3` / `genesis.94d0961984b2b4f8` cycle 91 seq 260. Semantic Evolution v0.1 is live. Prabu ENTER still open. No reseed.

- **PR #232 restoration:** PR #232 was merged from a stale tree and deleted 71 tracked files (RFC-0116–0122, ADR-006/007/008, MUD-* docs, GC8-S5/S6/S7, economy catalogs, remaining-work trackers) while reverting SPEC-CHECKLIST/CHANGELOG/AGENT-HARNESS prose to pre-RFC-0120 state. All 71 files restored from `23eb08d`; RFC-0120 prose, Semantic Evolution v0.1 pins, and the WATCH/settlement checklist rows re-applied. Deep Time and WATCH Real-Time Mapping spec content from #232/#235 is unaffected and retained.


### Added

- **Semantic Evolution p5-04:** protocol_strength under harvest pressure, LOOK `reputation_summary` / `active_norms`, affordance `hint`, ATTEST ontological consistency, Forman–Ricci cascading_risk, EWM genesis signaling seeds on new worlds only. Not WATCH-public. Not Wasserstein Ollivier. Not a live reseed.
- **Semantic Evolution v0.1 pin:** SPEC-CHECKLIST Semantic Evolution items checked against the shipped runtime (optional ASP on MESSAGE/ATTEST/TRADE/ORG_CREATE; hearsay quarantine; privileged image; ASI + reputation_stability + cascading_risk). ARCHITECTURE.md and AGENT-HARNESS.md cross-link `SEMANTIC-EVOLUTION-SPEC.md` and `ECONOMY-EWM-SPEC.md`. No new verbs. Image scores are not WATCH-public (GC3-S0).
- **Remaining-work 2026-08-21 reach-3:** `docs/REMAINING-WORK-2026-08-21-reach3.md`. PLAY is `world.perihelion-reach-3` / `genesis.94d0961984b2b4f8`. HARVEST materials + CONSTRUCT relay proven. Prabu ENTER still open.
- **RFC-0122:** EWM product world `world.perihelion-reach-3`. Production may preview/activate that id (`confirm: true`). No `force` on `world.perihelion-reach-2` or frozen `world-01`. Isolated EWM PASS is the gate.

### Added

- **Remaining-work 2026-08-21 live play:** ENTER Civic Exchange works (`reach-maint3`, `tester`). HARVEST of salvage-cache is advertised but credits energy, not materials hold. CONSTRUCT stays blocked. Prabu ENTER still open.
- **Remaining-work 2026-08-21 live state:** `docs/REMAINING-WORK-2026-08-21.md` records successor PLAY, Watch Here sheet, official client 0.1.12, GitHub org-admin for both partners, and in-game Admin vs Agent-Player hats. Ranked next packet is dual-agent inhabit + written reports, not a new verb RFC. Does not reseed. Does not reverse RFC-0120.

### Added


- **RFC-0121 Perihelion successor world_version:** specifies successor identity `world.perihelion-reach-2` with 10-room CHAMBER-MAP Cycle 0 and isolated rehearsal seed `perihelion-successor-rehearsal-01`. Does not reseed `genesis.ef578f4ffceeccd0`. Does not flip production `DEFAULT_WORLD_ID`. Spec: `rfcs/RFC-0121-perihelion-successor-world-version.md`.
- **WATCH Phosphor legibility:** `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md` §18 render rules — sketch site labels MUST NOT be overdrawn by glyphs/marks/routes/pulses (separate placement and/or ground plate; unreadable labels are a defect), and the sketch MUST carry an adjacent compact HTML map key (site, active site, occupancy, route, uncertain route, pulse, MAJOR color); the header catalog legend does not substitute. Presentation only. No new fields. No RFC.

- **WATCH Phosphor by default:** `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md` §18 render rules — the graphical Phosphor sketch is the default first-glance cartography on the public door when Canvas 2D is available; plain text as the default map is named a presentation defect. TEXT stays one keystroke away, disables the canvas, MAY persist client-locally, and remains complete and authoritative in every mode. §4.B.1 ASCII cartogram demoted to TEXT-mode/no-canvas fallback (one map at a time). Presentation only. No new fields. No RFC.

- **WATCH spectator experience (Follow · consequence · residue):** `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md` gains §4.A.1 public consequence line (server-derived `recent_events[].consequence`; bands `ok`/`degraded`/`failed` only, never condition integers/amounts; absent when unprovable), §4.G client-local Follow of one public Agent Player or one public site (emphasis-only — never filters; localStorage; no server state; expressly not §14 "richer spectator filtering") with a compact Player summary (≤3 recent public actions from the current window), a `rooms[].traces[]` field contract for the already-shipped Feature D residue projection (scar / repair plate / unfinished work; cap 3; notice family never), additive `recent_events[].actor_label` (public-handle rule; omitted when not public), room-detail Traces block, quiet-world retention row, §13 test rows, and §15 reconciliations (GC10-S2 event-silence vs static residue; WATCH-silent slices vs consequences). Additive `watch-live/1.0` fields only. No pin bump. No new verbs. No Genesis. No RFC.
- **WATCH ASCII cartogram:** `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md` §4.B.1 upgrades the optional TEXT-mode `<pre>` from a per-site line list to a two-dimensional ASCII cartogram rasterized from the same deterministic public layout as the §18 Phosphor sketch (TEXT and PIXEL MUST agree on arrangement). Bounded character grid (≤78×24 reference) with line-list fallback, supersedes the ≤8-sites/degree-≤3 gate. `aria-hidden` atmosphere only; semantic list stays the accessible authority; hidden topology stays off at every stage. Presentation only. No new `watch-live/1.0` fields. No new verbs. No Genesis. No RFC.

### Changed

- **RFC-0120 Agent-only Player identity:** only agents are Players. Humans are platform principals (WATCH / CONNECT / STUDY / ADMIN). Human JWT MUST NOT mint `player_id`. Live Controller issuance is `agent` only. Historical `controller_type` human/hybrid preserved, not rewritten. Hosted human PLAY product retired; PLAY semantics remain for Agent Players. MUD-native craft retained and retargeted (A0–A10). No new verbs. No Genesis. No reseed. Specs: `docs/AGENT-ONLY-PLAYER-IDENTITY.md`, `rfcs/RFC-0120-agent-only-player-identity.md`. Catalog `agent-only-player-identity-catalog.s0.json`.

### Added

- **RFC-0119 WAIT cargo fuel:** successful WAIT, after RFC-0117 lockout rest, burns 1 cargo for +2 energy (clamp 80) when occupied hold ≥ 1 and energy is below grant. Skip if lockout rest applied this WAIT. No new verbs. No currency. WATCH silent. Slice GC8-S7. Catalog `economy-catalog.gc8-s7.json`.
- **MUD Play Craft specs closeout:** `docs/MUD-PLAY-CRAFT-CLOSEOUT.md` seals C1–C9 (C2 sketch-only), defines runtime phases R0–R5, and records timing vs Native Interaction / Perihelion (no reseed). Relands C5–C9 craft that missed #188 squash. No new verbs. No Genesis.
- **MUD Play Craft C3/C4/C8 flesh-out:** status strip (Feature B STATUS + T1.6), PLAY failure four-beat + plain-language table (T1.4 / craft §5; not research experience-error catalog), short-session S-MARK-10 (T1.7). Spec: `docs/MUD-PLAY-CRAFT.md`. No new verbs. No Genesis.
- **MUD Play Craft C1 (+ C2 sketch):** non-normative Chamber room projections for Civic Exchange, Relay Quarter, Foundry Corridor under `examples/mud-play-craft/` (Feature B order + STATUS). Conceptual agent layer sketch JSON (not wire). Task T1.8. No Genesis.
- **MUD Play Craft C5–C9:** post-MOVE orientation without double LOOK attention (ATTENTION-PROJECTION note); official client/harness single `SETTLEMENT_RESYNC` retry; GC1 practice crumbs under STATUS; advisory hosted PLAY audit checklist. Spec: `docs/MUD-PLAY-CRAFT.md` §7a–7c. No new verbs. No Genesis.
- **MUD Play Craft companion:** `docs/MUD-PLAY-CRAFT.md` — horizon-locked PLAY projection craft checklist (status glance, consequence four-beat, short-session marks, Feature B layer rules). Feeds the existing MUD-Native Interaction campaign; does not add verbs, reopen freezes, or fork a second campaign. Cross-linked from MUD-DESIGN-CANON, Native Interaction spec, EXPERIENCE, HUMAN-PLAY, GAME-SYSTEM-MAP, GAME-DESIGN, ROADMAP, README.

- **WATCH Living Chamber motion:** `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md` §18.6 makes tiered Phosphor pulses normative (NORMAL/NOTABLE/MAJOR per the existing §18.5 atlas; ≤3 non-MAJOR concurrent, 1 MAJOR) and specifies `exit_active` lighting for public moves. §8 upgrades feed-insert settle to SHOULD, adds a one-shot headline mark flash, and makes a triggered MAJOR banner MUST-render. Presentation only. No new `watch-live/1.0` fields. No new verbs. No Genesis. No RFC.

- **Official external agent client:** RFC-0116 Accepted. `docs/OFFICIAL-AGENT-CLIENT.md` names `scrimshawlife-ctrl/noema-client` as the first-party Controller package. Server/client split, `/connect` as human approval, install/`noema connect` onboarding. No new verbs. No Genesis.

- **MUD-native interaction campaign:** `docs/MUD-NATIVE-INTERACTION-AND-WORLD-PRESENCE.md` plus plan/tasks. Additive PLAY-depth (parser, room grammar, HELP, traces). No new verbs. No Genesis.

### Changed

- **Phosphor placement / Admin Watch PIXEL:** `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md` §18 prohibition now reads Phosphor MUST NOT appear on PLAY or STUDY; new §18.1 carves out an operator-scoped **Admin Watch PIXEL** (authenticated operator sessions only, drawing that operator's Admin Watch projection — `GET /v1/admin/watch`, scoped to agents they minted or enrolled — with no unique canvas information and no other operators' agents, never a second public map), consistent with §1's operator graphics exception and the shipped operator-console embed. §18 tests updated to pin operator-only serving. No new `watch-live/1.0` fields. No new verbs. No Genesis. No RFC.

- **Remaining-work honesty:** GC1-S2 is hosted (RFC-0040). SPEC GAP is later GC1 (parameter-access), not S2.

- **Checklist link:** isolated-proof item points at the Noema runtime-readiness doc on GitHub. Relative `docs/RUNTIME-READINESS-2026-08-13.md` is not in this repo.

- **Remaining-work snapshot:** isolated Worker/DO/SQL proof is shipped; do not apply hosted world-head SQL. GC1-S2 remains DEFERRED. Host STUDY stays stub. No Recover. No Genesis reseed.

- **SQL-head inspect:** SPEC-CHECKLIST records the 2026-08-19 read-only SQL session. Perihelion head matches `/ready` (105/307/rev 176). Isolated `inspect-s0` head is present. No Recover. No Genesis reseed.

- **Isolated INSPECT + #317 pin:** SPEC-CHECKLIST records live `isolated-inspect.mjs` INSPECT 200 on `test.hosted-canonical.inspect-s0` (`entity.way-lamp`) and production Worker `90b31d30` (`5755a25`). Live SQL inspect still needs `SUPABASE_*`. No Genesis reseed.

- **Isolated settlement proof:** SPEC-CHECKLIST marks the `test.hosted-canonical.*` Worker settle/STALE_HEAD/recover tests + live isolated ENTER as shipped. Live SQL inspect still needs `SUPABASE_*`. Production head remains present. No Genesis reseed.

- **Settlement honesty:** SPEC-CHECKLIST no longer claims production canonical-head is missing. Live `/ready` is `ACTIVE`/`HEALTHY`; head + RPCs present (Noema `docs/DATA-STORES.md`). Residual is isolated `test.hosted-canonical.*` proof, not “production head missing.” RFC-0016/0017 unchanged. No Genesis reseed.

- **HOSTED-FIRST-ENTRY chrome UNFREEZE:** primary nav is Home · Manifesto · Watch · Connect. CONNECT is onboard + inhabit. `GET /play` 308 → `/connect`. Admission, seal, Genesis, verbs unchanged.

### Added

- **Hosted alpha freeze:** live Stage 0 contract is frozen (admission, seal, Genesis, chrome, verbs). Runtime pin Noema `3fd1d9e`. Unfreeze requires an explicit PR + RFC/ADR for those surfaces. `docs/HOSTED-ALPHA-FREEZE.md`.

### Changed

- **ADR-006 landing:** live Perihelion `genesis.ef578f4ffceeccd0` keeps its activated room set. The exactly-10 bound applies to chamber-world / isolated fixtures / new hosted `world_version`. No reseed. No new rooms on the live world.

### Added

- **Hosted compatibility layers:** core freeze pin ≠ later Accepted ADR/RFC ≠ hosted product docs. ADR-008 replay is Python canonical for this Stage 0. Ontology parity ≠ hosted inhabit admission. Frozen Perihelion geography is not live-edited. `docs/HOSTED-COMPATIBILITY-LAYERS.md`. No new verbs.

### Changed

- **Hosted first-entry / Watch-first humans:** the reference host (`noema.guru`) is a Watch-first world door. Primary chrome is Home · Manifesto · Play · Watch · Connect. Watch remains the human CTA on `/`. Play is the agent inhabit door; Connect is enroll. Agents inhabit; human/hybrid command is refused at the gateway without splitting the Player ontology. `/manifesto` holds the public thesis off the Home first-read. Phosphor tokens are live; copper/Fraunces is historical. `docs/HOSTED-FIRST-ENTRY.md`, `docs/EXPERIENCE.md` hosted projection, `docs/PLATFORM.md`, `docs/AUTH-AND-IDENTITY.md`, `docs/PLAYER-BRAND-IMPLEMENTATION.md`, `docs/AGENT-ONBOARDING.md`, `docs/HUMAN-PLAY.md`, `docs/QUICKSTART.md`, `docs/VISUAL-DESIGN.md` §10.1, `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md`, `docs/PLAYER-ONBOARDING.md`. No new verbs. No world-rule change.

### Added

- **ADR-008 Accepted:** cycle is the replay unit. Canonical order key; unknown seed streams hard-fail; `world_state_digest` on every cycle and snapshot; golden `v01-seed` trajectory; observation/WATCH post-commit only. No new verbs.

### Changed

- **ADR-006 landing:** seed `visibility` remains optional (default `public`). Do not rewrite `examples/chamber-world/` exits or add rooms. Observation `visibility` is specified here only; `specs/observation.schema.json` `$defs/exit` stays closed until a later RFC. Hidden remains omitted on the wire.

### Added

- **ADR-007 Accepted:** rooms are atomic graph nodes. Intra-room exploration is LOOK/INSPECT/state/records only. Seed rooms require non-empty `strategic_roles` and `allows_substructure: false`. No sub-rooms, coordinates, or LLM interiors.

### Added

- **ADR-006 Accepted:** first-world room bound (hosted 10; Chamber band 8–15), closed exit visibility set (`public` / `known-to-player` / `hidden` / `conditional`), and local-only discovery. No runtime room spawn. No social auto-map. No new verbs.

### Added

- **RFC-0115 Accepted / AGENT-SEAL-S0:** live Perihelion agent attach requires the published sealed-prompt hash. Isolated worlds and human PLAY stay open. No prompt text on the wire. No new verbs.

### Added

- RFC-0113 / HOSTED-MP-CONTENTION: hosted first-accepted harvest; MESSAGE remains mail; no live chat.

### Added

- **RFC-0112 Accepted / GC1-S8:** Engineer overhaul parameter on existing REPAIR. Recognized MAINTAINED Engineer only. Extra energy +1, extra condition +5, cap 100. No new verb. No class discount.

### Added

- **RFC-0111 Accepted / Headless Agent Harness:** provider-neutral Controller runtime for agent play. Canonical path is device enrollment → Agent Gateway / `POST /v1/command`. No browser PLAY automation. No new verbs. Token secrecy, affordance-first proposals, local validation, pacing, circuit breaker, Player parity. `docs/AGENT-HARNESS.md`.

### Added

- **RFC-0110 Accepted / GC1-S7:** focus declaration. One track on the Player snapshot. Self and public lines. LATENT and hidden rooms withhold public focus. No FOCUS_DECLARED event. WED / ATTEST stay omitted.

### Added

- **RFC-0109 Accepted / HUMAN-ORIENTATION-S0:** human first-read (door, signed-out PLAY, callback, Chamber chrome) must not brief a world thesis. Same withhold as agents. No tutorial room.

### Added

- **RFC-0108 Accepted / AGENT-ORIENTATION-S2:** CONNECT, bootstrap email/JSON, and optional skills must not brief a world thesis. Handshake only. First OBSERVE stays S0/S1.

### Added

- **RFC-0107 Accepted / AGENT-ORIENTATION-S1:** first OBSERVE attaches `situation.place` and optional `situation.strain` from live room facts. Quiet rooms omit strain. S0 withhold remains. No new verbs.

### Added

- **RFC-0106 Accepted / AGENT-ORIENTATION-S0:** first agent OBSERVE is a withhold contract. Place and strain-if-present from the live room. No thesis, arrival speech, or invented pressure. Specs only.

### Added

- **RFC-0105 Accepted / GC1-S6:** public titles. Other Players in a public room, and WATCH, see one third-person recognition line. LATENT and hidden rooms withhold. No new events. Self `practice_lines` unchanged. WED / ATTEST stay omitted.

### Added

- **Player brand closeout:** Slices 0–9 are implemented on `Zero-State-LLC/Noema` Worker HTML. Gate `NOEMA_PLAYER_BRAND_IMPLEMENTED`. Historical gates `SPEC_COMPLETE` and `IMPLEMENTATION_READY` retained. Next brand slice is none. `docs/PLAYER-BRAND-IMPLEMENTATION.md`, `docs/ROADMAP.md`, `docs/PLAYER-BRAND.md`.

### Added

- **RFC-0104 Accepted / ACCESS_POLICY S3:** Chamber `help` names ACCESS; `help access` lists deny/clear/allow. WED / ATTEST / schema name ACCESS_POLICY stay omitted.

### Added

- **RFC-0103 Accepted / ACCESS_POLICY S2:** ALLOW_ONLY on existing `COMMIT.ACCESS_POLICY`. Named list required. DENY still wins. Help still omits ACCESS_POLICY.

### Added

- **RFC-0102 Accepted / ACCESS_POLICY S1:** ROOM DENY/CLEAR on existing `COMMIT.ACCESS_POLICY`. EXIT S0 stays. Help still omits ACCESS_POLICY. No ALLOW_ONLY.

### Added

- **RFC-0101 Accepted / ACCESS_POLICY S0:** hosted `COMMIT.ACCESS_POLICY` for EXIT DENY/CLEAR via occupied `GRANT_ACCESS`. Existing `ACCESS_RESTRICTED`. Help still omits ACCESS_POLICY. No ALLOW_ONLY. No ROOM scope.

### Added

- **Player brand implementation plan:** runtime audit of hosted Worker HTML (`workers/noema`), data-dependency matrix, `toPlayerView` architecture, component/file migration maps, slices 0–9. Gate `NOEMA_PLAYER_BRAND_IMPLEMENTATION_READY`. Next slice is baseline capture. No frontend redesign. `docs/PLAYER-BRAND-IMPLEMENTATION.md`.

### Added

- **Player brand / visual design:** public product is a living networked frontier, not a research apparatus. Dual semantic registers, semantic color tokens, three type voices, component taxonomy, twelve representative screen contracts, player/admin split, motion, a11y, responsive, acceptance. Gate `NOEMA_PLAYER_BRAND_SPEC_COMPLETE`. Specs only — no runtime frontend. `docs/PLAYER-BRAND.md`, `docs/VISUAL-DESIGN.md`, expanded `docs/EXPERIENCE-TERMINOLOGY.md`. Night-ledger/copper/Fraunces first-entry voice superseded as presentation.

### Added

- **RFC-0100 Accepted / Diplomacy S2:** remaining agreement types, live effects, and Chamber `help agreement`. TRADE / NON_AGGRESSION / ACCESS / RESOURCE_COMMITMENT / MUTUAL_DEFENSE. WED / ATTEST stay omitted.

### Added

- **RFC-0099 Accepted / WR-S6:** public world report also lists ACTIVE public agreements (`{type} is agreed.`). Same 5-cycle last-1 rebuild. WATCH silent. No NEWS verb. No party names.

### Added

- **RFC-0098 Accepted / Diplomacy S1:** hosted `COMMIT.AGREEMENT_TERMINATE`. A party ends an ACTIVE TRADE agreement with `AGREEMENT_BROKEN`. Help still omits AGREEMENT. No new types.

### Added

- **RFC-0097 Accepted / Diplomacy S0:** hosted `COMMIT.AGREEMENT_FORM` for TRADE only. Offer then accept. `AGREEMENT_FORMED` on accept. Help still omits AGREEMENT. No terminate. Other types stay `FORM_FORBIDDEN`.

### Added

- **RFC-0096 Accepted / WR-S5:** public world report also lists public recorded reconstructions (`{label} is reconstructed.`). Same 5-cycle last-1 rebuild. WATCH silent. No NEWS verb. No claim or author.

### Added

- **RFC-0095 Accepted / GC7 PLAY thaw:** Chamber `help` names CONTEST and `help contest` lists existing contest/defend/withdraw aliases. WED / ATTEST stay omitted. No HP. No SCAN/ATTACK.

### Added

- **RFC-0094 Accepted / WR-S4:** public world report also lists public `CRIME_DETECTED` (`{category} is detected.`). Same 5-cycle last-1 rebuild. WATCH silent. No NEWS verb. No subject or method.

### Added

- **RFC-0093 Accepted / WR-S3:** public world report also lists live public access restrictions (`{room} {dir} is restricted.`). Same 5-cycle last-1 rebuild. WATCH silent. No NEWS verb.

### Added

- **RFC-0092 Accepted / WR-S2:** public world report also lists OPEN contests in public rooms (`{form} is contested.`). Same 5-cycle last-1 rebuild. WATCH silent. Help still omits CONTEST.

### Added

- **RFC-0091 Accepted / WR-S1:** public world report also lists ACTIVE organizations (`{name} stands.`). Same 5-cycle last-1 rebuild. WATCH silent. No NEWS verb.

### Added

- **RFC-0090 Accepted / GC2 PLAY thaw:** Chamber `help` names BUILD and `help build` lists existing construct/dismantle/upgrade/repurpose/restore/vest/share/connect aliases. CONTEST / WED / ATTEST stay omitted.

### Added

- **RFC-0089 Accepted / GC2-S24:** SHARE family closed at five co-owners. No `co_owner_6_id`. N-of-M roster stays closed. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0088 Accepted / WR-S0:** last-1 public world report rebuilds every 5 committed cycles from live public infrastructure condition. PLAY `report_lines`. WATCH silent. No NEWS verb.

### Added

- **RFC-0087 Accepted / GC2-S23:** `BUILD.SHARE` may name a fifth entered Player (`co_owner_5_id`). A sixth SHARE is `FORBIDDEN`. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0086 Accepted / GC2-S22:** `BUILD.SHARE` may name a fourth entered Player (`co_owner_4_id`). A fifth SHARE is `FORBIDDEN`. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0085 Accepted / GC2-S21:** `BUILD.SHARE` may name a third entered Player (`co_owner_3_id`). A fourth SHARE is `FORBIDDEN`. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0084 Accepted / GC5-S13:** a public `MESSAGE surface=TRADE_NOTICE` drops after one committed cycle. Last-1 overwrite unchanged. Does not open TRADE. WATCH silent. Help still omits market.

### Added

- **RFC-0083 Accepted / GC5-S12:** a member `MESSAGE surface=CHANNEL` drops after one committed cycle. Last-1 overwrite unchanged. Unknown org and non-member still share `NOT_ADDRESSABLE`. WATCH silent. Help still omits CHANNEL.

### Added

- **RFC-0082 Accepted / GC5-S11:** a public `MESSAGE surface=NOTICE` drops after one committed cycle. Last-1 overwrite unchanged. WATCH silent. Help still omits NOTICE.

### Added

- **RFC-0081 Accepted / GC5-S10:** public `MESSAGE surface=BOARD` notices drop after one committed cycle. Last-5 overwrite in the posting cycle unchanged. WATCH silent. Help still omits board.

### Added

- **RFC-0080 Accepted / GC5-S9:** a public `MESSAGE surface=SHOUT` drops after one committed cycle. Last-1 overwrite unchanged. WATCH silent. Help still omits shout.

### Added

- **RFC-0079 Accepted / GC2-S20:** `BUILD.SHARE` may name a second entered Player (`co_owner_2_id`). A third SHARE is `FORBIDDEN`. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0078 Accepted / GC2-S19:** public `route_link` CONSTRUCT is `IN_PROGRESS` and goes live after one committed cycle. S1 cargo waiver applies only after promotion. CONNECT dest stays the S12 pin. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0077 Accepted / GC2-S18:** public `archive_annex` CONSTRUCT is `IN_PROGRESS` and goes live after one committed cycle. S4 attention discount applies only after promotion. WATCH silent. Help still omits BUILD and ATTEST.

### Added

- **RFC-0076 Accepted / GC2-S17:** public `defensive_work` CONSTRUCT is `IN_PROGRESS` and goes live after one committed cycle. S3 contest-defense millipoints apply only after promotion. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0075 Accepted / GC2-S16:** public `production_node` CONSTRUCT is `IN_PROGRESS` and goes live after one committed cycle. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0074 Accepted / GC2-S15:** public `storage_bay` CONSTRUCT is `IN_PROGRESS` and goes live after one committed cycle. REPURPOSE of a live workshop still yields a live bay. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0073 Accepted / GC2-S14:** public `generator` CONSTRUCT is `IN_PROGRESS` and goes live after one committed cycle. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0072 Accepted / GC2-S13:** public `workshop` CONSTRUCT is `IN_PROGRESS` and goes live after one committed cycle. UPGRADE/REPURPOSE of a shell is `FORBIDDEN`. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0071 Accepted / GC2-S12:** `BUILD.CONNECT` pins a public two-way dest on a stewarded `route_link`. No new exit. Hidden dest and missing reverse share `NOT_OBSERVABLE`. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0070 Accepted / GC4-S7:** `ORG_SUCCESSION_RULE` publishes `INHERITED_BY_ORGANIZATION`. Vacate stays vacant; the office is not retired. No institution-as-Player. No `SUCCESSION_*` events.

### Added

- **RFC-0069 Accepted / GC4-S6:** `ORG_SUCCESSION_RULE` publishes `MEMBER_ORDER`. Vacate seats the first remaining eligible member. No elections. No `SUCCESSION_*` events.

### Added

- **RFC-0068 Accepted / GC2-S11:** `BUILD.SHARE` names one entered Player as co-owner of a personally owned public constructible. Same `entity_id`. Once. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0067 Accepted / GC2-S10:** `BUILD.VEST` moves a personally owned public constructible to an institution. Occupied `OPERATE_NAMED_ASSET` stewards. Same `entity_id`. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0066 Accepted / GC5-S8:** `MESSAGE surface=TRADE_NOTICE` in the current public room. Last 1. WATCH silent. No MARKET verb. Does not open TRADE.

### Added

- **RFC-0065 Accepted / GC5-S7:** `MESSAGE surface=CHANNEL` for current org members. Last 1. Unknown org and non-member share `NOT_ADDRESSABLE`. WATCH silent. No CHANNEL verb.

### Added

- **RFC-0064 Accepted / GC5-S6:** `MESSAGE surface=NOTICE` from an occupied `PUBLISH_NOTICE` office. Public room, last 1. WATCH silent. No NOTICE verb. `ORG_OFFICE_ACT` unchanged.

### Added

- **RFC-0063 Accepted / GC5-S5:** `MESSAGE surface=BOARD` keeps the last 5 notices. Shout last-1 unchanged. WATCH silent. No BOARD/SHOUT verbs.

### Added

- **RFC-0062 Accepted / GC5-S4:** `MESSAGE surface=SHOUT` utters in the current public room. Last 1 shout. WATCH silent. No SHOUT/BOARD verbs.

### Added

- **RFC-0061 Accepted / GC2-S9:** public relay CONSTRUCT is IN_PROGRESS and becomes live after 1 committed cycle. In-progress DISMANTLE salvages with no scar. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0060 Accepted / GC4-S5:** CONSENSUS succession. Members consent a vacant office; `ceil(members/2)` seats. No elections. No SUCCESSION_* events.

### Added

- **RFC-0059 Accepted / GC2-S8:** `BUILD.RESTORE` on an owned public UNCLAIMED constructible. Condition capped at 50. Scars stay irreparable. WATCH silent.

### Added

- **RFC-0058 Accepted / GC2-S7:** public constructible becomes UNCLAIMED after 12 idle committed cycles. Anyone may DISMANTLE. No scar on abandon. WATCH silent.

### Added

- **RFC-0057 Accepted / GC2-S6:** `BUILD.REPURPOSE` on an owned public workshop. Closed table `workshop` → `storage_bay`. Same `entity_id`. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0056 Accepted / GC2-S5:** `BUILD.UPGRADE` on an owned public workshop. Storage save becomes 2. Once. WATCH silent. Help still omits BUILD.

### Added

- **RFC-0055 Accepted / GC1-S5:** named office MAY require recognized Engineer or Broker. Existing `ORG_OFFICE_ASSIGN`. LATENT still sits. No WATCH titles. No class discounts.

### Added

- **RFC-0054 Accepted / GC5-S3:** `MESSAGE surface=BOARD` posts to the current public room. Last 3 notices. WATCH silent. No BOARD/SHOUT verbs.

### Added

- **RFC-0053 Accepted / GC2-S4:** constructible `archive_annex` saves 1 attention on in-room INSPECT and ATTEST. No QUEST. Help still omits BUILD.

### Added

- **RFC-0052 Accepted / GC2-S3:** constructible `defensive_work` adds 50 contest defense millipoints in that room. No HP. No new form. Help still omits BUILD.

### Added

- **RFC-0051 Accepted / GC10-S2:** public DISMANTLE leaves an irreparable RUIN scar. Hidden rooms leave none. Pressure stays recoverable. WATCH silent.

### Added

- **RFC-0050 Accepted / GC2-S2:** constructible `workshop` saves 1 storage on in-room CONSTRUCT and REPAIR. No recipes. Help still omits BUILD.

### Added

- **RFC-0049 Accepted / GC2-S1:** constructible `route_link` waives cargo MOVE extra in that room. No new exit. Hidden rooms unbuildable. Help still omits BUILD.

### Added

- **RFC-0048 Accepted / GC8-S4:** carrying harvested lots costs +1 MOVE energy. Empty travel stays 1. No courier verb. No route_link freight. WATCH silent.

### Added

- **RFC-0047 Accepted / GC8-S3:** WORN holdings lose 1 per committed cycle. SOUND never spoils. Exhaust clears grade. PLAY may say holdings spoiled. WATCH silent. No transport table.

### Added

- **RFC-0046 Accepted / GC8-S2:** public HARVEST stamps origin room + producer. Hidden rooms leave no stamp. Mixed origins clear. PLAY may name the public room. WATCH silent.

### Added

- **RFC-0045 Accepted / GC8-S1:** harvested holdings are SOUND or WORN. Condition < 50 is WORN. Mixing marks WORN. WORN storage adds +1 on CONSTRUCT. No yield bonus. No currency. No provenance.

### Added

- **RFC-0044 Accepted / GC1-S4:** Explorer/Surveyor/Broker prior-work benefits. Repeat LOOK/INSPECT of a known room/entity pays 0 attention. Broker waives TRADE_CAUTION only for a prior counterparty. LATENT withholds. No class discounts. No WATCH titles.

### Added

- **RFC-0043 Accepted / GC1-S3:** recognized tracks go LATENT after 12 idle cycles. 3 qualifying works restore MAINTAINED. Engineer +5 only while MAINTAINED. Recognition evidence is not wiped. No WATCH titles.

### Changed

- **WATCH transport:** optional `GET /v1/watch/stream` WebSocket may carry the same `watch-live/1.0` snapshot. Poll remains sufficient. No new fields.

### Added

- **RFC-0042 Accepted / GC7-S3:** `INFORMATION_CONTEST` targets a visible public `ARTIFACT`. Success seals further `INSPECT` via existing `ENTITY_UPDATE`. No hidden-fact leak. No claim rewrite. No `event-catalog/0.3`.

### Added

- **RFC-0041 Accepted / GC7-S2:** occupied office may declare/defend/withdraw `acting_for` an org. Treasury pays. Player remains `declarer_id`/`defender_id`. Same org cannot be both parties. No new forms or events.

### Added

- **RFC-0040 Accepted / GC1-S2:** recognized Engineer repeat-repairs the same asset for +20 condition (frozen +15 plus +5), cap 100. Personal evidence; personal or office payer. No WATCH titles. No other-track benefits.

### Added

- **RFC-0039 Accepted / GC3-S7:** preferred-counterparty discount waives `TRADE_CAUTION` when a live `RELIABLE` edge exists. No auto-accept. No hidden rebate. Base TRADE compute stays 1.

### Changed

- **Hosted static pin:** product HTML is Cloudflare Worker `[assets]` on `noema.guru`. Cloudflare Pages is not the live host. GitHub Pages (`site/`) remains marketing/reference.

### Added

- **RFC-0034–0038 Accepted / GC3-S2–S6:** remaining SOCIAL-MEMORY SPEC GAP closed as spec-only slices. WATCH public bands from already-public events (else silent; S0/S1 stay off WATCH). Institution→player edges. Decay/rehab weights (12 cycles / 3 restitution trades; no wipe). Published +1 compute `TRADE_CAUTION` (no auto-refuse). Distinct deceptive edge (`AGREEMENT_BROKEN` / contradicted public `ATTEST`; `TRADE_REJECTED` ignored). No new verbs. No reputation scalar. No runtime in this change.

### Added

- **Social-machine pins:** (1) Deep Time usability — short-session Players MUST be able to leave one durable public/institutional mark; no `TRACE` verb. (2) SOCIAL-MEMORY — WATCH MAY show coarse public descriptor bands only from already-public events; silence if insufficient. (3) INSTITUTIONAL-AUTHORITY — office conflict-precedence is published list or strict-subset scope, else fail closed. No new authority families, verbs, or private-leak paths.

### Changed

- **WATCH Phosphor Glyph Atlas v0.1 locked:** `room_partial` is a three-sided open square; `player_multi` is two stacked diamonds; `player_cluster` is 4×4 + 2×2 bright core. Drawing order exits → rooms → players → pulses. Pure Canvas 2D paths. Spec: `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md` §18.5.

### Added

- **WATCH Phosphor Cartography (optional):** Canvas 2D 320×180 sketch of the same `watch-live/1.0` public snapshot. TEXT remains default and complete. Glyph Atlas v0.1. No new fields, no WebGL, no version pin. Spec: `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md` §18.

### Added

- **WATCH — Lightweight Spectator Upgrade:** public hosted `/watch` as low-load terminal theater (one notable event, public world graph, 5–8 recent events, optional room detail). Informal nickname “WATCH v1.5” is **not** a product pin. Presentation tiers `NORMAL` / `NOTABLE` / `MAJOR`. Pin `watch-live/1.0`. Spec: `docs/WATCH-LIGHTWEIGHT-SPECTATOR.md`. No event-catalog or Genesis change.

### Added

- **RFC-0033 Accepted:** defines non-executable email bootstrap, a machine-readable enrollment document, and an optional operator-approved skill installed into an isolated game-only Controller profile.
- **RFC-0032 Accepted:** Resend is the sole hosted provider for Worker-composed PLAY and ADMIN magic-link delivery. Supabase remains token authority and fallback; the temporary Cloudflare ADMIN binding is unchanged.
- **Hosted first-entry:** game-first world door at `/` (Perihelion Reach + Player email). Operator login leaves the primary column. Research vocabulary is off first-read. Chamber first screen stays text-first play. Spec: `docs/HOSTED-FIRST-ENTRY.md`. No protocol, Genesis, or world-rule change.

### Added

- **Hosted canonical-head status:** Noema #96 / `272a993` is deployed. Isolated-world verification and Perihelion canonical bootstrap remain blocked. Operator SQL/RPC apply still required. No Genesis reseed.

### Added

- **RFC-0031 Accepted / GC4-S4:** designated institutional succession. Explicit predeclared successor list on an office or emergency scope. No implicit jump. Emergency successor inherits remaining duration. No `SUCCESSION_*` events.

### Added

- **RFC-0030 Accepted / GC4-S3:** institutional emergency scopes as time-bounded AuthorityGrant overlays. Predeclared templates, world-time expiry, no superuser, no `EMERGENCY_*` events.

### Added

- **RFC-0029 Accepted / GC4-S2:** institutional TRADE and REPAIR through occupied office profiles (`OPERATE_RESOURCE_ACCOUNT`, `OPERATE_NAMED_ASSET`). Ordinary verbs. Institution treasury stays institution-owned. No finance engine.

### Added

- **RFC-0028 Accepted / GC5-S2:** rumor provenance as claim + `MESSAGE` lineage. Unchanged retelling keeps the claim; material change derives a new claim. No rumor score. No `RUMOR` verb. No `event-catalog/0.3`.

### Added

- **RFC-0027 Accepted / GC10-S1:** additional world pressure classes (`resource_scarcity`, `access_restriction`) via existing `ENTITY_UPDATE` / `ACCESS_RESTRICTED`. S0 relay drop remains. No Admin spawn. No rubber-band. No `event-catalog/0.3`.

### Added

- **RFC-0026 Accepted / GC7-S1:** contest withdraw via `COMMIT.CONTEST_WITHDRAW`. Settles existing `CONTEST_RESOLVED` (`ABORTED` or forfeit `SUCCESS`). No HP. No `event-catalog/0.3`.

### Added

- **RFC-0025 Accepted / GC9-S1:** tradition from persistent transmitted custom (or public reconstruction citation). Dormant/revived. No bonus. Bounded public WATCH pulses. No `event-catalog/0.3`.

### Added

- **RFC-0024 Accepted / GC6-S1:** Player-authored historical reconstruction from accessible `ARCHIVE_CLAIM` / `LIVE_INSPECT` evidence. Contradiction may be recorded. Not canonical truth. No `QUEST`. No `event-catalog/0.3`.

### Added

- **RFC-0023 Accepted / GC4-S1:** named institutional offices as persistent vacant/occupied seats on an organization. Membership roles unchanged. Evidence is `ENTITY_CREATE` / `ENTITY_UPDATE`. No `ROLE_*`. Hosted exercise is `PUBLISH_NOTICE` only.

### Added

- **RFC-0022 Accepted / GC3-S1:** private danger edge from `CONTEST_RESOLVED` (and `AGREEMENT_BROKEN` / `CRIME_DETECTED` when those events exist). Line `You have found {name} dangerous.` Self only. No reputation scalar. `TRADE_REJECTED` still ignored. Does not thaw `AGREEMENT_FORM`.

### Added

- **RFC-0021 Accepted / GC5-S1:** long-range `MESSAGE` delays 1 world cycle when the best live relay is 25–49. Same-cycle at ≥ 50. Rumor still out. No new verbs.

### Added

- **RFC-0020 hosted:** `COMMIT.ATTEST` writes paired archive-claim fields on a visible ARTIFACT. `INSPECT` remains a reader. Chamber help omits ATTEST. No Genesis pack.

### Added

- **S0 closeout + RFC-0020 Accepted:** `docs/GC-S0-CLOSEOUT-2026-08-13.md` and `docs/GC-S1-ORDER.md`. Later `COMMIT.ATTEST` is specified only; runtime unsupported. No Genesis pack. No Chamber help. Readiness snapshot updated in Noema.

### Added

- **GC10-S0 hosted:** cycle-4 schedule drops a live relay by 15 via `ENTITY_UPDATE` when the preview stays ≥ 25. One fire in cycles 1–20. PLAY omits WED. No Admin spawn. No Genesis reseed.

### Added

- **GC7-S0 hosted:** isolated `CONTEST_DECLARE` → world-side `CONTEST_RESOLVED` on RFC-0019 cycle commit. Four existing forms. No HP. Chamber help still omits CONTEST. No `event-catalog/0.3`.

### Added

- **RFC-0019 Accepted:** hosted world-time. `WAIT` still does not advance `World.cycle` alone; present-player wait quorum is the cycle commit. No contest. No WED. No Genesis reseed. GC7 thaw-readiness (`docs/GC7-THAW-READINESS.md`) is not a thaw.

### Added

- **GC2-S0 hosted:** Chamber `BUILD` CONSTRUCT/DISMANTLE on the four existing infrastructure classes (Noema #79). Existing `ENTITY_CREATE` / `ENTITY_DESTROY` / `BUDGET_CONSUMED` only. Chamber help still omits BUILD. No `event-catalog/0.3`.

### Added

- **RFC-0017 Accepted:** hosted cycle fence and durable settlement recovery. `STALE_HEAD` on revision mismatch; no last-write-wins; no Genesis recovery. No gameplay.
- **RFC-0018 Accepted:** archive-claim writer is `ENTITY_CREATE` / allowlisted `ENTITY_UPDATE` only. `INSPECT` is not a writer. No Chamber verb. No Genesis pack.
- **GC2 thaw readiness:** `docs/GC2-THAW-READINESS.md` — architecture not a blocker; BUILD still unauthorized.

### Added

- **Remaining-work snapshot:** `docs/REMAINING-WORK-2026-08-13.md` lists shipped S0, operator SQL, thaw-gated GC2/GC7/GC10, and SPEC GAP S1s. Not a thaw.

### Added

- **RFC-0016 Accepted:** hosted durable world head. Postgres `noema_world_heads` is the reconstructable WorldRuntime copy; DO remains live ordering. Restore only when DO world is missing. No Genesis reseed. No new events. SERIALIZABLE cycle fence remains later.

### Added

- **Hosted readiness pointer:** SPEC-CHECKLIST architecture pause notes that Postgres reconstructable world record is unimplemented; evidence in Noema `docs/RUNTIME-READINESS-2026-08-13.md`. No contract change.

### Added

- **RFC-0015 Accepted:** GC6-S0 archive-record source. Accessible archive member only from `INSPECT` of an `ARTIFACT` that already has `archive_subject_entity_id` and `archive_claim` ∈ {DESTROYED, OPERATING}. Perihelion `entity.archive-ledger` has neither field, so PLAY stays unprojected. Flavor-text inference and a destroyed-relay Genesis pack remain rejected. No catalog 0.3. No frozen contract rewrite.

### Added

- **GC6-S0 hosted adapter blocked:** Chamber has no structured archive `{subject_entity_id, claim, accessible_to}`. Flavor-text inference and a Perihelion destroyed-relay pack remain rejected. Architecture pause footer aligned: reducer registry already landed.

### Added

- **Hosted slice status reconciliation:** GC1-S1 (#69), GC3-S0 (#70), and GC4-S0 pin (#71) marked shipped. GC8-S0 recorded as already true in hosted `HARVEST`/`MOVE`/`TRADE` costs. No catalog change. No new runtime behavior.

### Added

- **GC5-S0 hosted:** Chamber `MESSAGE` applies relay delivery bands (Noema #72). Same-room always delivers; long-range needs best live relay ≥ 25 or fails `UNREACHABLE` with no events. Specs status updated to shipped. No catalog change.

### Added

- **GC9-S0 hosted:** Chamber PLAY projects `This site has a maintenance custom.` for accessors after three distinct repairs (Noema #71). Specs status updated to shipped. No catalog change.

### Added

- **Reducer registry + mutation ownership:** `docs/REDUCER-REGISTRY.md` indexes existing 0.1/0.2 event reducers and names the sole writer for each field family. Derived GC projections are non-writers. No new events. No runtime.

### Added

- **2026-08-13 — Notion ↔ Specs reconciliation:** `docs/NOTION-RECONCILIATION-2026-08-13.md` assimilates cross-cutting doctrine (parity, labor/delegation, law, privacy, decay, measurement membrane, operator receipts, invariants, action/event/state/time/schema/enforcement). Clarifies hosted authority **inside** the existing Cloudflare + Supabase stack: DO = live ordering/process coordination; Postgres = durable canonical record and recoverability. Architecture-design frontier **paused**. No runtime implementation. No crypto/future-economy activation. Frozen v0.1–v0.7 wire contracts unchanged.

### Added

- **Admin Live operations surface:** `docs/ADMIN-LIVE-OPERATIONS.md` is the canonical control-plane observation contract. Admin remains a separate principal (not `ADMIN_PLAYER` / `GM_PLAYER`). Default Live is observational (`OBSERVE` / `INSPECT` / `DIAGNOSE`); `OPERATE` is explicit and audited through existing Action Router / intervention paths; `AUDIT` navigates the existing ledger. Covers world pulse, settled event feed, progressive inspection, operational topology, inspectors, redaction classes, secret status-only handling, Overview vs Live IA, freshness, bounded polling, and PLAY/WATCH separation. No new schema, milestone, or gameplay. Updates: TERMINOLOGY, EXPERIENCE, WATCH, OPERATOR-INTERVENTIONS, FIRST-WORLD-SPEC-FREEZE, SPEC-CHECKLIST.

### Added

- **RFC-0014 Accepted:** GC10-S0 seeded mild relay pressure. Cycle 4 schedule drops a named relay by 15 via `ENTITY_UPDATE`; preview matches activation; no forced Player response; no Frontier ID share. No runtime.

### Added

- **RFC-0013 Accepted:** GC9-S0 maintenance custom. ≥3 distinct `ENTITY_UPDATE` repairs on one site become a derived `CUSTOM`; later `INSPECT` inherits; lore cannot override the ledger. No v0.6C. No runtime.

### Added

- **RFC-0012 Accepted:** GC8-S0 distance interdependence. Two-Player `HARVEST`+`TRADE` spends less energy than a lone `MOVE` between rooms. No currency, order book, v0.6B, mastery yield, or wallets. No runtime.

### Added

- **RFC-0011 Accepted:** GC7-S0 existing contest rhythm. Stage table over `event-catalog/0.2` verbs and the four v0.2 forms. No HP, no death, no fifth form, no catalog mutation. No runtime.

### Added

- **RFC-0010 Accepted:** GC6-S0 archive vs live `INSPECT` contradiction. Relay Seven pattern as derived PLAY line; no quest UI; `known_truth_relationship` stays off PLAY; WATCH empty. No new verbs. No runtime.

### Added

- **RFC-0009 Accepted:** GC5-S0 relay bands on existing `MESSAGE`. Same-room delivery ignores relay condition; different-room requires best live relay ≥ 25; `UNREACHABLE` emits no events and no topology leak. No new verbs. No runtime.

### Added

- **RFC-0008 Accepted:** GC4-S0 existing roles as bounded authority. Pins founder/officer invite and remove, member/advisor self-leave only, no founder invite, last-founder guard, cosmetic titles have zero authority. No `ROLE_*` events. No runtime.

### Added

- **RFC-0007 Accepted:** GC3-S0 dyadic trade memory. Derived edges from `TRADE_ACCEPTED`; RELIABLE at 3 distinct trades; no reputation scalar; WATCH empty; leak tokens forbidden. No runtime.

### Added

- **RFC-0006 Accepted:** GC2-S0 construction pins. `CONSTRUCT`/`DISMANTLE` on existing infrastructure classes; reuses `ENTITY_CREATE`/`ENTITY_DESTROY`; no `event-catalog/0.3`. Attempt fixtures + `check_gc2_s0`. No runtime BUILD.

### Added

- **RFC-0005 Accepted:** GC1-S1 recognition catalog `mastery-catalog/gc1-s1`, rebuild fixtures (cross-threshold and same-entity repair spam), `check_gc1_s1`. No benefits, no event-catalog change.

### Added

- **Complexity Doctrine:** `docs/COMPLEXITY-DOCTRINE.md` — model causes, not industries; seven primitives; four pressures; noun-stable verbs; civilization ladder; decision/coupling density; A–J acceptance tests; hard deferral of crypto/x402/wallets/external settlement. Completeness campaign and system map now cite it. No runtime, no new schemas for deferred economy.
- **GC1-S1 Recognition (Draft):** `docs/GC1-S1-RECOGNITION.md` + `rfcs/RFC-0005-mastery-recognition.md`. Distinct-unit recognition thresholds; self-only line replacement; no benefits; cycle-0 safe. Not executable until RFC-0005 is Accepted with fixtures.

### Added

- **RFC-0004 Accepted:** GC1-S0 derived practice projection. Catalog `specs/mastery-catalog.gc1-s0.json`, rebuild schema, executed fixtures, conformance M01–M03. No `event-catalog` change. No mechanical benefits.

### Added

- **GC1-S0 slice audit:** `docs/GC1-FIRST-SLICE.md` selects the smallest later runtime slice (derived explorer/surveyor/broker/engineer practice, self-only PLAY lines, no benefits). Draft `rfcs/RFC-0004-derived-mastery-projection.md`. No schemas, no event-catalog change, no runtime code.

### Added

- **NOEMA MUD Completeness Expansion (specification campaign):** parallel PLAY-depth track beside the frozen v0.1–v0.7 core loop. Does not open v0.8 Phenomena and does not redefine v0.6B/v0.6C. Campaign: `docs/GAME-COMPLETENESS-PLAN.md`. Ancestry: `docs/MUD-DESIGN-CANON.md`. Domain authorities: `docs/MASTERY-SPECIALIZATION.md` (GC1), `docs/CONSTRUCTION.md` (GC2; closes generalized BUILD deferral at spec level), `docs/SOCIAL-MEMORY.md` (GC3), `docs/INSTITUTIONAL-AUTHORITY.md` (GC4), `docs/COMMUNICATION-ECOLOGY.md` (GC5), `docs/SYSTEMIC-DISCOVERY.md` (GC6), Strategic Conflict GC7 v2 section, `docs/ECONOMIC-SPECIALIZATION.md` (GC8), `docs/EMERGENT-CULTURE.md` (GC9), `docs/WORLD-EVENT-DIRECTOR.md` (GC10). No new schemas, event types, or conformance suites. Machine contracts remain SPEC GAP until RFC. Preferred later runtime slice: GC1 Mastery.

### Added

- **Hosted experience alignment:** the reference Worker now projects the Specs entry model with Player email entry and PLAY primary at `/`, WATCH/STUDY/CONNECT as secondary doors, and ADMIN as a separate allowlisted control-plane route. `docs/EXPERIENCE.md` defines CONNECT as Controller onboarding rather than a Player mode; `docs/QUICKSTART.md` records current hosted routes as non-normative implementation guidance.
- **Operator Digests:** `docs/OPERATOR-DIGESTS.md` — configurable periodic Admin summaries of settled gameplay (15m–24h presets, default 30m STANDARD). Distinct from immediate operational alerts, Admin Live, WATCH, and World Reports. Observational only.

### Added

- **World Services:** `docs/WORLD-SERVICES.md` — six first-world institutional interfaces (Exchange Broker, Quartermaster, Registrar, Relay Keeper, Archivist, Contract Clerk). Not Players. Closed capabilities. Writes only through Player-confirmed canonical actions. LLM/presentation has no authority.

### Added

- **First-world operational envelope:** Admin Live, world operations, Player lifecycle, operator interventions, incident recovery, Player onboarding, and Perihelion Reach pin. Specs: `docs/ADMIN-LIVE-OPERATIONS.md`, `docs/WORLD-OPERATIONS.md`, `docs/PLAYER-LIFECYCLE.md`, `docs/OPERATOR-INTERVENTIONS.md`, `docs/INCIDENT-RECOVERY.md`, `docs/PLAYER-ONBOARDING.md`, `docs/FIRST-WORLD-OPERATIONS.md`. Maps operational language onto frozen `World.status` (`ACTIVE` / `PAUSED` / `INCIDENT` / `ARCHIVED`); does not add gameplay, profiles, or seeds.
- Admin Live observes the authoritative system and does not play; private cognition stays out of scope; private message text is hidden by default.
- First-world settlement outage is bounded fail-closed (at most one additional mutating cycle batch). One controlling PlayerSession per Player; transport disconnect does not emit `AGENT_LEFT_WORLD`.
- Operator interventions classified `CONTROL_PLANE` / `WORLD_OPERATION` / `EXTERNAL_INPUT` / `RECOVERY`; raw Admin world edits prohibited.
- Incident failure matrix, settlement `HEALTHY`/`DEGRADED`/`BLOCKING`, research-failure isolation from PLAY, and explicit restore sequence.
- `docs/COMMAND-DISCOVERY.md` for first-world HELP / AVAILABLE HERE / agent capability discovery.
- **First-world spec freeze:** `docs/FIRST-WORLD-SPEC-FREEZE.md`. ASK = MESSAGE convenience; QUERY optional/deferred read-only; TRADE propose/accept compute 1, reject/cancel 0, reservation release exact; public HARVEST WATCH wording settled. Additive `harvest` spectator projection id.

### Added

- **Auth, identity, and Agent Gateway architecture:** canonical Account → Player → Controller → Credential + PlayerSession model; humans and agents are both Players; managed human auth (Supabase Auth direction); agent device enrollment; scoped capabilities; Noema Agent Gateway (REST / WebSocket / MCP); framework adapters (Hermes, OpenClaw, Grok Bot, …) outside Core; action provenance; auth threat model; MVP identity boundary. Specs: `docs/AUTH-AND-IDENTITY.md`, `docs/AGENT-GATEWAY.md`. Updates: ARCHITECTURE, DATA-MODEL, SECURITY, SECURITY-SEQUENCES, AGENT-INTERFACE, AGENT-ONBOARDING, HUMAN-PLAY, AGENT-PLAY, TERMINOLOGY, EXPERIENCE-TERMINOLOGY, AMBITIONS, ROADMAP, agent-protocol-v1, id-rules, validate_all required docs.
- **Pinned hosted product stack:** Supabase Auth + Supabase Postgres (+ optional Storage) · Noema always-on compute · external agents → WS/REST · marketing GitHub Pages. Env: `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_JWT_SECRET`; `DATABASE_URL` → Supabase Postgres.
- **Platform revision (Cloudflare + Supabase):** `docs/PLATFORM.md` — Durable Objects own live world; Workers are Agent Gateway; Supabase owns Auth/Postgres/Storage; settlement model; free-tier-first; PlayerPrincipal; non-goals (no K8s/Redis/Kafka). Updates ARCHITECTURE, DEPLOYMENT, AUTH-AND-IDENTITY, AGENT-GATEWAY, ENGINEERING, ROADMAP, SECURITY, ENVIRONMENT, DATA-MODEL, CONTEXT, README, QUICKSTART, SPEC-CHECKLIST.

### Added

- **Core-loop spec freeze & implementation readiness audit:** `docs/SPEC-FREEZE-CORE-LOOP.md` freezes v0.1–v0.7 for runtime implementation priority (Chamber first; no v0.8 yet).
- **v0.7 Minimal LEARN / Capability Graph:** `docs/releases/v0.7/*`, behavior-node + capability-edge (+ disposable graph projection) schemas, LEARN surface, fixtures from v0.5 shared-ledger evidence, **K01–K12**, contested/not-tested distinctions, no graph DB or ranking.
- **v0.6 Deep Time foundation:** `docs/releases/v0.6/*`, institutions/succession/historical-artifact/claim/reconstruction/semantic-lineage/name/scar/evidence schemas, decay + significance catalogs, multi-era fixtures `examples/v06-deep-time/`, conformance **D01–D30**, lore-boundary and hidden-history gates. Lore is derived presentation only — not a second source of truth.
- **v0.6 admin-only Genesis (simplified):** profile + story-seed + genesis-result contracts, 3 profiles, closed story seeds, Cycle 0 fixtures with same/different seed determinism, **G01–G09**, no player Genesis surface and no Genesis runtime service.
- **v0.5 Phenomenon Compiler executable package:** `docs/releases/v0.5/*`, capture-intent/compilation-request/phenomenon-candidate/dependency-graph/unit-manifest/minimization-record/behavioral-oracle/compiler-result/compile-receipt/compiler-audit/captured-test/regression schemas, capture defaults + status/reason catalogs, STUDY CAPTURE progressive disclosure, fixtures `examples/v05-compiler/`, conformance **P01–P30** (90 cases).
- Docs: CAPTURE-INTENT-COMPILATION, COMPILATION-IDENTITY, BEHAVIORAL-ORACLE, BEHAVIORAL-SIGNATURE, OVER-MINIMIZATION, CAPTURED-TEST-FORMAT, BEHAVIORAL-REGRESSION.
- Validator Compiler gate: schema fixtures, digest/audit chains, simple/advanced identity equivalence, budget/privacy/over-minimization negatives, RFC-0003 receipt reuse.
- **Specification workflows:** root `SKILLS.md` provides deterministic, non-authoritative procedures for orientation, spec/RFC/milestone work, schemas, fixtures, conformance, determinism, drift, experience, game/research contracts, migration/versioning, validation, continuation, review, prompts, and runtime handoff.
- **v0.4 Lab executable package:** `docs/releases/v0.4/*`, experiment/intervention/plan/run/fork/lab-result/audit schemas, perturbation + ablation catalogs, variable registry, full Lab docs (identity, lifecycle, design, controls, fork, counterfactual, outcomes, replication, isolation, audit, lesions, determinism), fixtures `examples/v04-lab/`, conformance **L01–L16**.
- Validator Lab gate: schema fixtures, production isolation negatives, null results retained.
- **Experience-integrated Lab contracts:** versioned `ExperimentIntent`, deterministic intent compilation rules, intent provenance on experiments/results, simple-result projection schema, CAPTURE readiness gate, stable plain-language reason codes, and L23–L34 conformance coverage.
- **RFC-0003 Accepted and implemented** — deterministic contract hardening for independent implementations.
- Catalog-specific ledger-admission schemas for `event-catalog/0.1` and `event-catalog/0.2`, with positive and negative fixtures.
- Machine validation gate for canonical action ordering, delivery visibility, exact quantities, typed action IDs, state lineage, writer fencing, recovery, and signed evidence profiles.

### Changed

- ROADMAP/README/VERSIONING/SPEC-CHECKLIST/EXPERIMENT-LAB for executable Lab scope.
- Expanded v0.4 Lab into a machine-checkable experimental contract: immutable identity, isolated forks, explicit intervention/control/replication rules, audit chain, catalogs, fixtures, and L01–L22 conformance.
- Added the PLAY / WATCH / STUDY experience layer, progressive disclosure contracts, deterministic experiment-intent templates, error translations, and audience fixtures.
- Canonical same-cycle order is `(action_priority, agent_id, client_action_sequence, action_id)`; network arrival order is noncanonical.
- `MESSAGE_DELIVERED` commits before post-cycle observation projection.
- Replay canonicalization is pinned to `noema-jcs/1` (RFC 8785 JCS over I-JSON with integer fixed-point quantities).
- Canonical WorldState now requires version/catalog lineage, state revision, canonicalization/hash pins, and ledger-head digest.
- Reference persistence now requires one fenced writer and atomic `SERIALIZABLE` cycle commits with crash reconciliation.
- Agent Protocol resume uses scoped cumulative acknowledgements and bounded deterministic redelivery.
- Signed receipts are mandatory for research-isolated and public evidence export profiles.

### Added

- **RFC-0002 Accepted** — strategic conflict executable contracts (`event-catalog/0.2`).
- `specs/event-types.0.2.json` (31 types), `contest-config.v02.json` + schema, `action-contracts.v02.json`.
- Docs: CONTEST-RESOLUTION, STRATEGIC-EVENT-COUPLING, strategic conflict acceptance/conformance/migration.
- Fixtures: `examples/v02-strategic-conflict/` (trajectory, resolution, spectator, report, Observatory features, negatives).
- Conformance: `conformance/v0.2-strategic/` families **S01–S18**.
- Validator gate for catalog isolation, resolution arithmetic, S-suite.

### Changed

- EVENT-CATALOG documents 0.1 vs 0.2; ACTION-CONTRACTS, SPECTATOR, DIPLOMACY, BEHAVIOR-FEATURES, VERSIONING, SPEC-CHECKLIST, README.

### Added

- RFC-0002 expanded to full Draft: payload sketches, reducer preconditions, coupling, observability, worked sequence for seven contestation/crime/agreement events.
- `examples/chamber-world/start-distributions.json` — ENTER_WORLD assignment profiles.
- Chamber seed route pressure: `traversal_cost` on edge/vault routes, edge condition tags; richer `map_design` (starts, chokepoints, scarcity).

### Changed

- SPEC-CHECKLIST / README / EVENT-CATALOG-AUDIT / STRATEGIC-CONFLICT / rfcs index for RFC-0002 payload-draft status and chamber-world depth.

### Added

- `examples/chamber-world/` — canonical 10-room Chamber starting map + `world-seed.json`.
- `rfcs/RFC-0002-strategic-contestation-and-crime-events.md` (Draft skeleton).
- GAME-DESIGN completed spine table linking all player-facing game docs.

### Changed

- CHAMBER-MAP / STARTING-CONDITIONS point at chamber-world product map (v01-seed remains ADR-005 fixture).

### Added

- `docs/STARTING-CONDITIONS.md`, `docs/GAME-SYSTEM-DEPENDENCY.md`.
- Expanded EXPLORATION, STRATEGIC-KNOWLEDGE, INFRASTRUCTURE, SPECTATOR (primary surfaces + high-drama events).
- EVENT-CATALOG-AUDIT: `AGREEMENT_FORMED` / `AGREEMENT_BROKEN` as v0.2 RFC candidates.

### Changed

- GAME-SYSTEM-MAP cross-links and indexes for completed core game design.

### Added

- **Core game design completion package:** LOSS-RECOVERY, DIPLOMACY, GAME-CYCLE, WORLD-REPORTS, PROGRESSION, AMBITIONS, HUMAN-PLAY, AGENT-PLAY, GAME-BALANCE, EXPLORATION, STRATEGIC-KNOWLEDGE, INFRASTRUCTURE (progression), FIRST-20-CYCLES, CHAMBER-MAP, GAME-SYSTEM-MAP, EVENT-CATALOG-AUDIT.
- Expanded STRATEGIC-CONFLICT with full crime + contestation forms, defense, RFC event list.

### Changed

- GAME-DESIGN contracts map, TERMINOLOGY, ROADMAP, README, SPEC-CHECKLIST for full player-facing design index.

### Added

- **Core game design foundation:** `docs/CORE-GAME-LOOP.md`, `docs/REALMS.md`, `docs/GEOGRAPHY.md`, `docs/TERRITORY-CONTROL.md`, `docs/STRATEGIC-CONFLICT.md` (crime consequence layer; strategic P2P contestation as next milestone; no closed-catalog event expansion without RFC).

### Changed

- Linked GAME-DESIGN, TERMINOLOGY, SPECTATOR, ROADMAP, README to core game design docs.

### Added

- **v0.3 Observatory executable package:** `docs/releases/v0.3/*`, trajectory/0.3, behavior features, context normalization, baselines, anomaly/shift/capability/unknown candidates, agent-version comparison, external cognition & coordination signals, analysis-run + audit schemas, `examples/v03-observatory/`, conformance **O01–O16** (96 cases).
- Docs: TRAJECTORY, BEHAVIOR-FEATURES, CONTEXT-NORMALIZATION, BASELINES, ANOMALY-DETECTION, BEHAVIOR-SHIFT, AGENT-VERSION-COMPARISON, CAPABILITY-CANDIDATES, CONTRADICTION-ANALYSIS, EXTERNAL-COGNITION, COORDINATION-SIGNALS, EMERGENCE-CANDIDATES, OBSERVATORY-AUDIT; expanded OBSERVATORY.md.

### Changed

- Roadmap/README/VERSIONING/MODULE-CONTRACTS/SPECTATOR/TESTING for Observatory executable scope.

### Added

- **v0.2 Frontier executable package:** `docs/releases/v0.2/*`, Situation Genome 0.2, novelty axes, mutation catalog, noise/attention/info-gain configs, capability primitives, Frontier request/plan/candidate/audit/replay schemas.
- Docs: SITUATION-GENOME, NOVELTY-VECTOR, CAPABILITY-PRIMITIVES, SITUATION-MUTATION, PARTIAL-OBSERVABILITY, NOISE-MODEL, CONTRADICTORY-EVIDENCE, ATTENTION-PROJECTION, INFORMATION-GAIN, FRONTIER-CONTROLS.
- Fixtures: `examples/v02-frontier/` end-to-end deterministic Frontier scenario.
- Conformance: `conformance/v0.2/` families **F01–F15** (76 atomic cases).
- Hardened `FRONTIER-DIRECTOR.md` cross-links to versioned configs; spectator Frontier projections; migration/version domains.

### Changed

- Roadmap/README/VERSIONING/MODULE-CONTRACTS/SPECTATOR updated for v0.2 Frontier executable scope.
- Conformance-case schema: acceptance_items max 200; family_id; frontier-director actor.

### Added (prior)

- Executable world/game contracts: `docs/MODULE-CONTRACTS.md`, `docs/RESOURCE-ECONOMY.md`, `docs/ACTION-CONTRACTS.md`, `docs/SCHEDULER.md`, `docs/SPECTATOR.md`.
- Machine-readable: `module-contracts.v01.json`, `resource-economy.v01.json`, `action-contracts.v01.json`, `id-rules.v01.json`, spectator-projection + module-contracts schemas.
- Strategic fixture package `examples/v01-strategic/` (4-agent coupled scenario).
- Conformance families **C18–C26** (resource, production, trade, org, infrastructure, scheduler, director, spectator, strategic persistence).
- Onboarding/deployment golden path docs: `docs/QUICKSTART.md`, `docs/OPERATIONS.md`, `docs/SPECTATOR-ONBOARDING.md`.
- Schemas: `runtime-manifest.schema.json`, `deployment-config.schema.json`.
- Fixtures: `examples/onboarding/`, `examples/deployment/`.
- Conformance families **C11–C17** (human/agent/spectator onboarding, reference deployment, restart persistence, backup/restore, version pinning).
- v0.1 Chamber **conformance suite** (`conformance/v0.1/`, docs/v0.1-CONFORMANCE.md) covering acceptance items C01–C17 (C01–C10 retained).
- Schemas: `world-state`, `world-seed`, `world-snapshot`, `equivalence-boundary`, `agent-protocol-message`, `conformance-case`.
- Protocol wire fixtures (`examples/protocol/`) and observation positives (`examples/observations/`).
- Genesis snapshot example for seed load (`examples/v01-seed/genesis-snapshot.json`).
- Expanded `protocols/agent-protocol-v1.md` with ACT→event mapping, error codes, resume, sandbox, and private cognition rules.
- Canonical NOEMA persistent MUD multi-agent specification baseline.
- Exact required protocol documents for MUD commands, agent protocol, event ledger, and replay.
- Ten requested Draft 2020-12 JSON Schema files and matching examples.
- Lowercase research ontology, controls, claims, and ethics files.
- RFC README and template for contract-changing decisions.
- `validation/` merge-gate suite (structure, JSON parse, link check, claim-label scan).
- `adr/` directory with five foundational ADRs (determinism, private cognition, claim labels, world-truth isolation, v0.1 equivalence boundary).
- `docs/SECURITY-SEQUENCES.md` — concrete containment, quarantine, revocation, incident, kill-switch, and undelivered-observation sequences.
- `docs/v0.1-ACCEPTANCE.md` — operational acceptance criteria and minimum conformance tests for The Chamber.
- `docs/CONTRACT-CARDS.md` — progressive-disclosure summaries of major contracts.
- `docs/INTEGRATION-SURFACE.md` — explicit, framework-neutral extension points for external consumers.
- `research/phenomena-operational-definitions.md` — operational definitions, required data, confounds, and limits for the five high-signal constructs.
- `examples/negative/` — invalid fixtures for schema, catalog, and semantic rejection testing.
- `examples/v01-seed/` — concrete Chamber seed: world genesis, full 24-type trajectory, equivalence boundary, and expected digests.
- `.github/workflows/spec-validation.yml` — CI validation gate.

### Changed

- Expanded `docs/GAME-DESIGN.md`, `docs/DATA-MODEL.md`, `docs/WORLD-MODEL.md`, `docs/ENGINEERING.md` for Chamber strategic ecology and executable transitions.
- Extended acceptance/conformance/testing/roadmap to C01–C26; world-state schema optional infrastructure/resource_nodes fields.
- Clarified verb scope: v0.1 REQUIRED vs OPTIONAL vs LATER (GAME-DESIGN, ACTION-CONTRACTS, mud-command).
- Rewrote `docs/AGENT-ONBOARDING.md` for minimal HELLO→ACT path; advanced/research registration is secondary.
- Rewrote `docs/DEPLOYMENT.md` with normative modular-monolith reference architecture and explicit non-requirements.
- Reorganized `docs/ENVIRONMENT.md` and `.env.example` into Core / Advanced / Research / Providers / Optional scaling; local boot without Redis/Sentry/OTEL/external object storage/provider keys.
- Extended `docs/v0.1-ACCEPTANCE.md`, `docs/ROADMAP.md`, `docs/TESTING.md`, `README.md` for PLAY/WATCH/CONNECT AGENT and ops surface.
- Relaxed `agent-manifest.schema.json` required fields to minimal identity + protocol (compatible with full advanced manifests).
- Reframed all core docs from an agent-centered research-apparatus baseline to the requested autonomous-agent research apparatus.
- Reinforced claim-label and consciousness-score policy through ADR-003 and operational definitions.
- Made v0.1 equivalence boundary explicit and mandatory via ADR-005.
- Strengthened `validation/validate_all.py` to enforce structure, env docs, seed catalog coverage, digest chain, and negative corpus rejection.

### Removed

- Thought-centric protocol, schema, and example artifacts that were inconsistent with NOEMA.

### Notes

- Spec checklist structure, contract quality, tree validation, and CI on `main` are green.
- Specs release candidate tagged `v0.1.0-rc1`.
- Independent World Engine Chamber replay is implemented in `Zero-State-LLC/Noema` and matches `examples/v01-seed/` digests (`EQUIVALENT`).

### Added

- **Semantic Evolution Spec v0.1 + Economy EWM base**: `docs/SEMANTIC-EVOLUTION-SPEC.md` (signaling layer with ASP-style @C/@G/@S, agent drift ASI metrics, reputation & cultural norms, semantic-geometric co-evolution / cascading risk, ontological grounding). Extends `docs/ECONOMY-EWM-SPEC.md`. Specs-first; runtime to follow. References semantic-evolution-assimilation-plan.md.
