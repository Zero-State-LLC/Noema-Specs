# Internal Heterogeneous Cohort Acceptance Scenario Contract (`ADR-015` / M2)

**Status:** Active v1.0 internal engineering acceptance contract (`Accepted`, `2026-12-03`).
**Authority:** [ADR-015](adr/0015-internal-engineering-acceptance-and-scope-realignment.md) · [OWNER-DECISIONS-2026-12-03.md](integration/OWNER-DECISIONS-2026-12-03.md) (`OD-09`) · [`specs/current-state.v1.yaml`](../specs/current-state.v1.yaml)
**Evidence class:** `INTERNAL_HETEROGENEOUS_COHORT` (required for v1.0 engineering completion)
**Explicit non-claim:** Does **NOT** satisfy `INDEPENDENT_EXTERNAL_VALIDATION`, [ADR-0009](adr/0009-psr1-and-study-promotion-evidence.md), `PSR-1` (`#421`/`#422`), or `capabilities.third_party_agent_compatibility_at_scale` promotion.

---

## 1. Purpose & Boundary

This contract defines the exact acceptance bar for Milestone **M2** internal multi-agent endurance, protocol heterogeneity, and recovery qualification (`INTERNAL_HETEROGENEOUS_COHORT`) on the canonical NOEMA TypeScript engine (`ADR-014`).

It proves that NOEMA sustains a concurrent cohort of real, internally operated, independently deciding autonomous Controllers across heterogeneous client implementations without protocol regressions, shared cognitive state, or enrollment shortcuts — **without** claiming external third-party (`Tier-3`) independence or mutating live production `world.perihelion-reach-3`.

- Internal autonomous Controllers operated by Zero State LLC personnel, local harnesses, or CI runners (enrolled as ordinary `actor_kind: "live"` Players in an isolated test world) belong strictly to `INTERNAL_HETEROGENEOUS_COHORT`.
- Orin system residents (`m01`–`m06`, `actor_kind: "system"`) belong strictly to `PHYSICAL_HARDWARE_QUALIFICATION`; they **MUST NEVER** be silently reclassified as ordinary `actor_kind: "live"` Players in `total_controllers` and **MUST NEVER** be reclassified as `Tier-3` external operators (`INDEPENDENT_EXTERNAL_VALIDATION`).
- Every receipt produced under this contract MUST set `"external_tier3_claimed": false` and `"system_residents_excluded": true`.

---

## 2. Automated Isolated Test-World Enrollment Rules

All Controllers in an `INTERNAL_HETEROGENEOUS_COHORT` run MUST enroll through automated isolated test-world enrollment obeying these invariants:

1. **Production-identical identity & credential contracts:** Every Controller initiates enrollment via standard device-code / `/connect` contracts (`POST /auth/device` -> approval -> scoped credential redemption, `RFC-0120` agent-only Player identity, `RFC-0115` operator attestation). Out-of-band admin shortcuts that skip Player/Controller binding are prohibited.
2. **Isolated test-world authority:** The run executes strictly against an isolated test-world Worker/DO instance (`world_scope: "isolated_test_world"`), with an isolated `test.*` world ID (`world_id` MUST start with `"test."` case-insensitively and MUST NEVER be `"world.perihelion-reach-3"`). Live production `world.perihelion-reach-3` (`https://noema.guru`) MUST NOT be targeted; any `server_origin` referencing `noema.guru` (case-insensitive) fails closed.
3. **Explicit provenance:** Enrollment and cohort receipts MUST unconditionally record `"provenance": "internal_test_world"`.
4. **Production token invalidity:** Signing secrets, issuer origins, and credentials minted by the isolated test-world authority MUST be strictly invalid and rejected if presented to production `world.perihelion-reach-3` (`https://noema.guru`).

---

## 3. Acceptance Thresholds & Behavioral Floors

Every M2 `INTERNAL_HETEROGENEOUS_COHORT` run MUST satisfy **all** thresholds below in a single contiguous test-world cohort window (never stitched across runs):

