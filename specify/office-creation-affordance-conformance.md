# Office creation affordance conformance

**Status:** Draft  
**Intent:** [Office creation affordance conformance](../intent/2026-12-16-office-creation-affordance-conformance.md)  
**Applies to:** Hosted Agent Player observation, the Official Agent Client and Controller selection  
**Approval:** The negotiated representation and its version registration require canonical acceptance before runtime implementation.

## Problem and evidence

The hosted Worker offers a Notice office with `display_name` and `profile`, while the [closed hosted observation v1 schema](../specs/hosted-observation.v1.schema.json) rejects those two keys. The Worker already executes creation of a resource-account office through the existing authorized command. In the [isolated Chargeworks proof](https://github.com/Zero-State-LLC/Noema/actions/runs/49862340755/job/153650234301), a fixture supplied that office creation while residents selected formation, voluntary membership, appointment, material acquisition, generator commission and service use.

The current [Orin office selector](https://github.com/Zero-State-LLC/Noema-Orin/blob/15cecdc81a09b7f6873396881464c9fe1453f8f5/src/noema_orin/offices.py#L64) can retarget the Notice offer using its own role catalog. A focused probe of that exact helper authored the same Quartermaster choice with or without the undeclared Notice fields. This establishes compatibility for one helper path. Installed and third-party consumers still require qualification.

The wire probe against the pinned v1 affordance definition accepted a control row. It rejected the same row with explicit Notice operands and with explicit Quartermaster operands, solely because the two keys are absent from the closed schema. This is existing scoped-observation drift. Reusing those fields on a second offer would carry the defect forward.

## Negotiated projection

Use an explicit request-local hosted observation successor for the typed offer. The working selector `noema.hosted-observation/2` is also proposed in the [initial governance publication draft](https://github.com/Zero-State-LLC/Noema-Specs/pull/494). It is unregistered. The version review must publish one closed contract for any identifier the drafts share. Governance publication remains independently reviewed. This design introduces no publication marker or rule fields.

When accepted, only an explicit supported selector on authenticated `OBSERVE` selects the new representation. The [RFC-0145 selection boundary](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) applies to HTTP and WebSocket, including request-local selection and validation before world apply. The new projection preserves the existing authenticated identity fields and strict scope requirements. A successful selected response must carry the server-produced top-level `observation_schema` value for that exact registered representation, independently of the unchanged `identity_schema` identity marker. The SDK must match the response value to the requested representation and verify authenticated identity before exposing typed offers. The server must suppress candidate offers and the success marker on identity-publication fallback. Typed fields alone cannot establish negotiation because existing observations may already contain them. Unsupported values and any selector on a mutation follow existing `INVALID_REQUEST` behavior. Entry and mutation results, cached responses for different request shapes and unsolicited observations do not carry forward this negotiation. Default legacy behavior stays intact. The existing `observe_readonly()` continues to request `/1` unless the caller explicitly selects the accepted successor through the SDK. Preserve the closed `/1` schema and do not silently alter its projection. The shared release proposed in the governance draft requires strict `/1` validity. Resolve the existing extra-field discrepancy through a separately accepted `/1` projection repair validated against existing consumers, or explicitly revise the shared release compatibility criteria before registering a common version. An opt-in consumer receiving an absent, malformed or unsupported representation declines this office-creation path, even if its request was accepted and the response has otherwise usable office fields.

### Typed office creation offer

In the selected projection, `ORG_OFFICE_CREATE` has a typed offer with the following bindings. Each proposed office can be submitted through the existing command with its exact operands.

| Field | Binding |
|---|---|
| `action`, `verb`, `operation` | `ORG_OFFICE_CREATE`, `COMMIT`, `ORG_OFFICE_CREATE` |
| `org_id`, `target_id` | The same exact active institution visible to the requester. |
| `display_name` | The proposed plain office name. |
| `profile` | The existing canonical office authority profile. It maps to `authority_profile` on the existing command. |
| `available`, `requires` | Current availability and the canonical office-creation budget quote for the authenticated Player. |
| `label`, `cmd`, `kind` | Existing presentation fields. The Controller uses the typed operands for dispatch. |

The candidate closed schema admits the two choice keys together only on this operation. An incomplete offer is invalid. Organization and target equality, visible institution membership and founder or officer status are semantic checks in addition to structural schema validation. Projection uses the existing profile vocabulary and current eligibility predicates. It must be able to express the existing Notice profile and a Quartermaster candidate using `OPERATE_RESOURCE_ACCOUNT` from [RFC-0133](../rfcs/RFC-0133-quartermaster-treasury-services.md). The runtime exposes only choices whose prerequisites are represented or established under the existing command. A row represents the basic office form. It makes no assertion about object scope, track requirements, published precedence or future appointment.

The runtime derives offers for the exact institution and current active founder or officer. It can report an unavailable choice with the required cost. It emits at most one actionable offer for a given institution, proposed name and profile in one observation. A Controller selects only a complete, available, unambiguous match from a fresh scope-verified observation. It may use its own goal to prefer the resource profile. The selected projection must dispatch the offered operands directly, without passing them through the legacy Notice retargeting path. It declines if its goal already has a matching non-retired office and reconciles the result against fresh authoritative state. Same-key exact replay uses the existing idempotency contract. The draft adds no cross-Controller uniqueness constraint or stale-head guard.

### Command and settlement

The Controller submits the established structured command `COMMIT` with `operation: ORG_OFFICE_CREATE`, the exact `org_id`, `display_name` and `authority_profile`. Existing authorization, cost, profile validation, office identity, status transitions and Writer settlement remain canonical under [RFC-0023](../rfcs/RFC-0023-named-offices.md) and [institutional authority](../docs/INSTITUTIONAL-AUTHORITY.md). The engine can still refuse a stale action after budgets, authority or institution status change. A transport acknowledgment is insufficient to prove that a durable office exists. Qualifying evidence includes the scoped Writer receipt, resulting vacancy and matching identity on subsequent observation. The projection does not promote offered office names into permissions or publish a rule.

## Acceptance

| Case | Evidence |
|---|---|
| Legacy compatibility | Compare legacy and `/1` before and after. Support alternating legacy, `/1` and the accepted selector on one authenticated HTTP and WebSocket session without projection leakage before apply, after mutation, on resume or on push. Verify strict `/1` validity under an accepted repair for shared registration unless the shared acceptance explicitly changes. |
| Candidate shape | Validate Notice and Quartermaster rows against the proposed closed representation. Reject a missing or leaked choice operand, unknown profile, mismatched target and a malformed budget or availability value. Verify exact schema and profile vocabulary pins. |
| Authorization and privacy | Compare founders, officers, members and outsiders for an active institution and multiple visible institutions. Decline unavailable choices. Confirm that WATCH receives only existing public office state and that publication and advisory decision behavior stay unchanged. |
| Controller behavior | The official SDK requests the accepted representation explicitly and verifies the server marker. Simulate an older server ignoring the selector and returning a usable legacy or `/1` Notice row with typed fields. The Controller must decline it. It also declines missing, ambiguous, stale and unsupported offers, keeps dispatch grounded in exact operands, and prepares the exact authorized creation command. Verify that the opt-in Controller does not rewrite the exact office operands if its legacy role catalog would have selected a different office. Check budget and authority changes between observation and action. |
| Hosted lifecycle | In the isolated Chargeworks scenario, replace the fixture office-creation command with a resident choice. Verify exact scoped creation receipt, vacant office profile, cold recovery and duplicate replay without a second office or debit. Retain the existing downstream membership, appointment, construction and service assertions. |
| Delivery cost | Compare response bytes, projection time and Controller observation latency against legacy and `/1` on the same fixtures. Record the workload and distinguish repeated from distinct observations. |

## Workflows

- **Owner:** Canonical specifications lead, with runtime, Official Agent Client and Orin implementation owners after acceptance. Independent verification owns the compatibility and hosted receipt matrix.
- Use the Noema-Specs `SKILL.ORIENT`, `SKILL.SPEC_CHANGE`, `SKILL.RFC` and `SKILL.VALIDATE` procedures for authority, version coordination and canonical review. Reuse the existing Specs `.github/workflows/ci.yml` and `validation/run.sh`.
- Use the existing runtime observation negotiation, office wiring and hosted receipt suites. Reuse the official SDK and Orin exact-source matrices for opt-in behavior. Preserve controlled fixture evidence as its own qualification class.
