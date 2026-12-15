# Noema next-generation initiative handoff — 2026-12-14

## Resume directive

Resume the user-authorized Noema next-generation initiative. This handoff records verified state and scope decisions; it does not claim completion. The release bar for this generation includes independently verified 72-hour autonomous operation, dynamic construction/world expansion, recovery, migration rehearsal, browser/native Godot, and release readiness. Shared human participation in world actions is explicitly deferred for this generation. HumanPrincipals remain non-inhabiting; the human-facing world experience delivered by this initiative is WATCH-only, while other authorized platform roles remain governed by RFC-0120. Scenario G (human-resident cooperation) is deferred and excluded from current release acceptance. Other resident-only scenarios remain in scope.

**Authority boundary:** Noema's authoritative runtime owns semantic state, valid actions, causality, persistence, settlement, permissions, identity and history. Noema-Orin supplies resident cognition. Noema-Specs owns contracts. Godot projects authoritative state and events into an embodiment/interaction layer; it must not create a competing simulation. Preserve production and resident continuity. Do not run destructive production operations, production migration/deployment, or incur material spend. Existing Noema instructions require explicit “deploy” for production deployment.

## Canonical record and current branches

- Noema-Specs main at the 2026-12-14 M0 baseline checkpoint: `87b5e226f9ceb54016d67f2257370ade6dd17142`; it subsequently advanced to `adafab6507b66548fdee10198ef35fda916ca546` when #598 merged. M0 baseline-evidence PR [#596](https://github.com/Zero-State-LLC/Noema-Specs/pull/596) is merged; this is a deliverable within M0, not M0 exit acceptance.
- Noema-Specs [#594](https://github.com/Zero-State-LLC/Noema-Specs/pull/594) (M1 shared inhabitation/dynamic topology) and [#595](https://github.com/Zero-State-LLC/Noema-Specs/pull/595) (RFC-0155 memory continuity) remain drafts based on old main `4268334b3442396285f127049961b0a3a2039e15`, not current main. Rebase/reconcile before review; do not treat drafts as normative contracts or accepted user decisions. #595 exact-head CI passed; #594 reports CI passed. Neither has completed user review.
- Current default-branch SHAs rechecked 2026-12-14: Noema `acfac76f5070f826e7ff382357aa92141df45321`; Noema-Specs `87b5e226f9ceb54016d67f2257370ade6dd17142`; Noema-Orin `c8e66070d279b8312450bc0a7699542cfef633c5`; noema-client `7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8` (all `main`). Local worktrees are historical isolated experiments, not authoritative upstream state.
- Local experiment root is `projects/noema-generation/` (relative to the workspace; the previous `workspace-local/` path was incorrect). Read-only inspection on 2026-12-15 found `Noema` branch `astra/generation` at `aade6a5f84151b087809ba1de8be78bd66bb8d7b` (clean); `Noema-Specs` branch `astra/continuity` at `93dbe941f2eed63b5e3faa08b781e9fc08f061ac` (untracked `.trail/.gitignore`); `Noema-Orin` branch `astra/keeper` at `9198dde680afd6dce8f1a6c49b17b55df5551a07` (clean); `noema-client` branch `astra/generation` at `b25f4bdbfa366ff6f3043976ced84bd8d50d8c7a` (clean); and `Noema-Godot` branch `astra/fabrication` at `54d3cd5dace8f266bb7f27c608c926b0a2d9552b` (untracked `graft/`). Preserve both untracked paths. These local branches are experiments, not default-branch authority; inspect `git worktree list` and status before resuming or cleaning.
- Local integration artifacts exist under `projects/noema-generation/integration-live/` and `integration-heldout-eval/`; inspect their manifests/reports before treating them as evidence. Dedicated Noema-Godot upstream repo creation remains unresolved; do not claim it exists.

## Evidence at checkpoint

The evidence register is [NEXT-GENERATION-BASELINE-2026-12-14.md](../evidence/NEXT-GENERATION-BASELINE-2026-12-14.md); source trial reports are indexed in [LOCAL-TRIAL-ARCHIVE-2026-12-14.md](../evidence/LOCAL-TRIAL-ARCHIVE-2026-12-14.md). M0's exact-head CI passed (run 49364892286), and its baseline evidence PR is merged. Linear still marks M0 in progress because the research synthesis and evaluation/uncertainty/source-audit exit evidence remain incomplete. The evidence register distinguishes implementation, specification, tests, operations and uncertainty; read it before making capability claims.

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
5. Prioritize a small integrated authoritative vertical slice: versioned topology/construction contract → runtime-validated project/resources/tasks/commissioning → persisted canonical event/state → reconnect/replay → Godot projection and authoritative WATCH projection. Add scenario evaluations against baseline before broad feature expansion.
6. Establish repeatable, source-pinned evaluation and actual browser/device/performance baselines. Treat 72-hour soak, A–J demos, security, recovery, migration rehearsal and release qualification as open until evidence demonstrates them.

## Open blockers and risks

- Independent Specs review (2026-12-15): #594/#595 remain divergent from current main and GitHub reports them non-mergeable. #594 requires separating/defering shared-human actor parts under the WATCH-only scope; resolve public-attribution/withdrawal semantics before any future reactivation, and define funded project/resource settlement and operational service contracts before construction claims. #595 is only a private Controller-memory continuity slice; identity/version continuity, retention/privacy and verifier/key lifecycle remain open. Neither draft is normative or implementation-ready.
- Dedicated Noema-Godot upstream repository cannot currently be created through the available GitHub connector. Use an authorized repository-creation path when available; until then keep the client isolated and report this gap.
- Local browser verification is blocked by the environment; arrange a real browser-capable runner and capture actual interactive evidence.
- The M1/M3 Specs drafts predate merged M0 and need base reconciliation.
- 72-hour soak and meaningful skill gain have not been demonstrated.
- Do not infer current upstream state from stale local branches or from documentation alone.

## One Mind decisions and current parallel work

The One Mind hub records a private live-world identity and retired-world constraints. Do not copy its identifiers into public project documentation. Before any live operation, verify the target through an authorized private operational channel; no live operation is authorized here. Its active Noema/client migration decision says to port unique Noema/client changes onto current main rather than merge stale Noema/client branches. During preparation, an earlier public draft briefly contained those private identifiers. The current PR branch was reset to a sanitized commit based on Specs main; no credentials or tokens were involved. Treat the earlier disclosure as public and do not reproduce the identifiers.

## Current PR and workstream status — historical checkpoint 2026-12-15 03:35 UTC; see scope update and live board

### Specs

- [#597 handoff](https://github.com/Zero-State-LLC/Noema-Specs/pull/597) is an open draft. At the prior handoff checkpoint, head `8d87582caff35eabb50afac740941f0ddbc944cc` exact-head CI run 49453250158 passed. Specs main subsequently advanced to `adafab6507b66548fdee10198ef35fda916ca546` when the reviewed #598 memo merged. GitHub currently reports #597's base SHA as the former `87b5e22` and `mergeable: false`; reconcile/recheck its base before review or merge. This update changes the PR head again; verify the live head and exact-head CI before treating the latest checkpoint as current.
- [#594 topology/shared-inhabitation contracts](https://github.com/Zero-State-LLC/Noema-Specs/pull/594) and [#595 memory RFC](https://github.com/Zero-State-LLC/Noema-Specs/pull/595) remain open drafts based on old Specs main `4268334b3442396285f127049961b0a3a2039e15`. Their CI passed at recorded heads, but reconcile to current main and review the RFC-0120 human actor conflict before treating the drafts as normative or implementing them.
- [#596 M0 evidence](https://github.com/Zero-State-LLC/Noema-Specs/pull/596) is merged at `87b5e226f9ceb54016d67f2257370ade6dd17142`; exact-head CI passed. That commit was the M0 baseline branch tip before #598 advanced Specs main to `adafab6507b66548fdee10198ef35fda916ca546`.
- [#598 research synthesis](https://github.com/Zero-State-LLC/Noema-Specs/pull/598) merged squash as `adafab6507b66548fdee10198ef35fda916ca546` after exact-head CI run 49451204349 passed and independent source review. It remains non-normative, focused and incomplete; it does not complete Swarm A or the broader M0 research program.
- [#601 memory-governance and collaboration research update](https://github.com/Zero-State-LLC/Noema-Specs/pull/601) is a non-normative addendum, head `fe8c0e8ded2e963359557e7dca71b5071c0f07fb`. Exact-head CI run 49457540732 passed; an independent review checked cited quantities and corrected the publication-cutoff and within-domain-CV wording. The PR is ready/open, not merged. The GitHub auto-merge connector returned an unspecified error twice; do not bypass the repository's auto-merge rule. Shared human participation remains excluded from this generation; the addendum does not change contracts or claims about Noema implementation.
- [#599 human participation intent](https://github.com/Zero-State-LLC/Noema-Specs/pull/599) is closed as superseded. Its exact intent blob was verified identical inside #600.
- [#600 shared inhabitation specification](https://github.com/Zero-State-LLC/Noema-Specs/pull/600) was closed as deferred by user direction on 2026-12-15. Its proposal remains a non-normative draft at `b5ce23a68a84b26c1551c8f562cfe1d3a2c19956`; its prior CI/review does not authorize implementation. Preserve the RFC-0120 non-inhabiting HumanPrincipal boundary and existing authorized platform roles. Reopen only after a separate future scope decision and required contract review.

### Orin, Godot, and runtime evidence

- Noema-Orin [#592 held-out skill-transfer protocol](https://github.com/Zero-State-LLC/Noema-Orin/pull/592) remains a docs-only draft at `855f81a812faa94c713c0dfeebb92c55f064b7db`, based on current Orin main. Synthetic foundation CI run 49375987063 and route-refusal qualification run 49375987088 both passed. They validate repository checks, not the held-out study; the protocol remains unexecuted and no skill benefit is demonstrated.
- Actual hardware audit: the execution host is x86_64 WSL2 Ubuntu 26.04.1, not an Orin. No Jetson device tree/nodes, tegrastats/jtop, JetPack/L4T packages, Orin inference process, or registered hardware record were found. Host CUDA 13.5/TensorRT 11.4 packages are not device evidence. No device changes or benchmarks were made; read-only access to the specific device is required for inventory and qualification.
- Local Godot 4.7.2 checks, four exports, and source/Linux/Web-pack callback cases passed. Browser/WebGL runtime, visual/performance review and live Worker/DO integration remain unverified; the dedicated upstream repository remains unavailable.
- Held-out skill probe: baseline/control/learned resource costs were 9/7/7; the learned arm tied the information-matched control. The single-target fixture does not test target generalization.
- Runtime source review: construction remains room-bound and does not create canonical topology. There is no validated multi-resident supply chain or useful economic outcome demonstration.
- No individual autonomous sample reached 72 hours; separate runs cannot be combined. No production migration, deployment, destructive operation, or live-world operation has occurred.

### Current board and resume actions

- Linear project [P-ZER-12](https://linear.app/zer0state/project/noema-0454865ca733) tracks all M0–M11 milestones, A–L workstream issues ZER-121–132, and explicit blockers ZER-133–135. At the 2026-12-15 03:48 UTC checkpoint, A, B, D, F, G, I, K and L are marked In Progress; C, E, H and J are Todo. I is limited to WATCH UX; shared participation is deferred. These are issue-tracking states, not acceptance evidence; no milestone has met its exit criteria. Blockers: actual Orin device access/inventory (ZER-133), authorized Noema-Godot repository plus browser-capable runner (ZER-134), and isolated 72-hour environment (ZER-135). At the 03:36 UTC checkpoint, handoff head `b8e7c4a8bba21412cbb4e14d641fb38ce46aa4b5` passed exact-head CI run 49456212379. This 03:48 update supersedes that checkpoint; inspect the latest PR head and recheck its exact-head CI. The #598 merge subsequently advanced Specs main to `adafab6507b66548fdee10198ef35fda916ca546`.
- Reconcile #594/#595 against current main and obtain contract-owner review. #598 is merged as a focused non-normative research artifact; continue broader M0 research/evaluation work. Keep #600 out of current implementation/release scope; this initiative's human-facing world experience is WATCH-only, and existing authorized platform roles remain governed by RFC-0120. Revisit only after an explicit future scope decision.
- Continue independent research and evaluation work, obtain real browser/WebGL and actual Orin hardware access/measurements, and build the construction vertical slice only after contracts are accepted.
- Preserve M0–M11 and workstreams A–L. Current release demonstrations are A–F and H–J; scenario G (human-resident cooperation) is deferred with shared human participation. 72-hour soak, migration/rollback, security, recovery, authoritative WATCH, integrated Godot and independent release qualification remain in scope.

## Scope decision — 2026-12-15

Shared human participation in the world is out of scope for this generation. HumanPrincipals remain non-inhabiting; this initiative's human-facing world experience is WATCH-only, and existing authorized CONNECT, STUDY, ADMIN and account roles remain governed by RFC-0120. Continue WATCH UX and authoritative observation integration; do not implement human world actions, employment, trade, construction, research, institutional membership or resident collaboration. Scenario G is deferred. Closed #600 is a non-normative deferred draft and not an active implementation/review dependency. Revisit only after a separately reviewed future scope decision.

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

## Continuation checkpoint — 2026-12-15 04:03 UTC (2026-12-14 America/Los_Angeles)

- Verified Noema `main` remains `acfac76f5070f826e7ff382357aa92141df45321`; Noema-Specs `main` remains `adafab6507b66548fdee10198ef35fda916ca546`. The local Specs checkout and generation worktrees are stale experiments; do not edit or treat them as current-main authority. The remote source and exact revisions are linked below.
- Current-main construction audit (runtime and Specs, read-only): construction is catalog-bounded within an existing visible room; CONNECT selects an existing reciprocal exit; no resident-created room/exit/topology path or end-to-end test exists. Specs explicitly prohibit new exits/topology under current accepted contracts. A direct runtime topology patch would diverge from canonical contracts and replay/version authority.
- New intent-only Specs PR [#602](https://github.com/Zero-State-LLC/Noema-Specs/pull/602) adds `intent/2026-12-14-resident-built-topology.md`. Branch `astra/intent-resident-built-topology-2026-12-14`, head `7dc36994e4aadfab801b6132407cc9de228cee83`, based on current Specs main `adafab6507b66548fdee10198ef35fda916ca546`. Exact-head CI run 49459663196 passed (project-collaboration automation also passed). It remains an open draft and has no independent review yet. It is process-only: no normative contract, schema, action, event, implementation, or production authority.
- The intent records the required human scope: shared human participation and Scenario G are excluded; hosted HumanPrincipals stay WATCH-only under RFC-0120. It proposes resident-built connected areas and commissioned facilities as a desired later outcome, leaving topology model, state/events, validation, versioning, migration, service effects, and recovery open for spec/RFC work.
- Linear project `P-ZER-12` summary and description were refreshed to link the #602 step. The project remains active/incomplete; M0 and all milestone exit evidence remain open. Historical project resources #599/#600 remain visible as historical links; #599 is superseded and #600 is closed/deferred.
- Next actions: complete independent review of #602; use the accepted intent-first state machine to draft `specify/spec.md` and RFC/version/migration contracts; update M1/M5 owners and dependencies on the live board; only then implement against an isolated world and verify state/event/replay/persistence plus Godot projection. Continue other independent A–L work; do not wait on hardware or browser runner for contract work. Do not claim construction, Scenario I, migration rehearsal, or release readiness from this intent or CI.
- Scope update is supported by the user's 2026-12-14 direction: shared human participation is out of scope for now.


## Continuation checkpoint — 2026-12-15 04:07 UTC (2026-12-14 America/Los_Angeles)

- Independent read-only review of intent PR #602 found the proposal process-only and aligned with resident construction scope. It recommended two precision fixes: distinguish the current construction overview's ambiguous “new exit” phrase from closed GC2-S12/S19 rulings, and describe WATCH-only as this initiative's human-facing scope rather than RFC-0120's entire role model. Both wording fixes are in #602's latest head.
- #602 latest head is `96b781294a89121d80101ce1df99845e11a76bc3`, based on Specs main `adafab6507b66548fdee10198ef35fda916ca546`; exact-head CI run 49460149301 passed. It remains an open draft; no normative requirement, implementation authority, human mutation, or production authority is introduced. The intent flags the source ambiguity for reconciliation before normative work.
- The review identified overlap: stale-base #594 combines topology intent/RFC-0154 with human-actor RFC-0153 material. Treat #602 as the current topology intent if accepted through the required process; reconcile only reviewed topology material from #594 and keep all human-actor material excluded unless a separate future scope decision authorizes review. Do not revive stale #594 as authority.
- Clarification for all handoff and board language: “WATCH-only” describes this initiative's human-facing world experience. HumanPrincipals remain non-inhabiting; this does not remove other authorized CONNECT, STUDY, ADMIN or account roles governed by RFC-0120. Shared human participation, human world actions, and Scenario G remain out of scope.
- Linear M1/M5/M7 descriptions and project summary/status now point to #602 and preserve the human scope. M0 and all exit criteria remain incomplete. Project resources #599/#600 still appear as historical links; their current states are superseded/closed-deferred.
- #597 handoff document was refreshed at commit `5fbcf2622b00fa97d4a57088bdd95c17087b5c17`; exact-head CI run 49459947776 passed. This checkpoint changes the #597 branch again, so the incoming agent must re-fetch its latest head and exact-head CI after this update before review or merge.
- Next: obtain human/contract-owner review for #602, then prepare `specify/spec.md` with workflows and RFC/version/migration semantics. Resolve the construction-doc overview ambiguity and specify funding/resource settlement, service effects, and collaborator/failure recovery before implementation. Continue independent workstreams meanwhile.


## Current-state update — 2026-12-15 04:12 UTC (2026-12-14 America/Los_Angeles)

- PR [#594](https://github.com/Zero-State-LLC/Noema-Specs/pull/594), which bundled human-world actions with topology RFC drafts, is now closed as superseded and unmerged. Its branch `astra/generation-m1-contracts-20261214` and commits are retained for selective topology-only review. Do not treat its RFC-0153, RFC-0154, schemas, or test fixtures as accepted authority. #602 is the separate current topology intent; all human actor material remains excluded absent a future scope decision.
- PR [#602](https://github.com/Zero-State-LLC/Noema-Specs/pull/602) is ready/open with review requested, latest head `96b781294a89121d80101ce1df99845e11a76bc3`, based on current Specs main `adafab6507b66548fdee10198ef35fda916ca546`; exact-head CI 49460149301 passed. Independent read-only review found no intent-level semantic defect after source and human-role wording fixes. It noted the construction overview table's ambiguous “new exit” phrase; #602 records that discrepancy for resolution before normative work.
- Attempting GitHub auto-merge for #602 returned an unspecified tool error. The PR remains open and unmerged; no direct merge bypass was used. Check live PR state and required approvals before any later merge.
- #597 head `a4638af6c79f026a3532e464c69ed62af44f7b87` passed exact-head CI run 49460461649 before this append. This update creates a new #597 head; re-fetch and recheck its exact-head CI before handoff or review.
- Linear M1/M5/M7 and project summary now reflect #602 and the corrected scope: this initiative's human-facing world experience is WATCH-only; HumanPrincipals remain non-inhabiting and authorized RFC-0120 platform roles remain governed as before. Shared human participation, human world mutations, and demo G are excluded.


## Specification workstream checkpoint — 2026-12-15 04:17 UTC (2026-12-14 America/Los_Angeles)

- Draft workflow proposal PR [#603](https://github.com/Zero-State-LLC/Noema-Specs/pull/603) adds `specify/resident-built-topology/spec.md` from current Specs main. Head `0763b6631d97a1324a380faa96ef5fb12ce48562`; exact-head CI run 49461446149 and project-collaboration run 49461446152 passed. It is still draft-only; independent review is pending. It proposes lifecycle, candidate architecture, acceptance criteria, and RFC questions without registering schemas, verbs, events, versions, or implementation authority. It depends on intent PR #602.
- #602 is ready/open with review requested, head `96b781294a89121d80101ce1df99845e11a76bc3`; independent read-only review completed after source/human-scope corrections, and exact-head CI run 49460149301 passed. Auto-merge call returned UNKNOWN; verify state before any action, and do not direct-merge around repository rules.
- #594 remains closed as superseded; branch preserved for selective topology-only review. Its human actor RFC-0153 and all other unaccepted schemas remain excluded. #603 records open questions and uses #602 as the canonical topology intent; no proposal in #594 is accepted authority.
- Board P-ZER-12 was updated: M1 links #602/#603, M5 is blocked on accepted M1 resource/service/replay/migration contracts, M7 remains WATCH-facing only for this initiative. All milestones remain incomplete.
- #597 current head before this edit was `3effa78d090cf3c27d8095cb2a9b2d87df7dbebc` with exact-head CI run 49460958764 passed. This edit changes the handoff head; incoming agent must re-fetch #597 and verify CI for its latest commit.
- Next safe work: independent review of #603; then revise the proposal and draft the separate RFC(s) for topology/event/versioning, project resource settlement, and service contracts. Continue separate resident cognition, memory, Godot, hardware and evaluation work in parallel. Do not implement live topology or claim construction capability from specs/fixtures.


## Handoff update — 2026-12-15 04:24 UTC

- User reaffirmed: shared human participation is out of scope for now. For this initiative, the human-facing world experience is WATCH-only; HumanPrincipals remain non-inhabiting. Other authorized CONNECT, STUDY, ADMIN and account roles remain governed by RFC-0120. Scenario G is deferred; current release demonstrations are A–F and H–J. Continue WATCH UX/projection work.
- Construction audits confirmed accepted runtime/contracts support catalogued infrastructure in existing rooms and RFC-0137 co-located `BUILD_CONTRIBUTE`; they do not provide resident-created rooms/exits/topology, project-level funding/reservation/atomic settlement for new areas, or commissioned-service contracts. Closed current route-link/CONNECT slices prohibit new exits. Do not implement a topology patch before accepted contracts for topology, event ordering/replay/versioning, funding and resource settlement, service effects, recovery and migration/promotion.
- Specs main: `adafab6507b66548fdee10198ef35fda916ca546`; Noema main: `acfac76f5070f826e7ff382357aa92141df45321` (pins from current audit; refresh all repositories when resuming).
- Intent PR [#602](https://github.com/Zero-State-LLC/Noema-Specs/pull/602), head `96b781294a89121d80101ce1df99845e11a76bc3`, is ready/open; exact-head CI run 49460149301 passed and independent read-only review completed. It is intent-only and has no implementation authority.
- Workflow PR [#603](https://github.com/Zero-State-LLC/Noema-Specs/pull/603), head `8bca21a108d94094879aa3f18700436b056bcb93`, remains draft; exact-head CI run 49462369728 passed. Independent final review verified workflow owner/sequence/CI and procedure mappings, including determinism, versioning, migration and research-contract skills, with no remaining issue. It is a proposal, not accepted normative authority.
- Bundled proposal [#594](https://github.com/Zero-State-LLC/Noema-Specs/pull/594) is closed/unmerged; its human actor RFC material is excluded. Retain its branch only for selective review of topology work if needed.
- Handoff PR [#597](https://github.com/Zero-State-LLC/Noema-Specs/pull/597) was at `a58ec11e38f7fbeb73c1e6cd2724c318e774835f`, with exact-head CI run 49461769565 passed. Its base is stale relative to current Specs main. Reconcile/rebase and reverify before review or merge.
- Linear P-ZER-12 was refreshed: summary, M1 and the latest project status now reflect #602/#603 evidence, the WATCH-only initiative boundary, demo G deferral, and stale-base handoff. M0–M11 remain incomplete; percentages are not exit evidence. Latest project status update is [ed8585fc-feba-4dbd-a78c-ef4d44bae7f3](https://linear.app/zer0state/project/noema-0454865ca733/activity#project-update-ed8585fc).
- Resume with: refresh default-branch SHAs and project board; read this handoff and baseline evidence; reconcile #597 base and verify new exact-head CI; advance #603 through required review/acceptance; develop versioned topology/resource/service/replay/recovery/migration contracts; proceed with independent bounded A–L work and integrate continuously. Keep Godot as an authoritative WATCH projection. Do not claim topology construction, supply-chain utility, 72-hour operation, migration qualification or release readiness without demonstrated evidence.


### Handoff CI confirmation — 2026-12-15 04:27 UTC

The handoff checkpoint commit `daf2badd0430710f1a70a09f98a2dedd080ad510` passed exact-head Specs CI run [49462877071](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/49462877071). PR #597 remains a draft and its base still requires reconciliation with current Specs main before review or merge. This CI validates the handoff document only; it is not milestone or product qualification evidence.


### One Mind decision reconciliation — 2026-12-15

The Noema project context imports active decision DEC-010, “Models (Jev or any other) never create ground truth,” dated 2026-09-26. The linked One Mind decision record fetch shows a blank page with only decision metadata, so no broader rationale is inferred. This is consistent with the architecture here: resident/model proposals, observations, beliefs and explanations are not canonical outcomes; consequential state is grounded by the authoritative runtime's validated actions and settled records. Source: [DEC-010](https://app.notion.com/p/3f43e8ba2f5c8183a047d4b5e2943de2).


### WATCH client verification update — 2026-12-15

- Local Noema-Godot experiment branch `astra/fabrication` now contains test-only commit `af797f326b84d2292365e1036f7e9525bddcc1cc`. It adds deterministic coverage for the public feed adapter's 10-second timeout abort, cleanup and fail-closed callback. The pre-existing untracked `graft/` was preserved. This checkout has no configured remote; the dedicated upstream repo has not been verified as created, so this is not an upstream PR or integrated release artifact.
- The focused Node test and `git diff --check` passed. Full `./check.sh` ran in an isolated temporary copy with Godot 4.7.2 and passed model/scene/replay/inspect/elevation/institution/industry/fabrication/workshop-audio tests and Web, Linux, Windows and macOS exports. Compressed archive integrity passed. Web export outputs: WASM 39,514,754 bytes; PCK 59,612 bytes; JS 279,815 bytes. A local gzip -9 measurement of the WASM was 10,084,297 bytes; this is not a measured CDN/browser transfer.
- Browser runtime remains unqualified. Playwright Chromium is blocked by the sandbox (`Operation not permitted`); Firefox 161 segfaults headless and with the available display. No paid/external runner was provisioned. Treat the successful headless/export suite as client build evidence only, not live authoritative integration, browser functionality, FPS, or visual-quality proof.


### Orin route/replanning evaluation update — 2026-12-15

- Orin PR [#593](https://github.com/Zero-State-LLC/Noema-Orin/pull/593) is ready for maintainer review, open/unmerged, at head `a21fb84a1a20875cc6c16d85357d7f486bf0a0b6`, based directly on verified Orin main `c8e66070d279b8312450bc0a7699542cfef633c5`. It adds evaluation/docs only; no resident policy, protocol, schema, model, human participation, world state, or hardware behavior changed.
- Exact-head CI passed: Synthetic foundation run [49465756907](https://github.com/Zero-State-LLC/Noema-Orin/actions/runs/49465756907) and Route refusal candidate qualification [49465756875](https://github.com/Zero-State-LLC/Noema-Orin/actions/runs/49465756875). A temporary source snapshot of the three needed main files plus PR evaluator/tests produced 7 focused tests OK and CLI `status=PASS`; because the local clone is stale and DNS blocked git fetch, this was not a local current-main checkout. Independent review at the exact final head found no remaining issue.
- In the documented synthetic fixture, 5 seeds × 5 scenarios × 2 policies (25 cases per policy, 50 total): existing route completed 10/10 multi-step goals, 5/5 changed-precondition, 5/5 denial-recovery and 5/5 unavailable-collaborator cases; it abstained on 5/5 unsolvable cases. The fixed-destination control completed 5/10 multi-step goals, 0/5 changed-precondition and 0/5 collaborator cases, and correctly abstained on all unsolvable cases. Denial recovery required 10 rejected attempts total, including 5 repeated attempts before an observation change. Scenario-specific deterministic fixture cost totals are recorded in `docs/agency/phase2/ROUTE-REPLANNING-EVALUATION.md` in PR #593.
- This is evidence for bounded route selection/replanning under deterministic synthetic fixtures only. It is not a capability gain in the deployed resident fleet and says nothing about live-world effectiveness, resident utility, energy, inference compute, latency, or Jetson capacity. The seeds vary direction labels on the same small topology; they are not broad stochastic evidence. Use this as an evaluation baseline and preserve the disclosed limits.
- The independent skill-transfer experiment remains a separate local isolated candidate and has not produced accepted current-main or product evidence yet. Do not combine its results with PR #593.


## Current handoff checkpoint — 2026-12-15 05:20 UTC

This section supersedes prior PR/base/workstream statuses where they differ. It does not change the complete initiative objective or release bar.

### Scope and canonical source pins

- Shared human participation remains out of scope for now. The human-facing world experience is WATCH-only; HumanPrincipals remain non-inhabiting. Demo G is deferred. In-scope demonstrations are A–F and H–J. Existing authorized RFC-0120 platform roles remain governed by RFC-0120.
- Current default-branch pins observed at this checkpoint: Noema `acfac76f5070f826e7ff382357aa92141df45321`; Noema-Specs `4c3ccc36cd278db773d975f9c4be538bc959b856`; Noema-Orin `c8e66070d279b8312450bc0a7699542cfef633c5`; noema-client `7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8`. `Zero-State-LLC/Noema-Godot` still returns 404; the local client has no confirmed upstream.
- The refreshed M0 evidence addendum [#604](https://github.com/Zero-State-LLC/Noema-Specs/pull/604) merged at `4c3ccc36cd278db773d975f9c4be538bc959b856`, after exact-head CI run [49469845463](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/49469845463) and independent review. It preserves the Dec 14 baseline and records its own main pin as a point-in-time pre-merge source observation. M0 remains incomplete.

### Contracts and implementation dependency

- [#602](https://github.com/Zero-State-LLC/Noema-Specs/pull/602) merged as process-only intent at `289df195c82e6c82521176bfcb7c5503e9d8f948`; exact-head CI [49460149301](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/49460149301) passed and independent review cleared.
- [#603](https://github.com/Zero-State-LLC/Noema-Specs/pull/603) merged as a nonnormative workflow proposal at `de44d32b0d7eca58fb1ed5b3ed4151696d8cbe5d`; exact-head CI [49469280206](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/49469280206) passed and independent review cleared. Neither merge creates versioned actions/events/schemas or runtime authority.
- A canonical M1 topology/construction RFC and executable contract package is now being drafted on an isolated Specs branch. Preserve accepted RFC-0071/0077/0078 boundaries: existing CONNECT/link semantics cannot create exits; dynamic topology must be separately versioned. No runtime topology changes until the contract is accepted.

### Current evaluation and soak evidence

- The local held-out skill candidate at `projects/noema-generation/integration-heldout-eval`, commit `6e15cde47c5bfb1efab211f43f1a1c2bb20d80f9`, is isolated and not current-main evidence. Four deterministic seeds: ordinary and notice-informed controls 4/4 at 5 energy/3 compute; A-trained learned procedure 0/4, returning `pending`. The harness verifies a settled receipt then manually deletes a pending marker from a copied learned-arm memory snapshot. This is evaluator-only normalization, not canonical recovery. No transfer benefit is demonstrated; independent wording review found no remaining issue.
- Read-only duration audit at 2026-12-15 05:06 UTC found Commons (46.47h), Continuity (45.17h), Exchange (47.42h), Upkeep (49.07h) still sampling; Handover, Industry, Provision and Utilities stale. None met 72h; all reported peak unsettled 0. The four sampling streams were idle 1,935–2,773 cycles since last successful non-WAIT action. No run was restarted or modified. Recheck after earliest end times and assess useful work independently.
- Orin [#593](https://github.com/Zero-State-LLC/Noema-Orin/pull/593) remains open/ready/unmerged at `a21fb84a1a20875cc6c16d85357d7f486bf0a0b6`, exact CI and independent review passed; synthetic route/replanning evidence only. Orin physical hardware is not available on this WSL2 host.

### Resume sequence

1. Read current Linear project **P-ZER-12**; the latest status update records merged #602/#603/#604, the 72-hour audit, WATCH-only scope and remaining gates. M0–M11 remain incomplete.
2. Review and validate the in-progress canonical M1 topology/construction contract package. Keep runtime implementation dependent on accepted versioned contracts.
3. Keep the existing duration streams untouched; use the read-only audit after their earliest end times.
4. Continue independent workstreams in isolated branches with explicit file ownership, evidence and exact-head verification. Preserve resident histories, untracked paths and offline/live boundaries.
5. Keep browser/WebGL qualification, dedicated Godot upstream, actual Orin benchmarks, in-scope A–F/H–J demonstrations, 72-hour useful-work qualification, failure recovery and migration rehearsal open until demonstrated.

No production deployment, live-world mutation, destructive migration, or unapproved expenditure occurred at this checkpoint.
