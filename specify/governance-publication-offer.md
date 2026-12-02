# Draft RFC-0124 amendment: Governance publication offer

**Status:** Draft for contract and version review. Does not amend the accepted RFC or the canonical schema until adopted.

**Intent:** [Governance publication discovery](../intent/2026-12-02-governance-publication-discovery.md) · **Tracking:** [Noema #1040](https://github.com/Zero-State-LLC/Noema/issues/1040)

## Proposed wire contract

A publication affordance uses the existing `action: ORG_OFFICE_ACT`, `verb: COMMIT`, and `operation: ORG_OFFICE_ACT`. An optional, literal-true `governance_publication` field distinguishes the offer on a representation that supports it. `org_id` and `target_id` MUST both name the same organization. `cmd` MUST be the empty string; the affordance supplies no default rule. Absence of the marker is not a publication offer. It is not a command argument. No WATCH representation gains the marker.

The engine derives the offer for an active organization using the existing publication authorization and reflects the existing compute cost in `available` and `requires`. It does not replace the command's checks. Notice offers remain unchanged. Advisory `rule_decision` remains excluded under [RFC-0146](../rfcs/RFC-0146-evidenced-agreement-performance-and-expiry.md). See [RFC-0124](../rfcs/RFC-0124-governance-rule-contract.md) for rule semantics and authority.

## Version review before acceptance

The current [hosted v1 schema](../specs/hosted-observation.v1.schema.json) closes its affordance object. It rejects the proposed property. Optionality preserves old payloads under a widened consumer but does **not** preserve a strict v1 consumer under a widened producer. [Versioning](../docs/VERSIONING.md#compatibility) requires checking both negotiation and closed schemas. Preserve strict v1 until review establishes the compatible representation or approves a versioned alternative. Do not encode the marker in display text, overload `phase`, or silently emit it on all hosted responses.

To resolve the version decision, inventory the default and negotiated HTTP and WebSocket response paths, including the actual unmodified SDK 0.3.2 session runner. Prove the marker can reach Orin through that SDK while strict legacy flows remain compatible. If no such path exists under the approved observation-only scope, return to the owner with the incompatibility; do not add a command selector, SDK change, or broader exception by inference. This draft registers no version or negotiation value and does not edit either canonical observation schema.

## Workflows

1. **Eligible publication:** a founder or officer without a notice office sees an available publication offer for their home organization. Orin constructs its explicit rule, the pinned SDK validates and sends it, and the isolated engine returns a canonical settled receipt and the resulting published rule. Exercise founder and officer as separate cases.
2. **Decline safely:** notice-only, other-organization, unavailable, insufficient-compute, or already-published cases produce no Orin publication proposal. Ordinary notice office holders retain notice posting but not publication authority. Independently verify the existing executor denies unauthorized publication.
3. **Mixed versions:** strict Orin with an old engine waits on the missing marker. Qualify the legacy Controller with the new engine in isolation to expose any mistaken offer match; do not use that pairing in production. Strict consumers of the previous representation continue to receive compatible observations. Test the complete observation path rather than only validating the offer fragment.
4. **Live work is separate:** if approved, install strict Orin first and publish the engine change second. An engine rollback removes the offer and leaves strict Orin waiting. No live world publication is required for source acceptance.

The [written OD-07 exception](https://github.com/Zero-State-LLC/Noema/issues/1040#issuecomment-7336468285) applies only to the optional observation discriminator. It grants no new Player action, event, authority, SDK behavior, or rollout approval.
