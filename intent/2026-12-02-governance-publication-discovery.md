# Intent: Discover existing governance publication

- **Status:** `draft`
- **Next stage:** [Draft contract](../specify/governance-publication-offer.md) · [Compatibility research](../docs/research/governance-publication-negotiation-20261202.md)
- **Author:** NOEMA maintainers (draft prepared from the operator's design review)
- **Date:** 2026-12-02

This record is process only, not a spec, a plan, an RFC, or implementation authority.

## Problem

The hosted engine already accepts structured governance publication from eligible founders and officers under [RFC-0124](../rfcs/RFC-0124-governance-rule-contract.md). It advertises the same operation (`ORG_OFFICE_ACT`) for posting notices, not for publishing a rule. The official client refuses unadvertised actions, and neither its name-only match nor the current Orin playbook distinguishes publication, notice, and organization targets. At the same time, canonical [hosted-observation.v1.schema.json](../specs/hosted-observation.v1.schema.json) closes `$defs/affordance` with `additionalProperties: false`, so emitting an unnegotiated `governance_publication` property breaks strict v1 consumers. See [Noema #1040](https://github.com/Zero-State-LLC/Noema/issues/1040), [Noema #1044](https://github.com/Zero-State-LLC/Noema/issues/1044), [Orin #355](https://github.com/Zero-State-LLC/Noema-Orin/issues/355), and [Orin #362](https://github.com/Zero-State-LLC/Noema-Orin/issues/362).

## Proposed outcome

An eligible Agent Player opting into a distinct request-local negotiated observation representation (candidate `noema.hosted-observation/2`) receives a publication offer scoped to the target organization (`org_id == target_id`, `cmd == ""`, `governance_publication: true`) and distinguishable from notices without parsing display text, while legacy default and `noema.hosted-observation/1` observers continue receiving strictly v1-valid affordance rows. A Controller supplies its own rule through the existing structured `ORG_OFFICE_ACT` action and cannot infer authority from the offer. The unattended Orin playbook fails closed and waits unless it observes a matching negotiated offer and no already-published rule.

## Affected users / systems

Hosted engine affordance projection and `OBSERVE` negotiation, hosted observation contract (`v1` preserved unchanged; candidate `/2` pending acceptance), official SDK (`Zero-State-LLC/noema-client` 0.3.2 installed / 0.3.3 released as compatibility targets; explicit opt-in session option pending acceptance), and the Orin founder/officer playbook.

## Constraints / non-goals

- **`OD-07` Hard Semantic Freeze compliance ([OWNER-DECISIONS-2026-12-01.md](../docs/integration/OWNER-DECISIONS-2026-12-01.md)):** `event-catalog/0.2` remains closed at 32 event types; zero new canonical Player verbs, industries, or authorization rules.
- **Scope of existing exception:** The [written OD-07 exception](https://github.com/Zero-State-LLC/Noema/issues/1040#issuecomment-7336468285) covers only an optional observation discriminator. Expanding it to register candidate `noema.hosted-observation/2` and an explicit opt-in SDK session option requires explicit owner acceptance (`Draft -> Accepted`).
- **Active holds while `draft`:** Canonical [hosted-observation.v1.schema.json](../specs/hosted-observation.v1.schema.json) MUST NOT be mutated, [Noema #1044](https://github.com/Zero-State-LLC/Noema/issues/1044) v1 preservation remains authoritative, and [Orin #362](https://github.com/Zero-State-LLC/Noema-Orin/issues/362) pause remains active until explicit owner acceptance unlocks Slice `N02`.
- **Non-goals:** No default rule text, command/event/authorization change, public WATCH exposure, useful-outcome redefinition, or live deploy/PyPI/Orin rollout authorization.

## Open questions

Compatibility research ([governance-publication-negotiation-20261202.md](../docs/research/governance-publication-negotiation-20261202.md)) established that `noema.hosted-observation/1` is closed (`additionalProperties: false`) and neither SDK 0.3.2 nor 0.3.3 negotiates observation schemas on `play()`/`Runner`. Remaining owner decision: whether to accept (`Draft -> Accepted`) the distinct request-local candidate selector (`noema.hosted-observation/2`) plus an explicit opt-in SDK session option to unlock `N02`, or defer `Noema #1040` with zero wire change.

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The executor authorizes publication separately from notice posting | `OBSERVED` | Engine source pinned in Noema #1040 |
| Canonical `hosted-observation.v1.schema.json` closes `$defs/affordance` (`additionalProperties: false`) and rejects unnegotiated `governance_publication` | `OBSERVED` | [hosted-observation.v1.schema.json](../specs/hosted-observation.v1.schema.json) and [test_hosted_observation_v1_compat.py](../validation/test_hosted_observation_v1_compat.py) |
| Installed SDK 0.3.2 and released SDK 0.3.3 check the advertised action name only and send unnegotiated `OBSERVE` in `play()` / `Runner` refresh | `OBSERVED` | Read-only inspection of installed 0.3.2 and released `v0.3.3` cited in [compatibility research](../docs/research/governance-publication-negotiation-20261202.md) |
| A negotiated `/2` marker survives the complete hosted observation, opted-in SDK, and Orin settlement path | `NOT_COMPUTABLE` | No isolated `/2` round-trip evidence yet (blocked on owner acceptance of `Draft -> Accepted`) |

## Author / date

- **Author:** NOEMA maintainers (operator design decisions)
- **Date:** 2026-12-02
