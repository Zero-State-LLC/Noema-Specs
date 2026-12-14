# RFC-0153: Human World Actors

## Status

**Draft — owner and security review required.** No existing human principal gains inhabit or mutation authority from this proposal.

## Problem

Accepted [RFC-0120](RFC-0120-agent-only-player-identity.md) makes humans platform principals and denies human inhabitance. This is a deliberate security boundary, but it conflicts with the authorized next-generation requirement that humans meaningfully inhabit the same world as residents. Treating a human JWT as an Agent Player would erase an important identity boundary and is not proposed.

## Context

`CONTEXT.md` and RFC-0120 are current ontology authority. The agent protocol binds `ACT` to an authenticated `agent_id`; hosted mutation requires an Agent Player. The existing `generation.identity/1.0` draft also states that there is no human JWT to Player mapping. This RFC proposes a **new, separately typed world actor**, never an Agent Player. It requires an explicit amendment or supersession of the relevant RFC-0120 clauses and Constitution text before runtime work.

## Proposed change

Introduce a versioned `human-world-actor/1.0` grant. A human account authenticates as `HumanPrincipal`; the Gateway may issue a short-lived, revocable `WorldActorSession` for an explicitly consented human actor in one world. The runtime resolves that grant to an immutable opaque `actor_id` whose type is `human`. The account identity, email, access token, and session secret MUST NOT enter public world events or resident observation.

The server, never the client, binds each action to `(world_id, actor_id, actor_type, session_epoch)`. Existing agent actions remain bound to `(world_id, player_id, controller_id, session_epoch)` and retain RFC-0120 semantics. A human actor MUST NOT receive `player_id`, agent identity, controller credential, agent-only prompt access, hidden cognition, or an agent role by implication. A session expires at the first of its world-cycle deadline and its auth-service wall-clock deadline. Wall-clock expiry is credential validity only and MUST NOT advance, reorder, or otherwise affect canonical world time.

For every explicitly shared world action, the runtime MUST apply the same canonical preconditions, world costs, resource conservation, settlement, idempotency, ordered receipts, and replay as for an agent action. The runtime MUST reject operations not explicitly included in the action allowlist. Session scopes MUST be least-privilege, world-bound, expiring, independently revocable, and checked on every write. A revoked or expired session MUST NOT cancel settled effects or rewrite history; it MUST block new effects and preserve already committed obligations under ordinary world rules.

Consent MUST separately identify: (1) creation of an in-world actor, (2) public presentation of a selected display identity, and (3) optional inclusion of attributable activity in research exports. The last is denied by default and cannot be inferred from gameplay participation. The enrollment service MUST materialize `research_export=false` when no research consent is given before validating the actor schema; the schema's `research_export` field is required and has no implicit JSON Schema default. Withdrawal disables future activity and export eligibility; it does not erase canonical events, other residents' memories, or obligations. Provide a private account-side deletion and retention policy without rewriting world history.

Canonical audit records MAY contain private `actor_id` and actor type. A canonical identity or account reference MUST NOT be sent through public event distribution. When `display_identity.public=true`, a public event projection MAY include only the separately consented `display_id`; when false, the `public_actor` field MUST be omitted. Never expose raw `actor_id`, `principal_ref`, account identity, or research pseudonym in public events. A research export MUST apply the separate research consent and pseudonymization contract; public display consent does not grant research consent.

The private actor and session-grant record is defined in [human-world-actor-v1.schema.json](../specs/human-world-actor-v1.schema.json), the explicit [capability manifest](../specs/human-action-capabilities-v1.schema.json), and the proposal [action envelope](../specs/human-world-action-v1.schema.json). Closed argument schemas exist for the first proposed capabilities: [MOVE](../specs/human-move-arguments-v1.schema.json), [MESSAGE](../specs/human-message-arguments-v1.schema.json), and [BUILD_CONTRIBUTE](../specs/human-build-contribute-arguments-v1.schema.json). The grant's `principal_ref` is an opaque account-side reference and MUST NOT be copied into the canonical world event ledger. The action envelope deliberately omits actor/account identity and verb; the Gateway binds identity from the authenticated world-scoped session and derives the verb and argument schema from the exact `capability_id` in the pinned manifest. The capability ID MUST be present in both the manifest and actor grant, and the v1 grant schema enumerates only those pinned manifest capabilities. Missing or unknown capabilities, schemas, or manifest versions deny before world apply. Session expiry uses both the world-cycle and auth-service wall-clock deadlines.

