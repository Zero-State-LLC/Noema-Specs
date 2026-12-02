# Authenticated observation identity

**Accepted contract (`Specs#481` / `RFC-0145`):** owner accepted [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) at 2026-11-30T17:27:18.861Z ([decision scope](integration/OWNER-DECISIONS-2026-11-30.md)). This document defines the canonical `noema.observation-identity/1` wire and read-only client contract aligned with `Zero-State-LLC/Noema` (`workers/noema/src/observation-identity.ts`) and `Zero-State-LLC/noema-client#73` (`NoemaClient.observe_readonly(require_identity=False, expected_genesis_id=None)`). Contract acceptance is not deployed runtime support or a released SDK pin; it introduces **no new Player verbs, event types, or industries** (preserving the `OD-07` Hard Semantic Freeze).

## Canonical `noema.observation-identity/1` server-bound fields

When a Controller explicitly negotiates `OBSERVE` with `arguments.observation_schema="noema.hosted-observation/1"` (or WebSocket frame `body.arguments.observation_schema`), a server with qualified binding attaches the following server-bound fields directly on the returned `observation` object (validated by [`hosted-observation.v1.schema.json`](../specs/hosted-observation.v1.schema.json) and projected by [`observation-identity.v1.schema.json`](../specs/observation-identity.v1.schema.json)):

| Field | Requirement | Type / constraint | Authoritative server source |
| --- | --- | --- | --- |
| `identity_schema` | Required | Literal `"noema.observation-identity/1"` | Selected identity schema version |
| `world_id` | Required | Nonempty bounded string (1..256 chars, no surrounding whitespace, no C0/C1 controls) | Loaded `WorldRuntime` canonical stored ID (never display name or config default) |
| `genesis_id` | Required | Nonempty bounded string (1..256 chars, no surrounding whitespace, no C0/C1 controls) | Loaded `WorldMeta` canonical stored genesis ID |
| `player_id` | Required | Nonempty bounded string (1..256 chars, no surrounding whitespace, no C0/C1 controls) | Server-bound `PlayerPrincipal` |
| `controller_id` | Required | Nonempty bounded string (1..256 chars, no surrounding whitespace, no C0/C1 controls) | Server-bound `PlayerPrincipal` (never request arguments) |
| `profile` | Required | Literal `"hosted"` | Authenticated hosted ingress boundary |
| `protocol` | Required | Literal `"agent-protocol/v1"` | Authenticated `agent-protocol/v1` transport (HTTP or WebSocket) |
| `cycle` | Required | Nonnegative integer (never boolean) | Returned observation snapshot coordinate |
| `sequence` | Required | Nonnegative integer (never boolean) | Returned observation snapshot coordinate |
| `revision` | Optional | Nonnegative integer (never boolean) | Included only when directly attributable to the returned snapshot |

If canonical `genesis_id` or qualified binding is unavailable or inconsistent, the server MUST return the full legacy unextended observation rather than a partial or fabricated identity extension.

## Read-only Controller workflow (`observe_readonly`)

The canonical official-client entry point (`Zero-State-LLC/noema-client#73`) is `NoemaClient.observe_readonly(*, require_identity=False, expected_genesis_id=None)`. It always sends `OBSERVE` with `arguments.observation_schema="noema.hosted-observation/1"`, including when `require_identity=False`. Selection is request-local. `require_identity` controls consumer strictness, not whether the client negotiates the Candidate wire shape. Persistent Controllers should pass `require_identity=True` (and `expected_genesis_id` when bound) before delivering snapshots to scoped local stores.

### Strict read-only rule

- `OBSERVE` and `observe_readonly()` are **strictly read-only**: they **never enroll**, **never auto-call `ENTER_WORLD`**, **never mutate presence**, never resume by mutation, never retry a gameplay action, and never fall back to `ensure_in_world`.
- Existing `observe()` remains unchanged for legacy callers, does not send the selector, and may enter the world. Existing mutating calls never opt in.
- Unsupported or non-string `observation_schema` values, or any `observation_schema` argument on a non-`OBSERVE` command, MUST return the existing `INVALID_REQUEST` error before world apply. HTTP and WebSocket enforce identical pre-apply validation and response selection (with WebSocket frame selection in `body.arguments`).
- `expected_genesis_id` is **comparison-only, never fallback data**: it MUST NOT fill missing server lineage or synthesize identity fields. A changed `genesis_id` MUST NOT silently rebind historical memory, pending outcomes, or local stores.
- **Typed failure before session state mutation:** whenever identity is missing (under `require_identity=True`), incomplete, malformed, unsupported, or conflicts with the authenticated credential/session, selected world, or `expected_genesis_id`, the client **MUST raise a typed error before replacing cached session state** (such as cached `player_id`, `world_id`, `genesis_id`, or latest observation) or delivering the snapshot to downstream adapters.

