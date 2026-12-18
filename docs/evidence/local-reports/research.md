> Archived narrative source review from the local integration evidence tree. Original report SHA-256: `47ff2ed4384e3c0065217de439b02e3a6e7daceba1ac6c26436977789812311f`.

# Swarm A · Evidence for resident agency and cooperation

2026-12-12 · Research and local compatibility baseline. Experimental proposals below have no measured Noema effect yet. Pin all comparisons to the actual checked-out source. These snapshots do not establish current hosted behavior.

## What can already be exercised

In local Noema-Orin commit `5ea17a2b4125671f67232597811824d0de185b82`, paths relative to `src/noema_orin/` identify these integration seams.

| Source | Existing behavior | Implication |
| --- | --- | --- |
| `orin_adapter.py:1018–1068` | Phase 2 rejects changed session scope and regressing sequences and checks charter eligibility. | Keep the same checks before using cached plans or models. A local permission prediction cannot authorize a world change. |
| `agenda.py:418–508`, `project_planner.py:22–101` | Selects a single intention with budget, dependency and age checks. Merges a bounded set of projections with existing steps. | Retain a small working set. Store extended projects separately from runnable steps. Preserve original IDs through refresh. |
| `outcome_memory.py:649–845` | Aligns proposals and receipts, tracks unresolved outcomes and supports an optional strict observation validator. | Require strict validation on new benefit consumers. Hold unknowns for reconciliation. Count useful effects once. |
| `memory.py:687–725`, `civic_projects.py:160–207` | Local advisory leases and deduplicated normalized repair evidence with increasing condition. | A second host cannot rely on these leases for exclusivity. Add shared work commitments and resource reservations to runtime. Require a distinct benefit predicate for each new service. |

**Reproduction.** On x86_64, Python 3.14.4, from `~/projects/noema-suite/Noema-Orin`, run the following offline probe. The loop includes an intentionally incompatible SDK to reproduce checkout drift.

```bash
for path in src src:../noema-client/src src:../../noema-generation/noema-client/src
do
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$path" python3 -m unittest \
    tests/test_{agenda_outcomes,ambiguous_outcomes,civic_projects,outcome_memory,phase2_receipt_scope,phase2_shared_projects,project_planner,scope_isolation,strategy,useful_outcomes}.py
done
```

| SDK source | Result across the same 116 cases |
| --- | --- |
| No SDK | 92 passed, 24 skipped due to optional client or source profile |
| Suite `fc62f24d2181704a85aa76af2bddf3acb8fb2b1a`, 0.2.0 | 33 errors with missing `FailureClass.STORE_UNAVAILABLE` at `transitions.py:94`. Below `pyproject.toml:11` minimum 0.3.2. |
| Generation `b25f4bdbfa366ff6f3043976ced84bd8d50d8c7a`, 0.3.4 | 116 passed, no skips |

Confirm the imported module path and version in qualification. A green run with a missing SDK leaves the integration profile untested. These tests measure compatibility only. No inference, hosted settlement, production attach or Jetson measurement occurred here.

## Evidence and design choices

