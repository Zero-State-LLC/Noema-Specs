# Topology commissioning conformance (accepted RFC-0153 contract)

Status: Gate A contract fixtures only; these cases do not establish implementation behavior. RFC-0153 is accepted as a semantic specification. The 0.4 catalog fixtures remain a proposal and are not registered or available for runtime pinning. Expected runtime outcomes require separate Gate B admission and implementation/deployment evidence.

Harness inputs MUST pin world/rules/contract/event catalog/schema/template/cost profile, starting snapshot digest, deterministic seed and ordered actions. Assertions compare canonical state, event order and resource ledger, not agent prose.

## Catalog version conformance

The harness validates the direct additive relationship against the frozen `specs/event-types.0.2.json` bytes from Noema-Specs default-main/PR base `970ead0721f9254f1b193a7261ddc1b2895c6d39` (Git blob `e1cf6a4b49fa1266864f3a21d513ff110094fdbf`), stored at [`baseline/event-types.0.2.base-main.json`](baseline/event-types.0.2.base-main.json). All 32 event variants, shared envelope binding, payload definitions, and reducer metadata must structurally match that frozen source in candidate 0.4. A representative `TRADE_CANCELLED` event validates under both schemas; each of the six topology event types validates under candidate 0.4 but is rejected by the registered 0.2 schema. Registry negotiation rejects reserved/unregistered 0.3 and refuses draft 0.4 for live admission. The catalog event samples are in [`examples/catalog/valid-event-catalog-0.4-topology-events.json`](../../examples/catalog/valid-event-catalog-0.4-topology-events.json) and the 0.3 rejection expectation is in [`examples/catalog/unsupported-event-catalog-0.3.json`](../../examples/catalog/unsupported-event-catalog-0.3.json).

## Positive cases

| ID | Setup/action | Expected canonical result |
|---|---|---|
| T01 | Valid project proposal by authorized Agent Player at current topology revision | Durable `PROPOSED`; no topology or resources change |
| T02 | Authorize with all project/site/topology scopes and finite quota available | `AUTHORIZED`; decision provenance recorded |
| T03 | Fund with available, unreserved integer resources | `FUNDED`; one reservation per requirement |
| T04 | Advance valid work across committed cycles | `IN_PROGRESS`; shells are non-traversable/non-functional |
| T05 | Validate graph with explicit connected directed edges and policy-valid reciprocal edge | `VALIDATING` receipt binds exact graph/revision/pins |
| T06 | Commission at matching revisions with all checks passing | One atomic revision increments; all graph/facilities active; durable CommissionRecord; only the dedicated event commissions |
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
| T22 | Event sequence gap or digest mismatch | Client stops applying and requests authoritative resnapshot; canonical state is unaffected |
| T23 | Reserved/unregistered catalog or unsupported client pin | Negotiation fails closed; no event is skipped/reinterpreted and no incompatible snapshot is applied |
| T24 | Client supplies arbitrary geometry, service capability, owner Player ID or hidden data | Untrusted fields ignored/rejected; server-owned canonical values prevail |
| T25 | Cancel/fail project after partial work | Terminal state and pinned resource settlement occur exactly once; no live partial edge |
| T26 | Legacy world without candidate pin | No topology change or auto-migration; old event interpretations preserved |
| T27 | A commissioned facility has no admitted service contract | Cannot be declared functional; reject template or mark nonfunctional by explicitly pinned rule |
| T28 | A task/collaborator/contribution revision emits `TOPOLOGY_PROJECT_REVISED` with a complete next-revision snapshot; replay reconstructs state | Project/task records and settled evidence are retained in the authoritative event ledger |

| T29 | Candidate footprint overlaps a pinned pre-existing area placement | Reject with `SPATIAL_COLLISION`; no project or world mutation |
| T30 | Candidate footprint exceeds the pinned integer-grid bounds | Reject with `SPATIAL_OUT_OF_BOUNDS` before resource reservation |
| T31 | A port/edge does not occupy the exact transformed boundary adjacency | Reject with `SPATIAL_EDGE_NOT_ADJACENT`; no edge or exit is active |
| T32 | Existing placement bytes are changed without changing the retained authoritative snapshot bytes/digest | Reject with `SPATIAL_SNAPSHOT_BYTES_MISMATCH`; source topology remains unchanged |
| T33 | Template profile exceeds its declared width, area, edge, port, capacity, role, or facility-class bounds, or its canonical digest is stale | Reject the profile before proposal admission; no geometry or capability is inferred |
| T34 | Cost profile duplicates a task/resource reservation line, exceeds its 32-line or integer amount bounds, has a stale digest, or settles above reserved amount | Reject the profile/settlement; reservation ledger remains conserved and unconsumed resources are released once |

Run the semantic conformance check with `bash conformance/topology-commissioning/validate.sh`. It validates the draft schema and every fixture against the currently pinned `world-event/1.0` envelope, requires closed event payloads and replay pins, checks commission-record equality, and asserts exact semantic rejection codes for structurally valid negative fixtures. It does not implement reducer, persistence, idempotency, permission, settlement, or client behavior; those require isolated runtime integration evidence. Repository CI invokes the check as a dedicated step after installing `validation/requirements-validation.txt`.

