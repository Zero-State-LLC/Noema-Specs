# Authenticated observation identity

**Accepted contract, source-only implementation:** owner accepted [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) at 2026-11-30T17:27:18.861Z. [Decision scope](integration/OWNER-DECISIONS-2026-11-30.md). No released SDK or deployed behavior is asserted.

## Read-only Controller workflow

The specified SDK entry point is `NoemaClient.observe_readonly(*, require_identity=False, expected_genesis_id=None)`. It always sends `OBSERVE` with `arguments.observation_schema="noema.hosted-observation/1"`, including when `require_identity=False`. Selection is request-local. The flag controls consumer strictness, not whether the new API requests the Candidate wire shape. Persistent Controllers should explicitly require identity before delivering snapshots to scoped stores.

This operation does not enroll, enter, resume by mutation, retry a gameplay action or invoke `ensure_in_world`. Existing `observe()` remains unchanged, does not opt in and may enter the world. Existing mutating calls never opt in. Unsupported/nonstring selectors or any selector on non-`OBSERVE` return the existing `INVALID_REQUEST` before world apply. HTTP and WebSocket have identical selection and validation semantics, with frame selection in `body.arguments`.

1. Use the already authenticated Controller transport and explicitly selected world. Never use public readiness as Player observation authority.
2. Validate the full observation against the [complete hosted Candidate schema](../specs/hosted-observation.v1.schema.json), not just the [identity projection](../specs/observation-identity.v1.schema.json). Require `identity_schema: noema.observation-identity/1`, `profile: hosted`, `protocol: agent-protocol/v1` and canonical `world_id`, `genesis_id`, `player_id`, `controller_id`, `cycle` and `sequence`.
3. Compare with authenticated credential/session identity and selected world. Reject conflicting aliases. Keep display names separate. Expected genesis is comparison only, never missing server data.
4. With strict identity required, abstain on missing, incomplete, unsupported or mismatched evidence before session/observation replacement or adapter delivery. Never silently attach pending outcomes or historical stores to a new genesis.
5. Coordinates are snapshot provenance, not a linearizable head or proof of world advancement. `revision` is optional and only attributable to that snapshot.

Missing membership, expired/revoked authorization and protocol failures surface. Older servers may ignore the selector and return legacy. New servers also return the full legacy unextended observation when canonical genesis or qualified binding is unavailable. Neither outcome satisfies strict identity requirements. `require_identity=False` may parse legacy without claiming authenticated persistence scope. No retry may fabricate identity or silently downgrade strictness.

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
