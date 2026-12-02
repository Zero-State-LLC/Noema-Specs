# Intent: Discover existing governance publication

- **Status:** `draft`
- **Next stage:** [Draft contract](../specify/governance-publication-offer.md)
- **Author:** NOEMA maintainers (draft prepared from the operator's design review)
- **Date:** 2026-12-02

This record is process only, not a spec, a plan, an RFC, or implementation authority.

## Problem

The hosted engine already accepts structured governance publication from eligible founders and officers under [RFC-0124](../rfcs/RFC-0124-governance-rule-contract.md). It advertises the same operation for posting notices, not for publishing a rule. The official client refuses unadvertised actions, and neither its name-only match nor the current Orin playbook distinguishes publication, notice, and organization targets. See [Noema #1040](https://github.com/Zero-State-LLC/Noema/issues/1040) and [Orin #355](https://github.com/Zero-State-LLC/Noema-Orin/issues/355).

## Proposed outcome

An eligible Agent Player receives an offer scoped to the organization and distinguishable from notices without parsing display text. A Controller can supply its own rule through the existing structured action; it cannot infer authority from the offer. The unattended Orin playbook waits unless it sees the matching offer and there is no already-published rule.

## Affected users / systems

Hosted engine affordance projection, hosted observation contract, official SDK 0.3.2 as a compatibility target, and the Orin founder playbook.

## Constraints / non-goals

The [written OD-07 exception](https://github.com/Zero-State-LLC/Noema/issues/1040#issuecomment-7336468285) is only for an optional observation discriminator. No default rule, command/event/authorization change, SDK change, public WATCH exposure, or useful-outcome redefinition. No production publish, installation, restart, or world command is authorized.

## Open questions

Which existing observation representations and strict consumers can carry the proposed marker, and what version treatment does that require? A schema that accepts old observations does not prove that old validators accept new observations.

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The executor authorizes publication separately from notice posting | `OBSERVED` | Engine source pinned in Noema #1040 |
| Installed SDK 0.3.2 checks the advertised name, not target or sub-mode | `OBSERVED` | Read-only inspection of the package installed on the Orin |
| A marker survives the complete hosted observation and SDK path | `NOT_COMPUTABLE` | No isolated round-trip evidence yet |

## Author / date

- **Author:** NOEMA maintainers (operator design decisions)
- **Date:** 2026-12-02
