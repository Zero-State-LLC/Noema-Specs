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

### Planning, memory evaluation, and coordination

- **OBSERVED — HTN planning (SHOP2).** SHOP2 describes a domain-independent Hierarchical Task Network planner using methods to decompose compound tasks and search over primitive actions. Its paper details temporal and metric planning features. The planner’s behavior depends on the encoded domain methods and world model. [SHOP2 paper, JAIR 2003](https://doi.org/10.1613/jair.1141)
- **OBSERVED — GOAP in game AI.** Orkin describes goal-oriented planning over a symbolic game state and actions with preconditions/effects for real-time game agents. This is a bounded game-AI result, not evidence of open-ended or long-horizon agency. [Orkin, Symbolic Representation of Game World State (AAAI workshop paper)](https://cdn.aaai.org/Workshops/2004/WS-04-04/WS04-04-000.pdf)
- **INFERRED — planner comparison.** Compare HTN, symbolic GOAP, receding-horizon planning, and persistent goal/agenda planning on identical runtime affordances and budgets. HTN may fit known project structure while reactive planning repairs local steps, but adopt a hybrid only if repeated trials show better settled completion, recovery, and cost than current-main controls. Validate each step and replan from fresh authoritative observations.
- **OBSERVED — long-horizon memory benchmarks.** MemBench evaluates effectiveness, efficiency, and capacity; AMA-Bench evaluates memory in agentic tasks and appears in PMLR’s ICML 2026 proceedings; LongMINT, also titled MINTEval, is listed as a NeurIPS 2026 paper and tests multi-target interference and changing information in long contexts. Their stated scopes differ and none is an authoritative world simulator. [MemBench, ACL Findings 2025](https://aclanthology.org/2025.findings-acl.989/), [AMA-Bench, ICML 2026](https://proceedings.mlr.press/v306/zhao26bs.html), [LongMINT / MINTEval, NeurIPS 2026 author listing](https://joykirat18.github.io/), [arXiv version](https://arxiv.org/abs/2605.18565)
- **INFERRED — memory evaluation.** Adapt benchmark probes for recall, updating, interference, and cost, while checking facts against canonical event history and testing whether memory improves settled world tasks. Do not treat answer accuracy on synthetic trajectories as proof of continuity or factuality in Noema.
- **OBSERVED — Contract Net Protocol.** Smith’s protocol defines task announcement, bid submission, and award among nodes in a distributed problem solver. Later cooperative-systems work discusses extending that negotiation protocol. The cited papers establish protocol designs, not that contract-net allocation is optimal or robust for Noema. [Smith 1980](https://doi.org/10.1109/TC.1980.1675516), [cooperative extension](https://doi.org/10.1109/ISIC.1998.713764)
- **OBSERVED — stigmergy and blackboards.** An empirical Wikipedia study reports associations between clustered edits, participation, and information quality in open collaboration. A recent LLM multi-agent blackboard paper proposes a shared workspace with iterative role selection; it is early task-specific evidence. Neither result establishes transfer to a persistent simulated civilization. [Zheng et al. 2023](https://doi.org/10.1080/07421222.2023.2229119), [blackboard architecture preprint](https://arxiv.org/abs/2507.01701)
- **INFERRED — coordination comparison.** Compare contract-net allocation, shared blackboards, stigmergic local traces, and institution-led coordination under identical agents, topology, work, resources, and failure schedules. Measure settled completion, total time/cost, load concentration, duplicate work, failure reassignment, and sensitivity to stale or misleading claims. If using shared project boards, give each claim provenance and scope, enforce authorization and expiry, and prevent one central coordinator from becoming mandatory.

### Organizational cybernetics and autopoiesis

- **OBSERVED — Viable System Model (VSM).** VSM proposes cybernetic conditions for organizational viability. Schwaninger and Scheef empirically tested its strong theoretical claim using survey and quantitative analysis and report support for their hypotheses. This evidence does not establish that any specific hierarchy or Noema institution will be effective. [Schwaninger & Scheef 2016](https://doi.org/10.1080/01969722.2016.1209375)
- **CONCEPTUAL / CONTESTED — autopoiesis and semantic closure.** Autopoiesis originated as a theory of self-producing living systems. Applying it to social organizations is contested, including debate over operational definition and empirical testability. Do not claim Noema residents or institutions are literally autopoietic without an operational definition and evidence. [Scheper & Scheper, critique of autopoiesis (1996)](https://doi.org/10.1002/bs.3830410101), [social-system debate](https://doi.org/10.1111/j.1468-5914.2004.00256.x)
- **INFERRED — institutional evaluation.** An institution should be evaluated by whether persistent records, roles, and rules produce measurable service outcomes and survive member turnover. Test service continuity, response to scarcity/failure, legitimacy and distributional effects, and succession or dissolution. Institutional persistence alone is not evidence of utility.

### NVIDIA Jetson Orin research boundary

- **OBSERVED — current official support information.** NVIDIA’s TensorRT Edge-LLM support matrix lists Jetson Orin as an official target on JetPack 7.2 with CUDA 13.2 and the JetPack-provided TensorRT package; it lists FP16, INT8, and INT4 model compute. The documentation says Orin does not perform FP8/FP4 model compute, while an FP8 KV-cache path converts values for FP16 attention. This is vendor compatibility information for a specific stack, not evidence about Noema’s device. [Official support matrix, accessed 2026-12-15](https://github.com/NVIDIA/TensorRT-Edge-LLM/blob/main/docs/source/user_guide/getting_started/support-matrix.md), [NVIDIA overview](https://nvidia.github.io/TensorRT-Edge-LLM/overview.html)
- **INFERRED — qualification gate.** Inventory the actual Orin module, JetPack/L4T, CUDA, TensorRT, driver, power mode, memory, thermals, models, and running services before selecting an inference runtime. Benchmark quality, latency, throughput, memory, power, and thermal stability on the installed stack. Do not assume TensorRT-LLM compatibility, infer compatibility from another JetPack release, or select quantization/batching before measuring. Resident capacity remains unmeasured until a device is accessible.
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

- Nau et al. (2003), *SHOP2: An HTN Planning System*, JAIR 20:379–404, DOI 10.1613/jair.1141.
- Orkin (2004), *Symbolic Representation of Game World State: Toward Real-Time Planning in Games*, AAAI Fall Symposium workshop paper.
- Wang et al. (2025), *MemBench: Towards More Comprehensive Evaluation on the Memory of LLM-based Agents*, ACL Findings 2025.
- Zhao et al. (2026), *AMA-Bench: Evaluating Long-Horizon Memory for Agentic Applications*, Proceedings of Machine Learning Research 306, ICML 2026.
- Lee et al. (2026), *LongMINT: Evaluating Memory under Multi-Target Interference in Long-Horizon Agent Systems* (also published as *MINTEval*), NeurIPS 2026; arXiv:2605.18565.
- Smith (1980), *The Contract Net Protocol: High-Level Communication and Control in a Distributed Problem Solver*, IEEE Transactions on Computers C-29(12), DOI 10.1109/TC.1980.1675516.
- O. Shehory and S. Kraus (1998), *Issues in Cooperative Systems: Extending the Contract Net Protocol*, DOI 10.1109/ISIC.1998.713764.
- Zheng et al. (2023), *Stigmergy in Open Collaboration: An Empirical Investigation Based on Wikipedia*, DOI 10.1080/07421222.2023.2229119.
- *Exploring Advanced LLM Multi-Agent Systems Based on Blackboard Architecture* (2025), arXiv preprint 2507.01701.
- Schwaninger & Scheef (2016), *A Test of the Viable System Model: Theoretical Claim vs. Empirical Evidence*, DOI 10.1080/01969722.2016.1209375.
- Scheper & Scheper (1996), *Autopsies on Autopoiesis*, Behavioral Science 41(1), DOI 10.1002/bs.3830410101.
- Mingers (2004), *Can Social Systems be Autopoietic? Bhaskar's and Giddens’ Social Theories*, DOI 10.1111/j.1468-5914.2004.00256.x.
- NVIDIA, TensorRT Edge-LLM official support matrix and overview, accessed 2026-12-15 (mutable vendor documentation).

- Park et al. (2023), *Generative Agents: Interactive Simulacra of Human Behavior*, arXiv:2304.03442.
- Shinn et al. (2023), *Reflexion: Language Agents with Verbal Reinforcement Learning*, NeurIPS 2023.
- Packer et al. (2023), *MemGPT: Towards LLMs as Operating Systems*, arXiv:2310.08560.
- Wang et al. (2023), *Voyager: An Open-Ended Embodied Agent with Large Language Models*, arXiv:2305.16291.
- Zhou et al. (2024), *SOTOPIA: Interactive Evaluation for Social Intelligence in Language Agents*, arXiv:2310.11667.
- Wang et al. (2024), *SOTOPIA-π: Interactive Learning of Socially Intelligent Language Agents*, ACL 2024.
- Zheng et al. (2022), *The AI Economist: Taxation policy design via two-level deep multiagent reinforcement learning*, Science Advances 8(18):eabk2607, DOI 10.1126/sciadv.abk2607.
- Sun et al. (2026), *Agent Planning Benchmark: A Diagnostic Framework for Planning Capabilities in LLM Agents*, arXiv:2606.04874 (preprint; verify publication status before relying on it as peer-reviewed evidence).

