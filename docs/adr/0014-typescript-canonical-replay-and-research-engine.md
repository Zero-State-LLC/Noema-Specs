# ADR-014: TypeScript Canonical World, Replay, and Lab Simulation Engine

- **Status:** Accepted
- **Date:** 2026-12-01
- **Amends:** [ADR-005](0005-v01-equivalence-boundary.md) (and clarifies hosted vs. offline scope in [ADR-008](0008-replay-conformance-and-deterministic-hardening.md))
- **Authority:** Owner approval `OD-02` (`2026-12-01`), [OWNER-DECISIONS-2026-12-01](../integration/OWNER-DECISIONS-2026-12-01.md)

## Context

NOEMA historically maintained two distinct world reducer implementations:

1. **Hosted TypeScript World Engine** (`Zero-State-LLC/Noema`, `workers/noema/src/world-actions.ts` with `createCheckpoint` / `resumeFromCheckpoint` and `NoemaWorldDO`), which executes live `event-catalog/0.2` gameplay (`GC1`–`GC10`, `RFC-0122`–`RFC-0147`).
2. **Offline Python Reference Runtime** (`Zero-State-LLC/Noema`, `src/noema/`), implementing an `event-catalog/0.1` 24-type subset alongside offline `research/{frontier,observatory,lab,compiler,learn}` modules.

Inspecting the Python `Lab` and `Compiler` code paths revealed two critical scientific-integrity defects:

- Running a separate Python world reducer alongside the TypeScript World Engine creates permanent semantic divergence between what happens in live worlds and what `Lab` / `Compiler` simulate.
- Offline `Lab` and `Compiler` paths contained synthetic shortcuts when experimental world traces were absent or minimized: `src/noema/research/lab/runs.py` fell back to hardcoded `_role_proxy` integer scores (`420`, `120`, `400`, `350`) by run role and intervention type, and `src/noema/research/compiler/oracle.py` (`BehavioralOracle`) evaluated `self.protected_ids.issubset(retained)` and `self.required_ids.issubset(retained)` rather than executing real replay against the world engine.

## Decision

1. **Hosted TypeScript is the single canonical world, replay, and `Lab` simulation engine.**
   - `workers/noema/src/world-actions.ts` (together with `createCheckpoint` and `resumeFromCheckpoint` and deterministic cycle/seed ordering) is the **sole authoritative implementation** of canonical world transitions, counterfactual replay, and isolated `Lab` experimental forks.
   - `ADR-005` equivalence boundary checks (identical ordered event digests, identical final canonical `WorldState` digest, and identical focal-agent observation digests at declared observation points) MUST be evaluated against executions of the canonical TypeScript World Engine for any claim-bearing `STUDY`, `Lab`, or `Compiler` evidence.
2. **Python `src/noema/` is demoted from parallel world reducer to analysis and packaging CLI.**
   - Python `src/noema/` MUST NOT act as a parallel authoritative world reducer for new mechanics, live worlds, or `STUDY` evidence.
   - Python tooling retains responsibility strictly for offline artifact inspection, schema/digest verification, Reproducibility Bundle packaging, and CLI orchestration invoking or consuming canonical TypeScript simulation outputs.
   - Historical `examples/v01-seed/` and `v0.1`–`v0.7` conformance fixtures remain preserved as archived baseline regression artifacts (`ADR-008`), not permission to treat Python reducers as equivalent to hosted TypeScript `event-catalog/0.2` semantics.
3. **Formal prohibition of `Lab` / `Compiler` mocks as scientific evidence.**
   - Synthetic score proxies (specifically `_role_proxy` / `"role_proxy_millipoints"` in `Lab`) and structural set-membership-only checks (specifically `issubset`-only `BehavioralOracle` evaluations without real deterministic replay) are **formally prohibited as scientific evidence** and MUST NOT produce `OBSERVED` or promotable (`READY` / `COMPILED` / `EQUIVALENT`) research outcomes.
   - Missing real replay trajectories or executable predicates MUST fail closed as `NOT_COMPUTABLE`.

## Consequences

- Eliminates split-brain divergence between hosted gameplay and experimental/replay verification (`ADR-005` / `ADR-008` / `EXPERIMENT-LAB` / `PHENOMENON-COMPILER`).
- Unblocks non-mocked `STUDY` (`PSR-2`) preparation by requiring real TypeScript `world-actions.ts` + `createCheckpoint`/`resumeFromCheckpoint` counterfactual execution rather than Python stub scores.
- Preserves existing `Noema-Specs` v0.1–v0.7 schema/conformance fixtures while prohibiting future research claims from citing Python parallel reducers or mock proxies.
