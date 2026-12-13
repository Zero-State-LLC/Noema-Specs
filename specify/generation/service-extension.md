# Generator stewardship experiment v1

Builds on [bounded reactivation](restart.md). Orin #542, Godot 1d0f743, Worker 65da31a. Explicit local opt-in. Human and fleet permissions remain unchanged.

## Need and decision

In the original experiment a buyer starting at 54 cannot reach 76 from four grants of four. The fifth draw comes due at the original outage boundary. Compare two independent interventions. Keep their values in host configuration, fixed for the whole run. Hold on mismatch after goal formation.

* A longer plan allows six draws within eighteen cycles from first observed availability. Retain the personal offer, cooldown, resource and outcome checks. Stop on loss or reserve attainment.
* After reaching its own reserve and two confirmed draws, the operator can monitor for the original twelve-cycle service window. Require prior creation, restoration, sale and demand evidence. Require current condition at most 38 and at least eight wear beyond its own draws. Record observation sequence, cycle and wear. Usage does not identify the other users or prove outstanding demand.

When the personal repair quote lacks material, the operator may perform one equipped harvest, then must recheck the quote. One repair spends three energy, two compute and one unit, raising condition by fifteen and renewing the twelve-cycle service term. Require separate receipts for subsequent fuel. No new message, repeat repair, ownership transfer or hidden authority. Rejection must leave settlement atomic. Repeat delivery must preserve the same receipt.

## Acceptance

Compare four isolated arms with canyon-29. Check at cycle 80 and separately through 170 rounds. Verify equivalent history at the decision boundary, actual payments, draw spacing, goal state, rejection and retry. Public replay distinguishes availability, repair, distinct draws and expiry without private claims about participants or prices.

| Plan | Repair | Buyer energy | Operator energy | Service cycles | Condition at loss |
|---|---|---:|---:|---:|---:|
| Original | Off | 70 | 78 | 12 | 38 |
| Longer | Off | 70 | 78 | 12 | 38 |
| Original | On | 70 | 78 | 21 | 53 |
| Longer | On | 78 | 78 | 21 | 49 |

Only the combination reached both targets. Each repair arm required an additional three harvested units, three compute and three tool condition. The operator temporarily fell to 74. The two surplus fuel units recovered four energy. Repair alone conferred no additional realized energy benefit. The later outage remains. One deterministic seed cannot establish general effectiveness.

## Upgrade boundary

Rehearsal admits only a stopped pre-request Restart pair with matching identity, genesis, roster, seed, Worker hash and unchanged controller dependencies except restart_policy. Require no pending outcome, outbox, open settlement or active restart goal. Advance only on a private copy, changing paired policy metadata atomically. Reject either half alone. Compare all retained source rows and identities. Roll back by reopening the untouched pre-upgrade pair under its original binary. This procedure excludes hosted records, in-flight goals and merging writes after divergence.
