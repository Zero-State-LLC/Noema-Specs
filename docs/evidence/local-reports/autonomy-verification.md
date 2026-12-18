> Archived narrative source review from the local integration evidence tree. Original report SHA-256: `93d470222ef73496cb5abffa6050f739760bf1d78d9041e53d8f332db08d3316`.

# L · Independent autonomy and supply checks

**2026-12-12 Pacific. Local candidate passes the bounded tests. Qualification remains open.** I tested the supplied bundles in `integration/build` without changing them. The observed defect in the original lab setup is material to interpreting earlier results.

## Failure and repair

The first bundle ran without JavaScript strict mode. Once strict mode was enabled, two of six autonomy cases and the supply case failed during the first harvest. The lab copied descriptive strings from `cycle0.scars` into the runtime. The update to `s.strength` in `deepTimeCoEvolve` threw a TypeError. Earlier permissive-mode results do not qualify the runtime initialization. The corrected `integration/lab.mjs` calls the pinned Worker's `cycle0ToWorld` at `workers/noema/src/world-do.ts:249`. I retested against the strict bundle after this repair.

## Reproduction and results

Use Node 22.22.1 with experimental SQLite, Python 3.14.4 and the pinned build. From `integration` run the commands below. The second invocation per directory is a new process resuming the state created by the first.

```sh
set -eu
node autonomy.test.mjs
node supply.test.mjs
for seed in foundry-1 canyon-29; do
  for profile in supply workshop; do
    trial=$(mktemp -d)
    node autonomous.mjs "$trial" 4 "$profile" 0 "$seed"
    node autonomous.mjs "$trial" 10 "$profile" 0 "$seed"
  done
done
```

All six autonomy tests and one supply test passed. Autonomy includes exits with an outbox entry prepared, a settlement write in progress and a committed result awaiting acknowledgment. Convergence compares selected state fields. Supply reloads after acceptance and retries before acknowledging. I independently opened all eight resulting databases read-only and verified SQLite integrity, matching world and Controller checkpoints, and zero pending requests on each pair.

| Seed | Genesis | Profile | Round 4 cycle / sequence | Round 10 cycle / sequence | Non-WAIT requests including enrollment |
|---|---|---|---|---|---|
| foundry-1 | genesis.6545a351c5c1b6da | supply | 0 / 17 | 3 / 33 | 12 |
| canyon-29 | genesis.2fb002a86d2ea7b9 | supply | 0 / 17 | 3 / 33 | 12 |
| foundry-1 | genesis.6545a351c5c1b6da | workshop | 1 / 15 | 7 / 33 | 6 |
| canyon-29 | genesis.2fb002a86d2ea7b9 | workshop | 1 / 15 | 7 / 33 | 6 |

## Material control

I replayed the recorded non-WAIT envelopes in receipt order on fresh, identically seeded worlds with each version of `applyWorldCommand`. The original bundle matched a fresh esbuild stdout digest from the pinned `heads/Noema` source. Both seeds returned the same material results.

| Observation | Original acfac76 | Personal trade candidate b034bd2 |
|---|---|---|
| Buyer / seller occupied cargo after acceptance | 3 / 0 | 3 / 0 |
| Buyer / seller typed units after acceptance | 0 / 3 | 3 / 0 |
| Buyer / seller typed units after conversion | 0 / 3 | 0 / 0 |
| Engineer energy before and after conversion | 68 → 74 | 68 → 74 |

The candidate moves three SOUND SALVAGE_COMPOSITE units with origin room.civic-exchange to the buyer, then consumes them. The nine harvested units pay for generator construction (five), assistance (one) and conversion (three). The engineer spends one compute for conversion. The accounting correction removes three stale units from the seller's typed inventory. It does not increase energy production or prove the stale units could be spent twice. The personal cargo branch in `world-actions.ts` only invokes `planPersonalCargoTrade` when both sides are personal packs. Treasury custody still needs its own qualification.

## Limits

- This run uses two deterministic policies and fixed partners. Both seeds followed identical command counts and outcomes. No evidence establishes robust route adaptation, independent partner selection or general long-term learning.
- In both supply runs the engineer memory reached `powered` and courier memory remained `offered` after acceptance. The courier records no confirmed delivery in that phase. Additional rounds advanced through scheduled WAIT commands. Repeated useful production and recovery from missing collaborators remain open.
- The isolated trial uses synthetic principals and two local SQLite stores. Trials do not establish hosted authentication, service failure recovery, Orin thermal stability, human use or a 72-hour soak.

## Tested inputs

Orin local revision `71e7dbd`. Worker candidate `b034bd2` based on the source subset from `acfac76f5070f826e7ff382357aa92141df45321`.

| File | SHA-256 |
|---|---|
| Original world-actions.js | f809d40ad184a597269d3c30d1e3a5f555e9d57494c2f93ac1e22798c571d50d |
| Strict candidate world-actions.js | 2afcbf2bd5b8a855c7100c877a43abd4a550149bf5d873a60dffa5d2b9a7c20b |
| world-do.js | 5f723f802f244c23ddd36c30f3bc456e750ec9404b3aba0e86102dc9b7fc8d84 |
| lab.mjs | ae6410e045c88dcf3d4cc717b75f6e5da8627525358b127b28a452b38d74c26f |
| autonomy.mjs | bc7c30e542462b53606f06c7686fa20f4d3f94800bfeb80c13272d4a9306c017 |
