# M0 research update: governed memory and collaboration value (2026-12-15)

**Status:** Non-normative research addendum to [the resident-agency synthesis](RESIDENT-AGENCY-RESEARCH-SYNTHESIS-2026-12-14.md). It adds studies not covered by that memo and translates them into proposed Noema evaluations. It changes no contract, runtime behavior, resident policy, or release acceptance. No Noema experiment is reported here.

## Evidence labels

**OBSERVED** describes results reported by a cited publication, not a reproduced Noema result. **INFERRED** identifies a candidate design or evaluation implication for Noema. No cited benchmark establishes persistent autonomous civilization, world-level utility, safe deployment, or the correct number of Noema residents.

## Long-lived memory must be governed, not only retrieved

- **OBSERVED — Memora (Findings of ACL 2026).** Memora evaluates remembering, reasoning, and recommendation across conversations spanning weeks to months. Its authors introduce Forgetting-Aware Memory Accuracy (FAMA), which penalizes use of obsolete or invalidated memory. In evaluations of four models and six memory agents, they report frequent reuse of invalid memories and failures to reconcile evolving information. This adds lifecycle mutation and selective forgetting to retrieval accuracy as explicit evaluation concerns. The study uses personalized dialogue traces; it does not measure event-sourced world memory or persistent resident identity. [ACL Anthology paper](https://aclanthology.org/2026.findings-acl.1337/)
- **OBSERVED — TimlMemBench (Findings of EMNLP 2026).** The benchmark separates a canonical-pool QA control from raw-native memory-system evaluation. Its package includes 208 reviewed samples, 1,566 sessions, 1,715 questions, and 1,821 memory-governance or activation cases. The authors report that raw-native systems are less stable on lifecycle updates, scope and boundary control, provenance recovery, activation, and restraint than QA accuracy alone suggests. The benchmark is English/Chinese dialogue data, not an authoritative world simulator. [ACL Anthology paper](https://aclanthology.org/2026.findings-emnlp.507/)

**INFERRED — Noema evaluation extension.** A resident memory test should check whether an agent:
1. recalls a still-valid claim with source, time, scope, and confidence;
2. updates or marks a claim superseded after a contradictory canonical event;
3. avoids reuse after a claim is revoked, expired, or made private to another context;
4. refrains from retrieving or communicating a true but irrelevant or unauthorized fact; and
5. distinguishes world-observed facts from resident inference, intention, and reported speech.

Keep memory quality checks separate: answer correctness, provenance correctness, lifecycle correctness, scope compliance, justified activation/restraint, and resource cost. Ground truth for world facts comes from authoritative event history and permissions, not a generated explanation. Include an information-matched control that receives the same valid facts without learned/consolidated memory, plus stale-memory and conflicting-event fixtures. Report per-case errors and cost; do not collapse them into a single memory score.

These are evaluation recommendations, not a proposal for new schema fields. Any new canonical memory lifecycle or privacy semantics require contract review.

## Collaboration should be selected and measured

- **OBSERVED — MultiAgentBench (ACL 2025).** It evaluates task completion and collaboration/competition with milestone-based indicators across interactive tasks and tests star, chain, tree, and graph coordination. In its reported research setting, graph topology performs best; cognitive planning improves milestone achievement by 3% in that benchmark. These findings are conditional on its tasks, models, and measurement procedure; they do not identify a universally best topology or demonstrate persistent collective work. [ACL Anthology paper](https://aclanthology.org/2025.acl-long.421/)
- **OBSERVED — capability and coordination (Nature Machine Intelligence, 2026).** A controlled study compares single-agent and four multi-agent architectures across 260 configurations, six agentic benchmarks, and three model families while holding prompt, tools, and compute ceilings constant. It reports that single-agent baseline capability predicts whether coordination helps or hurts, and models coordination overhead rather than treating communication as free. The fitted selection model selects the best architecture in 87% of held-out configurations under within-domain cross-validation. These are results on the evaluated task/model set, not a rule for Noema's resident population or persistent civilization. The paper also notes that two benchmark adapters did not reproduce their upstream harnesses exactly. [Nature Machine Intelligence paper](https://www.nature.com/articles/s42256-026-01268-y)

**INFERRED — Noema evaluation extension.** Preserve the distinction between (a) whether multiple persistent residents are necessary for a world outcome and (b) whether a particular LLM task benefits from spawning several reasoning agents. Resident identity, commitments, specialization, and independent histories are world properties; task-level coordination topology is an architecture variable. Do not use task benchmark results to remove residents or centralize world authority.

For project and collaboration trials:
- Derive milestones from settled runtime state transitions, accepted work receipts, resource settlement, and service outcomes. An LLM-generated milestone judgment is not sufficient evidence.
- Compare a resident acting alone, decentralized collaboration, and institution/project-coordinated collaboration where all are valid; pin the same world, goals, tools, resources, compute ceiling, and scenario seed.
- Record completion, useful outcome, elapsed world time, inference/communication cost, repeated or conflicting actions, work distribution, failure reassignment, and recovery.
- Include cases where collaboration is necessary (distinct capabilities, location, or simultaneous obligations) and cases where coordination adds no value. Measure whether the system selects a suitable mode and whether it recognizes when collaboration is blocked.
- Use milestone or causal-contribution traces only as diagnostic evidence. Validate consequential success against authoritative outcomes and report ambiguous contribution attribution separately.
- Repeat stochastic trials and preserve per-seed results. Do not infer general superiority from one topology, model, seed, or benchmark.

This preserves Noema's multi-resident civilization objective while making coordination overhead, model capability, resource limits, and actual settled contribution measurable. It does not select a project protocol or alter current runtime contracts.

## Open work for M0/M4

1. Add memory lifecycle, scope, provenance, and restraint cases to the current baseline evaluation plan; first map them to existing resident and runtime records without inventing fields.
2. Design paired collaboration trials with matched compute/resource budgets and settled-event milestones; establish individual and coordination controls.
3. Separate resident-level cooperation from inference-time multi-agent orchestration in metrics and experiment manifests.
4. Report when a test cannot distinguish true skill transfer from explicit notice, tool affordance, or a stronger model.
5. Keep all outcomes **NOT_COMPUTABLE** until an experiment is run with pinned code, model, configuration, world, seeds, and replayable event evidence.

## Sources

- Uddin et al. (2026), “From Recall to Forgetting: Benchmarking Long-Term Memory for Personalized Agents,” Findings of ACL 2026. [DOI: 10.18653/v1/2026.findings-acl.1337](https://aclanthology.org/2026.findings-acl.1337/)
- Zhou et al. (2026), “TimlMemBench: A Diagnostic Benchmark for Governed Use of Long-Term Memory in Dialogue Agents,” Findings of EMNLP 2026. [DOI: 10.18653/2026.findings-emnlp.507](https://aclanthology.org/2026.findings-emnlp.507/)
- Zhu et al. (2025), “MultiAgentBench: Evaluating the Collaboration and Competition of LLM agents,” ACL 2025. [DOI: 10.18653/v1/2025.acl-long.421](https://aclanthology.org/2025.acl-long.421/)
- Kim et al. (2026), “Capable language models can outgrow the benefits of collaboration,” *Nature Machine Intelligence* 8, 1157–1172. [DOI: 10.1038/s42256-026-01268-y](https://www.nature.com/articles/s42256-026-01268-y)