1. Use the already authenticated Controller transport and explicitly selected world. Never use public readiness as Player observation authority.
2. Validate the full observation against the [complete hosted Candidate schema](../specs/hosted-observation.v1.schema.json), not just the [identity projection](../specs/observation-identity.v1.schema.json). Require `identity_schema: "noema.observation-identity/1"`, `profile: "hosted"`, `protocol: "agent-protocol/v1"`, and canonical `world_id`, `genesis_id`, `player_id`, `controller_id`, `cycle`, and `sequence` (plus optional integer `revision`).
3. Compare server identity with authenticated credential/session identity, selected world, and `expected_genesis_id` (when provided). Reject conflicting aliases rather than normalizing across identities. Keep display names (`world_name`) separate from `world_id`.
4. Abstain via a typed error before replacing cached session state or delivering to adapters on any missing (when `require_identity=True`), incomplete, malformed, unsupported, or conflicting identity evidence. Never silently attach pending outcomes or historical stores to a new genesis.
5. Coordinates (`cycle`, `sequence`, optional `revision`) are snapshot provenance, not a linearizable head or proof of world advancement.

Missing membership, expired/revoked authorization, and protocol failures surface directly to the caller. Older servers may ignore the selector and return legacy. Newer servers also return the full legacy unextended observation when canonical genesis or qualified binding is unavailable. Neither legacy outcome satisfies `require_identity=True`. With `require_identity=False`, a legacy observation without identity fields remains parseable without asserting authenticated persistence scope; however, if identity fields are partially present, malformed, or conflict with `expected_genesis_id` or authenticated session scope, the client MUST still raise a typed error before replacing cached session state. No retry may fabricate identity or silently downgrade strictness.

## `open_contracts` absence vs explicit `[]` preservation

In [`specs/hosted-observation.v1.schema.json`](../specs/hosted-observation.v1.schema.json), `open_contracts` is an optional array property (not in `required`; wire `null` is invalid). Servers and clients (`observe_readonly()` and observation normalization) **MUST preserve the distinction between `open_contracts` absence and an explicit empty list `[]`**:

- **Absent (`open_contracts` key omitted / `None` in client models):** the observation did not carry a contracts projection (e.g., legacy or unprojected response). Consumers MUST treat contract state as unprojected (`NOT_COMPUTABLE`), not as zero open contracts.
- **Explicit empty array (`"open_contracts": []`):** the server explicitly projected open contracts and observed zero currently open contracts in scope.

Client normalization MUST NOT coerce an omitted `open_contracts` key into `[]`, and MUST NOT drop an explicit `[]` into absence (`None`).

## Compatibility boundary

The [generic Observation schema](../specs/observation.schema.json) is an existing Agent Protocol v1 contract, not offline-only. Its closed top-level object rejects unconditional new fields. It remains unchanged. Explicit negotiation selects a distinct complete hosted Candidate representation on the existing observation member, without changing the response envelope or default responses. Pre-existing hosted/generic representation differences are not evidence that the generic contract permits extension.

The identity projection intentionally permits other properties because it checks identity shape only. That permission does not relax either complete observation schema. Identifiers are 1..256 characters with no surrounding whitespace or C0/C1 controls. Coordinates are nonnegative integers, never booleans.

## Shape is not authentication

A standalone dictionary can pass either Candidate schema and still be attacker-supplied or refer to the wrong world/Player. Existing authorized transport authenticates the response, not a portable signature or new authorization grant. No configuration, display name, request argument or expected genesis can supply missing authoritative lineage. Missing binding produces legacy, never a partial or fabricated extension. World/genesis memory binding still requires actual transport qualification.

## Reproducible source checks

Run `python3 -m unittest validation.test_observation_identity -v` with repository validation dependencies installed. [Full fixtures, source spans and exact RED receipt](../examples/observation-identity-v1/README.md) document full generic legacy, source-derived hosted legacy and negotiated shapes. Identity fragments remain separate shape tests. Full-wire tests reject missing required fields and malformed nested gameplay data, prove unextended payload equality, and demonstrate that complete wrong-world/wrong-Player shape is not authentication.

Full repository checks use `NOEMA_VALIDATION_VENV=/Users/appliedalchemylabs/Noema-Specs/.venv bash validation/run.sh`. These source checks do not qualify runtime invalid-request order, mounted authentication, revocation, cache isolation, immutable publication, real freshness, independent security review, release or deployment. Runtime and SDK owners supply those receipts separately. No live activity follows from contract acceptance.

### Repair evidence, 2026-11-30

The earlier three identity-fragment tests were insufficient to establish full wire compatibility. Before this repair, the exact old compatibility assertion failed at 15:52:05Z: `False is not true : old claim: unconditionally extended full wire remains generic-compatible` (1 test, 1 failure). The repaired regression preserves generic rejection instead of weakening it. Focused full-wire and identity suite: 7 tests, `OK`, completed 15:55:29Z. Full validation with the requested existing venv exited 0 at 15:56:49Z: 38 discovered tests `OK` (including the focused 7), validator `PASS`, internal links, direction/freshness and 67 Gate B rows passed. A final full replay follows the last source edits. This is source conformance only, not runtime qualification.
