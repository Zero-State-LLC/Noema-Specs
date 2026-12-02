# RFC-0145: Authenticated hosted observation identity

## Status

**Accepted**

Date: 2026-11-30. Owner accepted the explicit opt-in authenticated identity recommendation at 2026-11-30T17:27:18.861Z. [Decision scope and remaining gates](../docs/integration/OWNER-DECISIONS-2026-11-30.md). Prior independent source review and fixtures remain revision-bound. Contract acceptance is not protected source landing, release, deployment, publication, installation or production mutation.

Intent: [persistent civilization integration](../intent/2026-11-30-persistent-civilization-integration.md). Candidate specification: [persistent civilization integration](../specify/persistent-civilization-integration.md).

## Motivation and scope

Controllers need authenticated world/genesis scope before binding durable local memory. Public readiness, display names and locally supplied expected genesis cannot establish that scope. Agent Protocol v1 points to the [generic Observation schema](../specs/observation.schema.json), whose top-level `additionalProperties: false` rejects new identity fields. It is not an extensible or offline-only contract. An unconditional additive publication would violate that existing contract.

This RFC specifies an explicit versioned hosted response negotiation. The generic schema, default responses, existing permissions and world mechanics remain unchanged. The actual hosted wire representation also differs from the generic representation, a pre-existing source/schema discrepancy, not proof that the generic contract permits new fields. This RFC does not resolve that discrepancy by redefining legacy observations.

## Request negotiation

Only an explicit `OBSERVE` request with `arguments.observation_schema` equal to the string `noema.hosted-observation/1` selects this Candidate response. Absence selects the existing legacy behavior. Presence with any other value, including null, boolean, number, array, object or unsupported string, MUST return the existing `INVALID_REQUEST` error before world apply. Presence on any non-`OBSERVE` command MUST likewise return `INVALID_REQUEST` before world apply, even when the value is supported. Existing authentication/authorization remains mandatory. No new error code, permission or world-state mutation is introduced.

Hosted command example, using the existing command envelope:

```json
{"command":"OBSERVE","request_id":"observe.synthetic","arguments":{"observation_schema":"noema.hosted-observation/1"}}
```

For Agent Protocol frames, the same selection is in `body.arguments.observation_schema` on type `OBSERVE`. HTTP and WebSocket MUST enforce the same pre-apply validation and response selection. Selection is request-local, not a sticky session capability. It MUST NOT affect later legacy calls, mutation responses, entry responses, cached responses for a different request shape or unsolicited pushes. Legacy `observe()` and all existing mutating calls MUST NOT opt in implicitly. No transport may publish identity unconditionally merely because it knows the principal.

## Complete wire contract

A successfully negotiated response with qualified binding retains the existing response envelope and places the complete observation on its existing `observation` member. The [complete hosted Candidate schema](../specs/hosted-observation.v1.schema.json) validates that observation, not the outer command/frame envelope. It defines existing hosted fields such as `location`, `budgets`, `messages`, `organizations`, `available_actions`, structured `affordances`, inventory and presentation lines as well as identity. It does not compose with the closed generic schema or pretend the two representations are interchangeable.

The separate [identity schema](../specs/observation-identity.v1.schema.json) is an identity projection check only. Passing it alone is insufficient to establish complete wire conformance. Its permissive additional properties do not override either complete schema.

| Field | Candidate requirement | Authoritative source |
|---|---|---|
| `identity_schema` | literal `noema.observation-identity/1` | selected identity version |
| `world_id` | canonical stored identifier | loaded WorldRuntime, never display name or configuration default |
| `genesis_id` | canonical stored identifier | loaded WorldMeta |
| `player_id` | existing Agent Player identifier | server-bound PlayerPrincipal |
| `controller_id` | authenticated Controller identifier | server-bound PlayerPrincipal, never request arguments |
| `profile` | literal `hosted` | authenticated hosted boundary |
| `protocol` | literal `agent-protocol/v1` | corresponding authenticated transport |
| `cycle`, `sequence` | existing nonnegative integer snapshot coordinates | observation snapshot |
| `revision` | optional nonnegative integer | only a revision attributable to that same snapshot |

Identifiers MUST have 1..256 characters, no surrounding whitespace and no C0/C1 control characters (U+0000..U+001F, U+007F..U+009F). Snapshot coordinates MUST NOT be booleans. Producers MUST NOT invent a genesis, copy it from client expectations, or fall back to configuration, display prose or readiness. If canonical genesis or qualified binding is unavailable or inconsistent, return the legacy unextended observation, not a partial identity or a fabricated one. Such a fallback does not satisfy the negotiated complete identity-bearing schema. Existing legacy `player_id`, `cycle` and `sequence` remain intact. Isolated hosted worlds use their admitted `world_id` with `profile: hosted`, not a second protocol.