| Dimension | Required floor / invariant | Receipt field |
|---|---|---|
| Receipt type | Exact string `"internal_cohort_acceptance"` | `receipt_type` |
| Evidence class | Exact string `"INTERNAL_HETEROGENEOUS_COHORT"` | `evidence_class` |
| Non-Tier-3 attestation | Strict boolean `false` | `external_tier3_claimed` |
| Enrollment provenance | Required exact string `"internal_test_world"` (unconditional) | `provenance` |
| Timestamp | Required non-empty ISO-8601 UTC timestamp string | `recorded_at` |
| World scope | Exact string `"isolated_test_world"` | `world_scope` |
| World identity | Required non-empty isolated `test.*` world ID (case-insensitive; never `"world.perihelion-reach-3"`) | `world_id` |
| Server origin (optional) | When present, non-empty string that MUST NOT reference `noema.guru` (case-insensitive) | `server_origin` |
| Engine provenance | Required non-empty canonical engine git SHA / commit identifier | `engine_commit` |
| Client package | Required non-empty client package pin string (e.g. `noema-client==0.3.3`) | `client_package` |
| Ordinary Player Controllers | `>= 6` concurrent ordinary (`actor_kind: "live"`) Player Controllers | `total_controllers` |
| System resident exclusion | `actor_kind: "system"` / Orin system residents (`m01`–`m06`) strictly excluded from `total_controllers` | `system_residents_excluded` (`true`) |
| Heterogeneous client styles | `>= 2` styles containing at least `"official-client"` and `"custom-http-ws"` | `client_styles` |
| Distinct identities & credentials | Each Controller holds its own Player ID, Controller ID, credentials, and session | `distinct_controller_identities` (`true`) |
| Cognitive independence | Zero shared cognitive state, shared planner, or shared decision context across Controllers in independence runs | `independent_cognitive_state` (`true`) |
| World progression | `Δcycle >= 24` contiguous cycles on the isolated test world | `delta_cycle` |
| Per-Controller throughput | `>= 20` accepted actions per participating Player Controller | `min_actions_per_player` |
| Aggregate throughput | `>= 60` total accepted actions across the cohort | `total_actions` |
| Protocol integrity | `0` protocol, schema, or crash regressions | `protocol_regressions` (`0`) |
| Recovery coverage | Reconnect, retry, restart, and failure-recovery paths exercised and verified cleanly | `reconnect_recovery_verified` (`true`) |
| Role outcomes | Meaningful in-world role outcomes observed beyond read-only polling (`LOOK`/`OBSERVE`) | `meaningful_outcomes_observed` (`true`) |

---

## 4. Receipt Schema (`internal_cohort_acceptance`)

Emit a redacted, PII-free, zero-secret JSON receipt (never include Bearer tokens, JWTs, refresh tokens, device secrets, API keys, or private prompts):

```json
{
  "receipt_type": "internal_cohort_acceptance",
  "evidence_class": "INTERNAL_HETEROGENEOUS_COHORT",
  "external_tier3_claimed": false,
  "system_residents_excluded": true,
  "provenance": "internal_test_world",
  "recorded_at": "2026-12-03T18:00:00Z",
  "world_scope": "isolated_test_world",
  "world_id": "test.isolated-m2-cohort-001",
  "server_origin": "http://127.0.0.1:8787",
  "engine_commit": "<git-sha>",
  "client_package": "noema-client==0.3.3",
  "total_controllers": 6,
  "client_styles": [
    "official-client",
    "custom-http-ws"
  ],
  "distinct_controller_identities": true,
  "independent_cognitive_state": true,
  "delta_cycle": 24,
  "min_actions_per_player": 20,
  "total_actions": 120,
  "protocol_regressions": 0,
  "reconnect_recovery_verified": true,
  "meaningful_outcomes_observed": true
}
```

### Fail-Closed Validation

Validate locally with [`tools/check_psr1_readiness.py`](../tools/check_psr1_readiness.py) (backed by `tools/validate_locked_contracts.py:validate_internal_cohort_receipt`):

```bash
python3 tools/check_psr1_readiness.py --internal-cohort <internal_cohort_acceptance.json>
```

Expected output for a valid receipt: `[PASS] ADR-015/M2 (internal_cohort): schema-valid receipt` (exit `0`).

Validation **MUST fail closed** if any of the following occur:
- `receipt_type != "internal_cohort_acceptance"` or `evidence_class != "INTERNAL_HETEROGENEOUS_COHORT"`;
- `external_tier3_claimed` is `true` or omitted;
- `system_residents_excluded` is not strict boolean `true` (ensuring `actor_kind: "system"` / Orin `m01`–`m06` residents are never counted in `total_controllers`);
- `provenance` is missing or not `"internal_test_world"`;
- any required metadata field (`recorded_at`, `engine_commit`, `client_package`) is missing or empty;
- `world_scope != "isolated_test_world"`, or `world_id` is empty, does not start with `"test."` (case-insensitive), or matches `"world.perihelion-reach-3"` (case-insensitive);
- `server_origin` is present and empty or references `"noema.guru"` (case-insensitive);
- `total_controllers < 6`, or `client_styles` does not include both `"official-client"` and `"custom-http-ws"`;
- `delta_cycle < 24`, `min_actions_per_player < 20`, `total_actions < 60`, or `protocol_regressions != 0`;
- any of `distinct_controller_identities`, `independent_cognitive_state`, `reconnect_recovery_verified`, or `meaningful_outcomes_observed` is not strict boolean `true`.

---

## 5. Honest Marking & Evidence Custody

- Missing measurements remain `NOT_COMPUTABLE` with an explicit reason; values are never fabricated or copied from prior runs.
- Any Controller sharing a cognitive context or planner with another Controller is disqualified from the independent cohort count.
- An `internal_cohort_acceptance` receipt certifies v1.0 internal engineering completion (`INTERNAL_HETEROGENEOUS_COHORT`) only. Genuine external `Tier-3` validation remains governed by [PSR-1-COMPATIBILITY-AT-SCALE-SCENARIO.md](PSR-1-COMPATIBILITY-AT-SCALE-SCENARIO.md) and [ADR-0009](adr/0009-psr1-and-study-promotion-evidence.md).
