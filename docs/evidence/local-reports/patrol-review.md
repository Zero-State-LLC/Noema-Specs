> Archived source review from the local integration evidence tree. This copy preserves the report text for auditability; the original test code and raw SQLite stores are not included. Source SHA-256: `e5ca0c23288b7f239d76f2806cfc6d158d01aab29a497323a466fdbbc7d246dc`.

# L · Reserve response and repeat patrol

**C passed the delayed-present regression. D showed a cheaper route than inspection first. The same cost was achievable from the current notice alone.** Sustained independent skill acquisition remains unqualified.

## Scenario C

I ran `node relief.test.mjs` in `integration`. All three tests passed, including the two-cycle delayed builder and the post-commit retry. I also ran `node autonomous.mjs "$dir" 13 "$profile" 0 rivergate-47` with separate private temporary directories for each profile, then inspected the SQLite receipts and settlement rows.

| Profile | Active builder behavior | Commission | End cycle / sequence |
|---|---|---|---|
| delayed | Cinder harvested and contributed at cycle 2. Sable submitted no work. | Cinder once | 5 / 40 |
| departure | Cinder harvested and left at cycle 0. Sable harvested and contributed at cycle 2. | Sable once | 3 / 38 |

Noema-Orin revision `4a0f359` checks the roster partner ID against observed local presence. This addresses the earlier false positive for a slow builder in the same room. Local absence can also mean travel. A present but permanently stalled partner may still block relief. Neither case was qualified here. The experiment controls departure and delayed execution.

## Scenario D

I ran `node patrol.mjs rivergate-47 ember-291` using existing bundles and examined the serialized skills. Both matched forks began at sequence 54 after the test driver created a second production demand. The lab trained on Lumen's first successful repair. The script restored the saved record from disk and used the same fresh damage notice, Worker observations, location and budgets across forks. Both seeds gave the same results.

| Policy | Commands | Energy spent | Compute spent | Materials spent | End condition |
|---|---|---:|---:|---:|---:|
| Script baseline | Move, move back, harvest, move, repair | 9 | 3 | 1 | 100 |
| Saved procedure | Harvest, move, repair | 7 | 3 | 1 | 100 |
| Notice-guided control, rivergate-47 only | Harvest, move, repair | 7 | 3 | 1 | 100 |

**What caused the difference.** The baseline visits the generator before collecting supplies. The saved procedure goes to work carrying one material. The two avoided empty trips cost one energy each. I reproduced the same rivergate-47 fork independently from the stored utilities head. For an extra control I initialized ordinary maintenance survey state with current scope, position and sequence, empty history and no skill. I set only the repair site and target from the conversion notice. The same policy adapter, admission checks and Worker successfully executed all three commands. Lumen's energy fell from 70 to 63, compute from 64 to 61, and free storage returned to 16. The confirmed repair event restored the same generator from 99 to 100. This was a manually constructed control, not a deployed policy. In this trial prior training showed zero incremental energy savings over that control.

**Evidence and persistence.** The separate `orin-skill` revision `cfd28c4` validates a predefined harvest, loaded move and repair sequence against private settled receipts. It retains a specific source, direction, target, site, actor, genesis, sequence and request digest. The tested record derived from sequence 36. New observations must still support the route and harvesting. The code supplies the action order and expected costs. The digest references requests, and saved state is trusted. Dropping the digest and saved cost from a local record still produced a harvest proposal on an otherwise matching notice. The exercise demonstrates scoped reuse under a trusted host, without authenticating arbitrary stored input.

**Repeatability limit.** I executed the learned dispatch on rivergate-47, retained the returned restored memory, waited four world cycles using Worker commands, and used the driver's return-to-origin and production pattern again. At cycle 8 and sequence 82, the same generator reached 99. The current post-repair memory returned `scope_conflict` because its location still recorded the repair site after the driver moved the resident. Reloading the old trained snapshot proposed harvest. A complete skill lifecycle must maintain location through external dispatch, preserve history and support subsequent uses without rolling back memory. No repeated autonomous dispatch, general transfer, final service economics or fleet learning was demonstrated.

All tests used an isolated world. The initial utilities run used SQLite. The comparison forks used successful in-memory settlement callbacks and a driver-provided notice. No remote changes or rebuilds were performed.

Tested bundle SHA-256 `b23919674737785f038ec5c7365a8c14decf03c4eaaf7b774f144b8a91de2fcf`. Patrol script SHA-256 `d1b5faa1a51cbb9e11872b488151e97e4f7e818ca009a1837da08ce8255ab2c7`. Runner SHA-256 at start `a80df1666e042993ed058798f1725be8d94bf0d4467c055e0f918775a319fedb`.

## Addendum · Repeat dispatch and WAIT repair

Fresh trial `node patrol.mjs dryglen-509` passed on Orin skill revision `cf23091` and Worker candidate `a300b56` (bundle SHA-256 `22b421e4dde993506943858587d49ac1a792def016e1c11cf0d15657565f374e`). The repeat used the latest restored memory, a settled return receipt, four elapsed cycles and fresh wear. It preserved two history entries and repeated harvest, move and repair for seven energy. An unsettled return did not dispatch. Initial learned and notice-guided responses still tied at seven energy versus nine for inspection first. This resolves the earlier handoff failure in a driver-assisted trial. The trusted local driver still supplies the notice and return receipt.

I also ran two fresh Worker worlds with that seed, genesis `genesis.08674348930bb234`, using real harvest commands. WAIT converted one unreserved unit into two energy, freed the slot and removed the typed lot, grade and origin. With the same unit reserved for trade, WAIT left both energy and inventory unchanged. The buyer later received one unit with its origin intact. Replaying either WAIT did not change balances. No rebuild, deployment or hosted qualification occurred.
