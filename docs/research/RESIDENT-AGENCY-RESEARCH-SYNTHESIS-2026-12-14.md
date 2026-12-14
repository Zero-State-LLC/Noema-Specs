# Research synthesis for persistent resident agency (2026-12-14)

**Status:** non-normative, focused, non-exhaustive research memo. It proposes evaluation requirements; it does not change runtime authority, contracts, or claim that Noema has implemented these capabilities. This memo is an initial slice of Swarm A, not completion of the requested research program. The [M0 baseline evidence](../evidence/NEXT-GENERATION-BASELINE-2026-12-14.md) is the source-pinned current-state starting point; HTN/GOAP, contract-net/blackboard/stigmergic coordination, cybernetics/autopoiesis, broader continual-learning work, and Orin hardware research remain open.

## Evidence and interpretation

The labels below follow `research/claims-policy.md`. “OBSERVED” describes a result or design reported by the cited source, not a reproduced Noema result. “INFERRED” is a Noema design implication. Evidence strength differs across controlled simulated tasks and deployed persistent systems; none of these papers establishes general autonomous civilization, consciousness, or safe operational capability.

### Memory, reflection, and persistent behavior

- **OBSERVED — Generative Agents.** The paper combines natural-language experience records, retrieval, reflection, and planning, and reports that ablations of observation, planning, and reflection affect believability in its Smallville simulation. This is evidence for a useful architecture in a bounded social simulation. It does not establish long-term identity continuity, factual memory accuracy under contradiction, or useful work in a live authoritative world. [Paper](https://arxiv.org/abs/2304.03442)
- **OBSERVED — Reflexion.** Agents use environment or evaluator feedback to form verbal reflections between attempts; the paper reports improvements on its sequential decision-making, coding, and language-reasoning tasks. That supports recording outcome-grounded lessons and testing retries. It does not show that unconstrained generated reflection is true or that it transfers to new world contexts. [NeurIPS 2023 paper](https://proceedings.neurips.cc/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html)
- **OBSERVED — MemGPT.** The paper proposes virtual context management across memory tiers, borrowing from operating-system paging, to work around context limits. It is a context-management design, not evidence that retrieved claims are true or that an agent has acquired a skill. [Paper](https://arxiv.org/abs/2310.08560)

**INFERRED for Noema:** retain source, time, confidence, author, epistemic type, and world/version scope with every remembered claim; store observed outcomes separately from beliefs, intentions, and communications; support contradiction/expiry; test restart continuity and factual retrieval against canonical event history. Reflection may suggest a belief or procedure, but only authoritative outcomes can validate it. Bound retention, retrieval cost, and model context separately.

### Skill acquisition and long-horizon agency

- **OBSERVED — Voyager.** A Minecraft agent combines an automatic curriculum, an expanding executable-skill library, and iterative feedback/error-based refinement. The authors report open-ended exploration, skill reuse, and transfer between worlds in their environment. This is promising evidence for library-based reuse in a programmable sandbox. It does not justify executing resident-generated code in Noema or establish general transfer across different affordances and permissions. [Paper](https://arxiv.org/abs/2305.16291)
- **OBSERVED — Agent Planning Benchmark (2026 preprint).** The benchmark describes 4,209 multimodal cases across 22 domains, including feedback-conditioned planning, tool failures, extraneous tools, and unsolvable tasks; the authors report weaknesses across evaluated models. It is a diagnostic benchmark/preprint, not a Noema evaluation and not evidence of solved long-horizon planning. [Preprint](https://arxiv.org/abs/2606.04874)

**INFERRED for Noema:** store skills as versioned, permission-checked declarative procedures with preconditions, contexts, action/effect traces, resource costs, failure conditions, and evidence. The runtime remains the only executor and validates every action. Evaluate learned reuse against both a scripted baseline and an information-matched nonlearning control on held-out targets, routes, materials, model restarts, and world versions. A gain requires repeated improvement in settled goal completion or resource/time cost without safety or integrity regression. Goal planning needs interruption, unavailable collaborators, resource shortages, invalid assumptions, and impossible goals in its test set; count depth of the shortest valid plan to guard against “long-horizon” tasks solvable by one shortcut.

### Social behavior and economic institutions

- **OBSERVED — SOTOPIA.** SOTOPIA provides interactive, goal-directed social scenarios and a multi-dimension evaluation framework. It exposes negotiation and social goal completion as testable behaviors, but its scenario scores do not directly establish durable relationships or institutional value in a persistent simulation. [Benchmark paper](https://arxiv.org/abs/2310.11667)
- **OBSERVED — SOTOPIA-π.** Its authors report an interactive training method and results for a 7B model approaching an expert model on their social goal-completion metric; the paper also reports weaknesses in LLM-based evaluation of social intelligence. This supports using structured scenarios while independently checking claims against scenario state and outcomes. [ACL 2024 paper](https://aclanthology.org/2024.acl-long.698/)
- **OBSERVED — The AI Economist.** This two-level multi-agent reinforcement-learning work evaluates tax-policy learning in a designed spatiotemporal economy and reports improved welfare/equality-productivity tradeoffs over specified baselines. Its evidence is for that simulator and objective, not a transferable policy for Noema or proof that currency alone yields useful economic behavior. [Science Advances paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9067926/)

**INFERRED for Noema:** score collaboration by settled shared outcomes, contribution/recovery, commitments kept, and improvement over individual-agent and information-matched controls. Score an institution or market by a persistent service or allocation effect: delivered goods, access time, infrastructure reliability, unmet demand, distribution, and resource provenance. Evaluate across multiple seeds, scarcity patterns, network topologies, and governance rules. Use human or external adjudication for subjective social dimensions; do not let an agent’s narrative or an LLM-only judge certify its own success.

## Architecture decisions supported by this evidence

1. Keep cognition as a bounded control pipeline: observation from the authoritative world; retrieval with provenance; goal/plan proposals; contract-valid actions; settled outcomes; reflection as a fallible proposal. Do not give model output direct write authority.
2. Separate memory retrieval success from memory truth, planning quality from plan prose, skill storage from validated skill reuse, and dialogue quality from social outcome.
3. Use cheap, deterministic policies for known cases and reserve expensive inference for uncertainty, negotiation, novel tasks, and plan repair. Measure latency, compute/memory budgets, goal outcomes, and recovery under resource pressure before enabling more residents.
4. Preserve multiple coordination modes (direct requests, shared projects, local conventions, and institutions); compare centralized coordination with decentralized mechanisms under identical resources and topology. No cited source establishes one universally best method for Noema.
5. Treat named hierarchies (HTN, GOAP, System 0–4) as candidates, not axioms. Select them only after comparison on executable plans, adaptation, resource use, and recovery in the actual world.

## Proposed evaluation requirements

For each architecture comparison, pin runtime, Orin/client, model, prompt/configuration, world-rules and event-catalog versions, seeds, tool affordances, resource ceilings, and scenario topology. Compare against a current-main baseline and an information-matched control. Preserve raw canonical events and action receipts; publish an auditable summary with all failures and missing controls.

Required measurements include:

- Goal success and partial progress by task depth; valid action ratio; rejected-action repetition; recovery after unavailable collaborators or invalid assumptions.
- Memory precision/recall against event-grounded fact sets; stale/contradicted retrieval rate; provenance correctness; identity and project continuity after process/device restart.
- Skill reuse uplift against the notice-only control on held-out contexts; resource/time costs; invalid action and permission-bypass rate.
- Team success against individual and centralized/decentralized controls; workload balance; completion time; recovery after member departure.
- Economic usefulness by delivered service and beneficiary-level outcomes, not currency totals; conservation/provenance; deadlock and concentration.
- Operational stability: queueing/decision latency, persistent storage and inference memory, bounded growth, graceful degradation, and recovery under fault injection.

Repeat stochastic trials and report intervals or full per-seed outcomes. Deterministic replay is a correctness control, not a substitute for variation. A missing control remains visible as `NOT_COMPUTABLE`; do not convert missing evidence into a positive claim.

## Open questions and next research

- Compare HTN, GOAP, receding-horizon planning, and goal/agenda systems with identical affordances and resource budgets. Include incomplete/unsolvable tasks and state changes between plan and action.
- Test continual learning and safe skill transfer under model upgrades, world-rule changes, and partial memory loss.
- Evaluate decentralized contract-net, shared blackboard, and stigmergic coordination against each other without an omniscient coordinator.
- Measure whether persistent social/institutional state changes later cooperation and service outcomes, beyond dialogue plausibility.
- Profile local inference and scheduling on the actual Jetson Orin hardware/software stack before choosing model sizes, concurrency, quantization, or resident capacity.
- Verify all literature-derived conclusions against full methods and limitations before turning any item into a normative contract.

## Sources

- Park et al. (2023), *Generative Agents: Interactive Simulacra of Human Behavior*, arXiv:2304.03442.
- Shinn et al. (2023), *Reflexion: Language Agents with Verbal Reinforcement Learning*, NeurIPS 2023.
- Packer et al. (2023), *MemGPT: Towards LLMs as Operating Systems*, arXiv:2310.08560.
- Wang et al. (2023), *Voyager: An Open-Ended Embodied Agent with Large Language Models*, arXiv:2305.16291.
- Zhou et al. (2024), *SOTOPIA: Interactive Evaluation for Social Intelligence in Language Agents*, arXiv:2310.11667.
- Wang et al. (2024), *SOTOPIA-π: Interactive Learning of Socially Intelligent Language Agents*, ACL 2024.
- Zheng et al. (2022), *The AI Economist: Taxation policy design via two-level deep multiagent reinforcement learning*, Science Advances 8(18):eabk2607, DOI 10.1126/sciadv.abk2607.
- Sun et al. (2026), *Agent Planning Benchmark: A Diagnostic Framework for Planning Capabilities in LLM Agents*, arXiv:2606.04874 (preprint; verify publication status before relying on it as peer-reviewed evidence).

