# Governance publication discovery: compatibility research

**2026-12-02 · Recommendation, not an accepted contract**

[Noema #1040](https://github.com/Zero-State-LLC/Noema/issues/1040) · [Noema #1044](https://github.com/Zero-State-LLC/Noema/issues/1044) · [Orin #362](https://github.com/Zero-State-LLC/Noema-Orin/issues/362) · [Specs draft #494](https://github.com/Zero-State-LLC/Noema-Specs/pull/494) · [Draft contract](../../specify/governance-publication-offer.md)

## Recommendation

Keep default hosted observations and negotiated `noema.hosted-observation/1` unchanged (`Noema #1044`). If founder/officer publication discovery is worth another wire version and SDK release, introduce a distinct request-local hosted observation representation (candidate name `noema.hosted-observation/2`, unregistered while `Draft`) and an explicit official SDK session opt-in. Use the new selector only on `OBSERVE`, not as a sticky session flag at the server or on a mutation. Keep Orin's planner target-scoped and fail closed on missing, unavailable, or ambiguous offers. If this work cannot get explicit owner approval (`Draft -> Accepted`), leave `#1040` blocked and `#362` paused rather than bypassing existing discovery or widening `/1`.

## What the primary sources establish

| Claim | Status and source |
|---|---|
| `/1` is already negotiated and closed; it is not an open extension envelope. | **OBSERVED.** [RFC-0145 § selection](../../rfcs/RFC-0145-authenticated-hosted-observation-identity.md), [hosted v1 affordance schema](../../specs/hosted-observation.v1.schema.json), [versioning rules](../VERSIONING.md#compatibility), and [v1 compatibility regression tests](../../validation/test_hosted_observation_v1_compat.py). A control `ORG_OFFICE_ACT` row validates; the same row with `governance_publication: true` fails `additionalProperties`. |
| Engine source currently recognizes `/1`, not an arbitrary selector. | **OBSERVED.** [Noema `3a81a0f`, `world-do.ts`](https://github.com/Zero-State-LLC/Noema/blob/3a81a0f/workers/noema/src/world-do.ts#L1731-L1745). Scope is source, not a claim about a deployed Worker. Existing [runtime tests](https://github.com/Zero-State-LLC/Noema/blob/3a81a0f/workers/noema/test/observation-identity-runtime.test.ts) cover default, request-local, HTTP/WS, and cache behavior that the new representation should preserve. |
| Installing 0.3.3 does not make the resident negotiate observation representations. | **OBSERVED.** Released [SDK 0.3.3 `client.py`](https://github.com/Zero-State-LLC/noema-client/blob/v0.3.3/src/noema_client/client.py#L492-L545) hardcodes `/1` in `observe_readonly()`; [`play()`](https://github.com/Zero-State-LLC/noema-client/blob/v0.3.3/src/noema_client/client.py#L670-L735) calls plain `observe()`, and [`Runner` refresh](https://github.com/Zero-State-LLC/noema-client/blob/v0.3.3/src/noema_client/runner.py#L187-L198) sends plain `OBSERVE {}`. These paths are materially unchanged on SDK main `ff51138`. Orin main [`b79fde3` still calls `client.play()`](https://github.com/Zero-State-LLC/Noema-Orin/blob/b79fde3/src/noema_orin/players.py#L412-L415). The physical installed 0.3.2 has the same limitation. |
| SDK parsing can carry the candidate field, but marker-to-settlement is unproved. | **OBSERVED** for parsing/validation of a synthetic observation on installed 0.3.2 ([receipt](https://github.com/Zero-State-LLC/Noema-Specs/pull/494#issuecomment-7336504717)); **NOT_COMPUTABLE** for hosted resident delivery and settlement until the complete run exists. |

## Alternatives

- **Widen `/1` in place:** breaks strict negotiated clients even when the default response is untouched. Reject.
- **Tune Orin only, prefetch `/1`, or bump to 0.3.3:** prefetch is overwritten by the session-opening `observe()` and does not solve schema incompatibility. Reject.
- **Put the marker in a label, command string, or undocumented `phase`:** disguises a wire semantic change and can misroute the shared `ORG_OFFICE_ACT` operation. Reject.
- **Use low-level session/transport glue in Orin:** still needs a recognized selector and risks duplicating official authentication, refresh, and report behavior. Prefer a small supported SDK option with unchanged defaults. A separate one-off founder command would also not qualify the resident `play()` workflow.
- **Defer:** zero wire cost. Keep `#1040` open and treat m01's result as a role gap, not permission to game useful-outcome counts. Choose this if the owner does not want to expand the current exception.

## `OD-07` compliance boundary

Per [OWNER-DECISIONS-2026-12-01.md](../integration/OWNER-DECISIONS-2026-12-01.md), this proposal preserves the Hard Semantic Freeze: `event-catalog/0.2` remains closed at 32 event types, zero new canonical Player verbs or industries are added, and canonical `specs/hosted-observation.v1.schema.json` remains untouched while this PR is `Draft`.

## Acceptance and sequencing

1. **Authority first (`Draft -> Accepted` gate):** obtain explicit owner acceptance to expand the existing [observation-only exception](https://github.com/Zero-State-LLC/Noema/issues/1040#issuecomment-7336468285) to the distinct candidate selector (`noema.hosted-observation/2`) and explicit SDK opt-in, unlocking Slice `N02` implementation across Worker, `noema-client`, and Orin. Until accepted, `Noema-Specs #494` remains `Draft`, `Noema #1044` v1 preservation remains authoritative, and `Orin #362` pause remains active. The SDK upgrade is a new qualification baseline, not evidence for the existing 0.3.2 runner. Accept the version contract before runtime work.
2. **Engine in isolation:** clone the `/1` compatibility controls, add `/2` positive/negative snapshots on HTTP and WebSocket, and show the same principal can alternate default, `/1`, and `/2` without cache, resume, idempotency, or unsolicited-frame contamination. Reject using the selector on mutations before apply. Keep strict v1 snapshots and existing notice/advisory behavior unchanged.
3. **SDK and Orin in isolation:** keep one opt-in session observation path; select at session open and on any refresh that drives a publication decision. Mutation and entry responses remain unnegotiated and must not inherit a previously cached offer. A missing or unsupported negotiated representation disables publication; if the session continues on legacy observations, it must do so without the publication path. Bound added observations and measure latency/cadence before shipping an eager per-turn refresh. Qualify the released SDK with founder and officer settlements, wrong-organization, notice-only, budget-short, already-published, stale/current-observation, and mixed-version cases. Record both the settled receipt and resulting rule.
4. **Separate live approvals:** first install the strict Orin planner with new publication disabled or safely absent on the old engine; then deploy the negotiated engine representation; then opt in the designated resident. Rolling back the engine must leave the strict planner waiting, not falling back to notices. None of these steps is approved by this research.
