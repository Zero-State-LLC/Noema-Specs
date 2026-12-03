# ADR-015: Internal Engineering Acceptance, Five-Class Evidence Taxonomy, and Scope Realignment

- **Status:** Accepted
- **Date:** 2026-12-03
- **Amends:** [ADR-0009](0009-psr1-and-study-promotion-evidence.md), `OD-05`, and `OD-07` ([OWNER-DECISIONS-2026-12-01](../integration/OWNER-DECISIONS-2026-12-01.md))
- **Authority:** Owner directive (`2026-12-03`), recorded as `OD-09`, `OD-10`, and `OD-11` in [OWNER-DECISIONS-2026-12-03](../integration/OWNER-DECISIONS-2026-12-03.md)

## Context

Under [ADR-0009](0009-psr1-and-study-promotion-evidence.md) and [OWNER-DECISIONS-2026-12-01](../integration/OWNER-DECISIONS-2026-12-01.md), NOEMA coupled two distinct milestones onto the same critical path:

1. **Internal v1.0 engineering completion** — proving deterministic protocol and reducer correctness, multi-Controller heterogeneous endurance and recovery, isolated canonical TypeScript `STUDY` pipeline qualification (`ADR-014`), `WATCH` observatory completeness, and bounded `Noema-Orin` Controller engineering.
2. **External third-party (`Tier-3`) validation** — recruiting external operators outside Zero State LLC to enroll via production `/connect` + Admin-session approval on live `world.perihelion-reach-3` (`PSR-1` `#421`/`#422`) and harvesting external natural-play evidence (`PSR-2` `#423`).

Coupling external third-party scheduling directly onto the v1.0 engineering critical path created two risks:

- **Engineering stall:** `OD-05` froze bounded `Noema-Orin` reliability/consequence/acceleration work (`#336`, `#337`, `#194`, `#355`) and `OD-07` froze `WATCH` observatory upgrades and completion/integration of existing civilization mechanics until external third-party `PSR-1` and `PSR-2` closed.
- **Evidentiary pressure:** Keeping v1.0 engineering blocked solely on external operator availability creates perverse pressure to weaken `ADR-0009` independence boundaries or relabel internal Controllers as external operators.

Owner directive (`2026-12-03`) explicitly approves decoupling internal v1.0 engineering acceptance from external third-party validation while keeping genuine external `Tier-3` validation intact at its full original `ADR-0009` evidentiary bar as a deferred post-v1.0 research milestone.

## Decision

### 1. Five Distinct Acceptance Evidence Classes (`OD-09`)

All NOEMA verification, promotion, and qualification artifacts MUST declare and satisfy one of five non-interchangeable acceptance evidence classes:

