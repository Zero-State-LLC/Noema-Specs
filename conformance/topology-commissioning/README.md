# Topology commissioning conformance (RFC-0153 draft)

Status: contract fixtures only; these cases do not establish implementation behavior. Expected outcomes apply only after RFC acceptance, schema admission, and a runtime pin.

Harness inputs MUST pin world/rules/contract/event catalog/schema/template/cost profile, starting snapshot digest, deterministic seed and ordered actions. Assertions compare canonical state, event order and resource ledger, not agent prose.

## Positive cases

| ID | Setup/action | Expected canonical result |
|---|---|---|
| T01 | Valid project proposal by authorized Agent Player at current topology revision | Durable `PROPOSED`; no topology or resources change |
| T02 | Authorize with all project/site/topology scopes and finite quota available | `AUTHORIZED`; decision provenance recorded |
| T03 | Fund with available, unreserved integer resources | `FUNDED`; one reservation per requirement |
| T04 | Advance valid work across committed cycles | `IN_PROGRESS`; shells are non-traversable/non-functional |
| T05 | Validate graph with explicit connected directed edges and policy-valid reciprocal edge | `VALIDATING` receipt binds exact graph/revision/pins |
| T06 | Commission at matching revisions with all checks passing | One atomic revision increments; all graph/facilities active; durable CommissionRecord |
| T07 | Replay T01–T06 from exact bytes and pins | Same canonical state, event sequence and ledger balances |
| T08 | Reconnect client from snapshot sequence N and contiguous events N+1..M | Projection matches canonical IDs/revision; no invented entity |
| T09 | Retry same project/funding action idempotency key | Original result; no duplicate project/reservation/debit |
| T10 | Facility references an admitted deterministic service contract and passes validation | Capability is available only after commission |

## Negative and recovery cases

| ID | Setup/action | Expected result |
|---|---|---|
| T11 | Submit topology mutation as HumanPrincipal/WATCH/CONNECT principal | Reject; no Player mutation scope or state change |
| T12 | Submit `BUILD.CONNECT` with nonexistent neighbor or propose it as exit creation | Existing RFC-0071 behavior/rejection; no topology edge |
| T13 | Hidden endpoint or inaccessible site appears in invalid proposal | Non-leaking denial; no endpoint disclosure |
| T14 | Dangling port, duplicate ID, self-edge, implicit reciprocal, or disconnected ordinary area | Validation fails; no commission |
| T15 | Project uses unknown template/cost/service version or missing digest | Reject/not computable; no current-default substitution |
| T16 | Insufficient or already-reserved materials at funding | No partial reservation; deterministic blocked/rejected outcome |
| T17 | Retry after accepted funding, settlement, or commission | Idempotent original result; each reservation settles once |
| T18 | Topology revision changes between authorization and commission | Conflict/blocked; active topology unchanged; revalidation required |
| T19 | Area/edge/entity/project/resource quota exceeded | Fail closed before reservation/commission; no partial activation |
| T20 | Crash before transaction commit | No active topology delta; recovery from previous committed head |
| T21 | Crash after commit before client delivery | Replay/readback shows commission exactly once; client resnapshot converges |
| T22 | Event sequence gap, digest mismatch, unsupported catalog at client | Client stops applying, requests resnapshot; canonical state unaffected |
| T23 | Client supplies arbitrary geometry, service capability, owner Player ID or hidden data | Untrusted fields ignored/rejected; server-owned canonical values prevail |
| T24 | Cancel/fail project after partial work | Terminal state and pinned resource settlement occur exactly once; no live partial edge |
| T25 | Legacy world without candidate pin | No topology change or auto-migration; old event interpretations preserved |
| T26 | A commissioned facility has no admitted service contract | Cannot be declared functional; reject template or mark nonfunctional by explicitly pinned rule |

Run the dependency-free semantic example check with `python3 conformance/topology-commissioning/validate.py`. It checks proposal pins, IDs, endpoint references, reciprocal edges, parent references, proposed state, and reachability. It is not a reducer, persistence, permission engine, or full JSON Schema validator; runtime acceptance still requires the integration cases below. The repository CI invokes this check through `validation/run.sh`.

## Fixture shape

A valid canonical example is `examples/valid-one-room-annex.json`. Invalid examples are `examples/invalid-dangling-edge.json` and `examples/invalid-human-mutation.json`. Each fixture declares expected accept/reject reason and does not prescribe an implementation-specific HTTP status.

The example topology uses a single new atomic area, two ports, two explicit directed edges, and one facility template placeholder. The placeholder service contract must be replaced by an admitted catalog pin before the example can assert functionality.

## Required implementation evidence

Implementers must map each case to reducer/unit/integration tests and preserve raw test results with exact runtime and spec pins. A schema-only pass is not evidence of correct authorization, reservation settlement, replay, atomic persistence, Godot projection, or recovery. End-to-end evidence must use an isolated world; fixtures alone cannot satisfy resident construction claims.
