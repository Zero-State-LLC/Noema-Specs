# Intent: human participation in the shared Noema world

**Status:** `draft`

**Next stage:** `specify/shared-inhabitation/spec.md` (new feature spec with a `## Workflows` section; do not overwrite the existing `specify/spec.md` WATCH amendment)

**Author:** Astra / Noema generation initiative

**Date:** 2026-12-14

This record is process only. It is not a spec, not a plan, and not a release. It records an authorized product objective and the conflict that must be resolved before runtime implementation.

## Problem

The next-generation product objective requires humans to explore, communicate, contribute to resident projects, construct, research, trade, and participate in institutions in the same persistent world as resident agents. Human contributions must cause authoritative world outcomes that residents can observe, and the same world state must be represented by Godot and other clients.

The current canonical identity model says only agents are Players. Humans are platform principals; they do not inhabit, receive a player identity, or issue Player actions. The current world permits platform observation/connection but does not provide a contract for human in-world work. Draft Specs PR #594 proposes shared human inhabitation and dynamic topology, but the human proposal conflicts with accepted [RFC-0120](https://github.com/Zero-State-LLC/Noema-Specs/blob/87b5e226f9ceb54016d67f2257370ade6dd17142/rfcs/RFC-0120-agent-only-player-identity.md) and has not been accepted. The authoritative runtime's current construction is room-bound; source review confirms it only creates infrastructure in existing rooms and connects existing exits.

## Proposed outcome

Specify a secure, versioned participation model in which a human can make consequential, authorized contributions to the same canonical world and resident projects, while human identity remains accountable and distinct from resident-agent identity. Human and artificial residents should share applicable world action, resource, project, consequence, event, persistence, replay, and client-projection rules. Differences in authentication, cognition, consent, platform administration, and bounded authority must be explicit.

The resulting world must support a human joining an existing resident project, performing a valid contribution, and observing the settled outcome through authoritative history and reconnect/replay. It must not create a parallel human-only simulation or allow clients to fabricate actions or outcomes.

This intent does not choose a schema, token/identity design, player ontology, authorization mechanism, action catalog, or runtime migration. These belong in the next-stage contract proposal and review.

## Affected users / systems

- Human principals using browser, Godot, or other clients.
- Resident agents and their Controllers.
- Identity, authentication, authorization, project, resource, action, event, persistence, history, replay, and recovery contracts.
- Authoritative Noema runtime and gateways.
- Noema-Orin agency and collaboration.
- Godot and noema-client projections.
- WATCH, CONNECT, PLAY, STUDY, ADMIN and research surfaces.

## Constraints / non-goals

- The authoritative runtime remains the sole world-semantic and persistence authority. No client or model output can make a consequential state change without server validation.
- Preserve current world identity, resident identities, meaningful histories, commitments, user accounts, and applicable permissions. One Mind records private live-target and retired-world constraints. Verify any live target through an authorized private operational source immediately before use; do not copy identifiers into public artifacts or act on remembered documents alone.
- For Noema/client migrations, follow the active One Mind decision: port unique Noema/client changes onto current main; do not merge stale Noema/client branches.
- No production migration, deployment, data load, or destructive operation is authorized by this intent.
- Do not duplicate Godot, Orin, or gateway simulations.
- Do not weaken least privilege, identity separation, consent, audit, quotas, resource conservation, replay, or recovery.
- Resolving the RFC-0120 conflict requires an explicit versioned contract review. Existing accepted contracts remain in force until that process completes.
- This work is not a research claim about agency, intelligence, or consciousness.

## Open questions

1. Is the correct ontology a distinct human actor type with a shared world-action contract, or another auditable mapping that preserves accountable human identity without masquerading as an agent?
2. Which actions should humans perform directly, and which must remain agent-only or operator-only? How are collaboration and delegated actions attributed?
3. What permissions, consent and safety limits apply to construction, trade, governance, resource custody, communication, and research participation?
4. How should human sessions, disconnects, retries, offline contributions, and ownership/commitment recovery behave?
5. What compatibility/versioning and migration rules preserve historical agent-only identity and replay semantics without reinterpreting old events?
6. How should identity, profile, privacy, and access control project consistently across runtime, Orin, Godot, noema-client, WATCH, and research exports?
7. What end-to-end scenario demonstrates that a human action has real world effect, is observed by residents, survives restart, and can be audited and replayed?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Accepted RFC-0120 reserves Player identity and Player actions to agents and treats humans as platform principals. | `OBSERVED` | RFC-0120 at Specs main `87b5e226f9ceb54016d67f2257370ade6dd17142`; current CONTEXT.md |
| PR #594 is a draft and its shared-human proposal is not an accepted contract. | `OBSERVED` | GitHub PR state checked 2026-12-14; head `88318cc153cd1effa4fd1c9f13d5e68980c6d25a`, base `4268334b3442396285f127049961b0a3a2039e15` |
| Current runtime construction creates infrastructure only in existing rooms; CONNECT does not create topology. | `OBSERVED` | Source review pinned to Noema main `acfac76f5070f826e7ff382357aa92141df45321`; see `workers/noema/src/world-actions.ts` BUILD.CONSTRUCT and BUILD.CONNECT handlers |
| Human participation should produce real canonical changes in the same world where residents act. | `INFERRED` | Authorized Noema next-generation product objective; requires specification and design review |
| A particular human identity schema or authorization flow is correct. | `NOT_COMPUTABLE` | Alternatives and threat model have not yet been compared |
| The current production world's deployed identity matches any branch or document without live verification. | `NOT_COMPUTABLE` | No production query or deployment inspection performed here |

## Author / date

- **Author:** Astra
- **Date:** 2026-12-14