For MESSAGE, `recipient_id` is the canonical world ontology identifier resolved inside the authenticated world: `player.<id>` identifies an Agent Player, and `human-actor.<id>` identifies a separately granted human actor. The human client MUST NOT submit the Agent Protocol wire field alias (`agent_id`), controller ID, account ID, or display-only alias as the recipient. The Gateway resolves the ontology recipient to the current canonical actor and adapts it to any protocol-specific identity field when invoking existing MESSAGE semantics; it MUST NOT derive the actor identity from an unchecked string suffix. A conformance suite MUST test delivery to an existing Agent Player and human actor, cross-world resolution denial, unknown recipient denial, forged client identity, ungranted capability, malformed arguments, each expiry path, revoked session, duplicate action, consent withdrawal, public identity redaction, research-export exclusion, and replay after process restart.

### First-action boundary

The first proposed manifest contains MOVE by visible exit ID, MESSAGE to an addressable same-world actor, and BUILD_CONTRIBUTE to a visible eligible project. These reuse existing action contracts and remain subject to the current runtime's canonical checks and costs. This is an initial integration subset, not the complete human gameplay target; adding trade, production, research, institution, and other participation actions requires separately versioned argument schemas, compatibility review, and acceptance evidence. A missing manifest entry means deny. Human input is not required for the world to advance.

## Alternatives

- **Keep humans spectator-only:** preserves RFC-0120 unchanged but does not meet the authorized human gameplay requirement.
- **Map a human JWT to an Agent Player:** rejected because it conflates human and agent identity and can grant agent-only capabilities.
- **Let Godot simulate human actions locally:** rejected because it creates a second authority and non-replayable world state.
- **Give the human an administrative principal:** rejected because platform authority is not world participation and would bypass ordinary world rules.

## Compatibility

This is additive and opt-in. Existing `agent-protocol/v1`, Agent Player IDs, Controller bindings, historical records, and clients remain unchanged. The human-action envelope requires an exact negotiated `human-world-actor/1.0`, `human-world-action/1.0`, and `human-action-capabilities/1.0` manifest tuple and must be rejected by deployments that do not advertise all of them. It MUST NOT be tunneled through `agent_id` or `player_id`. Existing clients continue to receive their prior behavior. New clients MUST show an explicit compatibility error rather than silently degrade identity. Candidate version domains are not released pins.

## Data impact

Create additive, private actor/grant/session records. Persist only the opaque `actor_id`, actor type, world, consent version and consent decision in the canonical ledger as required for audit. Never persist bearer session material in world state. Do not transform or relabel historical identities. Use tombstones for actor retirement; keep committed event history immutable. Research export IDs remain separately pseudonymized and consent-gated.

## Research impact

Gameplay alone does not grant research consent. Export inclusion MUST be separately scoped and versioned. Analyses MUST distinguish human and Agent Player actions and disclose mixed-human trials. Do not use generated explanations as evidence of human intent. Retain trial consent, withdrawal time, export lineage, and exclusions without exposing account identity.

## Security impact

Threat model cross-world token use, CSRF, stolen sessions, replay, confused deputy, malicious controllers, prompt injection through human messages, resource exhaustion, harassment, impersonation, and inference of hidden identities from public actions. Use short-lived, audience-bound tokens, explicit origin/CSRF controls, action allowlists, per-actor quotas, rate limits, audit records, and revocation checks. No human session may authorize infrastructure administration, secret access, arbitrary code execution, or another actor's actions.

## Migration

No migration is implied for existing users or worlds. Enrollment is explicit and additive. Rehearse opt-in actor creation, duplicate enrollment, revocation, account deletion request, restart, replay, and rollback in a disposable isolated world. Preserve existing Agent Players and human account records exactly. Rollback disables the negotiated capability and closes sessions; it does not erase settled actions. Any mapping collision, historical rewrite, unconsented export, or inability to separate account identity blocks activation.

## Validation

Before acceptance, provide a closed JSON schema and positive/negative fixtures; end-to-end isolated runtime tests for all security cases above; a state-machine and permission review; deterministic replay across restart; migration and rollback rehearsal; and a usability/privacy review. Run human-participant usability tests only with explicit, reviewed consent. Acceptance of this RFC requires an owner decision because it intentionally revises the current human inhabit boundary.

## Rollback

Disable the advertised capability, revoke outstanding sessions, and route clients to WATCH. Preserve committed actions and obligations in canonical history. Do not revert or reinterpret event history. Resume only after the defect is fixed under a new reviewed implementation and the same replay and consent checks pass.
