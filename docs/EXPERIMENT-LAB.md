# Experiment Lab

The Lab converts Observatory candidates into controlled experimental evidence, never automatic causal truth.

```text
Observatory Candidate → Experiment Design → Validated Plan → Controlled World Fork / Replay → Intervention → Run → Measurement → Controls / Replication → Lab Result → v0.5 Compiler Handoff
```

Lab records are research-layer records. Ordinary experiments MUST run only on isolated forks or explicitly authorized experimental worlds. They MUST NOT mutate a production world, append to its ledger, rewrite source trajectories, or make conclusions canonical world truth. `live_world_experiment` is forbidden. An authorized live observation is an **OBSERVATIONAL STUDY**, not an intervention.

Claim-bearing behavior is deterministic: pinned schemas/catalogs/metrics, canonical digests, explicit graph ordering, and recorded inputs only. Per [ADR-014](adr/0014-typescript-canonical-replay-and-research-engine.md) (`OD-02`, `2026-12-01`), Hosted TypeScript (`workers/noema/src/world-actions.ts` + `createCheckpoint`/`resumeFromCheckpoint`) is the single canonical simulation engine for world replay and `Lab` forks; Python `src/noema/` is demoted to an analysis/packaging CLI, and synthetic score proxies (`_role_proxy`) are formally prohibited as scientific evidence. LLMs may summarize or suggest candidates, never decide validation, comparison, or claims. Failed interventions/controls, nulls, non-reproduction, counterevidence, confounds, partials, `NOT_COMPARABLE`, and `NOT_COMPUTABLE` are immutable retained evidence. A v0.5 handoff requires `compiler_readiness: READY`; it does not create a permanent fixture.

## Experience translation

Authorized STUDY views present intent-first TEST actions through the versioned [experiment intent catalog](../specs/experiment-intent-catalog.json). The translation is deterministic and does not weaken Lab design, isolation, controls, identity, or audit requirements.

## Intent compiler and result projection

The complete product boundary is **USER INTENT → Intent Compiler → Validated Experiment Design → Experiment Plan → Isolated Lab Execution → Lab Result → Simple Result Projection**. [`EXPERIMENT-INTENT-COMPILATION.md`](EXPERIMENT-INTENT-COMPILATION.md) defines versioned TEST defaults and overrides. [`SIMPLE-RESULT-PROJECTION.md`](SIMPLE-RESULT-PROJECTION.md) defines the claim-preserving return path. `source_intent_id` joins the simple request, experiment, Lab result, and advanced audit detail.

## Extension Points

Non-normative future guidance; no new behavioral authority or reopening of accepted/deferred slices.

- **Document-specific seam:** Extend intent-to-result traceability examples for failed controls, partial runs, and non-reproduction.
- **Invariants, compatibility, promotion, and verification:** Keep isolated execution, immutable counterevidence, deterministic claim-bearing decisions, and source_intent_id linkage. New TEST intents need versioned catalog/schema authority and positive/negative fixtures; verify production-ledger nonmutation and READY-only Compiler handoff, never automatic causal truth.
