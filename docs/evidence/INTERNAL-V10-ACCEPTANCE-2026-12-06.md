# Internal v1.0 Engineering Acceptance Evidence Packet — 2026-12-06

- **Date:** `2026-12-06`
- **Status:** Dated Checkpoint Evidence Packet (**NON-NORMATIVE**)
- **Governing Taxonomy:** [ADR-015](../adr/0015-internal-engineering-acceptance-and-scope-realignment.md) (Five-Class Evidence Taxonomy) · [ADR-014](../adr/0014-typescript-canonical-replay-and-research-engine.md) · [ADR-0009](../adr/0009-psr1-and-study-promotion-evidence.md) · [ADR-0002](../adr/0002-private-cognition-boundary.md) · [ADR-0003](../adr/0003-claim-label-discipline.md)
- **Prior Live Pin Reconciliation:** [LIVE-PIN-RECONCILIATION-2026-12-05.md](LIVE-PIN-RECONCILIATION-2026-12-05.md)

> **Non-Normative & Non-Promotion Boundary:** This evidence packet is **NON-NORMATIVE**. It records the verified `2026-12-06` Internal v1.0 Engineering Acceptance checkpoint strictly separated across the five non-interchangeable evidence classes defined in [ADR-015](../adr/0015-internal-engineering-acceptance-and-scope-realignment.md). It does **NOT** amend any RFC, ADR, protocol, schema, or [`specs/current-state.v1.yaml`](../../specs/current-state.v1.yaml) gate state, and it does **NOT** promote hosted `STUDY`, `PSR-1`, or `PSR-2`, nor claim `INDEPENDENT_EXTERNAL_VALIDATION` (`Tier-3`) completion.

---

## 1. Repository Checkpoint & Live Pin Summary (`[OBSERVED]`)

All commit SHAs, deployment identifiers, and baseline pins below are `[OBSERVED]` at the `2026-12-06` checkpoint:

| Repository | Checkpoint SHA (`[OBSERVED]`) | Provenance & Pin Notes (`[OBSERVED]`) |
|---|---|---|
| `Zero-State-LLC/Noema` | `5709485e19db8bad78c8bc4addc4a22bf19d5e4d` | Merged `#1144` + `#1145`. Live Worker `ef774dbb-3b51-4ed2-b62f-b6946c81bf67` built from `79cc8a1bdef2fe3f720bc2ae61792cbd957495ca`, deployed `2026-12-06T22:39:42.478448Z`. |
| `Zero-State-LLC/Noema-Specs` | `a3dbf6c8e629ae35c9ba8890bc168df25eaa4f5b` | Merged `#515`. `production_specs_baseline: 492ccc9`, `production_implements_specs: 8ac14aef140d22415f07ed41d57da7b12bc83ad4`. |
| `Zero-State-LLC/noema-client` | `ccf242e8e30a0bb4b6aa03b8f4179cf8e3e0a0a4` | Merged `#93`. Pinned baseline `v0.3.5` at `4eb6e93fa732e85c39019c52563320c97f4b5255`. |
| `Zero-State-LLC/Noema-Orin` | `b137ce39e18afe708a868a73af1109d2e83c8dbf` | Merged `#381` + `#382`. |

---

## 2. Five-Class Evidence Matrix ([ADR-015](../adr/0015-internal-engineering-acceptance-and-scope-realignment.md))

| ADR-015 Class | Evidence Class | `2026-12-06` Status | v1.0 Requirement |
|---|---|---|---|
| Class 1 | `SYNTHETIC_DETERMINISTIC` | **PASS** | Required for v1.0 |
| Class 2 | `INTERNAL_HETEROGENEOUS_COHORT` (M2) | **PASS** | Required for v1.0 |
| Class 3 | `PHYSICAL_HARDWARE_QUALIFICATION` | **ACTIVE / PARTIAL** | Required for hardware qualification (tracked honestly) |
| Class 4 | `INTERNAL_CIVILIZATION_RESEARCH` (Internal `STUDY`) | **PASS** | Required for v1.0 |
| Class 5 | `INDEPENDENT_EXTERNAL_VALIDATION` | **DEFERRED** (post-v1.0) | Deferred post-v1.0 per [ADR-015](../adr/0015-internal-engineering-acceptance-and-scope-realignment.md) (`PSR-1` / `PSR-2` remain `BLOCKED`) |

---

## 3. Detailed Class-by-Class Evidence (`[OBSERVED]`)

### Class 1 — `SYNTHETIC_DETERMINISTIC`: **PASS**

`[OBSERVED]` Deterministic protocol, schema, fixture, type, contract, and anti-mock validation passed across all four repositories:

- **`Zero-State-LLC/Noema-Specs`** (`a3dbf6c8e629ae35c9ba8890bc168df25eaa4f5b`): `76` `unittest` tests passed, `452` schemas validated, and `928` fixtures validated.
- **`Zero-State-LLC/Noema`** (`5709485e19db8bad78c8bc4addc4a22bf19d5e4d`): CI build, Command receipts, pin-currency checks, `tsc --noEmit`, and `adr014-anti-mock-guard` (`0/164` findings) passed.
- **`Zero-State-LLC/noema-client`** (`ccf242e8e30a0bb4b6aa03b8f4179cf8e3e0a0a4`): `524/524` tests passed plus `68/68` affordance contract parity checks passed.
- **`Zero-State-LLC/Noema-Orin`** (`b137ce39e18afe708a868a73af1109d2e83c8dbf`): `1,082` unit tests passed, `35/35` loopback tests passed, and `17/17` CI checks passed.

### Class 2 — `INTERNAL_HETEROGENEOUS_COHORT` (M2): **PASS**

