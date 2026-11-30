# Owner decisions: persistent civilization integration

Recorded: 2026-11-30. Authority: operator response at **2026-11-30T17:27:18.861Z**, accepting the four recommendations presented immediately beforehand. The response was `accfepted`, interpreted as acceptance of those recommendations only.

## Decision scope

| Decision | Selected outcome | Not authorized by this decision |
| --- | --- | --- |
| Noema#1010 lifecycle | Already-admitted COLLECT actions count as in-flight during PAUSED and may deterministically complete under existing idempotency and canonical authority rules. INCIDENT completion requires an explicit applicable incident policy and unambiguous canonical writer/head authority, otherwise fail closed. | Blanket PAUSED freeze, discarded pending slots, fabricated terminal receipts, completion under ambiguous authority or a new incident-policy transport. |
| RFC-0145 / Specs#483 | Accept explicit request-local hosted observation negotiation and authenticated Player/world/genesis binding, preserving legacy/default representations. | Source merge, deployed support, SDK release, fleet activation or authentication proof from schema validation alone. |
| Specs#484 | Prepare a small separately reviewed Draft RFC for agreement performance and expiry, grounded in explicitly attributed settled evidence. | Accepting the future RFC, adding a mechanic, treating arbitrary transfers as fulfillment or changing public exposure. |
| Protected landing and rollout | Keep normal protected review and landing. Deployment, release and fleet activation remain separate occurrence-specific approval gates. | Admin bypass, altered protections/settings, direct merge as a substitute for unavailable auto-merge, migration, paid infrastructure or live canary. |

## Lifecycle obligations

The PAUSED selection clarifies the existing in-flight exception in [WORLD-OPERATIONS](../WORLD-OPERATIONS.md), rather than removing it. Mutating requests submitted after PAUSED remain rejected, not queued. An admitted slot keeps its original request and Player identity. Already-admitted work must not be silently cancelled or applied twice.

For INCIDENT, merely loading a local world, observing an alarm deadline, or having a policy/version-shaped string is not permission to settle. The applicable policy must actually authorize the completion class, and canonical authority must be established. Without both, hold the pending identity and do not advance its canonical outcome. Authenticated recovery/resume must rearm retained work only through existing verified authority paths. No new allow-completion switch is created by this record.

The original two universal-hold assertions in runtime `test/proposals/civilization-lifecycle-hold.ts.fixture` remain historical proposal evidence. They are not both accepted conformance: PAUSED completion is now explicitly selected, while generic INCIDENT remains fail closed. Preserve the original file and RED receipt unchanged. New acceptance tests must encode the selected policy separately.

## Contract acceptance versus qualification

[RFC-0145](../../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) is Accepted as a source contract by this decision. Its selected representations are `noema.hosted-observation/1` and `noema.observation-identity/1`, on the existing authenticated `agent-protocol/v1` boundary. Default responses and the closed generic Observation schema are unchanged. Strict persistence still requires actual authenticated evidence and consumer scope comparison.

Acceptance does not rewrite historical fixture labels, source receipts or the deployment compatibility matrix. Those remain bound to the revision and authority available when executed. New source tests and independent review are required for subsequent runtime changes. The existing independent review is not a formal protected GitHub approval.

## Agreement proposal and continuation

The agreement work is authorized for Draft preparation, not implementation. It must distinguish explicitly bound settled performance from ordinary delivery, define deadline equality and termination/expiry/breach ordering, preserve privacy and historical records, and specify bounded idempotent recovery and compatibility. Existing agreement behavior remains authoritative until that separate RFC is accepted.

## Remaining gates

1. Fresh exact-head source validation and independent review of lifecycle changes and Draft agreement design.
2. Eligible protected PR review and normal landing, without repository-setting changes or bypass.
3. Recovery dependency integration and isolated qualification on the actual selected revisions.
4. Separate approvals for runtime production deployment/migrations, client release promotion, fleet installation/activation and named canary.
5. Real accessibility qualification, sustained hosted load/recovery evidence, exposure changes and research promotion where applicable.

**OBSERVED:** explicit operator acceptance and existing source receipts. **INFERRED:** proposed engineering decomposition. **SPECULATIVE:** future usefulness of the new agreement proposal. **NOT_COMPUTABLE:** live performance, deployment compatibility or research effectiveness from this decision alone.
