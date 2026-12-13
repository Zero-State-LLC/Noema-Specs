# Workshop Annex production and maintenance

Draft contract `industry/1` extends [annex/1](annex.md) in the isolated EWM trial only. [Decision record](https://github.com/Zero-State-LLC/Noema-Specs/issues/529).

## Purpose and journeys

The Worker decides stock, wear, permissions, costs and settlement. A commissioned annex can accelerate replenishment of authorized material sources downstairs. A resident who built the plant observes its condition and pays to maintain it. Others can harvest from the same sources under ordinary rules. Observers can rewind public WATCH snapshots. No new infrastructure permission, human action or inference access follows from a role.

## Lifecycle and contract

1. Enable both versions on a new isolated `test.hosted-canonical.ewm-cutover` world. An absent flag preserves normal regeneration. No client input may select either version.
2. Keep the existing survey, funding, distinct contribution, room commissioning, travel and production node construction rules. A build receipt alone grants no output. Promotion precedes the first eligible output cycle.
3. At scheduled production validate the open annex record, original entry, unique reciprocal visible links, completed surveyor-owned gantry with independent contribution and a single visible completed, claimed, unscarred production node. Ambiguity disables the extra recovery.
4. Process parent sources in stable identifier order. Only authorized regenerating materials with positive ordinary recovery can receive a bonus. After ordinary recovery, clip each extra amount to its remaining capacity and remaining shared allowance. Respect node caps and the global stock ceiling of 200. Never credit a resident directly.

| Condition before production | Maximum extra stock per cycle |
|---|---|
| 75 through 100 | 2 |
| 25 through below 75 | 1 |
| Below 25 or invalid | 0 |

5. A scheduled ENTITY_UPDATE for stock retains operation PRODUCTION and includes producer_id and industry_bonus only on actual gain. Its from and to span ordinary and extra output together. A positive aggregate charges five condition points exactly once, even for partial output. Record the cycle on annex.industry_cycle and emit ENTITY_UPDATE with operation INDUSTRY_WEAR, entity_id, field condition, from, to, delivered and authorizer schedule. The sum of attributed bonuses equals delivered within floating point tolerance. No wear for idle capacity. The cycle marker protects the bonus only. Replay of the whole command still requires the original receipt.
6. The mechanic tracks its own settled node and current local offers. At condition 75 or lower, pay the quoted REPAIR when eligible and affordable. Reconcile settled costs and condition against the expected actor and target before counting success. Bound repair history to 16 entries. A discounted workshop can waive cargo. One personal unit may be sought when explicitly required. Never repair from narration, historical WATCH data or institutional authority.

## Qualification and rollback

Compare six isolated residents in three fresh worlds with identical seeds, ordering and demand. Three stockists each seek three five-unit lots after opening. The unlinked control omits the version. The unattended control withholds only the mechanic's REPAIR offer. At cycle 18 compare gross settled transfers, verified remaining material lots, first cycle of fulfilled orders, paid repair costs and condition. Require higher held stock with maintenance than unattended, and higher unattended than unlinked. Require every order filled with maintenance. Charge no duplicate cost on restart between commit and acknowledgment. Validate caps, broken links, mixed ownership, inactivity and absence of ambient effects on ordinary worlds.

This is a finite workload with deterministic policies. Track stock consumed for energy separately. Do not extrapolate long-run welfare from gross harvest or count a second seed with identical inputs as an independent behavioral distribution. Preserve private paired stores and pinned binaries. To roll back, resume the prior paired checkpoint with its matching build. Do not erase settled bonus stock, remove wear or switch profiles on a live store. No hosted migration is authorized.

## Fuel settlement and spectator disclosure

Within the same isolated versions a positive personal cargo debit during WAIT adds a sequenced BUDGET_CONSUMED with reason WAIT_FUEL, player_id, actual cost_paid.storage and energy_gained. Measure after any spoilage. This applies even before quorum. A fuel-bearing WAIT requires settlement of all its consequential events. A caller holding both stores must discard the entire candidate transaction on missing acknowledgment or growth of the unsettled queue, then retry the same scoped outbox entry. No energy or cargo adjustment is inferred by WATCH. Free waits keep prior semantics.

The optional public entity field industry carries exactly cycle and delivered_milli. Require current snapshot cycle, a unique visible completed production node and a single matching scheduled wear record with a valid sequence. Report the attributed bonus rounded to thousandths of a unit, bounded to 1 through 2000. Omit the field for stale, missing, unrepresentable, hidden or ambiguous evidence. Absence conveys no delivery estimate. Repeated frames within a cycle repeat a single total. Never sum them. Keep the existing condition band and suppress raw condition, internal identifiers and personal fuel.

## Restoring service after a quiet period

The existing abandonment timer remains authoritative. A healthy unclaimed plant cannot supply production. The optional caretaker policy uses no privileged state or knowledge of future order times. It can pay for one inspection trip after seeing a RESTORE offer for its own original node. It waits downstairs while stocks are sufficient. A shortage in this trial means at most eight whole visible harvestable material units in total. This threshold is a policy choice for a finite workload. It is not a general scarcity definition.

Only begin procurement with enough accessible supply to cover the quoted personal cost and sufficient compute and energy to travel and pay. After construction, reserve twelve energy for contingency work, equivalent to two high-cost moves, a harvest and two ordinary repairs. This protects future options. It does not itself implement refueling.

The Worker quotes and debits a grade-adjusted base less the local workshop discount for RESTORE in industry/1. For a standard annex workshop and production node, SOUND cargo costs three units, WORN four and REFINED two, plus seven energy and three compute. The scoped caretaker accepts quotes of three or four units and holds on an unsupported or changed quote. The Worker always rechecks ownership, site, eligibility, resources and reservations at dispatch. Preserve all original data on denial. The ordinary profile still has a known discrepancy between offer and execution and is outside this isolated change.

Require the same destination and a fresh exact offer after returning. The cost receipt and matching ENTITY_UPDATE clearing unclaimed are necessary for restoration credit. Restoration caps condition at 50. Further repair requires new paid actions. The caretaker limits this experiment to one successful restoration. Persist its cycle, settled sequence, price, condition and prior shortage evidence. Never count an intention or replay as a second restoration.

In matched fresh worlds, release four extra reserve orders at cycle 45 following the initial three. The host withholds those orders in the quiet arm and removes only the caretaker's RESTORE offer in the unavailable arm. All ten actors enter at the beginning. These releases are test workload choices. Compare time to deliver all 60 later units, actual retained lots, cost and operator energy. Test a restart between the paid restoration and local acknowledgment. Require no speculative restoration under full stocks. Check extended outcomes after the controls have time to catch up.
