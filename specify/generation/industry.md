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

## Repeated service trial · keeper/1

This optional Orin strategy runs on industry/1 in a new isolated world. Identity, WAIT, construction, authorization, settlement and the public projection remain unchanged. The one-restoration caretaker is a comparison policy. No upgrade of a live controller or economy is implied.

1. Bind local memory to world, genesis, resident and role. Retain the production node from the resident's own settled commission. On RESTORE the host requires the same owner and target and the most recent abandonment or restoration transition to be ABANDON. The Worker enforces its own permission checks independently. An unclaimed node cannot resume delivery through REPAIR.
2. Reserve twelve energy including during construction. At or below 45 energy, descend for personal fuel. Seek at least 67 energy, buying five units from a valid harvest offer only with an empty hold and at least 16 visible whole units in total. This is a bounded heuristic. Do not assume stock replenishes on schedule.
3. The scheduler persists a settled personal WAIT_FUEL response as fuel_outcome alongside the actor checkpoint for delivery to the next decision. Require one personal WAIT, a one-unit debit and the corresponding change in cargo, free capacity and energy, capped at 80. Allow scheduled events at quorum only if contiguous and unambiguous. Never substitute an ordinary action outcome. A duplicate, conflicting or missing debit cannot create fuel credit. Recover the same request after interruption before acknowledgment.
4. After twelve cycles since the last known service, observing ten whole units arms a single inspection on a subsequent fall to eight or fewer. At 40 energy or above a shortage may interrupt charging after exhausting the current lot. The trip consumes that inspection opportunity. A fresh RESTORE quote, subsequent observed shortage and paid procurement take priority over refueling on the return leg. Require a matching second offer at the site and a new settlement before counting another restoration. Stop on changed terms. During low-energy service below condition 60 reserve energy for descent and harvest as well as contingency when paying ordinary workshop repairs.
5. Keep the last eight restoration records with their observations, the last sixteen repair records, cumulative counts and the last fuel receipt identifier. Observed offer sequences identify evidence available locally. They are distinct from the runtime ABANDON sequences. The settlement ledger remains authoritative.
6. Credit whole tool-assisted industrial harvest quantities only. Leave fractional residue in the source. Preserve the aggregate grade of remaining cargo after spoilage, repair and restoration. Never attribute a mixed or previously unknown load to the last producer.

### Matched evaluation

Enroll eighteen participants before time advances. Three initial stockists and three subsequent groups of four each request fifteen units per actor. Release the later groups at cycles 45, 90 and 135 in the host only. Compare the keeper against the original caretaker under identical scheduling and against a keeper without later orders. Stop at cycle 180. Require three separate restorations with renewed demand, none in the quiet arm, all later orders filled by the horizon and at least twelve energy remaining. Restart after the first fuel payment and second restoration before acknowledgment. Check for identical replies, unchanged world state, bounded memory and conserved budgets. Compare completion cycles, retained cargo, credited production and personal costs separately. More restorations alone cannot establish improved economic performance.

## Experience-dependent duty · annex proficiency/2

The experimental annex steward is an alternative private policy in the isolated industry study. Bind its role to the annex controller. A cooperative steward has no new action grant. Do not change Worker permissions or prices, alter the existing keeper's memory or upgrade a live actor in place.

Proficiency v2 is scoped by world, genesis, actor, role, origin, annex and assigned node. At each applicable decision require all of the following before selecting a lower departure threshold.

- A personally purchased lot of five at the origin with two energy and one compute paid, followed by five ordered personal one-unit fuel settlements earning ten energy in total.
- A subsequent observed abandonment offer, shortage and paid restoration of that node, matching the standard three-unit quote.
- A settled personal improvement of this producer in this annex. The current ordinary repair quote must still match three energy and two compute. Require a usable descent, an empty hold and five available storage slots.
- The refill completion, repair and restoration are each at most 24 world cycles old. Date the refill from the fifth settled WAIT observation. Receiving that outcome later cannot extend its lifetime. On reading a v1 cache discard the old eligibility evidence and preserve identity, pending work and underlying histories. Retain one batch of five burns and bounded evidence references. Replacement lots displace prior refill evidence. Reject conflicting receipts. Default to the ordinary policy when evidence cannot qualify. No grade, experience or title confers authority.

Level 1 can defer departure from 45 to 30 energy. Level 0 uses 45. Preserve the twelve-energy reserve and urgent stabilization rule in both. This is a predefined strategy conditioned on experience. The resident does not estimate an optimal threshold. An inspection, intent or level alone cannot demonstrate successful use.

For the matched study release buyers 45 cycles apart beginning at 30, 45 or 60. Observe each world until 45 cycles after the third release. Separately compare the original caretaker, the keeper, a fixed 30-energy rule after the first restoration, and the evidence-dependent controller. Record group completion relative to release, retained stock, bonus output, fuel spending and energy floor. Reconcile extended repairs with prior ledger events separately from the resident decision. Count only actual repairs in the changed energy band outside urgent stabilization when attributing service to a longer shift. Do not credit the experience gate with gains also achieved by a fixed informed strategy. Keep raw receipts private.

See [regional fabrication](foundry.md) for the optional isolated ore source and workshop completion signal.
