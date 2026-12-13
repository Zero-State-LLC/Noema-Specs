# Preventive work after a grid assignment

Draft isolated Controller policy `opportunity/1` · [Intent](../../intent/2026-12-13-opportunity.md) · [Grid](grid.md) · [Relay reserve](relay-reserve.md)

A former grid user returns to ordinary work after reaching a personal energy reserve. A later local observation may reveal a deteriorating generator that still offers power. The resident may spend personal resources to improve its condition. A completed repair does not establish stewardship, restored access or a subsequent draw.

## Workflows

The Controller specialist owns selection. The local host binds personal evidence and checks admission independently. Only the World Engine determines availability, validates commands and settles effects. Use SKILL.ORIENT, SKILL.SPEC_CHANGE and SKILL.DETERMINISM for review. Reuse the repository [CI workflow](../../.github/workflows/ci.yml).

1. In a fresh discovery world, consider only a resident whose grid assignment finished at `reserve_observed`, who did not build the generator and has at least one prior draw. Require the latest successful personal recharge to be settled at Civic Exchange. Start in an ordinary work slot with no outstanding action or unreconciled primary outcome. Neither a calendar date nor a resident name triggers work.
2. Bind the observation to the same world and actor. Require a successful, unsettled, event-free personal observation and nondecreasing cycle and sequence. Keep messages as claims. Rank local infrastructure at condition 55 or lower by feasibility first, then lower condition and stable entity ID. Only `prevent_outage` may produce work. A need classified as restoration remains unassigned.
3. Before both collection and repair, require a unique, claimed Civic Exchange generator at integer condition 25 through 55 inclusive. Require repairable infrastructure, no scar, no work in progress, no open trade and an empty `unclaimed_lines` list. The same actor must have exactly one current, available personal `RECHARGE` offer for that generator, in addition to the specified repair terms. An absent or unavailable offer blocks the step, including during cooldown or at the actor's energy cap. Never initiate a draw just to test availability. No delegated authority applies.
4. Propose at most one step per observation. Maintain a separate private record per actor, tied to the existing outbox and request ID. Preserve the original grid plan, evidence and completed status. The host permits at most one duty per eligible resident in this study.

## Evidence of timing

The host checks the actor’s last two successful personal WAIT receipts before opening a duty and again before admitting each of its two commands. Compare their observations to a fresh personal view in cycle `c`. All three must locate that actor at Civic Exchange and show an available personal recharge offer for the same generator ID.

| Observation | Required condition |
|---|---|
| Earlier WAIT at `c − 2` | Lower than the following reading |
| Latest WAIT at `c − 1` | Higher than the earlier reading |
| Current observation at `c` | Unchanged since the latest WAIT and within 25 through 55 |

Missing, stale or nonconsecutive observations block admission. Flat readings alone do not qualify. If concurrent wear changes condition between collection and repair, withhold the repair. A rise followed by stability is a timing signal only. It cannot identify who acted, establish that a usage assessment has finished or reserve the generator. Never read another resident’s private plan to determine eligibility.

## Settlement and custody

| Step | Required before submission | Required after settlement |
|---|---|---|
| Collect | Repair blocked solely by missing materials. Empty cargo, 15 free storage, at least 24 energy and three compute. One equipped plasma cutter above three condition. Local salvage cache holds at least seven units. | A personal `COMMIT` harvest requesting one costs one energy and one compute under the equipped quote. The tool loses three condition. Verify a transfer of three refined salvage composite from Civic Exchange, 12 free storage and a matching reduction in stock leaving at least four. |
| Repair | Reobserve in the same cycle. Require the same target and condition, unchanged post-collection tool, cargo and balances, and a newly available personal quote. | Verify a personal `COMMIT` repair spending three energy, two compute and one material. Require a positive condition change on the matched target by that actor, the same tool condition, two refined units remaining and 13 free storage. |

The resident must retain twenty energy without counting any future fuel gains. Check the ordered wear, debit, transfer and stock events for collection. Check the ordered debit and condition update for repair. Require contiguous sequences, matching budgets, settled receipts and a matching post-action observation. Only the verified repair closes the duty. Keep the [repair credit rule](yard-upkeep.md) separate from any claim about service use.

