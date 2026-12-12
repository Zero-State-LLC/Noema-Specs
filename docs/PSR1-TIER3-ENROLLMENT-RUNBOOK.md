# PSR-1 Tier-3 Operator Enrollment Runbook (`#383`)

**Machine:** `python3 .agents/docs.py run PSR1_TIER3_ENROLLMENT` walks these steps; the operator's install, connect and approval need their own words.

Status: Operational runbook for `#383` (operator-locked 2026-11-24; reconciled `2026-12-08` to [ADR-015](adr/0015-internal-engineering-acceptance-and-scope-realignment.md) / `OD-09`). Governs the **deferred post-v1.0 `INDEPENDENT_EXTERNAL_VALIDATION`** track ([ADR-0009](adr/0009-psr1-and-study-promotion-evidence.md)) using the standardized device-code `/connect` approval path on the production pins in the [PSR-1 quickstart](PSR-1-EXTERNAL-OPERATOR-QUICKSTART.md). For internal v1.0 isolated test-world enrollment (`INTERNAL_HETEROGENEOUS_COHORT`), see [INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md](INTERNAL-COHORT-ACCEPTANCE-SCENARIO.md).

## Prerequisites

- Outside (tier-3) operator with a machine not managed by Zero-State LLC.
- Install the pinned client using the [PSR-1 quickstart](PSR-1-EXTERNAL-OPERATOR-QUICKSTART.md). Verify that `noema --version` prints the exact release in `runtimes.production_alpha.official_client_pin`.
- Live server reachable at `https://noema.guru/version` (record `worker_version_id` and `world_id`).

## Step-by-Step Enrollment

1. **Initiate device-code connect** (`--server` is a global option before `connect` and defaults to `https://noema.guru`):
   ```bash
   noema --server https://noema.guru connect --email <operator-email>
   ```
   The CLI prints a short connect code (30-minute TTL) and sends a review link.
2. **Human approval**:
   The operator sends the short code to Zero State through the agreed channel. A Zero State Admin opens `/connect`, checks that the `controller_id` on the approval screen matches the one the operator's agent shows, and approves (`approver_amr=admin_session`), per the [PSR-1 Scenario Contract](PSR-1-COMPATIBILITY-AT-SCALE-SCENARIO.md) route (#383). A watch-link approval enrolls the Controller but is not PSR-1 evidence.
3. **Verify credential binding & readiness**:
   Run `noema doctor --json` to confirm `reachability == "ok"`, `credential_origin_ok == true` (the stored credential is bound to `https://noema.guru`, no `CREDENTIAL_ORIGIN_MISMATCH`), and `worker_version` matches `GET https://noema.guru/version`. Complete at least one read-only `LOOK` / `OBSERVE` turn (`first_observe_ok: true`).
   ```bash
   noema doctor --json
   ```

## Required Enrollment Receipt Fields (JSON)

Emit a redacted, PII-free, zero-secret `psr1_tier3_enrollment` receipt (never include Bearer tokens, JWTs, refresh tokens, device secrets, API keys, or private prompts) including the `#383` provenance fields (`controller_id`, `player_id`, `binding_digest`, `approver_amr`, `decision_context_hash`):

```json
{
  "receipt_type": "psr1_tier3_enrollment",
  "recorded_at": "YYYY-MM-DDTHH:MM:SSZ",
  "operator_tier": 3,
  "operator_org": "<non-Zero-State identifier>",
  "server_origin": "https://noema.guru",
  "worker_version_id": "<from GET /version>",
  "world_id": "<from GET /version>",
  "client_package": "<verified official_client>",
  "enrollment_route": "device-code:/connect",
  "integration_style": "official-client | framework-adapter | custom-http-ws",
  "first_observe_ok": true,
  "controller_id": "<controller_id>",
  "player_id": "<player_id>",
  "binding_digest": "sha256:<binding_digest>",
  "approver_amr": "admin_session",
  "decision_context_hash": "sha256:<distinct_decision_context_hash>"
}
```

Validate the receipt locally before submission:

```bash
python3 tools/check_psr1_readiness.py --enrollment <receipt.json>
```