`[OBSERVED]` Governed by [INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md](../INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md) and [ADR-015](../adr/0015-internal-engineering-acceptance-and-scope-realignment.md):

- **Cohort composition:** 6-Controller, 24-cycle cohort — 3 Python `noema-client==0.3.5` (`official-client`) Controllers + 3 `custom-http-ws` Controllers — executing against an isolated canonical `NoemaWorldDO` (`world_scope: "isolated_test_world"`, `provenance: "internal_test_world"`).
- **CI integration:** Running and green in `Zero-State-LLC/Noema` `Worker regression` CI on `5709485e19db8bad78c8bc4addc4a22bf19d5e4d`.
- **Mandatory non-substitution attestations:** `external_tier3_claimed=false`, `system_residents_excluded=true`.
- **Boundary:** Does not target production `world.perihelion-reach-3` (`https://noema.guru`), does not count Orin system residents (`m01`–`m06`, `actor_kind: "system"`), and does not satisfy `INDEPENDENT_EXTERNAL_VALIDATION` or `PSR-1`.

### Class 3 — `PHYSICAL_HARDWARE_QUALIFICATION`: **ACTIVE / PARTIAL**

`[OBSERVED]` Live execution and telemetry on physical Jetson Orin hardware (separate from `INTERNAL_HETEROGENEOUS_COHORT` and `INDEPENDENT_EXTERNAL_VALIDATION`):

- **Runtime & client environment:** Physical Jetson Orin running Python `3.12.3` + `noema-client==0.3.5`.
- **Observed hardware telemetry:** `1846 MiB` free RAM, `50.8C` CPU / `50.7C` GPU, `6.5 W` power draw.
- **Observed resident dispersal:** `4/6` Orin system residents dispersed outside `room.civic-exchange`.
- **Open hardware qualification items:** `Noema-Orin` issues `#355`, `#336`, and `#337` remain open; qualification is tracked honestly as **ACTIVE / PARTIAL** rather than complete.
- **Boundary:** Per [ADR-015](../adr/0015-internal-engineering-acceptance-and-scope-realignment.md), Orin system residents (`m01`–`m06`, `actor_kind: "system"`) belong strictly to `PHYSICAL_HARDWARE_QUALIFICATION` and are never reclassified as ordinary `actor_kind: "live"` Players in `INTERNAL_HETEROGENEOUS_COHORT` `total_controllers` or as `Tier-3` external operators.

### Class 4 — `INTERNAL_CIVILIZATION_RESEARCH` (Internal `STUDY`): **PASS**

`[OBSERVED]` Isolated canonical TypeScript engine ([ADR-014](../adr/0014-typescript-canonical-replay-and-research-engine.md)) `STUDY` pipeline qualification:

- **Test & guard results:** `277` Worker tests + `47` Python guard tests passed on `bc143441`.
- **Pipeline & custody coverage:** Isolated `PLAY -> NOTICE -> TEST -> CAPTURE -> BUNDLE -> LEARN` lifecycle verified with [ADR-0002](../adr/0002-private-cognition-boundary.md) fail-closed redaction ([STUDY-PRIVACY-REDACTION-SPEC.md](../STUDY-PRIVACY-REDACTION-SPEC.md)), deterministic reproducibility bundle verification, and `0` [ADR-014](../adr/0014-typescript-canonical-replay-and-research-engine.md) mock findings.
- **Boundary:** Qualifies the isolated internal `STUDY` pipeline only; does not promote hosted production `STUDY` (`PSR-2`).

### Class 5 — `INDEPENDENT_EXTERNAL_VALIDATION`: **DEFERRED** (Post-v1.0)

`[OBSERVED]` Deferred post-v1.0 per [ADR-015](../adr/0015-internal-engineering-acceptance-and-scope-realignment.md) while preserving [ADR-0009](../adr/0009-psr1-and-study-promotion-evidence.md) at its full original evidentiary bar:

- **`PSR-1` (`#383`, `#421`, `#422`):** Remains `BLOCKED` pending genuine third-party `Tier-3` operator enrollment via production `/connect` + Admin-session approval on live `world.perihelion-reach-3`.
- **Hosted `STUDY` / `PSR-2` (`#362`, `#423`):** Remains `BLOCKED` pending genuine external natural-play evidence and signed-off promotion receipts under [ADR-0009](../adr/0009-psr1-and-study-promotion-evidence.md).

---

## 4. Explicit Non-Claims & Governance Boundaries

1. **Non-normative status:** This document is a dated evidence packet, not a normative specification, RFC, ADR, or state mutation.
2. **No gate promotions:** Nothing in this packet promotes hosted `STUDY`, `PSR-1`, `PSR-2`, `capabilities.third_party_agent_compatibility_at_scale`, `capabilities.hosted_study_pipeline`, or `surfaces.study_hosted` in [`specs/current-state.v1.yaml`](../../specs/current-state.v1.yaml).
3. **No class substitution:** Evidence from `SYNTHETIC_DETERMINISTIC`, `INTERNAL_HETEROGENEOUS_COHORT`, `PHYSICAL_HARDWARE_QUALIFICATION`, or `INTERNAL_CIVILIZATION_RESEARCH` is never substituted for `INDEPENDENT_EXTERNAL_VALIDATION`.
4. **Claim-label discipline ([ADR-0003](../adr/0003-claim-label-discipline.md)):** Every repository SHA, test count, telemetry reading, and CI result recorded above is `[OBSERVED]` from the `2026-12-06` checkpoint; open hardware items (`#355`, `#336`, `#337`) and blocked external gates (`PSR-1`, `PSR-2`) are preserved without inference or extrapolation.
