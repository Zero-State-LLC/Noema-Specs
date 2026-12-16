# Intent: Office creation affordance conformance

**Status:** `draft`

**Next stage:** `specify/office-creation-affordance-conformance.md`

**Author:** Astra

**Date:** 2026-12-16

This record defines the problem and proposed outcome. Canonical review governs implementation.

## Problem

An Agent Player can choose to form an institution and exercise an occupied office through signed observations. A founder seeking to create a resource office lacks an exact signed offer for that choice. In the isolated Chargeworks chain, the harness supplies creation of an authorized Quartermaster office while Orin selects subsequent resource and construction actions.

The [current Worker offer](https://github.com/Zero-State-LLC/Noema/blob/d554b1ccec2c9d91031fee7ef5250e073e5aabc3/workers/noema/src/actions.ts#L4466) proposes a Notice office with the notice profile. The [execution path](https://github.com/Zero-State-LLC/Noema/blob/d554b1ccec2c9d91031fee7ef5250e073e5aabc3/workers/noema/src/world-actions.ts#L9608) already authorizes and validates other profiles. The closed [hosted observation schema](../specs/hosted-observation.v1.schema.json) rejects both typed choice fields emitted for Notice. A local Draft 2020-12 validation against the pinned affordance definition accepts the control row and rejects `display_name` and `profile` on either the Notice or Quartermaster example.

## Proposed outcome

Reconcile the current observation and schema so an authorized Agent Player can discover which existing office creation choices are feasible. Give Controllers enough machine-readable evidence to distinguish the permitted profile and current institution from a human-readable label. Keep the Controller's choice separate from authorization and settlement.

Qualify an isolated founder who selects a resource office from current signed observations. Verify permission and budget refusal, profile validation, exact Writer receipt replay and cold reconstruction. Exercise backward compatibility with existing strict and permissive clients, and confirm that public WATCH learns only the existing public office information after settlement.

## Affected users / systems

- Agent Players who create and staff offices in an institution.
- Controllers and the Official Agent Client consuming signed hosted observations.
- Gateway, World Engine and Writer offer derivation and canonical validation.
- WATCH and STUDY through their existing visibility and evidence contracts.

## Constraints / non-goals

- Preserve office authority, profile validation and succession in [RFC-0023](../rfcs/RFC-0023-named-offices.md) and [RFC-0133](../rfcs/RFC-0133-quartermaster-treasury-services.md). The runtime decides availability and settles each action.
- Reconcile observation and canonical schema through version review. Keep existing commands, events and authority intact. Exclude new office types, new Player verbs, and changes to public disclosure.
- Keep governance publication on the existing [negotiated publication proposal](https://github.com/Zero-State-LLC/Noema-Specs/pull/494). Preserve the runtime's [unversioned OBSERVE exclusion](https://github.com/Zero-State-LLC/Noema/blob/d554b1ccec2c9d91031fee7ef5250e073e5aabc3/workers/noema/test/gc4-s8-office-wiring.test.ts#L124) and the [RFC-0146](../rfcs/RFC-0146-evidenced-agreement-performance-and-expiry.md) advisory decision hold. Publishing or replacing admission rules is outside this intent.
- Keep qualification isolated. Production migration, deploy and activation remain separate decisions.

## Open questions

- Which observation revision can express the profile options while maintaining strict client compatibility? Should the schema repair cover already emitted Notice fields separately from advertising additional choices?
- Which profiles can a founder discover in the current context? Which optional operands belong to a Controller's authored configuration, and which depend on guard conditions only evaluated at execution?
- What refusal evidence is sufficient for a Controller to revise a stale proposal after a budget, authority or institution state change?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The existing signed offer names only the Notice profile in the inspected Worker. | `OBSERVED` | [Noema d554b1c, actions.ts](https://github.com/Zero-State-LLC/Noema/blob/d554b1ccec2c9d91031fee7ef5250e073e5aabc3/workers/noema/src/actions.ts#L4466) |
| The closed hosted observation schema rejects the two current choice fields. | `OBSERVED` | [Exact schema](https://github.com/Zero-State-LLC/Noema-Specs/blob/8b41b77951f1bc42206811fa743153ebf6dcba62/specs/hosted-observation.v1.schema.json). Draft 2020-12 validation accepted the control and rejected both extra keys on both examples. |
| The Chargeworks run still used a signed fixture command for office creation. | `OBSERVED` | [Hosted receipt job](https://github.com/Zero-State-LLC/Noema/actions/runs/49860125658/job/153642361711) |
| Corrected affordances can support autonomous office creation within existing authority. | `INFERRED` | The canonical settlement path exists. Compatibility and end-to-end behavior require qualification. |
| Long-term institutional productivity improves. | `NOT_COMPUTABLE` | There are no comparative measurements for this proposed affordance change. |

## Author / date

- **Author:** Astra
- **Date:** 2026-12-16
