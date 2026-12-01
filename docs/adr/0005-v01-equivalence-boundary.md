# ADR-005: v0.1 equivalence boundary profile

## Status
Accepted

## Context
v0.1 acceptance requires recorded sessions to replay to a defined equivalence boundary.

## Decision
The mandatory v0.1 profile requires:
1. identical ordered event digests;
2. identical final canonical WorldState digest;
3. identical observation digests at every declared focal-agent observation point.

The boundary object follows the structure defined in docs/REPLAY.md. Implementations MAY add stricter comparisons but MUST NOT weaken this profile while claiming v0.1 conformance.

## Consequences
- Clear acceptance test for The Chamber.
- Later behavioral-equivalence modes can layer on top without invalidating early evidence.

## Amendment (2026-12-01, ADR-014)
- Amended by [ADR-014](0014-typescript-canonical-replay-and-research-engine.md) (`OD-02`, Accepted `2026-12-01`): Hosted TypeScript (`workers/noema/src/world-actions.ts` + `createCheckpoint`/`resumeFromCheckpoint`) is designated the single canonical world, replay, and `Lab` simulation engine. Python `src/noema/` is demoted from parallel world reducer to analysis/packaging CLI, and mock Lab/Compiler proxies (`_role_proxy`, `issubset`-only oracles) are formally prohibited as scientific evidence.
