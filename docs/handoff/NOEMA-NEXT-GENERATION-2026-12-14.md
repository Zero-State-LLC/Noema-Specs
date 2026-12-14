# Noema next-generation initiative handoff — 2026-12-14

## Resume directive

Resume the full user-authorized Noema next-generation initiative (original request, sections 1–38; milestones M0–M11; workstreams A–L; demonstrations A–J). This handoff records verified state; it does not narrow scope or claim completion. The release bar remains the user's complete definition of done, including independently verified 72-hour autonomous operation, human-resident cooperation, dynamic construction/world expansion, recovery, migration rehearsal, browser/native Godot, and release readiness.

**Authority boundary:** Noema's authoritative runtime owns semantic state, valid actions, causality, persistence, settlement, permissions, identity and history. Noema-Orin supplies resident cognition. Noema-Specs owns contracts. Godot projects authoritative state and events into an embodiment/interaction layer; it must not create a competing simulation. Preserve production and resident continuity. Do not run destructive production operations, production migration/deployment, or incur material spend. Existing Noema instructions require explicit “deploy” for production deployment.

## Canonical record and current branches

- Noema-Specs main at handoff: `87b5e226f9ceb54016d67f2257370ade6dd17142`. M0 evidence PR [#596](https://github.com/Zero-State-LLC/Noema-Specs/pull/596) is merged.
- Noema-Specs [#594](https://github.com/Zero-State-LLC/Noema-Specs/pull/594) (M1 shared inhabitation/dynamic topology) and [#595](https://github.com/Zero-State-LLC/Noema-Specs/pull/595) (RFC-0155 memory continuity) remain drafts based on old main `4268334b3442396285f127049961b0a3a2039e15`, not current main. Rebase/reconcile before review; do not treat drafts as normative contracts or accepted user decisions. #595 exact-head CI passed; #594 reports CI passed. Neither has completed user review.
- Current default-branch SHAs rechecked 2026-12-14: Noema `acfac76f5070f826e7ff382357aa92141df45321`; Noema-Specs `87b5e226f9ceb54016d67f2257370ade6dd17142`; Noema-Orin `c8e66070d279b8312450bc0a7699542cfef633c5`; noema-client `7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8` (all `main`). Local worktrees are historical isolated experiments, not authoritative upstream state.
- Noema-Godot local experiment `workspace-local/projects/noema-generation/Noema-Godot`, branch `astra/fabrication`, commit `54d3cd5d...`; dedicated upstream repo creation is still unresolved (GitHub connector lacks repo-creation capability; upstream lookup returned 404). Do not claim an upstream repository exists.
- Other experiments under `workspace-local/projects/noema-generation/`: runtime `integration-live` at `7d839dadec3e3399931f01286e97f20282505f5f`; heldout eval `integration-heldout-eval` at `50a639f4f77efbd6ad9f7f3b352e57c28522807f`. Check git status and preserve pre-existing untracked `graft/` and `.trail/.gitignore` before any cleanup/staging.

## Evidence at checkpoint

The evidence register is [NEXT-GENERATION-BASELINE-2026-12-14.md](../evidence/NEXT-GENERATION-BASELINE-2026-12-14.md); source trial reports are indexed in [LOCAL-TRIAL-ARCHIVE-2026-12-14.md](../evidence/LOCAL-TRIAL-ARCHIVE-2026-12-14.md). M0's exact-head CI passed (run 49364892286), and its evidence PR is merged. The evidence register distinguishes implementation, specification, tests, operations and uncertainty; read it before making capability claims.

Measured local autonomous samples were 129,824–139,256 seconds each, with no individual sample reaching 72 hours; all four were stale at the latest audit. All four reported zero peak unsettled events. These separate runs are not a continuous soak and cannot satisfy Scenario I. Do not add their durations together. Fresh audit exited 1 because qualification failed.

Heldout procedural skill probe: candidate build, patrol scenario, transfer test and diff check passed. Baseline/informed-control/learned energy values were 9/7/7; learned tied control, so there is no demonstrated learning benefit. Safe abstention on mismatched contexts passed, but the fixture has only one canonical repair target, so valid target transfer is unmeasured. This is not evidence of skill improvement.

Godot local checks passed under Godot 4.7.2 for headless suites and Web/Linux/Windows/macOS exports. Browser WebGL2 runtime, screenshots/visual quality, FPS and real end-to-end projection were not verified: local loopback networking was denied and Firefox headless segfaulted. Export success is not browser runtime qualification.

Current runtime evidence indicates construction is limited to nine closed structures inside existing rooms; CONNECT links existing reciprocal exits but does not create topology. Production is bounded restock, not a validated multi-resident supply chain. Orin has SQLite/FTS memory, persistent agenda, goal planner/replay, outcome journal and inference scheduling; typed source-bound epistemic records remain missing, and planner/scheduling flags are off by default. Consult source and evidence register before extending these statements.

No production migration, deployment, destructive data operation or continuous 72-hour soak was performed in this checkpoint.

## Immediate handoff sequence

1. Read Specs `AGENTS.md`, `SKILLS.md`, `CONTEXT.md`, merged M0 evidence, then apply `SKILL.ORIENT` and `SKILL.DRIFT_AUDIT`. Use the repository's required `.trail` workflow. Respect the Specs state machine: review required before normative acceptance.
2. Reconcile current default branch SHAs for all discovered repositories and update the evidence register. Inspect the live project board and this handoff PR; keep board status and links synchronized.
3. Rebase/reconcile #594 and #595 onto current main, resolve any semantic drift, and get independent review. Keep proposed semantics distinct from implemented runtime/client behavior.
4. Parallelize independent, bounded work per authorized A–L swarm with explicit ownership, dependencies, acceptance evidence and isolated branches/worktrees. Keep one shared contract/dependency ledger; integrate continuously. A useful parallel start is (a) runtime construction/topology source trace, (b) Orin memory/goal/skill evaluation, (c) Godot browser/vertical-slice feasibility, (d) current-state/research and board/spec reconciliation. Do not parallelize conflicting contract edits without coordination.
5. Prioritize a small integrated authoritative vertical slice: versioned topology/construction contract → runtime-validated project/resources/tasks/commissioning → persisted canonical event/state → reconnect/replay → Godot projection and human contribution. Add scenario evaluations against baseline before broad feature expansion.
6. Establish repeatable, source-pinned evaluation and actual browser/device/performance baselines. Treat 72-hour soak, A–J demos, security, recovery, migration rehearsal and release qualification as open until evidence demonstrates them.

## Open blockers and risks

- Dedicated Noema-Godot upstream repository cannot currently be created through the available GitHub connector. Use an authorized repository-creation path when available; until then keep the client isolated and report this gap.
- Local browser verification is blocked by the environment; arrange a real browser-capable runner and capture actual interactive evidence.
- The M1/M3 Specs drafts predate merged M0 and need base reconciliation.
- 72-hour soak and meaningful skill gain have not been demonstrated.
- Do not infer current upstream state from stale local branches or from documentation alone.

## One Mind decisions and current parallel work

The One Mind hub records a private live-world identity and retired-world constraints. Do not copy its identifiers into public project documentation. Before any live operation, verify the target through an authorized private operational channel; no live operation is authorized here. Its active Noema/client migration decision says to port unique Noema/client changes onto current main rather than merge stale Noema/client branches. During preparation, an earlier public draft briefly contained those private identifiers. The current PR branch was reset to a sanitized commit based on Specs main; no credentials or tokens were involved. Treat the earlier disclosure as public and do not reproduce the identifiers.

This session produced four open draft Specs PRs:
- [#597 handoff](https://github.com/Zero-State-LLC/Noema-Specs/pull/597), sanitized single-file branch based on current main; exact-head build passed at `07e5e21`.
- [#598 research synthesis](https://github.com/Zero-State-LLC/Noema-Specs/pull/598), focused non-normative evidence-to-requirements memo; exact-head build passed at `b8dd676`. This is not the complete Swarm A research program.
- [#599 human participation intent](https://github.com/Zero-State-LLC/Noema-Specs/pull/599), intent-first record for the conflict between user objective and RFC-0120. Its corrected next-stage path avoids overwriting the existing WATCH spec. Exact-head build passed at `d7c4b76`. It does not revise RFC-0120 or authorize runtime changes.
- [#600 shared inhabitation spec](https://github.com/Zero-State-LLC/Noema-Specs/pull/600), a separate workflow/acceptance draft based on #599's intent branch; build status is pending. It remains non-normative.

Three bounded workstreams are active/recent:
- Swarm C current-main source review is complete. No safe topology code should land before contract acceptance. Existing `BUILD.CONSTRUCT` is room-bound and `BUILD.CONNECT` only links existing reciprocal exits; draft #594 is not normative and its human-actor proposal conflicts with RFC-0120. The reviewer proposed a transaction/replay-tested expansion slice after service/funding contracts are resolved.
- Swarm D/F produced [Noema-Orin PR #592](https://github.com/Zero-State-LLC/Noema-Orin/pull/592), titled “docs(agency): define held-out skill transfer evaluation”, based on main `c8e66070d279b8312450bc0a7699542cfef633c5`, exact head `1a3dc63727185f12325c7f667d66449557dec2f1`. It has not been executed and proves no skill gain. Exact-head CI currently fails `git diff --check` for trailing whitespace in the new protocol file; owner is correcting.
- Swarm G/H/I completed local WATCH revalidation on isolated branch `astra/watch-revalidation` at `c3a725afd0f97bae8eff3ba9b329189292807f2b`. `./check.sh`, four exports, and 12 callback cases each for current pinned source, Linux pack and Web pack passed in headless/native Godot. It fixes denied-target scene withdrawal, simulated-world labels, stale route accessibility, and late/malformed responses. Full report: `workspace-local/projects/noema-generation/godot-revalidation/PUBLIC-WATCH.md`. No upstream Noema-Godot remote exists; lookup returned 404, so not integrated upstream. No Worker/DO/browser/WebGL verification: local loopback is EPERM, Chromium failed before WebGL.

## Project management

Use Linear project `P-ZER-12` as the execution board and this document as a checkpoint, not as a replacement for the full user directive. Keep workstream owners, dependencies, acceptance criteria, evidence links, blockers, decisions, PRs and integration status current. Add a handoff note to every active workstream when ownership changes. No subagent result is accepted without reading its evidence and reconciling against canonical contracts.

## Verification commands/results captured

- M0 Specs exact-head CI: passed, run 49364892286; merged at `87b5e22`.
- Duration audit: failed qualification as described above (fresh run exit 1).
- Godot `./check.sh`: exit 0; exports/headless only, with browser/runtime limitations above.
- Heldout skill probe: build/scenario/transfer/diff checks passed; efficacy not demonstrated.
- Browser launch attempt: failed due environment networking permission and headless Firefox crash.
- All referenced local experiments were isolated; no production state changed.

Update this handoff when branch heads, reviews, tests, blockers or ownership change.