The JCS checks reconstruct canonical bytes and SHA-256 values using the topology digest profile and the RFC-0003 Replay constraints: UTF-16 property ordering, UTF-8 output, I-JSON duplicate/non-finite/unsafe-value rejection, and integer-only replay quantities. Vectors cover supplementary-plane key ordering, integer serialization, and string escaping. Positive and negative vectors independently recompute schema, event-envelope, proposal, design, source-snapshot, and spatial-frame digests; copied digest strings are not accepted as evidence. The retained proposal/design JCS text and source-snapshot placement bytes are checked against parsed values. These checks qualify the contract fixtures only, not any deployed runtime implementation.

Gate A was accepted 2026-12-16 as a semantic specification only. These fixtures validate closed, bounded draft template/cost profile definitions and their JCS references; catalog profiles remain `DRAFT_UNACCEPTED` and are not admitted for runtime use. The fixture-level cost oracle covers reservation, partial consumption, idempotent retry, terminal cancellation/failure, release, and conservation. This oracle is not an implemented settlement reducer or operational evidence. Gate B separately requires catalog acceptance and registry admission; isolated authoritative runtime evidence and settlement lifecycle verification remain further qualification gates.

## Static fixture coverage

| Fixture/check | Acceptance cases covered |
|---|---|
| `valid-one-room-annex.json` | T01 proposal envelope, T05 graph shape, schema/envelope composition |
| `valid-commissioned-topology.json` | T06 atomic commission record/event binding and version pins; facility is explicitly nonfunctional because the draft registry has no admitted service |
| `invalid-human-mutation.json` | T11 exact `NO_PLAYER_MUTATION_SCOPE` |
| `invalid-dangling-edge.json` | T14 exact `DANGLING_PORT` |
| `invalid-existing-area-collision.json` | T14 existing ID collision |
| `invalid-closed-edge.json` | T14 no open traversable proposed path |
| `invalid-inprogress-base-route.json` | T14 an in-progress base edge cannot supply a traversable path |
| `invalid-closed-base-route.json` | T14 a commissioned but closed base edge cannot supply a traversable path |
| `invalid-commission-record-entity-id.json` | CommissionRecord activated IDs must equal commissioned topology delta IDs |
| `invalid-commissioned-entity-state.json` | Commission event cannot name entities that are not commissioned |
| `valid-portable-item-repair-effect.json` | Candidate repair service has a deterministic 60→95 effect and exact resource/event result; fixture only, not runtime evidence |
| `invalid-functional-service-not-admitted.json` | A pinned but unadmitted service cannot make a facility functional |
| `invalid-commission-port-state.json` | Every activated port must be commissioned |
| `invalid-project-event-binding.json` | Event project ID/revision must equal the project record |
| `invalid-proposed-topology-base-revision.json` | Proposal topology base must equal the event-before and project-expected revision |
| `invalid-commission-topology-base-revision.json` | Commission topology base must equal its event-before revision |
| `invalid-commission-topology-revision-step.json` | Commission advances topology revision exactly once |
| `invalid-event-world-binding.json` | Event world ID equals the project world ID |
| `invalid-area-world-binding.json` | Every new area belongs to the project world |
| `invalid-template-id-binding.json`, `invalid-template-version-binding.json`, `invalid-template-digest-binding.json` | Event template ID/version/digest equals the project pin |
| `invalid-cost-profile-id-binding.json`, `invalid-cost-profile-digest-binding.json` | Event cost profile ID/digest equals the project pin |
| `invalid-proposal-digest-binding.json` | Proposal event digest equals the immutable project proposal digest |
| `invalid-root-area-duplicate.json`, `invalid-root-port-duplicate.json`, `invalid-root-edge-duplicate.json`, `invalid-root-facility-duplicate.json` | Optional root summaries must exactly match one topology-delta entity |
| Mutated closed-payload, missing-cost-pin, missing-envelope-time checks | T15/T22 structural fail-closed validation |

The remaining T02–T04, T07–T10 (including an admitted measurable service), T12–T13, T16–T27 outcomes require runtime, persistence, client, or migration implementations and cannot be demonstrated by specification fixtures alone. Their implementation evidence remains a release gate.

## Fixture shape

Positive examples are `examples/valid-one-room-annex.json` and `examples/valid-commissioned-topology.json`. Schema-valid negative examples and their exact semantic codes are listed in `examples/expectations.json`; schema failure or an unrelated rejection does not satisfy a negative case.

The example topology uses a single new atomic area, two ports, two explicit directed edges, and one explicitly `NONFUNCTIONAL` structure. The draft service registry has one unaccepted repair candidate and no admitted services. `FUNCTIONAL` facilities require a pinned contract that is actually admitted. The validator checks the candidate's deterministic effect fixture alongside the transition matrix and lifecycle guards; this is static conformance evidence, not runtime service evidence.

## Required implementation evidence

Implementers must map each case to reducer/unit/integration tests and preserve raw test results with exact runtime and spec pins. A schema-only pass is not evidence of correct authorization, reservation settlement, replay, atomic persistence, Godot projection, or recovery. End-to-end evidence must use an isolated world; fixtures alone cannot satisfy resident construction claims.
