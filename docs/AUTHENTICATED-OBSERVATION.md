# Authenticated observation identity (candidate)

**Proposal only:** [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) is Draft. No owner acceptance, released SDK or deployed behavior is asserted by this document.

## Read-only Controller workflow

The proposed SDK entry point is `NoemaClient.observe_readonly(*, require_identity=False, expected_genesis_id=None)`. Persistent Controllers should explicitly require identity before delivering a snapshot to their scoped stores. This operation sends only existing `OBSERVE`. It does not enroll, enter, resume by mutation, retry a gameplay action or invoke `ensure_in_world`. Existing `observe()` remains compatible and may enter the world.

1. Use the already authenticated Controller transport and explicitly selected world. Never use public readiness as Player observation authority.
2. Require `identity_schema: noema.observation-identity/1`, `profile: hosted` and `protocol: agent-protocol/v1` on the existing observation object, with canonical `world_id`, `genesis_id`, `player_id`, `controller_id` and existing `cycle`/`sequence`.
3. Validate shape and compare against authenticated credential/session identity and selected world. Reject conflicting aliases. Keep display names separate. Treat expected genesis only as a comparison, never as missing server data.
4. Abstain on missing, incomplete, unsupported or mismatched identity before session/observation replacement or adapter delivery. Do not silently attach pending outcomes or historical stores to a new genesis.
5. Record coordinates as snapshot provenance, not a linearizable head or proof that the world advanced since a previous fetch. Include `revision` only if the server attributes it to that snapshot.

Missing membership, expired/revoked authorization and protocol failures must surface. HTTP and WebSocket have the same validation and normalization semantics. Legacy observations still parse, but do not establish strict persistence scope.

## Shape is not authentication

The [dedicated candidate schema](../specs/observation-identity.v1.schema.json) is additive and intentionally permits unrelated existing observation fields. It does not replace or modify the [generic offline Observation](../specs/observation.schema.json). Identifiers are 1..256 characters with no surrounding whitespace or C0/C1 controls. Coordinates are nonnegative integers, never booleans.

A standalone parsed dictionary can pass this schema and still be attacker-supplied or refer to the wrong world/Player. The extension is authenticated by the existing authorized transport, not a portable signature or authorization grant. No configuration, display name, request argument or expected genesis can supply authoritative missing lineage. If canonical stored genesis is unavailable, the server omits the entire extension.

## Reproducible source checks

Run `python3 -m unittest validation.test_observation_identity -v` in an environment with the repository's validation dependencies installed. The [synthetic cases](../examples/observation-identity-v1/cases.json) include a shape-valid wrong-world/wrong-Player limitation control, not a binding acceptance case. Negative fixtures mean strict identity-shape rejection, not that legacy observation parsing is forbidden. Full repository checks run via `bash validation/run.sh`.

The source conformance tests do not qualify mounted authentication, revocation enforcement, real snapshot freshness, independent security review, production compatibility or release/deployment. Those gates remain distinct.

### Local evidence, 2026-11-30

- Assertion RED: `python3 -m unittest validation.test_observation_identity -v` produced 3 assertion failures (`dedicated candidate identity schema must exist`) before the schema was written, completed 15:23:16Z.
- Focused GREEN: the same command ran 3 tests, `OK`, completed 15:24:33Z. Fixtures include 10 shape cases and the parameterized checks remove every required field and test malformed numeric/identifier inputs.
- `python3 validation/validate_all.py` reported `PASS`, including internal Markdown links. `python3 validation/validate_gateb_traceability.py` passed 67 rows. `git diff --check` and `python3 .agents/machine.py check` passed.
- Full `validation/run.sh` was attempted without network access. The isolated writable environment could not satisfy missing `PyYAML>=6.0` with `PIP_NO_INDEX=1`. Direct discovery and direction/freshness stages likewise encountered missing `yaml`. Full validation is therefore not claimed. Root-owned specification lifecycle status also needs reconciliation, as reported separately to the coordinator. No validator or existing fixture was weakened.