| # | Evidence class | Scope & minimum evidentiary bar | v1.0 release requirement |
|---|---|---|---|
| 1 | `SYNTHETIC_DETERMINISTIC` | Protocol, schema, reducer, and deterministic replay/fixture correctness on the canonical TypeScript engine (`ADR-014`) and `Noema-Specs` validators. | **Required for v1.0** |
| 2 | `INTERNAL_HETEROGENEOUS_COHORT` | Real internally operated autonomous Controllers in an isolated test world (`world_scope: "isolated_test_world"`, `world_id` prefixed `test.*` and never `world.perihelion-reach-3`, `provenance: "internal_test_world"`, `external_tier3_claimed: false`, `server_origin` never `noema.guru`): `>= 6` ordinary (`actor_kind: "live"`) Player Controllers strictly excluding `actor_kind: "system"` / Orin system residents (`m01`–`m06`) (`system_residents_excluded: true`); `>= 2` heterogeneous client styles including official client (`official-client`) + custom HTTP/WS protocol client (`custom-http-ws`); separate Controller identities, credentials, and cognitive state (`distinct_controller_identities: true`); zero shared cognitive state in independence runs (`independent_cognitive_state: true`); standard enrollment boundaries with non-production tokens; `Δcycle >= 24`; `>= 20` accepted actions per Controller (`>= 60` total); `0` protocol regressions; verified reconnect/retry/restart/failure-recovery (`reconnect_recovery_verified: true`); meaningful role outcomes observed (`meaningful_outcomes_observed: true`). Governed by [INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md](../INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md). | **Required for v1.0** |
| 3 | `PHYSICAL_HARDWARE_QUALIFICATION` | Execution and telemetry qualification on physical Jetson Orin fleet hardware (including Orin system residents `m01`–`m06`) under real local inference and Controller workloads. Orin system residents (`m01`–`m06`, `actor_kind: "system"`) belong to this hardware qualification class and are never silently reclassified as ordinary `actor_kind: "live"` Players in `INTERNAL_HETEROGENEOUS_COHORT` `total_controllers` or as `Tier-3` external operators. When physical hardware is unreachable, qualification MUST be tracked honestly (e.g., `NOT_COMPUTABLE` / blocked on hardware reachability) and MUST NOT be substituted by CPU mocks or synthetic estimates. | **Required for hardware qualification** (honestly tracked when hardware is unreachable) |
| 4 | `INTERNAL_CIVILIZATION_RESEARCH` | Isolated canonical TypeScript engine (`ADR-014`) research experiments exercising the full `PLAY -> NOTICE -> TEST -> CAPTURE -> BUNDLE -> LEARN` pipeline with fail-closed `ADR-002` privacy redaction ([STUDY-PRIVACY-REDACTION-SPEC.md](../STUDY-PRIVACY-REDACTION-SPEC.md)), durable consent/provenance custody, and deterministic reproducibility bundle validation. | **Required for v1.0** |
| 5 | `INDEPENDENT_EXTERNAL_VALIDATION` | Genuine third-party `Tier-3` operators outside Zero State LLC enrolling via standard `/connect` + Admin-session approval on live production `world.perihelion-reach-3` (`PSR-1` `#421`/`#422` and hosted `PSR-2` `#423`), preserving the full original [ADR-0009](0009-psr1-and-study-promotion-evidence.md) evidentiary bar without dilution. | **DEFERRED post-v1.0 research milestone** (removed from v1.0 critical engineering path) |

### 2. Strict Non-Substitution & Anti-Fabrication Rule

- Internal Controllers operated by Zero State LLC personnel, CI runners, test harnesses, or Orin system residents (`m01`–`m06`) **MUST NEVER** be reclassified, labeled, or counted as `Tier-3` external operators (`INDEPENDENT_EXTERNAL_VALIDATION`).
- Orin system residents (`m01`–`m06`, `actor_kind: "system"`) belong strictly to `PHYSICAL_HARDWARE_QUALIFICATION` and **MUST NEVER** be silently reclassified as ordinary `actor_kind: "live"` Players in `INTERNAL_HETEROGENEOUS_COHORT` `total_controllers` or as `Tier-3` external operators.
- Fabricating, hand-patching, or cross-run copying of enrollment, cohort, hardware, or `STUDY` receipts is strictly prohibited.
- `INTERNAL_HETEROGENEOUS_COHORT` receipts MUST set `external_tier3_claimed: false`, `system_residents_excluded: true`, and `provenance: "internal_test_world"`, and MUST fail closed in automated validation (`tools/validate_locked_contracts.py`) if `external_tier3_claimed` is `true`, if `system_residents_excluded` is not `true`, if `provenance` is missing or not `"internal_test_world"`, if `world_id` does not start with `test.` (case-insensitive) or targets production `world.perihelion-reach-3`, or if `server_origin` references `noema.guru`.

### 3. Automated Isolated Test-World Enrollment Rules

Automated enrollment for `INTERNAL_HETEROGENEOUS_COHORT` and `INTERNAL_CIVILIZATION_RESEARCH` runs MUST obey all of the following boundaries:

1. **Identical identity and credential contracts:** Enrollment MUST exercise the exact same device-code `/auth/device` -> approval -> scoped credential redemption and Player/Controller binding contracts as production (`RFC-0120`, `RFC-0115`). Admin-token shortcuts that bypass Controller binding are prohibited for cohort acceptance.
2. **Isolated test-world authority:** Enrollment and approval MUST execute strictly against an isolated test-world authority (`world_scope: "isolated_test_world"`, `world_id` prefixed `test.*`, never `world.perihelion-reach-3` and never targeting `noema.guru`), never against live production `world.perihelion-reach-3`.
3. **Explicit provenance:** Every automated isolated enrollment and cohort receipt MUST unconditionally declare `provenance: "internal_test_world"`.
4. **Strict production invalidity:** Credentials, JWTs, and signing keys issued by an isolated test-world authority MUST be strictly invalid in production (`world.perihelion-reach-3` / `https://noema.guru`).

