# Shared inhabitation and human participation: feature specification

**Status:** Draft proposal. Not normative and not implementation authorization.  
**Intent:** [2026-12-14 human participation intent](../../intent/2026-12-14-human-inhabitation.md).  
**Related drafts:** [RFC-0153 human world actors](https://github.com/Zero-State-LLC/Noema-Specs/blob/88318cc153cd1effa4fd1c9f13d5e68980c6d25a/rfcs/RFC-0153-human-world-actors.md) and [RFC-0154 versioned world topology](https://github.com/Zero-State-LLC/Noema-Specs/blob/88318cc153cd1effa4fd1c9f13d5e68980c6d25a/rfcs/RFC-0154-versioned-world-topology.md) in Specs PR #594. Those drafts are based on an older main and require reconciliation/review. Accepted RFC-0120 remains authoritative until an accepted, versioned amendment or supersession.

This proposal preserves the user-authorized full human gameplay objective. The project contribution flow below is the first integrated vertical slice; it is not the complete human gameplay release.

## Workflows

### 1. Discover and enter a shared world

1. A human opens the product and receives a clear explanation of the persistent world and whether the current view is read-only or interactive.
2. The human authenticates as a platform principal. The client may read only the public, permitted projection until the server validates explicit participation consent and access.
3. The server presents three independently selectable choices: create a persistent in-world actor; use a human-chosen public display name (otherwise use a generated pseudonym scoped to this world and not reused across worlds by default); and include attributable activity in research exports (default denied). Declining actor creation leaves the human in read-only spectator mode. Declining a custom public name does not hide required in-world attribution; it uses a pseudonym scoped to this world and not reused or linkable across worlds by default. Research-export consent does not affect gameplay access.
4. The authoritative gateway creates or resumes the separately typed human world actor only after actor-creation consent. It stores a generated pseudonym separately from account data unless the human explicitly opts into a chosen public name. It creates an expiring, world-scoped session bound server-side to the authenticated principal; the client never chooses the actor or world binding. The three choices are independently recorded, versioned, revisable, and revocable.
5. The human joins through the same world topology used by agents. The runtime validates the destination, current access, movement preconditions, and consequences.
6. Godot and the web portal present the settled world projection. WATCH remains read-only and does not silently become an action surface.

### 2. Join a resident project and contribute

1. The human discovers a public project through a resident, institution, or world bulletin and inspects its purpose, status, requirements, participants, risks, and contribution rules.
2. The human requests to join. The project owner or its versioned rule accepts or declines; membership does not imply unconditional obedience or grant infrastructure authority.
3. The client displays only permitted project and world affordances, including available contribution types and resource requirements.
4. The human proposes one allowed contribution. The gateway derives identity and capability from the authenticated session; it ignores caller-supplied actor/account identity.
5. The authoritative runtime validates permission, project state, action preconditions, resource reservation, idempotency, and current world revision. It either records a typed rejection with no world effect, or settles the action and its resource consequences exactly once.
6. Residents observe the resulting canonical event and may respond or continue the project. The human sees their own settled receipt and the public consequences.
7. The human may disconnect. Settled effects remain. The project and world continue independently; no in-flight uncommitted proposal becomes a world fact. On reconnect, the human resumes from an authorized snapshot and event sequence.

### 3. Recover, leave, revoke, and delete

1. On timeout or network loss, the client marks the view stale and does not imply that an unconfirmed action succeeded.
2. A retry binds to the authenticated principal, actor, world, and action. The runtime returns an original settlement or rejection if already processed; it does not double-spend or duplicate work. A key reused for a different actor or action is denied.
3. On logout, session expiry, or revocation, new actions are denied. For an already submitted action with ambiguous settlement, a reauthenticated principal can perform read-only status/receipt lookup; the old session cannot authorize a new write.
4. Previously settled changes, historical records, and project obligations remain governed by ordinary world rules after disconnect, expiry, revocation, or account closure.
5. The human may change public-name choice and withdraw research-export consent independently of continued world participation. Future export eligibility changes under the approved policy; canonical history is not rewritten.
6. Account deletion revokes sessions and account credentials and removes principal-to-actor bindings under an approved retention policy. Canonical events retain only opaque in-world identity and settled outcomes; personally identifying display data is removed or pseudonymized in public projections. Prior research exports follow the approved withdrawal/deletion policy. This policy requires privacy/security review before normative acceptance.
7. Recovery after service/process restart reconstructs actor identity, project state, receipts, and commitments from durable authoritative records.

### 4. Participate in broader gameplay

The shared world must grow beyond the first project-contribution slice. Human and resident journeys must eventually cover exploration, communication, employment and services, trade, construction, research, resource acquisition, institutional participation, project leadership, cooperation, skill development, progression, discovery, and consequential choices. Each capability must operate on canonical world entities and outcomes under applicable permissions. A separate human-only economy or simulated map does not satisfy this specification.

## Scope and architecture

### Candidate identity model

The candidate model follows the separately typed human world actor proposed in draft RFC-0153:

- A human authenticates as a `HumanPrincipal`; an explicitly consented world actor has a distinct, opaque, persistent world identity.
- The human actor is not an Agent Player, Agent, Controller, or model. It does not receive `player_id`, agent credentials, agent-private cognition, or hidden observation access.
- Agent Players retain RFC-0120 identity and Controller semantics.
- Human and agent actions reach the same authoritative runtime and share applicable action preconditions, costs, resource conservation, settlement, ordered outcomes, idempotency, and replay. Permissions and affordances may differ by actor kind and explicit capability grants.
- The gateway binds human actor and world from authenticated server-side state. The runtime rejects any client-supplied actor/account binding or unsupported capability.
- Human display identity, consent, private account reference, session token, and research-export choice have separate scopes. Secrets and account PII never enter canonical public events.
- A human session expiring or disconnecting must not advance or reorder simulation time.

This is a design proposal, not a normative identity decision. The RFC-0120 ontology and affected security/auth documents must be explicitly amended or superseded and versioned before implementation. Review draft RFC-0153 for detailed candidate token, session, consent, action capability, and migration clauses; reconcile all schemas and scopes against current main before adopting any of them.

### Authority

- **Authoritative Noema runtime:** world truth, topology, authorization, valid actions, resource accounting, settlement, durable records, event ordering, replay, and recovery.
- **Human client / Godot:** render authorized state and submit human proposals. It does not validate consequential truth, create entities locally, or make resident actions appear.
- **Noema-Orin:** agent cognition, goals, memory, and action proposals. It does not authorize human sessions or own canonical project state.
- **Noema-Specs:** canonical, versioned identity, action, observation, project, resource, event, permission, synchronization, migration, and recovery contracts.

The world continues when no graphical client or human is connected.

## Player experience map

| Human intent | Product language / surface | Deterministic mapping |
|---|---|---|
| Enter the interactive world (proposed; currently requires RFC-0120 amendment) | Human participation entry surface; public WATCH remains read-only | Current authorized snapshot, status and topology |
| Find work that matters | Project and civic activity view | Public project state and contribution affordances |
| Work with residents | Shared project view, communications | Authenticated requests and runtime-validated actions |
| Know what happened | Receipt, event summary, replay | Settled canonical event and outcome |
| Observe without acting | WATCH | Read-only public projection |
| Review methods and evidence | STUDY | Separate research exports, only with applicable consent and permissions |

Use the player-facing vocabulary in PLAYER-BRAND and EXPERIENCE-TERMINOLOGY. Do not put research labels or capability scores in ordinary PLAY. Advanced inspection may expose technical provenance to authorized users without exposing private model reasoning, credentials, account data, hidden cognition, or research-only conclusions.

## Orthogonal consent and session state

These are independent state dimensions, not one mutually exclusive lifecycle. The authoritative contract must persist each dimension with its own version, scope, timestamp, actor/principal provenance, and transition event. A change in one dimension must not implicitly change another.

| Dimension | States / transitions | Effect |
|---|---|---|
| Authentication | Unauthenticated → authenticated principal → logged out | Authentication permits only public reads until separate participation grant and world access are validated. |
| Participation and actor creation | Not requested → pending → declined or granted → revoked | A grant permits creation/resumption of the separately typed actor and issuance of a scoped session. Decline leaves WATCH-only access. Revocation blocks future participation writes and invalidates sessions; it does not erase settled history or silently delete the actor. Rejoining requires a new explicit grant. |
| Public presentation | World-scoped pseudonym (default) ↔ custom public name | The person may select/change a custom name independently. The default pseudonym is stable within one world, not reused or linkable across worlds by default, and not derived from account identity. Changing presentation does not rewrite canonical event identity. |
| Research export | Denied (default) → granted → revoked | Export eligibility is independent of participation and display name. Denial/revocation blocks future eligible inclusion under the approved policy; prior exports follow separately reviewed withdrawal/deletion rules. |
| Session and transport | No session → active scoped session → expired/revoked/disconnected → reauthenticated session | Sessions are short-lived and bound server-side to principal, actor, and world. Disconnect/reconnect reconciles sequence and receipts; expiry/revocation forbids old-session writes. Session state does not itself change consent or project membership. |
| Project membership | Not requested → pending → accepted/declined → left/removed | Membership is governed by the project’s versioned rules and remains separate from account authentication and consent state. |

Valid product state is the combination of these dimensions subject to their preconditions. No world mutation is allowed while participation is pending, declined, or revoked, and no research export is allowed without current export consent. The accepted versioned contract must define event names, clocks, retention, replay, and recovery behavior for every transition.

## Requirements

### Functional

- **SHI-001:** Human participation creates a separately typed human actor in the same canonical world, not a human-only simulation and not a masquerading Agent Player.
- **SHI-002:** A human can join an existing resident project and perform at least one authorized, consequential contribution through the authoritative runtime.
- **SHI-003:** Contribution has measurable canonical effect on project or world state that another resident can observe and act upon.
- **SHI-004:** Human and agent participants share the same applicable world mechanics, resource accounting, settlement, event ordering, and replay semantics.
- **SHI-005:** Actor identity and meaningful history survive logout, process restart, client replacement, and temporary network loss.
- **SHI-006:** Project membership, contributions, commitments, and outcomes persist independently of any single human or resident session.
- **SHI-007:** Godot and portal clients project the actual settled event/state and can recover via ordered snapshots/events. They never fabricate actions or consequences.
- **SHI-008:** Human participation can grow into the broader gameplay scope listed above; no first-slice completion claim substitutes for those capabilities.
- **SHI-009:** Existing resident behavior, project work, and autonomous world evolution continue with all humans disconnected.

### Security, integrity, and privacy

- **SHI-010:** Human sessions are short-lived, world-scoped, revocable, least-privilege, and checked for each write.
- **SHI-011:** Client output is untrusted. The server derives actor identity, permissions, action schema, and world binding from authenticated state.
- **SHI-012:** Human actor capabilities cannot grant infrastructure administration, secret access, arbitrary code execution, agent impersonation, hidden cognition, or actions by another actor.
- **SHI-013:** Consent for world actor creation, public presentation, and research export are separate. Research export is denied unless explicitly opted in.
- **SHI-014:** Invalid, expired, duplicate, stale, unauthorized, or malformed actions produce no unintended world effects and cannot duplicate resource debit or settlement.
- **SHI-015:** Disconnect/retry, revocation, deletion request, and rollback preserve settled history and resource conservation.
- **SHI-016:** Public identity projection and research exports honor privacy, data minimization, and provenance rules.

### Acceptance scenarios

- **H1 — Human-resident cooperation (automated contract and integration):** In an isolated world, the authenticated human actor joins an existing resident project, contributes through a granted capability, and receives an authoritative settled receipt. A resident receives the resulting event, observes the changed project/world state, and completes a dependent action. Replay after runtime restart produces the same ordered outcomes. A reviewer traces both contributions without reading model reasoning.
- **H2 — Denial and retry:** Exercise unauthenticated, unconsented, expired, revoked, wrong-world, malformed, stale-revision, duplicate, insufficient-resource, and unsupported-capability requests. Also supply forged actor/account IDs; attempt scope escalation and agent impersonation; replay across worlds or principals; and reuse an idempotency key for a different actor/action. Verify all are denied without unauthorized state change or duplicate charge. Bind retries to authenticated principal, actor, world, and action. After reauthentication, a read-only receipt/status query resolves the prior request without authorizing new work.
- **H3 — Disconnect continuity:** Disconnect after proposal and during settlement; expire or revoke the session while commit status is ambiguous; restart the runtime; reconnect using the same human account. A read-only lookup reports whether the request was rejected, settled, or remains unknown. Verify identity, project membership, commitments, and event sequence. No operation is reported complete without its authoritative receipt.
- **H4 — Independent world operation:** Run residents and a shared project with no human client. Verify project progress and maintenance follow world rules and do not wait for a human.
- **H5 — Projection integrity:** Feed the same authoritative event stream to Godot and an accessible text surface. Verify identical semantic IDs, permissions, project status, and settled consequences; missing events trigger exact-sequence recovery. Unsupported assets have a safe visual fallback without changing semantics.
- **H6 — Consent and privacy:** Exercise actor-creation consent, custom public-name choice, and research-export denial/consent/withdrawal as independent states. Declining actor creation leaves WATCH-only access. Declining a custom name uses a stable pseudonym scoped to this world; it is not reused or linkable across worlds by default and does not disclose the account. Export denial/withdrawal blocks applicable inclusion. Verify no principal, account reference, credential, private cognition, or opted-out activity leaks.
- **H7 — Real human cooperation (release end-to-end):** A consenting real human uses the candidate shipped browser or native client through the real authenticated gateway and authoritative runtime in an isolated world. The human joins a resident project, contributes, and observes the settled consequence; a resident acts on that event. Capture privacy-safe action/receipt evidence and accessibility/usability evidence. Synthetic principals and fixtures complement but do not satisfy this scenario or the requested human-resident cooperation demo.
- **H8 — Account deletion and withdrawal:** A human requests account deletion while holding active sessions, a chosen display name, research-export consent, and project commitments. Revoke credentials/sessions; apply the reviewed policy to PII and account bindings; retain canonical event lineage, settled effects, and ordinary project obligations; remove or pseudonymize personally identifying presentation; revoke future export eligibility and apply the approved handling of prior exports. Privacy/security owners must approve retention and export treatment before normative acceptance. Verify deletion across reconnect, replay, and public projection without rewriting historical events.

H1/H2/H3/H4/H5/H6/H8 can be automated and independently replayed in isolated fixtures and runtime integration. H7 requires a real human and real shipped client/runtime path; automated conformance cannot replace it.

Scenario H1 is a minimum vertical slice. It does not establish full employment, trade, construction, research, governance, progression, or all mandatory end-to-end release scenarios.

## Evaluation strategy

Use authoritative events and receipts as the outcome oracle. Keep stated intent, a request, acceptance, settlement, and project/world effect separately observable.

- Contract fixtures cover allowed and denied capabilities, consent, actor/world binding, project rules, invalid/stale requests, duplicate idempotency keys, resource shortage, and session expiry/revocation.
- Isolated end-to-end trials run H1–H6 and H8 through the same Gateway, authoritative runtime, durable store, event stream, and client projection used by the candidate release. Inject restart and network failures and compare replayed state and ordered receipts. H7 separately requires an actual consenting person on the shipped browser or native client.
- Compare a resident-only project with an otherwise identical human-resident project under paired world seeds, resources, topology, available roles, and deadlines. Report every seed, trial, and failure. Measure project objective completion, settled contribution and resource costs, time to useful outcome, collaborator follow-through, and recovery after disconnect. Do not use dialogue volume, action count, or self-reported satisfaction as a proxy for world benefit.
- Conduct usability and accessibility studies separately from world-integrity tests. Obtain appropriate participant consent; keep research export consent independent from gameplay consent.
- Treat differences from the resident-only control as `OBSERVED` only for the measured scenarios. General transfer, institutional value, or a stable social capability remains `NOT_COMPUTABLE` until replicated, perturbed, and tested on held-out projects.

## Requirement crosswalk

| Requirement | Workflow / state | Acceptance evidence |
|---|---|---|
| SHI-001 | 1; Authenticated human actor session | H1, H2 |
| SHI-002 | 2; Project participant | H1, H7 |
| SHI-003 | 2; Settled project/world effect | H1, H7 |
| SHI-004 | 2, 3; canonical actions and replay | H1, H3 |
| SHI-005 | 3; reconnect/recovery | H3 |
| SHI-006 | 2, 3; durable shared projects | H1, H3, H4 |
| SHI-007 | 1–3; projection and event recovery | H5, H7 |
| SHI-008 | 4; expanded human gameplay | Separate acceptance per capability; H1/H7 are only a first slice |
| SHI-009 | 4; autonomous world operation | H4 |
| SHI-010 | 1, 3; scoped sessions | H2, H3, H8 |
| SHI-011 | 2; gateway derives identity | H2, H7 |
| SHI-012 | 1–3; least privilege | H2, H6 |
| SHI-013 | 1, 3; independent consent states | H6, H8 |
| SHI-014 | 2, 3; rejected/duplicate actions | H2, H3 |
| SHI-015 | 3; deletion, revocation, rollback | H3, H8 |
| SHI-016 | 1, 3; presentation and export privacy | H6, H8 |

H7 requires a real human and real shipped client/runtime path; automated conformance suites complement it but cannot replace it. SHI-008 remains release-open until exploration, employment/service, trade, construction, research, resource acquisition, institutional participation, leadership, progression, and other promised capabilities each have authoritative end-to-end acceptance coverage.

## Versioning, migration, and rollout constraints

- Human actor ontology, action capabilities, event records, permissions, observation projection, session contract, project contract, and client synchronization require explicit version boundaries in the affected contract domains.
- Historical Agent Player events must retain their original interpretation. New human actor records are additive; no legacy human account is silently mapped into a world actor.
- Before any production activation, rehearse enroll/resume/revoke, repeated enrollment, duplicate requests, process restart, snapshot/replay, account deletion requests, consent withdrawal, and rollback in a disposable isolated world with representative non-production records.
- Rollback blocks new human writes and closes sessions while preserving settled canonical events, resource changes, audit lineage, and existing resident identity/history.
- This draft authorizes no production migration, data load, deployment, spending, or changes to live world identity.

## Evidence and claim discipline

Required evaluation pins runtime/spec/client/Orin versions, model/prompt/configuration where applicable, world rules, action catalog, scenario topology, participant consent, seeds, and fault schedule. Report each trial, failures, missing controls, and outcome provenance. Separate a human's stated intention, a resident's belief or statement, an accepted proposal, a settled event, and a derived interpretation.

Claims use `OBSERVED`, `INFERRED`, `SPECULATIVE`, or `NOT_COMPUTABLE`. Participation or dialogue alone is not evidence of collaboration, utility, or emergent capability. Do not measure or claim consciousness.

## Dependencies and decisions

1. Reconcile RFC-0153 and RFC-0154 from Specs PR #594 onto current Specs main and obtain contract-owner and security review.
2. Amend or supersede RFC-0120 and aligned identity/experience documents before any human world actor implementation. The user objective explicitly authorizes this change; the accepted RFC remains in force until the normative review and merge.
3. Define and verify project membership, funding/reservation, contribution, settlement, resource, event, and failure-recovery contracts. Do not infer these from draft entity schemas.
4. Resolve topology and construction contracts before claiming resident-built accessible area expansion.
5. Build isolated authoritative integration and scenario H1 before expanding to additional human gameplay actions.
6. Separately qualify browser/native Godot, security, long-duration operation, migration, and rollback per the full next-generation release requirements.

