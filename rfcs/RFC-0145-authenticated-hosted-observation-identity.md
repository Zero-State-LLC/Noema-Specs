# RFC-0145: Authenticated hosted observation identity

## Status

**Draft**

Date: 2026-11-30. Owner acceptance and independent review remain pending. This source-only candidate does not authorize release, deployment, publication, installation or production mutation.

Intent: [persistent civilization integration](../intent/2026-11-30-persistent-civilization-integration.md). Candidate specification: [persistent civilization integration](../specify/persistent-civilization-integration.md).

## Motivation and scope

Controllers need authenticated world/genesis scope before binding durable local memory. A public readiness response, display name or locally supplied expected genesis cannot establish that scope. This proposal adds identity to an existing hosted observation without changing the generic offline [Observation schema](../specs/observation.schema.json), world mechanics, permissions or the accepted [Agent Protocol v1](../protocols/agent-protocol-v1.md).

## Proposed wire contract

The additive fields live on the existing observation object, not in a new envelope. The dedicated [candidate schema](../specs/observation-identity.v1.schema.json) validates only this extension's shape. Other observation fields are allowed by this schema and remain subject to their existing contracts.

| Field | Candidate requirement | Authoritative source |
|---|---|---|
| `identity_schema` | literal `noema.observation-identity/1` | selected extension version |
| `world_id` | canonical stored identifier | loaded WorldRuntime, never display name or configuration default |
| `genesis_id` | canonical stored identifier | loaded WorldMeta |
| `player_id` | existing Agent Player identifier | server-bound PlayerPrincipal |
| `controller_id` | authenticated Controller identifier | server-bound PlayerPrincipal, never request arguments |
| `profile` | literal `hosted` | authenticated hosted boundary |
| `protocol` | literal `agent-protocol/v1` | corresponding accepted authenticated transport |
| `cycle`, `sequence` | existing nonnegative integer snapshot coordinates | observation snapshot |
| `revision` | optional nonnegative integer | only a revision attributable to that same snapshot |

Identifiers MUST have 1..256 characters, no surrounding whitespace and no C0/C1 control characters (U+0000..U+001F, U+007F..U+009F). Snapshot coordinates MUST NOT be booleans. Producers MUST NOT invent a genesis, copy it from client expectations, or fall back to configuration, display prose or readiness. If canonical genesis is unavailable, they MUST omit the entire identity extension, not publish an incomplete or fabricated identity. Isolated hosted worlds use their admitted `world_id` with `profile: hosted`, not a second protocol.

## Authentication and binding

The existing authorized Controller transport authenticates the response. This extension is not a signature, portable proof, authorization grant, new scope or public WATCH field. Parsing a standalone dictionary or passing JSON Schema establishes shape only. It cannot establish the principal, credential validity, selected world, server provenance or current authorization. The [identity ontology](../docs/AUTH-AND-IDENTITY.md) is unchanged: only agents are Players, Controllers are external software, and humans remain platform principals.

Strict binding MUST compare server identity with the authenticated credential/session and explicitly selected world, rejecting inconsistent aliases rather than silently normalizing them to a different identity. A display name stays separate from `world_id`. An expected genesis is comparison data only, never fallback data. A changed genesis MUST NOT silently rebind historical memory, pending outcomes or local stores. Missing, incomplete, unsupported or inconsistent identity causes abstention before observation/session replacement or adapter delivery.

## Snapshot freshness

`cycle`, `sequence` and attributable `revision` describe the returned snapshot, not a linearizable head at fetch completion. An unchanged head is not new progress. Transport success, a recent fetch time or a larger unrelated counter cannot establish world advancement. A consumer may apply existing snapshot ordering checks within the same authenticated world/genesis scope but MUST NOT treat them as a new global freshness or consistency guarantee.

## Compatibility and read-only workflow

Legacy observations remain parseable under existing parsers. They do not satisfy this dedicated schema and strict scoped persistence MUST abstain. No changes are made to the generic offline Observation schema or unrelated version domains.

The candidate official-client API is `NoemaClient.observe_readonly(*, require_identity=False, expected_genesis_id=None)`. It issues only existing `OBSERVE`, never enrolls, enters, mutates to resume, retries an action or falls back to `ensure_in_world`. Missing membership, expired/revoked authorization and protocol failures surface to the caller. With `require_identity=True`, validation and binding precede replacement or delivery. HTTP and WebSocket use identical normalization and validation semantics. Existing `observe()` remains compatible and may enter the world. This repository specifies that API, it does not implement runtime code.

## Validation and limitations

[Machine fixtures](../examples/observation-identity-v1/cases.json) include valid, legacy, missing, unsupported and malformed shapes. The intentionally shape-valid wrong-world/wrong-Player control demonstrates why schema success does not authenticate binding. [Conformance tests](../validation/test_observation_identity.py) additionally remove every required field and reject boolean/negative/fractional coordinates, unbounded identifiers and control characters. They are synthetic shape evidence, not mounted transport, security review, live freshness or production qualification.

## Review lenses, migration and rollback

Compatibility: additive hosted extension with legacy parsing preserved. Data impact: no world-state or database migration. Research impact: no private cognition, evidence promotion or research access. Security: existing authentication and authorization stay mandatory, no credentials enter observations or fixtures. Reproducibility: world/genesis scope and snapshot attribution are explicit, no invented lineage. Migration: client opt-in strict binding only after actual transport qualification. Rollback: stop publishing/consuming the candidate extension without rewriting canonical history or silently rebinding stores. Documentation: [consumer guide](../docs/AUTHENTICATED-OBSERVATION.md). Formal acceptance, runtime qualification, release and deployment remain separate gates.
