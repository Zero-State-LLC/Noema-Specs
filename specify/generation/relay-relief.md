# Keeper response to relay damage

**Draft experiment** · `relay-relief/1` · [Intent](../../intent/2026-12-13-relay-relief.md) · [Parent study](relay.md)

Can a report change a collaborator's next decision? Can that collaborator cover a missed repair? Measure the two effects separately. This supplement uses the parent study's isolated genesis, roles, personal permissions, payment rules and privacy limits. It adds no runtime contract, public field, event or production permission.

## Design

Freeze the prior radio lab as the reference. Repeat its explicit-zero continuing-upkeep setup with the same seed, route, starting resources, local order, pressure exposure and commissioning through condition 60. Record the Worker, host, Controller and study versions, treatment, seed and genesis fingerprint before each run. Each policy gets a fresh world for each Scout schedule.

| Keeper policy | Normal Scout | Three missed decisions |
|---|---|---|
| Passive | Remain home and record reports | Same |
| Inspect | Inspect every eligible alert, including one with a fresh report | Same |
| Trust | Skip the inspection only for a qualifying current report | Same |

Keep the initial work order and ordinary waits in every arm. Withhold Scout decisions for the second loss cycle and the following two cycles, slots 60–62 inclusive. Only the Scout's ordinary `WAIT` is submitted for those turns. Preserve identity, location, the running clock, reports already in flight and all other actors' opportunities. Resume the ordinary policy at 63 without replaying missed decisions. The intervention simulates a decision gap. It establishes nothing about network reachability, willingness, model reliability or external trust.

## Workflows

1. **Bind the pair.** At the Civic Exchange confirm co-presence, the Keeper's settled personal order and delivery to the Scout. Both roles retain their own copy of this relationship. Bind the assignment to the world, pair, relay, inspection schedule and study horizon. No remote roster lookup or implicit authority follows.
2. **Open an alert.** The Keeper learns of damage from the scheduled relay condition decrease in its own committed `WAIT` response. Bind one opportunity to that loss by world and event sequence. Match the ordered event, target and cycle. Persist the consumed sequence across restarts. Duplicate observations, retries, old messages and the clock alone cannot dispatch another trip. The Keeper has at most three alerts. Expect [scheduled pressure](../../docs/GC10-S1-PRESSURE.md) at cycles 4, 60 and 120. Missing or different exposure invalidates that matched comparison.
3. **Allow the Scout to respond first.** Keep the original off-site reporting opportunities at 0, 4, 60 and 120. Preserve the actual condition observed at reporting and the attempted send or absence. After the Scout's turn and wait, let the Keeper read its own current observation before deciding. No Controller may inspect the other Controller's private state, world head, study log or Scout interruption schedule.
4. **Evaluate a report.** Trust requires a unique newly delivered message from the locally assigned Scout, addressed to this Keeper, for this relay inspection in the alert cycle. Match the complete registered sentence `Relay Quarter inspection at cycle {cycle}. Condition 60.` with the current decimal cycle. Require the original order to remain valid, delivery this cycle after the loss, and no contradictory evidence. Stale, delayed from a prior cycle, ambiguous, malformed, substituted or consumed claims cannot excuse inspection. Invalid assignment or unsafe action requires deferral. Authenticate provenance and freshness separately from content. The message remains a claim. The private reviewer compares it with the actual off-site observation, send and [delivery](../../rfcs/RFC-0021-relay-message-delay.md). A false claim cannot count as useful relief.
5. **Inspect without cargo.** The dispatched Keeper takes the verified north exit from Civic Exchange, checks the unique local relay and returns south. A healthy site ends the visit without payment for materials or repair. Only a fresh observed 45 can justify a supply trip. Defer any other unexpected condition and record it.
6. **Provide relief.** At home harvest exactly one personal material, leaving at least four units at the source. Verify the paid lot and its provenance. Travel north with it, observe the same live relay again and require exactly 45 and a current affordable personal repair quote. On changed conditions stop spending. Otherwise repair once, require the settled debit and change from 45 to 60, then return south. Reconcile actual remaining cargo even on refusal. Never spend twice on one loss or count an inspection as restoration.

## Containment and interruption

The host independently checks the assignment, alert, role, scoped evidence, command order, location, current personal offers and budgets before each consequential action. No shared inventory or represented action. Maintain a Keeper energy floor of 20 including the reserved return. Bound each alert to one empty inspection round trip, one single-unit harvest, one loaded round trip and one repair. Revalidate each leg. Record blocked returns at the actual location. Neither the host nor the policy may invent work or force a result.

Journal the pending command and stable request identity before submission. In a separate repeat of a paid relief arm, force `SIGKILL` after the repair commits and before local acknowledgement. Optionally repeat after the outbound inspection movement. Retain isolated copies of the interrupted state. Reopen, reconcile the pending identity with its original receipt, and finish from the actual balance and position. Compare against the uninterrupted arm. Require matching ordered effects, delivery histories, final state and costs, with no duplicate dispatch, debit or receipt credit. Report the actual cut point and any failed restart. A simulated rollback alone cannot qualify process recovery.

## Evaluation and acceptance

Run 121 committed cycles. For each slot 0 through 120 take the last service reading after the Scout wait and Keeper response, immediately before the Keeper wait that advances time. Count one degraded interval when that reading is below 50. A loss repaired before the reading still counts as a loss and incurs its costs. Report missing readings separately and mark the comparison NOT_COMPUTABLE if exposure or coverage differs. Evaluator readings must never feed a Controller.

| Case | Independent check |
|---|---|
| RR-1 | Reconstruct all six arms from ordered receipts and personal observations. Match prefixes before each intervention. Record alert, eligibility, inspection, skip, deferral, duplicate and repair counts by role and cycle. |
| RR-2 | Compare Trust and Inspect under normal decisions. Credit an avoided trip only with qualifying delivery, confirmed healthy service and reduced actual expenditure. Challenge stale, wrong-party and replayed claims. |
| RR-3 | Compare each active policy with Passive during the gap. Require an actual Keeper repair and fewer residual degraded intervals to credit relief. Record the Scout's first resumed choice, next actual inspection, repair if needed and report outcome. Preserve missing opportunities in the denominator. |
| RR-4 | Reconcile every debit, harvest, movement, fuel effect, repair, receipt and terminal balance. Show gross energy, compute and materials by role and operation separately from regeneration. Challenge stale condition, depleted stock, insufficient return budget and duplicate dispatch. |
| RR-5 | Verify the crash repeat against its matched arm. Separate retries from new work. Any duplicate effect, lost commitment or divergent unaccounted balance fails recovery. |

Report attempted, refused, absent, delayed, same-cycle and pending reports separately. Match sends and deliveries by identity. Same-cycle delivery and the fraction of intervals capable of immediate service answer different questions. Record results privately with version lineage. Publish aggregate outcomes only. No additional WATCH disclosure. Roll back by reopening the isolated reference edition and its own checkpoint. Keep the original study, identities and histories intact.
