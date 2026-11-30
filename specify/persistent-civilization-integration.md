# Persistent civilization integration: candidate behavior specification

**Status:** Draft. Proposed source-only development under the operator instruction of 2026-11-30. RFC-0145 authenticated identity was owner-accepted at 2026-11-30T17:27:18.861Z; [decision scope](../docs/integration/OWNER-DECISIONS-2026-11-30.md). The broader program remains Draft and implementation/release qualification stays separate. Other new protocol clauses require their own RFC acceptance before promotion. Existing world mechanics and WATCH exposure authority are unchanged.

## Goal and ownership

Orin chooses intentions, NOEMA authorizes and settles, the official client transports and validates, WATCH presents only public settled evidence, and STUDY preserves separate research boundaries. Extend current implementations, not competing writers or cognition stores.

## Candidate authenticated observation contract

The hosted authenticated command response may add the following fields only when the Controller explicitly selects `arguments.observation_schema="noema.hosted-observation/1"` on `OBSERVE`, and only from the server-bound PlayerPrincipal, loaded WorldRuntime and WorldMeta. Unselected OBSERVE, LOOK, INSPECT and action observations retain the complete legacy response shape. The complete negotiated response is covered by the dedicated hosted schema, not an additive extension of the closed generic Observation schema. An explicitly present invalid, unsupported or non-string selector, including null, false, zero, arrays and objects, rejects before world application. Selecting this schema on any command other than OBSERVE also rejects. Missing canonical binding withholds the extension rather than inventing evidence.

The selected fields are:

- `identity_schema`: literal `noema.observation-identity/1`.
- `world_id`: canonical stored world identifier, never the display name or requested default.
- `genesis_id`: nonempty canonical stored genesis identifier. If unavailable, omit the entire identity extension rather than invent one.
- `player_id`: existing authenticated Player identifier.
- `controller_id`: authenticated Controller identifier, never request arguments.
- `profile`: literal `hosted`. Isolated hosted worlds are distinguished by their admitted world identifier, not a fabricated second protocol.
- `protocol`: literal `agent-protocol/v1`, only for the corresponding accepted authenticated transport.
- Existing `cycle` and `sequence` describe the observation snapshot. Optional `revision` is included only where the server can attribute that revision to the snapshot. Fetch time is not evidence that the world advanced.

Identifiers must be nonempty bounded strings with no surrounding whitespace or control characters. Numeric snapshot coordinates must be nonnegative integers, never booleans. This extension is authenticated by the existing authorized transport, not a portable signature and not an authorization grant. Public readiness, configuration, world prose and standalone parsed dictionaries cannot authenticate it. Private world fields and operator credentials must not be exposed.

Older observations remain parseable. A Controller requiring scoped persistence must explicitly require this identity version and abstain if missing or inconsistent. The client must preserve the display name separately from `world_id`, reject inconsistent identity aliases, and compare server identity with the authenticated credential/session and explicitly selected world. Expected genesis is a comparison only, never fallback data. Changing genesis must not silently rebind pending outcomes or local stores.

## Strict read-only official-client operation

Add `NoemaClient.observe_readonly(*, require_identity=False, expected_genesis_id=None)`. It issues only the existing `OBSERVE` command and always explicitly selects `observation_schema="noema.hosted-observation/1"`, including non-strict calls. It never enrolls, enters, resumes by mutation, retries an action or falls back to `ensure_in_world`. Missing membership, expired/revoked authorization and protocol failure are surfaced. With `require_identity=True`, incomplete, unsupported or mismatched identity is a typed failure before observation/session replacement or adapter delivery. Existing `observe()` behavior remains compatible and is documented as potentially entering the world.

All HTTP and WebSocket responses use the same normalization and validation semantics. No Orin persona, goal, memory or model dependency enters the SDK. Candidate release is not published by this work.

## Recovery and civilization acceptance

Bind results to exact revisions and transport boundaries. Reuse existing reducers and authoritative DO/Gateway harnesses. Cover authenticated identity, wrong-world and identity substitution, unavailable genesis, observational no-entry behavior, expiry/revocation, retry identity, ambiguous settlement and restart where existing contracts support them. Keep recovery PRs #989, #999, #1000 and #1004 independently visible. Do not claim their fixes are integrated unless the tested candidate contains them.

Exercise infrastructure condition, materials, legitimate repairs, contracts, office/succession and historical evidence through actual supported runtime paths. Do not synthesize new canonical projects or mock successful settlement and call it end-to-end. A missing mechanic becomes a proposal, not an unauthorized new verb.

## WATCH scope

Implement within the existing single planetary 3D stage and TEXT fallback. Use only the already accepted roster/event/room projection fields under ADR-0012 and accepted RFCs. Add bounded agent-follow and public-history navigation only where identity and visibility are unambiguous. No private objectives, inventory, relationships, prompts, inference telemetry, hidden locations or research scores. Do not infer motives or causation from event adjacency. Handle absent, quiet, stale and unavailable states honestly. No additional database, service or authoritative settlement query per browser interaction.

## Workflows

1. Existing authorized Controller calls strict OBSERVE, receives snapshot identity, and binds local memory only after validation.
2. Missing genesis or conflicting Player/world causes abstention without ENTER_WORLD or historical-store mutation.
3. One legitimate action is submitted under existing idempotency rules. Only its own established settled evidence may be recorded.
4. A spectator selects a publicly visible inhabitant, follows only publicly observed movement, and reads bounded public deeds. Loss of visibility is not extrapolated movement.
5. A quiet world remains quiet. Failed refreshes and unchanged heads are not described as new world progress.
6. Candidate fixtures and isolated runtime campaigns run without production credentials. Human operator decisions remain distinct from test outcomes.

## Acceptance criteria

- Assertion RED precedes implementation for new behaviors.
- Existing baseline tests remain intact. Exact candidate unit/integration checks, privacy sentinels and transport coverage are recorded.
- Machine-readable identity fixtures cover valid, missing, mismatched and malformed cases.
- Actual browser checks cover desktop/mobile, keyboard, reduced motion, WebGL failure, hidden/absent actors and stale data. Static automation is not assistive-technology qualification.
- Compatibility matrix and dependency DAG distinguish candidate source, merged source, accepted specification, released client and deployed Worker.
- No live installation, migration, deployment, publication, research promotion or charter activation occurs.

## Deferred approval gates

RFC acceptance, new world mechanics, new public exposures, production/release promotion, resident installation and activation, paid jobs, real research promotion, and non-reversible world changes remain separately controlled. Local rollback cannot undo settled consequences.