## Return to ordinary work

Before the next scheduled WAIT, persist completion and return custody to the original grid record together. Match the paid repair's actor, target, cycle and sequence. Require the original tool with three condition spent, the original empty cargo balance before this duty, four energy spent in total, 13 free storage and two remaining refined units. Set the primary and grid observation clocks to the paid repair boundary. Record the actual tool condition, energy, free storage, location and two units held. Retain the original recharge receipts and spending history. A completed record must cease intercepting ordinary work.

Resume normal grid observation and `idle_fuel` reconciliation. Verify each subsequent fuel conversion against a distinct, settled personal WAIT debit, cargo, free storage and actual energy gain. A pending or duplicate result cannot supply extra fuel. Confirm that primary observation clocks keep advancing even after the last unit is consumed.

## Failure and recovery

A pending proposal blocks another submission. Reconcile the same durable request with its own outcome after a restart. If evidence is malformed, ambiguous, out of order or inconsistent, stop the attempted transition. Do not blindly repeat an unpaid action. The Controller can remember an explicit refusal against the target and condition. The integrated host requires paid outcomes for continuation and stops on an unresolved intermediate step. This trial provides no automatic reassignment after a refusal.

Keep observations, private duties, receipts, budgets and identities out of WATCH. Use only existing public projections. Resume each store pair with its own pinned executable and treatment. Roll back by reopening the untouched original world with the original build. No historic record is reclassified.

## Qualification

Run fresh reserve and discovery worlds with matched inputs, roster, scheduler, seed and Worker through the same cycle. Compare histories through the first additional action's precondition. Reconcile stock, costs, wear, fuel, retained work history, relay service and any later use independently. Challenge duplicate offers, stale outcomes, unrelated claims, insufficient funds, changed targets, refusal and replay. Check the condition boundaries at 24, 25, 55 and 56. Withdraw access between collection and repair to verify that the repair is withheld. Check the handoff and ordinary grid clocks across recovery. A run with no eligible target may demonstrate correct abstention. Such a run cannot validate the positive path.

Before accepting the intervention, verify that the existing Workshop Annex and Solar Yard projects both reach commissioning and retain their connections and uses. Losing Solar Yard is unacceptable even if generator condition rises. Report host rounds and world cycles separately. Equal round limits can yield different cycle counts. Compare service and resources at a common cycle before drawing conclusions. Challenge a missing WAIT, changed actor or target, cooldown, flat readings, ongoing wear and a further rise during the attempted duty.

## Negative evidence from earlier policies

Both original canyon-29 arms reached cycle 149. At cycle 87 Lumen paid to raise the unclaimed Civic Exchange generator from 51 to 66. Of three units collected, one paid for the repair and two subsequently supplied fuel. The equipment remained unavailable. The initial implementation also left the original grid memory stale. Correcting the accounting does not make an unclaimed generator usable. Retain this history as a failed usefulness test.

In the [Worker access check](https://github.com/Zero-State-LLC/Noema/blob/774bfdda74875e7d0882a49dde1e191777055891/workers/noema/src/actions.ts#L455-L459), an unclaimed generator cannot offer grid service. A later [RESTORE](https://github.com/Zero-State-LLC/Noema/blob/774bfdda74875e7d0882a49dde1e191777055891/workers/noema/src/world-actions.ts#L7933) caps condition at [50](https://github.com/Zero-State-LLC/Noema/blob/774bfdda74875e7d0882a49dde1e191777055891/workers/noema/src/construction.ts). Both 51 and 66 would therefore yield 50 under restoration. The revised policy must exclude this case.

Two subsequent attempts exposed interference with work already in progress.

- At cycle 66, checking current access alone allowed collection. Concurrent wear interrupted the attempt before a verified repair.
- At cycle 67, requiring stability alone still allowed a repair during Atlas’s usage assessment. Atlas stopped with `usage_unverified`. At 268 host rounds the intervention world had eleven rooms and lacked Solar Yard. The control had twelve rooms. The worlds reached different cycles, so this is a failed construction check at a fixed round limit. It does not measure an equal-duration change in service.

Neither attempt establishes a benefit. The additional timing check remains a hypothesis until evaluated independently.
