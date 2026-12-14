> Archived source review from the local integration evidence tree. This copy preserves the report text for auditability; the original test code and raw SQLite stores are not included. Source SHA-256: `1b9d875cf107f497b97151b0e34867bec3ddd73e0bc66179387336f2b6eec902`.

# When should a resident reopen a mill?

This is an offline engineering experiment for scenarios F and J. No new identities were enrolled in the hosted world. The scheduler enrolled eighteen synthetic participants in each fresh local world. Two residents extended the district and a third built and serviced the production node. Three early stockists depleted stock. The host released twelve more stockists in groups of four. No controller saw the schedule. The stockists seek reserve inventory. This does not measure trade, end use or citizen welfare.

## Evidence at cycle 180

| Policy | Outages | Paid returns | Last delivery by group | Later lots retained | Bonus output | Operator materials | Final energy |
|---|---|---|---|---:|---:|---:|---:|
| [One return](study-one-restoration.json) | 39, 70 | 45 | 55, 110, 167 | 144 | 93 | 6 | 12 |
| [Keeper](study-upkeep.json) | 39, 61, 110, 149 | 45, 92, 135 | 54, 119, 169 | 144 | 121.6228 | 47 | 19 |
| [Keeper without new orders](study-idle-mill.json) | 39 | None | None | 0 | 62.6228 | 18 | 68 |

Each active arm delivered 180 gross units. The later stockists burned 36 as fuel. The keeper spent 12 on the plant and 35 on personal fuel. Its energy reconciles as 80 − 131 + 70 = 19. The quieter arm spent 15 units on fuel despite no recurring service. The keeper's 28.6228 extra attributed units did not offset the additional 41 operator materials on a simple count. Gross output excludes base regeneration. Some industry delivery is fractional. The trial does not establish a net gain or continuous service.

An independent read of the private SQLite stores matched ABANDON and RESTORE on the same producer at ledger sequences 242→287, 388→531 and 649→745. The third return plus three repairs produced one unit per cycle from 136 through 146. Pine at 141 and Opal at 144 took five when source stock including that cycle's bonus was 5.2592 and 5.9592 respectively. Subtracting that single delivery would have left each below five, holding the rest of its history fixed. This is a local dependency, not a counterfactual trajectory. The node retired again at sequence 831 with condition 20.

## Reproduce

Use Node 22.22.1 with node:sqlite, Python 3.11 and the pinned candidate sources. Run the following from this directory.

```sh
./build.sh candidate
node upkeep.test.mjs
./package-field.sh keeper
```

The test executes the Worker action and settlement paths in a local SQLite harness with Python controllers. At the first paid fuel WAIT and second RESTORE the host closes both stores, reopens, retries the unacknowledged command and checks receipt equality and unchanged world head before continuing. This exercises local recovery. It does not establish cross-service durability on a hosted deployment. The test also checks bounded repair and restoration history, observed need, credited fuel, hold conservation and the full expected series. Timeline columns are cycle, operator energy, cumulative personal harvest, fuel units, nonfuel material spending, attributed output, repair count, restoration count and three cumulative order totals.

The separate 260-round capture ends one cycle later. It contains 376 public projections and excludes controller memory. After extraction use `./start.sh replay` to inspect frames 106, 166 and 271 for outages and 128, 230 and 306 for restorations. Frame 337 shows another outage. Use `./start.sh compare` for fresh trials and `./start.sh --watch --service` for a separate interactive crew. Headless playback and rewind verify projection behavior. Browser execution, visual review and user testing are outstanding.

## Discovery and limits

The [early exit](early-exit.json) pilot delivered 150 of 180 and the [early charge](early-charge.json) pilot completed all orders at 179 but missed the third return. [Separating inspection from fuel](premature-inspection.json) still wasted a trip too soon after service and allowed charging to interrupt an inspected return. The final policy waits at least twelve cycles after its own service before arming a new inspection, completes procurement before considering new fuel and protects low-condition repairs. Pilot builds differed. Use the matched study for comparisons.

All trials here use canyon-29, a fixed roster order, known construction roles and a hand-authored deterministic policy. The sequence is a development case. Neither robustness on unseen workloads nor learned generalization follows. No model inference, GPU, privileged credentials or live account data were required. To roll back, stop the isolated harness and return to the prior study archive. Keep private databases with their original versions. No shared database was migrated.

## Follow-up on service timing and experience

[Compare the twelve worlds](service-report.html). The development trial used departures at 45 energy. [A later departure at 36](pilot-floor36.json) and [one at 30](pilot-floor30.json) apply only after restoration. The latter brought the last delivery forward from 169 to 154 with 85 fuel instead of 35. This additional consumption increases the need for successful replenishment. Using jasper-426 instead of canyon-29 gave identical numeric series across [one return](jasper-once.json), [keeper](jasper-upkeep.json) and [the 30-energy trial](jasper-floor30.json) compared with their original arms. The different seed is weak evidence for robustness here.

The follow-up changes order release by ±15 cycles and preserves the observation window after the last release. The additional experience-dependent arm uses private settlement history from the resident's own route. It can adopt the longer shift temporarily after replenishing fuel and demonstrating paid restoration and repair. It never receives the later order schedule. The harness independently joins each qualifying repair to the prior repair, restoration, harvest charge, stock transfer and five fuel debits. The report exposes numerical measurements and references only. No receipt contents or raw identities are embedded.

To reproduce, keep the Orin keeper checkout at 9198dde and the separate orin-steward checkout at a49d5d7. Use the compiled Worker from `./build.sh candidate`. The following commands compare new, isolated results with the saved measurements without overwriting them.

```sh
set -e
results=$(mktemp -d)
for shift in -15 0 15; do
  for rule in once 45 30 practiced; do
    case "$rule:$shift" in
      practiced:*) expected=practice-$((45+shift)) ;;
      once:0) expected=study-one-restoration ;;
      45:0) expected=study-upkeep ;;
      30:0) expected=pilot-floor30 ;;
      *:-15) expected=shift-$rule ;;
      *:15) expected=late-$rule ;;
    esac
    ./keeper-sensitivity.sh "$rule" "$shift" > "$results/$expected.json"
    cmp "$expected.json" "$results/$expected.json"
  done
done
python3 service-report.py
```

For the optional exploratory arm use rule 36 with shift 0. The fixed departure treatments share the upkeep profile. Their configuration is determined by the rule argument and the file mapping above. Before the review the store did not record the differing source hashes or schedule. Fresh experimental stores bind both on open. Existing trials stay paired with the original harness. Never reinterpret a live store as an isolated trial.

The first independent review found a stale refill accepted at cycle 67. The fifth fuel WAIT settled at 42 and was acknowledged at 43. The revised v2 cache dates eligibility from the receipt and invalidates prior proficiency evidence. The comparison rechecks each eligible refill against actual WAIT observation cycles and rejects ages greater than 24. The replay archive documents the original keeper study and does not include this follow-up role.

Independent checks of the corrected runs confirmed the longest credited refill age was 22 cycles. The policy requiring experience tied the fixed 30-energy rule on early and original releases. On late releases it finished two cycles later and used two fewer fuel units. Use `python3 check-service-report.py` to compare the report with saved evidence. None of these trials demonstrate skill transfer or learning a threshold from outcomes.
