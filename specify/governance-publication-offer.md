# Draft RFC-0124 amendment: Governance publication offer

**Status:** Draft — awaiting explicit owner acceptance (`Draft -> Accepted`). Does not amend [RFC-0124](../rfcs/RFC-0124-governance-rule-contract.md), mutate [hosted-observation.v1.schema.json](../specs/hosted-observation.v1.schema.json), or register any canonical version identifier until adopted.

**Intent:** [Governance publication discovery](../intent/2026-12-02-governance-publication-discovery.md) · **Research:** [Compatibility research](../docs/research/governance-publication-negotiation-20261202.md) · **Tracking:** [Noema #1040](https://github.com/Zero-State-LLC/Noema/issues/1040) · **Preservation guard:** [Noema #1044](https://github.com/Zero-State-LLC/Noema/issues/1044) · **Orin pause:** [Orin #362](https://github.com/Zero-State-LLC/Noema-Orin/issues/362)

## Locked negotiated compatibility boundary

Canonical [hosted-observation.v1.schema.json](../specs/hosted-observation.v1.schema.json) closes `$defs/affordance` with `"additionalProperties": false`, and [observation.schema.json](../specs/observation.schema.json) likewise closes top-level extensions. Per [VERSIONING.md](../docs/VERSIONING.md#compatibility) and [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md):

1. **Legacy and `/1` observers MUST remain strictly unchanged.** Both default unnegotiated hosted observations and negotiated `noema.hosted-observation/1` observations MUST continue emitting strictly v1-valid affordance rows with **no** `governance_publication` property (`Noema #1044`). Regression tests in [`validation/test_hosted_observation_v1_compat.py`](../validation/test_hosted_observation_v1_compat.py) enforce that canonical v1 accepts valid `ORG_OFFICE_ACT` affordance rows without `governance_publication` and rejects any affordance row carrying an unnegotiated `governance_publication` key.
2. **No silent widening or text encoding.** Producers MUST NOT widen `noema.hosted-observation/1` in place, emit `governance_publication` on unnegotiated responses, encode publication discovery in display text/labels/`cmd`, or overload `phase`.
3. **Distinct request-local negotiation (candidate `/2`).** Carrying `governance_publication` requires an explicit, request-local `OBSERVE` selector on a distinct negotiated hosted observation representation (candidate identifier `noema.hosted-observation/2`; unregistered while this document is `Draft`) paired with an explicit opt-in session option in `Zero-State-LLC/noema-client`.

## Proposed wire contract (candidate negotiated representation)

### Request selection and isolation

- **Selector:** Only an explicit `OBSERVE` request carrying `arguments.observation_schema` equal to the candidate representation identifier (`"noema.hosted-observation/2"` once registered on acceptance) selects the publication-offer-capable representation.
  - HTTP command envelope: `{"command":"OBSERVE","request_id":"...","arguments":{"observation_schema":"noema.hosted-observation/2"}}`.
  - WebSocket `OBSERVE` frame: same string on `body.arguments.observation_schema`.
- **Pre-apply rejection:** Absence of `arguments.observation_schema` selects existing legacy behavior. Presence of any unsupported, malformed, or non-string value MUST return `INVALID_REQUEST` before world apply. Presence of `arguments.observation_schema` on any non-`OBSERVE` command (including `ENTER_WORLD` and mutations) MUST return `INVALID_REQUEST` before world apply, matching [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md).
- **Request-local only:** Selection is never sticky at the session or principal layer. A single authenticated principal alternating default `OBSERVE`, `/1`, and candidate `/2` MUST experience zero cross-contamination across HTTP/WebSocket responses, caches, resume/idempotency records, mutation/entry responses, or unsolicited frames.

### Affordance payload shape (on candidate negotiated `/2` only)

A governance publication affordance emitted on the negotiated `/2` representation uses the existing `ORG_OFFICE_ACT` operation with these exact fields:

- `action`: `"ORG_OFFICE_ACT"`
- `verb`: `"COMMIT"`
- `operation`: `"ORG_OFFICE_ACT"`
- `org_id` and `target_id`: MUST both name the exact same active organization identifier.
- `cmd`: `""` (empty string; the affordance supplies no default rule).
- `governance_publication`: literal boolean `true`. Absence of `governance_publication` means the row is **not** a publication offer; producers MUST NOT emit `governance_publication: false` and MUST NOT accept `governance_publication` as a command argument.
- `available` and `requires`: derived from existing publication authorization and compute cost checks for that active organization.

Existing invariants preserved:

- The affordance does not replace or weaken command execution authorization under [RFC-0124](../rfcs/RFC-0124-governance-rule-contract.md); the executor remains sole authority.
- Existing notice-posting offers remain unchanged without `governance_publication`.
- Advisory `ORG_OFFICE_ACT.rule_decision` remains excluded from advertised affordances under [RFC-0146](../rfcs/RFC-0146-evidenced-agreement-performance-and-expiry.md).
- No public WATCH representation (`watch-live/1.0`, `watch-map/1.0`, `spectator-projection/1.0`) gains `governance_publication`.

### Fallback and fail-closed semantics

- **Unnegotiated or unsupported server:** If a client requests candidate `/2` against an engine that does not support it (returns `INVALID_REQUEST` or a legacy observation lacking a matching `governance_publication: true` offer), publication discovery MUST fail closed (publication disabled). If an SDK session continues on legacy observations, it MUST do so with the publication path disabled.
- **No stale offer inheritance:** Mutation and entry (`ENTER_WORLD`) responses remain unnegotiated and MUST NOT inherit or reuse a previously cached publication offer.
- **Planner target scoping:** Orin's founder/officer planner MUST require a current negotiated observation containing an available `governance_publication: true` offer whose `org_id` and `target_id` both match the intended organization, and no already-published rule. On missing, unavailable, ambiguous, or wrong-organization offers, Orin waits rather than falling back to notice posting or text parsing.
- **Rollback safety:** Rolling back the engine removes `/2` support and leaves the strict Orin planner safely waiting.

## Owner acceptance gate (`Draft -> Accepted`)

This document is **Draft** and confers no implementation, version-registration, release, or deployment authority.

1. **Gate to unlock Slice `N02`:** Explicit owner acceptance (`Draft -> Accepted`) is required to expand the `2026-12-02` observation-only exception to authorize registering candidate `noema.hosted-observation/2` (schema + conformance fixtures) and adding an explicit opt-in SDK session option in `Zero-State-LLC/noema-client`, unlocking downstream `N02` implementation in `Zero-State-LLC/Noema`, `Zero-State-LLC/noema-client`, and `Zero-State-LLC/Noema-Orin`.
2. **Active holds until acceptance:** While this contract remains `Draft`:
   - Zero canonical schema mutation (`specs/hosted-observation.v1.schema.json` and `specs/observation.schema.json` stay untouched) and zero new version registration in [VERSIONING.md](../docs/VERSIONING.md).
   - [Noema #1044](https://github.com/Zero-State-LLC/Noema/issues/1044) v1 preservation remains authoritative on the hosted engine.
   - The [Noema-Orin #362](https://github.com/Zero-State-LLC/Noema-Orin/issues/362) pause remains active.

## `OD-07` compliance and non-goals

This draft strictly obeys the `OD-07` Hard Semantic Freeze ([OWNER-DECISIONS-2026-12-01.md](../docs/integration/OWNER-DECISIONS-2026-12-01.md)):

- **`event-catalog/0.2` remains closed at 32 event types:** zero new event types and no event-catalog bump.
- **Zero new canonical Player verbs or operations:** reuses existing `ORG_OFFICE_ACT` / `COMMIT` under [RFC-0124](../rfcs/RFC-0124-governance-rule-contract.md).
- **Non-goals:** no new industries, entity classes, authorization grants, default rule text, WATCH surface exposure, useful-outcome redefinition, or silent legacy schema widening. The [written OD-07 exception](https://github.com/Zero-State-LLC/Noema/issues/1040#issuecomment-7336468285) covers only the optional observation discriminator unless explicitly expanded by the owner at `Draft -> Accepted`.

## Workflows

Acceptance criteria for Slice `N02` qualification after `Draft -> Accepted`:

1. **Eligible publication (isolated engine + opt-in SDK + strict Orin):** a founder or officer without a notice office negotiates candidate `/2` and receives an available `governance_publication: true` offer scoped to their home organization (`org_id == target_id`, `cmd == ""`). Orin constructs its explicit rule, the opted-in SDK validates and submits `ORG_OFFICE_ACT`, and the isolated engine returns a canonical settled receipt and the resulting published rule. Exercise founder and officer as separate cases.
2. **Decline safely:** notice-only, wrong-organization, unavailable, insufficient-compute, missing-selector, or already-published cases produce no Orin publication proposal. Ordinary notice office holders retain notice posting without `governance_publication` and without publication authority. Independently verify the executor denies unauthorized publication.
3. **Strict v1 preservation and mixed versions:** default `OBSERVE` and negotiated `/1` snapshots remain strictly v1-valid with zero `governance_publication` keys; same-principal alternation across default, `/1`, and `/2` on HTTP and WebSocket shows zero cache, resume, idempotency, or unsolicited-frame bleed; non-`OBSERVE` or malformed selectors fail pre-apply with `INVALID_REQUEST`. Strict Orin against an older engine waits on the missing negotiated offer. Qualify legacy Controllers against the `/2`-capable engine in isolation to prove zero mistaken offer match.
4. **Separate live rollout gate:** source acceptance authorizes no live deploy, PyPI publish, or Orin install. When separately approved for rollout: install strict fail-closed Orin first, deploy engine `/2` second, and opt in the designated resident third; verify engine rollback leaves Orin waiting without falling back to notices.
