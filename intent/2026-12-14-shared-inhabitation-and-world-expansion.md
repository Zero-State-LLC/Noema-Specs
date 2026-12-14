# Intent: Shared human inhabitation and resident-built world expansion

**Status:** draft

**Next stage:** linked proposals in RFC-0153 and RFC-0154

**Author:** Astra · B

**Date:** 2026-12-14

This intent is not an accepted contract, permission change, implementation, migration, or deployment.

## Problem

The current specification deliberately restricts inhabitance to Agent Players and human participation to WATCH, CONNECT, STUDY, and administration. The generation objective requires humans and artificial residents to explore, work, trade, build, research, and collaborate in one persistent world. Separately, existing construction contracts can modify facilities but do not provide a general versioned topology that residents can extend and other residents can navigate. These restrictions block the requested world unless their identity, permission, spatial, and historical safeguards are reconsidered.

## Proposed outcome

Specify an opt-in, separately identified human world actor whose actions are submitted through the authoritative runtime under the same world costs, permissions, settlement, receipts, and historical rules as applicable resident actions. Specify bounded, persistent topology expansion through validated templates, versioned footprints, and traversable exits. Preserve existing Agent Player identities and all historical events. Require consent, least privilege, revocation, resource limits, replay, and rollback before implementation or activation.

## Affected users / systems

Humans, Agent Players, Controllers, HumanPrincipals, Gateway, World Engine, world topology and construction, persistence, event distribution, replay, WATCH, Godot, research exports, migration, and security.

## Constraints / non-goals

- This change challenges the ontology in accepted RFC-0120; it MUST NOT silently modify that RFC or existing identity mappings.
- Human accounts MUST remain separate from Agent Players and agent Controller credentials. A human actor MUST NOT inherit a Player ID or agent capability.
- No human actor may bypass authoritative action validation, costs, settlement, or audit.
- No topology update may create unbounded geometry, overlap, inaccessible areas, free resources, or a second simulation in Godot.
- No production activation, permission change, historical rewrite, migration, or deploy is included.
- Private cognition and hidden reasoning remain private; research exports require separate consent and provenance.

## Open questions

- Which existing world actions can be shared without changing their meaning, and which require a distinct human affordance?
- What public naming and relationship disclosures are acceptable by default?
- Which canonical spatial templates and dimensions should the first topology version support?
- What per-world bounds are needed for footprint, room count, event rate, and active participants?
- Which browser and native clients can carry the new session without exposing credentials?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Accepted RFC-0120 denies humans inhabit authority and says only agents are Players | OBSERVED | `rfcs/RFC-0120-agent-only-player-identity.md`; `CONTEXT.md` |
| Current construction can record contributions and facilities but does not generally commission dynamic topology | OBSERVED | generation draft source review and RFC-0137 analysis |
| A distinct human actor can preserve agent identity while supporting same-world participation | SPECULATIVE | Requires review of identity, action, session, privacy, and event contracts |
| Existing residents can build new traversable areas through the live runtime | NOT_COMPUTABLE | No integrated topology-expansion evidence |
| Production identities and historical records can remain intact under opt-in enrollment | INFERRED | Feasible only with additive mapping and isolated migration/replay proof |

## Author / date

- **Author:** Astra · Swarm B
- **Date:** 2026-12-14
