# Persistent civilization integration plan

## Source baseline and boundaries

2026-11-30 fetched heads: runtime e02f49e, Specs d2e23e7, official client 2dbe953. Orin integration stacks on PR305 1c107ed, itself dependent on PR297 e47055d. All work is isolated source development. RFC acceptance and all rollout gates remain distinct.

## Tracer bullets and file ownership

1. **Contracts:** root owns intent/spec/plan and published dependency graph. Specification worker owns RFC0145, a separate hosted observation-identity schema, positive/negative fixtures, validation tests and normative-candidate documentation. No edits to the generic offline Observation schema.
2. **Runtime identity:** runtime worker owns `workers/noema/src/types.ts`, new identity helper if needed, the authenticated publication seam in `world-do.ts`, and new identity tests. It must obtain identity from principal/world/meta, never configuration or public readiness. Other runtime behavior remains unchanged.
3. **Official client:** client worker owns typed identity parsing, strict read-only observe operation, its new tests and SDK documentation. Existing observe compatibility remains, no release promotion. Match this specification exactly and report any needed contract change before changing it.
4. **WATCH:** WATCH worker owns existing `watch.ts`, a narrow helper if justified, new WATCH tests and UI documentation. Existing public fields only. No edits to runtime projection or identity modules. Browser verification belongs to root integration.
5. **Civilization campaigns:** campaign worker owns only new tests/scripts exercising existing real Gateway/DO paths and official client, plus evidence documentation. No production fixtures, success mocks, new mechanics or source ownership overlap.
6. **Orin:** root creates a separate branch stacked on PR305 and implements strict SDK compatibility qualification without enabling fleet activation. Existing blocked CLI is not removed merely because candidate source now parses identity.
7. **Integration:** root validates all exact heads, machine checks, schemas, native suites, browser behavior and isolated compatibility. Records independent review findings and repairs in handoff files. No self-approval or acceptance claim substitutes for required review.

## Dependency graph

```mermaid
flowchart TD
  Spec[Proposed identity RFC and fixtures] --> Runtime[Authenticated runtime publication]
  Spec --> Client[Typed client and readonly OBSERVE]
  Runtime --> Campaign[Actual isolated protocol campaigns]
  Client --> Campaign
  P297[Orin PR297 foundation] --> P305[Orin PR305 cognitive depth]
  P305 --> Orin[Source-only Orin compatibility]
  Client --> Orin
  Campaign --> Qualify[Exact-head source qualification]
  Orin --> Qualify
  ADR[Accepted WATCH ADR0012 and existing projection] --> Watch[Bounded follow and public history UX]
  Watch --> Qualify
  Recovery[Recovery PR989 999 1000 1004 independent reviews] --> Rollout[Future gated rollout packet]
  Qualify --> Rollout
  Approval[RFC acceptance release deployment and operator approvals] --> Rollout
```

## Verification and stop conditions

Capture assertion failures before repairs. Run each owning repo's checks and preserve exact output. Test missing/wrong identity and no-entry behavior, privacy sentinels, alias conflicts, scope changes and legacy compatibility. Do not infer production reliability from local HTTP/DO tests or synthetic loads. New canonical mechanics and exposure requests are proposals requiring acceptance, not hidden implementation scope. If a required owner decision blocks one lane, continue independent accepted-scope work.
