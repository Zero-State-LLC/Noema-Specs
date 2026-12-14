# M0 baseline evidence register — 2026-12-14

This is a bounded engineering baseline, not a release qualification. It records the current remote default-branch commits queried through GitHub, the local experimental checkouts used for work, and the evidence available in this workspace. Local experimental commits are not treated as upstream or deployed state. No production action, data migration, deployment, or trial restart occurred.

## Repository baseline

| Repository | Remote default branch / SHA | Local checkout / SHA | Evidence and qualification status |
|---|---|---|---|
| `Zero-State-LLC/Noema` | `main` `acfac76f5070f826e7ff382357aa92141df45321` | `astra/generation` `aade6a5f84151b087809ba1de8be78bd66bb8d7b` | Remote metadata confirms a live Worker pin in the latest commit. Local integration artifacts exercise pinned Worker subsets; this is not a fresh full-current-main or hosted-runtime qualification. |
| `Zero-State-LLC/Noema-Specs` | `main` `4268334b3442396285f127049961b0a3a2039e15` | `astra/continuity` `93dbe941f2eed63b5e3faa08b781e9fc08f061ac` | Local checkout is stale. M3 proposal is independently based on the remote SHA in draft PR [#595](https://github.com/Zero-State-LLC/Noema-Specs/pull/595); exact-head CI passed at `23ae769e394d0978fb82156237e3af3032fa3174` (run `49214922592`). Draft status means no accepted canonical contract yet. |
| `Zero-State-LLC/Noema-Orin` | `main` `c8e66070d279b8312450bc0a7699542cfef633c5` | `astra/keeper` `9198dde680afd6dce8f1a6c49b17b55df5551a07` | Local candidate is not rebased or tested against current remote main. Its isolated memory-provenance focused tests passed, but full suite had loopback-dependent failures/errors in this executor. Do not treat its branch or test result as current-main qualification. |
| `Zero-State-LLC/noema-client` | `main` `7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8` | Local observation bridge based on older SDK `b25f4bd`; candidate tree SHA `32a547823483669fe0a1c8f20f94fd44bb1f2fa3` | Candidate focused tests passed (81), but candidate has not been rebased/retested on current remote main. |
| `Zero-State-LLC/Noema-Godot` | GitHub repository lookup returned 404; no remote default branch/SHA | Local `astra/fabrication` `54d3cd5dace8f266bb7f27c608c926b0a2d9552b` | The Godot client currently exists as a local checkout, not a confirmed GitHub repository. Creation is an initiative requirement; available GitHub operations in this environment do not expose repository creation. Local work can continue, but there is no upstream release history to reconcile. |

The integration harness source baseline for the earlier local trials was `astra/object-live` at `7afe6287ea6205318a7cb1da491821dd95913f98`; the fresh `./qualify.sh` run below used the later tested commit `3ffbf1ce0e8dbeb21f6dd1167a8f6c63340e5f11`. Both are local experimental commits, not upstream or deployed state. `research.md` is a prior focused research/evaluation proposal; it explicitly labels proposed comparisons as unmeasured. Repository and local commit identities must be refreshed before any later release decision.

### Current authoritative runtime boundary

Read-only source inspection of Noema `main` at `acfac76f5070f826e7ff382357aa92141df45321` found that the Worker supports nine closed infrastructure classes in existing rooms. `BUILD.CONSTRUCT` checks location, occupancy, permissions, and resources, and settles canonical events. `CONNECT` can link a route entity only to already-existing reciprocal exits; it does not create rooms or exits. Production is bounded regeneration at existing stock nodes, not a complete resident-built supply chain. See remote [`construction.ts`](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/construction.ts), [`world-actions.ts`](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/world-actions.ts), and [`world-do.ts`](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/world-do.ts).

This is consistent with accepted Specs [RFC-0077](https://github.com/Zero-State-LLC/Noema-Specs/blob/4268334b3442396285f127049961b0a3a2039e15/rfcs/RFC-0077-archive-annex-cycle.md), which scoped construction to existing geography. The local annex trial uses a custom integration candidate; it does not change the remote-main runtime fact. Dynamic topology is proposed in draft [M1 PR #594](https://github.com/Zero-State-LLC/Noema-Specs/pull/594) and remains unaccepted and unimplemented. Runtime topology settlement, held-out geometry, and hosted recovery are still release gates.

## Fresh local qualification evidence

### Godot checkout

- Command: `./check.sh` in the local Noema-Godot checkout.
- Result: exit 0 on Godot `4.7.2.stable.official.ed1daf0bf`.
- Checks: public browser adapter test; import; projection, scene, replay, inspection, elevation, institution, industry, fabrication, and workshop-audio headless suites; Web, Linux, Windows, and macOS exports; Web runtime asset/thread checks; macOS package integrity.
- Export sizes: Web WASM 39,514,754 bytes; PCK 59,612; HTML 5,337; JS 279,815; Linux executable 73,579,032; Windows executable 109,268,480 plus 59,612 PCK; macOS ZIP 59,703,060.
- Expected editor socket diagnostics were recorded during import/export and filtered by `check.sh`; this does not imply a browser failure or browser success.
- Not established: actual WebGL2 browser startup/rendering, hosted reconnect behavior, human usability, visual quality, GPU/FPS performance, signed native binaries, or a public Noema-Godot repository. The existing integration ledger records loopback restrictions before browser startup; no browser evidence is inferred from exports.
- Existing headless profile evidence in `Noema-Godot/profile-results.json` is a scene-application comparison, not FPS or GPU evidence; see the read-only audit summary in this workstream.

### Integrated local qualification

- Command: `./qualify.sh` from this integration harness at commit `3ffbf1ce0e8dbeb21f6dd1167a8f6c63340e5f11`.
- Result: exit 0. The script rebuilt the pinned local Worker candidate; passed autonomy (7), supply (2), annex (4), relief (3), field participation (5), cooperative governance (4), industry (4), and recall (2) Node test cases; passed the SDK unittest suite and generation-contribution receipt validator; ran the Godot import/headless scene suites and Web/Linux/Windows/macOS exports; and replayed, rewound, and verified fresh utilities, annex, departure, cooperative, and industry recordings.
- The trial recordings were generated under private `/tmp/noema-*` directories. They contain synthetic principals and local state; they are not hosted-world or human usability evidence.
- The four-seed patrol comparison (`canyon-29`, `foundry-1`, `saffron-7`, `harbor-77`) reported identical costs and action sequences for the notice-informed and learned variants: 7 energy, 3 compute, condition 100, actions HARVEST/MOVE/REPAIR. The baseline used MOVE/MOVE/HARVEST/MOVE/REPAIR and 9 energy. This demonstrates that the current skill flag did not add measurable benefit over the informed nonlearning control on this scenario. It does not establish held-out transfer.
- A fresh isolated held-out skill probe at integration commit `0d651805f85ab2ec53df9c6e67de8205555699ca` (evaluation harness commit `50a639f4f77efbd6ad9f7f3b352e57c28522807f`) reproduced the same 9/7/7 energy comparison. The learned procedure safely abstained on a different genesis and admission-only synthetic changed-target/site/source probes; no altered probe was submitted to the Worker. The fixed fixture has only one canonical repairable target, so valid target transfer could not be tested. The probe used deterministic local policies, no inference, and fresh temporary SQLite stores. It demonstrates scoped reuse and rejection behavior, not a learning gain or generalization.
- The run exercised the local pinned candidate set, not current remote `main` for every repository, and does not qualify hosted authorization, production settlement, external human play, browser rendering, Orin hardware behavior, general procedural expansion, or the 72-hour gate.

### Persistent operation

Fresh `python3 -B duration_audit.py` in this checkout returned exit 1 because qualification gates are unmet. At the latest observation (`2026-12-14 04:58 UTC`), four isolated studies remain `sampling`; four are `stale`; none has passed 72 hours. For the four sampling profiles, the audit reported:

| Profile | Elapsed seconds | Cycles | Last non-WAIT cycle | Current idle cycles | Duration gate |
|---|---:|---:|---:|---:|---|
| Commons | 80,403.64 | 1,250 | 67 | 1,183 | false |
| Continuity | 75,718.68 | 1,092 | 604 | 488 | false |
| Exchange | 83,884.41 | 1,355 | 28 | 1,327 | false |
| Upkeep | 89,834.68 | 1,412 | 217 | 1,195 | false |

Each reported zero unsettled events. Duration and settlement integrity alone do not establish useful autonomous work. Do not restart, merge, or mix these pinned trial histories.

Follow-up read-only `python3 -B duration_audit.py` at `2026-12-14 18:42 UTC` returned exit 1. The same four studies remained sampling and four were stale; none had passed 72 hours. The active studies reported:

| Profile | Elapsed seconds | Cycles | Last non-WAIT cycle | Current idle cycles | Unsettled peak |
|---|---:|---:|---:|---:|---:|
| Commons | 129,824.05 | 2,073 | 67 | 2,006 | 0 |
| Continuity | 125,139.26 | 1,915 | 604 | 1,311 | 0 |
| Exchange | 133,304.71 | 2,178 | 28 | 2,150 | 0 |
| Upkeep | 139,256.36 | 2,235 | 217 | 2,018 | 0 |

This adds elapsed time only; all four remain mostly idle since their last non-WAIT action. Useful-work and stability gates remain open.

## Scenario evidence map

Because the integration checkout has no remote, its original test code, logs, and SQLite stores are not directly fetchable from this PR. The sanitized source review notes are now archived under [`local-reports/`](local-reports/), with original report digests; their scope and provenance are indexed in [LOCAL-TRIAL-ARCHIVE-2026-12-14.md](LOCAL-TRIAL-ARCHIVE-2026-12-14.md). These are narrative records, not raw receipt data or rerunnable source. The following evidence remains bounded and is distinguished from release proof:

| Required demo | Current bounded evidence | Missing for release claim |
|---|---|---|
| A — autonomous construction | Fixed annex/Yard builds, local authoritative events, topology/replay and process restart checks ([annex review](local-reports/annex-review.md), [Yard review](local-reports/yard-review.md)) | General site/design selection, collision/structural validation, resource-funded construction under varied seeds, hosted settlement, and durable service utility. |
| B — supply chain | Bounded scripted production/stocking ([autonomy and supply verification](local-reports/autonomy-verification.md), [Foundry review](local-reports/foundry-review.md), [maintenance review](local-reports/keeper-review.md)) | Endogenous demand, net useful output, attributable consumption/benefit, sustained viability and costs. |
| C — collaborative recovery | Controlled builder departure and reassignment ([relief review](local-reports/relief-review.md), [patrol review](local-reports/patrol-review.md)) | General obstacle classification, negotiation/replanning, broader collaborator failures and diverse tasks. |
| D — skill development | Persisted repair procedure lowered measured cost 9→7 ([patrol review](local-reports/patrol-review.md)) | A notice-guided nonlearning control also scored 7; no incremental skill-learning advantage or broad held-out transfer. |
| E — institutional formation | One fixed cooperative/service trial ([cooperative review](local-reports/cooperative-review.md)) | Succession, authority revocation, longevity, load, benefit comparison and hosted continuity. |
| F — autonomous maintenance | Bounded maintenance trial with documented resource tradeoffs ([keeper review](local-reports/keeper-review.md)) | Continuous service under endogenous degradation/demand and net benefit against a passive baseline. |
| G — human-resident cooperation | Scripted local guest input while world continued ([field review](local-reports/field-review.md)) | Real human usability, authenticated hosted guest, and end-to-end participation review. |
| H — world expansion | Fixed additional rooms with connected local topology and replay ([annex review](local-reports/annex-review.md), [Yard review](local-reports/yard-review.md)) | Generalized dynamic topology generation, adversarial invalid-layout cases, and held-out expansion. |
| I — 72-hour operation | Four separate live sampling trials, none yet at the duration gate ([duration evidence](LOCAL-TRIAL-ARCHIVE-2026-12-14.md#participation-duration-and-recovery)) | 72 hours plus useful-work, stability, pathological-behavior, memory-growth and recovery gates. |
| J — failure recovery | Local process termination/reopen/replay checks ([annex review](local-reports/annex-review.md), [cooperative review](local-reports/cooperative-review.md), [autonomy archive](LOCAL-TRIAL-ARCHIVE-2026-12-14.md#participation-duration-and-recovery)) | Network partition, ambiguous remote commit, multi-service outage, hardware restart and hosted recovery. |

## Research and uncertainty

The archived local research synthesis [research.md](local-reports/research.md) evaluates Generative Agents, Voyager, Reflexion, MemGPT, SOTOPIA, Contract Net, blackboards, TERMES, AI Economist, and organizational/cybernetic ideas. It defines paired tests with independent runtime oracles and scopes claims to the environments studied.

A focused current literature update adds three useful evaluation cautions:

- [AMA-Bench (2026)](https://arxiv.org/abs/2602.22769) studies memory on agent-environment trajectories and reports limitations involving causal/objective information and similarity retrieval. For Noema this motivates tests over linked observations, goals, actions, settled consequences, and corrections. The paper evaluates memory QA; it does not demonstrate durable world agency.
- [LongMINT (2026)](https://arxiv.org/abs/2605.18565) stresses interference from interconnected, frequently updated information and aggregation across evidence. This motivates historical as-of queries, contradictory updates, cross-session restarts, and multi-source questions. Its benchmark does not establish Noema-specific memory performance.
- [Vending-Bench 2](https://andonlabs.com/evals/vending-bench-2) adds long-running supplier negotiation, delayed deliveries, and adversarial quotes. [Epoch AI's review](https://epoch.ai/benchmarks/vending-bench-2/review) flags changing live supplier inputs and a time-step structure that constrains agent turns. It also reports flaws in the simulated environment that agents can exploit to inflate final-balance scores, and provider-dependent context accounting and truncation that complicate model comparisons. Noema should therefore evaluate conserved resources and realized services, waiting time, downtime, fairness/rights, and total costs, with adversarial exploit checks—not ending balance alone.

These are evidence-informed requirements, not claims that Noema has implemented them. This baseline is not a systematic literature review or an Orin hardware benchmark.

Unknown or unverified: deployed runtime identity and configuration, production storage and rollback state, actual NVIDIA Jetson model/OS/driver stack, device inference throughput and power/thermal behavior, current end-to-end latency/cost, current full-main test results across all repositories, browser-hosted rendering, visual quality by independent human review, and the existence/configuration of a Noema-Godot upstream repository.

## Next evidence-producing actions

1. Reconcile local Noema, Orin, client and Specs worktrees to the remote SHAs above before porting or integration. Preserve every experiment store and resident history.
2. Run paired, multi-seed topology generalization and held-out skill-transfer trials with the research oracles in `research.md`; do not present scripted controls as learning.
3. Qualify the Web export on an actual WebGL2 browser host and gather independent visual/usability review.
4. Continue the existing duration streams without resetting them; require useful-work and stability gates in addition to wall time.
5. Inspect hardware and deployment inventories before any NVIDIA optimization claim or operational migration.