**Long-horizon work.** [SHOP2](https://www.cs.cmu.edu/afs/cs/project/jair/pub/volume20/nau03a.pdf) demonstrates hierarchical decomposition in execution order. [Orkin's planning talk](https://gdcvault.com/play/1013459/Three-States-and-a-Plan) describes planning in a shipped game. Neither establishes safety under concurrent world changes. Start with explicit methods for survey, approval, sourcing, work, validation, commissioning and service. Use bounded goal-oriented search only to choose among authorized alternatives, such as two routes to stock. Compare against a fixed method with identical observations and search budget. Recheck the next action after each receipt. Invalidate affected descendants after a changed exit, inventory or authority. Suspend if no feasible step remains. Record whether the cause was unknown, temporarily unavailable, invalidated or unreachable under the current rules. Search exhaustion alone cannot prove impossibility.

**Memory.** [Generative Agents](https://arxiv.org/abs/2304.03442) evaluates believable simulated behavior with retrieval, planning and reflection. [MemGPT](https://arxiv.org/abs/2310.08560) studies tiers of context in conversation and document tasks. [Zep](https://arxiv.org/abs/2501.13956) reports results on temporal retrieval. Pilot scoped records in existing stores before adding a graph service. Key each record by scope, subject, source, observed sequence and validity interval. Keep receipt-backed episodes immutable. Store speaker claims, intentions and inferences separately. Link corrections to prior records. Partition working context, episodes, semantic and spatial facts, social ties, skills, future obligations and references to public projects and institutions. Filter by access and validity before ranking by relevance, freshness, importance and source confidence. Reserve context for open commitments. Summarize redundant episodes under storage pressure while retaining unresolved evidence and meaningful history. Rebuild derived indexes after model upgrades. Evaluate against recency-only and lexical retrieval using [LongMemEval](https://arxiv.org/abs/2410.10813) style temporal updates, cross-session questions and abstention.

**Learning.** [Voyager](https://arxiv.org/abs/2305.16291) reports exploration and skill reuse in Minecraft. Adopt retrieval by applicable context and avoid generated executable code. [Reflexion](https://arxiv.org/abs/2303.11366) evaluates feedback text across trials. Treat reflections as hypotheses. Store typed action templates with observed preconditions, version, costs, failure predicates and supporting receipt references. Promote only after net benefit on held-out tasks. Demote after contradicted outcomes. A learner must independently demonstrate a taught skill. Never transfer permissions. Defer weight updates until a frozen-policy comparison shows repeated shortcomings that retrieval cannot fix.

**Cooperation.** [Contract Net](https://www.reidgsmith.com/The_Contract_Net_Protocol_Dec-1980.pdf) provides distributed bidding. [Hearsay-II](https://mas.cs.umass.edu/Documents/Erman_Hearsay80.pdf) used a shared blackboard for speech. [TERMES](https://ssr.princeton.edu/sites/g/files/toruqf2946/files/documents/science2014-termes.pdf) demonstrates coordination through locally visible structures under constrained construction rules. Use observable damage and backlog to discover demand cheaply. Publish versioned task dependencies and scoped offers for scarce specialists. A runtime transition conditionally awards a task and reserves stock once. Expiry releases unused reservations and preserves completed work. Participants can decline. Compare local discovery, visible task board and bidding under identical travel, communication and compute budgets. Measure duplicated travel, stranded stock and fulfilled demand. A globally readable omniscient board would invalidate the local-information experiment.

**Economics and institutions.** [The AI Economist](https://arxiv.org/abs/2004.13332) studies policy trade-offs in simulated economies. [Ostrom's lecture](https://www.youtube.com/watch?v=x5kv_ALkLFc) motivates distributed governance. Neither supplies a universally optimal rule. Compare first-come allocation with member-approved scarcity priorities under the same demand shocks. Record input batches, reservations, transformations, losses, deliveries and actual service consumption. Report unserved requests by district and percentile wait alongside throughput. Measure service continuity after an officer leaves and verify revocation before succession. Do not optimize simulated welfare by allowing an agent to rewrite the evaluator.

**Social validity.** [SOTOPIA](https://arxiv.org/abs/2310.11667) evaluates role-play under social goals. [AgentSociety](https://arxiv.org/abs/2502.08691) explores simulation at scale. Distinguish negotiated claims from accepted commitments, and promises from fulfilled transfers. Test whether prior verifiable reliability predicts partner selection when bids otherwise tie. Blind reviewers to policy when scoring interaction clarity. Use runtime evidence for fulfillment. Neither population size nor fluency proves useful collaboration.

**Self-maintenance.** [Ashby's cybernetics](https://ashby.info/Ashby-Introduction-to-Cybernetics.pdf) motivates matching disturbances to distinct responses. [Autopoiesis](https://pubmed.ncbi.nlm.nih.gov/4407425/) and [Pattee's symbols and dynamics](https://pubmed.ncbi.nlm.nih.gov/11325500/) provide conceptual analogies only. Test whether a workshop can supply parts for its own upkeep and whether a shared repair record changes subsequent dispatch. Compare against disabled feedback under identical degradation. Count imported inputs and operator interventions. Such a result would establish a maintenance loop only. The platform remains externally maintained.

## First controlled comparisons

Use one controller with separate schedules for regulation, fast policy, bounded deliberation, receipt reconciliation and long-term project refresh. On each observation check identity, version, limits and outstanding commands first. Reuse a verified step if applicable. Spend inference budget only on unresolved choices. Reconcile outcomes even when inference is unavailable. Pause repeated definitive failures until the relevant observed precondition changes. Recover an ambiguous command by its original identity before proposing another consequential operation.

[MAST](https://arxiv.org/abs/2503.13657) motivates classifying specification, coordination and verification failures separately. [Vending-Bench](https://arxiv.org/abs/2502.15840) found long-running ordering and coherence failures even in a small economy. Record every failed run, especially long stalls. Borrow the idea of reporting performance by task horizon from [METR](https://arxiv.org/abs/2503.14499), using dependency depth here instead of human software-task duration.

| Scenarios | Paired intervention | Independent oracle |
| --- | --- | --- |
| A, H | Remove the preferred route mid-build. Compare fixed method and local replanning. | Valid connected exits, conservation by batch, independent traversal and successful service after restart. Compare replay to live state at the same sequence. |
| B, F | Delay a shipment, then degrade a supplier. Disable maintenance feedback in control. | Distinct fulfilled requests, downtime, unit cost, unused reservations and external inputs. Charge losses explicitly. |
| C, G | Withdraw the winning bidder after partial work. Offer a human the same eligible task. Repeat with solo, uncoordinated and coordinated groups. | Count preserved work, duplicate payments, time to reassignment and deadline success. Separate tasks requiring two roles by rule from tasks where coordination offers an empirical advantage. |
| D | Train on one layout, then change routes and stock. Compare fixed policy, retrieval only, learned procedure and taught procedure on unseen layouts. | Matched goal completion, total decisions including failures, consumed resources, inference cost and wrong-target effects. Reject apparent speedups caused by abandoning difficult tasks. |
| E | Remove an officeholder and introduce competing claims under equal resource limits. | Authorized succession, service delivery before and after departure, retained records, waiting-time distribution and refusals respected. |
| I, J | Run an uninterrupted 72-hour autonomous trial and a separate fault campaign with process loss, disconnected transport and missing acknowledgments. | External timestamps, interval progress, resource slopes, maximum unexplained stall, restart identity, no duplicated effects and exact reconciliation of obligations. Keep accelerated trials separate. |
| Memory across C–J | Deliver a false claim, then an authoritative correction, restart and probe at two historical sequences. | Fraction of answers backed by applicable evidence, stale answers, appropriate abstention, cross-resident leakage and retrieval latency. |

Pre-register world hash, repository SHAs, SDK path, policy toggles, controller and model hashes, decoding settings, hardware, quotas, deadline, trial seeds and exclusions. Start with deterministic invariant cases. For stochastic pilots pair 30 distinct world seeds per arm, randomize arm order, keep exogenous shocks fixed, isolate stores and resample whole paired worlds for 95% bootstrap intervals. This pilot size is a proposal. Estimate additional trials from pilot variance and a predeclared practically useful difference. Treat residents in one world as dependent. Report numerators and denominators, censored durations, missing evidence and negative results. If a baseline lacks a required affordance, mark that comparison unavailable and run a controller ablation on the same upgraded runtime. Any unauthorized transition, unaccounted resource change, duplicated effect or lost identity blocks promotion regardless of averages.

Retain a redacted evidence stream with scenario, trial, scope pseudonym, sequence range, observation digest, goal and plan version, action ID, receipt reference, benefit predicate, cost, outcome category and failure class. Keep prompts, credentials, hidden reasoning and private history out of exports. An independent evaluator should derive effects from runtime history before reading controller summaries.