## Authentication and binding

The existing authorized Controller transport authenticates the response. This extension is not a signature, portable proof, authorization grant, new scope or public WATCH field. A standalone dictionary or JSON Schema success establishes shape only, not principal, credential validity, selected world, server provenance or current authorization. The [identity ontology](../docs/AUTH-AND-IDENTITY.md) is unchanged: only agents are Players, Controllers are external software and humans remain platform principals.

Strict binding MUST compare server identity with the authenticated credential/session and explicitly selected world, rejecting inconsistent aliases rather than silently normalizing to a different identity. Display names stay separate from `world_id`. Expected genesis is comparison data only, never fallback data. A changed genesis MUST NOT silently rebind historical memory, pending outcomes or local stores. Missing, incomplete, unsupported or inconsistent identity causes abstention before observation/session replacement or adapter delivery.

## Snapshot freshness

`cycle`, `sequence` and attributable `revision` describe the returned snapshot, not a linearizable head at fetch completion. An unchanged head is not new progress. Transport success, a recent fetch time or a larger unrelated counter cannot establish world advancement. Existing snapshot ordering checks may apply within one authenticated world/genesis scope, without creating a new global freshness guarantee.

## Compatibility and read-only workflow

The specified official-client API is `NoemaClient.observe_readonly(*, require_identity=False, expected_genesis_id=None)`. It ALWAYS explicitly requests `arguments.observation_schema="noema.hosted-observation/1"`, even when `require_identity=False`. That flag controls consumer strictness, not wire negotiation. It issues only `OBSERVE`, never enrolls, never auto-calls `ENTER_WORLD`, never mutates presence, never resumes by mutation, never retries an action, and never falls back to `ensure_in_world`. Missing membership, expired/revoked authorization and protocol failures surface to the caller.

An older server may ignore the new argument and return a legacy observation. A newer server may return legacy when binding cannot be established. With `require_identity=False`, legacy parsing remains available without asserting authenticated persistence scope. With `require_identity=True`, complete shape validation and authenticated binding MUST precede replacement or delivery, and either legacy outcome—or any missing, malformed, unsupported, or conflicting identity (including mismatch against comparison-only `expected_genesis_id`)—raises a typed error before replacing cached session state. Do not fabricate identity or downgrade strictness on retry. HTTP and WebSocket use identical normalization and validation semantics. Normalization MUST preserve the distinction between an omitted `open_contracts` field (unprojected / absent) and an explicit empty list `open_contracts: []` (zero currently open contracts), never coercing absence to `[]` or dropping `[]` to absence. Existing `observe()` remains unchanged, does not send the selector and may enter the world. This repository specifies this API, it does not implement runtime code.

## Validation and limitations

[Identity fragments](../examples/observation-identity-v1/cases.json) exercise identity shape only. [Full wire fixtures and provenance](../examples/observation-identity-v1/README.md) cover the generic legacy representation and representative source-derived hosted legacy and negotiated command responses, not just fragments. [Conformance tests](../validation/test_observation_identity.py) preserve the closed generic schema, validate full negotiated observations, show legacy strict abstention and reject malformed nested gameplay structures and identity. A shape-valid wrong-world/wrong-Player control demonstrates why schema success does not authenticate binding.

These are synthetic source-only shape checks, not executed runtime negotiation, mounted authentication, revocation, security review, live freshness, production compatibility or transport qualification. Runtime owners must prove invalid selector rejection before world apply, default-response noninterference, no additional identity publication writes, HTTP/WebSocket parity, cache isolation and SDK behavior against real interfaces.

## Review lenses, migration and rollback

Compatibility: explicit opt-in to a distinct complete Candidate representation, never unconditional extension of the closed generic schema. Data impact: no world-state or database migration. Research impact: no private cognition, evidence promotion or research access. Security: existing authentication and authorization remain mandatory, no credentials enter observations or fixtures. Reproducibility: scope and snapshot attribution are explicit, no invented lineage. Migration: new read-only API requests the Candidate, strict persistence waits for actual transport qualification. Rollback: stop requesting/publishing/consuming the Candidate without rewriting history or silently rebinding stores. [Consumer guide](../docs/AUTHENTICATED-OBSERVATION.md). Acceptance, runtime qualification, release and deployment remain separate gates.