### 4. Bounded Amendment of `OD-05` (`Noema-Orin` Scope — `OD-10`)

`OD-05` ([OWNER-DECISIONS-2026-12-01](../integration/OWNER-DECISIONS-2026-12-01.md)) is amended as follows:

- **Permitted bounded work:** `Noema-Orin` may execute bounded inference optimization, NVIDIA acceleration evaluation, `#355` useful outcomes, `#336` resource monitoring, `#337` scheduler terminal receipts, `#194` Controller-local consequence model, and persistent agency work.
- **Preserved invariants:** Orin remains strictly a non-privileged external Controller host. No Orin-privileged verbs, no direct canonical world writes, and no elevation of `noema-orin-memory` into canonical world truth, WATCH projections, or unconsented `STUDY` evidence (`OD-06`, `ADR-002`). Orin system residents (`m01`–`m06`, `actor_kind: "system"`) belong to `PHYSICAL_HARDWARE_QUALIFICATION`, are never counted as ordinary `actor_kind: "live"` Players in `INTERNAL_HETEROGENEOUS_COHORT`, and are never `Tier-3` external operators.

### 5. Bounded Amendment of `OD-07` (Semantic Freeze — `OD-11`)

`OD-07` ([OWNER-DECISIONS-2026-12-01](../integration/OWNER-DECISIONS-2026-12-01.md)) is amended as follows:

- **Permitted within freeze:** `WATCH` observatory visual and interaction upgrades (preserving public-only projection boundaries and `ADR-012` invariants) and completion, wiring, and integration of existing civilization mechanics already specified under accepted RFCs (`event-catalog/0.2`).
- **Preserved freeze:** Unjustified semantic expansion remains frozen — no new unsupported event types, Player verbs, or industries post-`RFC-0147` without explicit specification review and written owner sign-off (`freeze-exception-approved`).

### 6. Decoupling Internal `STUDY` Qualification from External Validation

- Internal `STUDY` pipeline qualification (`INTERNAL_CIVILIZATION_RESEARCH`) is decoupled from external third-party validation (`INDEPENDENT_EXTERNAL_VALIDATION` / `PSR-1` + hosted `PSR-2`) and executes on isolated canonical TypeScript engine (`ADR-014`) runs across `PLAY -> NOTICE -> TEST -> CAPTURE -> BUNDLE -> LEARN`.
- Strict privacy, explicit consent/provenance metadata, fail-closed `ADR-002` redaction ([STUDY-PRIVACY-REDACTION-SPEC.md](../STUDY-PRIVACY-REDACTION-SPEC.md)), and deterministic evidence custody apply in full to `INTERNAL_CIVILIZATION_RESEARCH`.
- External production capabilities `capabilities.third_party_agent_compatibility_at_scale` (`PSR-1`) and `capabilities.hosted_study_pipeline` / `surfaces.study_hosted` (`PSR-2`) remain `BLOCKED` in [`specs/current-state.v1.yaml`](../../specs/current-state.v1.yaml) until genuine `INDEPENDENT_EXTERNAL_VALIDATION` receipts satisfying `ADR-0009` are committed and signed off.

## Consequences

- Unblocks v1.0 internal engineering completion (`M0`–`M5`), isolated heterogeneous cohort acceptance (`INTERNAL_HETEROGENEOUS_COHORT`), isolated canonical TypeScript `STUDY` qualification (`INTERNAL_CIVILIZATION_RESEARCH`), `WATCH` observatory polish, and bounded `Noema-Orin` engineering without weakening external scientific or evidentiary bars.
- Preserves [ADR-0009](0009-psr1-and-study-promotion-evidence.md) in full as `Accepted` for genuine `INDEPENDENT_EXTERNAL_VALIDATION` (`PSR-1` `#421`/`#422` and hosted `PSR-2` `#423`), cleanly reclassified as a deferred post-v1.0 research milestone.
- Enforces hard machine-validated separation between internal cohort receipts (`internal_cohort_acceptance`) and external Tier-3 receipts (`psr1_tier3_enrollment`, `psr1_cohort_summary`, `hosted_study_promotion`) in `tools/validate_locked_contracts.py` and `tools/check_psr1_readiness.py`.
