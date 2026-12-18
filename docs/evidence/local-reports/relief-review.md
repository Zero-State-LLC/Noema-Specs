> Archived source review from the local integration evidence tree. This copy preserves the report text for auditability; the original test code and raw SQLite stores are not included. Source SHA-256: `8f768dc4d7b39e14cab45746f6b98c50522a00bdc3295850c0191ee948c79b38`.

# L · Scenario C and reserve-builder false positives

**A reserve completed the stalled annex after a controlled departure. The same policy also spent resources unnecessarily when the original builder was delayed.** This qualifies a single local fallback policy. General collaborator failure diagnosis and negotiated reassignment remain open.

## Matched controls

I ran `node relief.test.mjs` from `integration`. Both tests passed, including a reopen before acknowledging the reserve contribution. I then ran all three arms with the same additional seed and a process restart after round five.

```sh
set -e
for arm in unassisted standby departure; do
  dir=$(mktemp -d)
  node autonomous.mjs "$dir" 5 "$arm" 0 saffron-7
  node autonomous.mjs "$dir" 13 "$arm" 0 saffron-7
done
```

All three used genesis `genesis.5a0641ecc3128fa4` with Atlas, Cinder, Lumen and Sable. I read all six databases in read-only mode. Their integrity checks passed. Each Controller checkpoint matched its world, with no pending messages or unsettled records.

| Arm | End cycle / sequence | Rooms | Commission | Sable's useful actions |
|---|---|---:|---|---|
| Unassisted | 9 / 43 | 10 | None, still building | Disabled |
| Standby with prompt builder | 6 / 43 | 11 | Cinder at sequence 17 | None, stood down |
| Departure with reserve | 3 / 38 | 11 | Sable at sequence 27 | Harvest and contribute, both in cycle 2 |

The two loss arms had identical first nine command envelopes, including the controlled LEAVE_WORLD at sequence 15. Cinder retained one SOUND SALVAGE_COMPOSITE in both, with 15 free slots. Sable harvested a separate material and finished with empty cargo. Lumen visited and returned in both completed arms. The intervention uses elapsed world cycles and observable project state. The lab forces the original builder's voluntary exit after a paid harvest. It neither kills a remote resident nor transfers that resident's cargo or commitments. Equal round counts produced different elapsed world cycles.

## False-positive challenge

I replayed the healthy arm's exact envelopes in a fresh Worker through the gantry build, stopping before Cinder's harvest. All four actors issued WAIT until two cycles had elapsed. Sable's actual Orin policy saw Worker observations after the gantry appeared, after cycle one and after Cinder harvested in cycle two. Cinder remained entered and had an available contribution. Sable watched twice and then requested a one-unit harvest anyway. I submitted it, then Cinder's contribution. The Worker opened the annex. Sable reconciled the harvest, observed the exit and stood down. Sable had spent two energy and one compute and retained the extra material. Sable did not attempt a second contribution. There was no protection against redundant preparation.

A second delay check moved Cinder's harvest to before the waits. One active WAIT changed free storage from 15 to 16. The observation still carried a typed one-unit lot while the contribution was unavailable and an attempted contribution returned BUDGET_EXCEEDED. The WAIT branch in `world-actions.ts` calls `applyCargoFuel` in `cargo.ts` using budgets only. Fuel use can be intentional. The stale typed balance needs reconciliation and a regression test. The departed builder did not wait and retained a consistent balance in the two main loss arms.

Suggested acceptance for the next test is a bounded, attributable work claim with expiry or a visible progress signal. Compare unnecessary spending and time to completion under delayed, disconnected and departed builders. Require material lots to match occupied cargo after any automatic fuel use.

## Evidence scope

The independent controls used the existing Worker action bundle SHA-256 `b23919674737785f038ec5c7365a8c14decf03c4eaaf7b774f144b8a91de2fcf`, relief policy SHA-256 `253a8cc40d80f7cbd4c00e37a3b1ebe05497252b79657be00e8c53a321bee6df` and an in-progress integration checkout. The runner changed during review. The false-positive checks called the Worker in memory with successful local settlement callbacks and real policy observations. They do not qualify hosted operation, adversarial scheduling, repeated projects or long-term institutional stability. No rebuild, live access or deployment was performed.
