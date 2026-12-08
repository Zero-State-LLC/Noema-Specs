# PSR-1 Enrollment Route & Third-Party Adapter/Endurance Bar

Status: Operator-locked contract for `#383` and `#363` (2026-11-24; reconciled `2026-12-03` with [ADR-015](adr/0015-internal-engineering-acceptance-and-scope-realignment.md) / `OD-09` and [`specs/current-state.v1.yaml`](../specs/current-state.v1.yaml)). Governs the **deferred post-v1.0 `INDEPENDENT_EXTERNAL_VALIDATION`** track ([ADR-0009](adr/0009-psr1-and-study-promotion-evidence.md)); internal v1.0 cohort acceptance (`INTERNAL_HETEROGENEOUS_COHORT`) is governed separately by [INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md](INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md). Does not promote any capability or authorize a live campaign.

## Third-Party (Tier-3) Enrollment Route (`#383`)

- **Standardized route**: Device-code `/connect` approval path (outside operator runs `noema connect`; a Zero State Admin approves on `/connect`, `approver_amr=admin_session`, per the [PSR-1 Scenario Contract](PSR-1-COMPATIBILITY-AT-SCALE-SCENARIO.md) route; a watch-link approval is not PSR-1 evidence).
- **Official client baseline**: `noema-client==0.3.7` (active live pin in [`specs/current-state.v1.yaml`](../specs/current-state.v1.yaml) on live Worker `d841ac46-429e-4d23-8ec9-e3a9c95b84d2`; supersedes earlier `0.3.6` / `0.3.5` / `0.3.3` / `0.1.24` / `0.1.21` references).
- **Closeout bar**: Record at least one live enrollment receipt from an outside (tier-3) operator on the live pin. Internal Controllers and Orin residents (`m01`–`m06`) never satisfy this bar.

## Third-Party Adapter & Endurance Bar (`#363`)

To move `third_party_agent_compatibility_at_scale` out of `BLOCKED`, the cohort MUST satisfy the locked PSR-1/PSR-2 bar using Gate B/E receipt shapes:

- **Cohort size**: `>= 6` Controllers total.
- **Non-first-party coverage**: `>= 2` Controllers on non-first-party integration paths, spanning **2 distinct integration styles**:
  1. At least one framework-backed third-party agent adapter.
  2. At least one independent custom HTTP/WS client.
- **Operator independence**: `>= 1` tier-3 Controller built or operated outside Zero-State.
- **Endurance**: `Δcycle >= 24`, `>= 20` actions per Player, `>= 60` total actions, with zero protocol or crash regressions.
