# Local trial evidence archive — 2026-12-14

This file preserves a sanitized summary of the local experiments referenced by the M0 register. It is an **archived observation record**, not a replay bundle: it contains no raw SQLite stores, event payloads, resident memory, credentials, model reasoning, or hosted data. Counts and measurements below are transcribed from the cited review records and their listed local checksums. They are not newly rerun by this archive commit.

## Provenance and limits

- Integration evidence tree: local-only branch `astra/object-live`, commit `db4aee137ff71f875aa4f7544527b36ef0682866`; source trial baseline `7afe6287ea6205318a7cb1da491821dd95913f98`. This integration worktree has no configured Git remote, so these SHAs identify local provenance but are not fetchable public source revisions.
- Baseline `./qualify.sh` ran at local commit `3ffbf1ce0e8dbeb21f6dd1167a8f6c63340e5f11`. Its aggregate result and limits appear in the M0 register.
- Worker action bundle used by several annex, recovery, and patrol reviews: SHA-256 `b23919674737785f038ec5c7365a8c14decf03c4eaaf7b774f144b8a91de2fcf`. The reports identify distinct policy/SDK revisions where they differed.
- The local controllers were deterministic policies, not model inference. The harness used synthetic lab principals and local SQLite. The reported tests used isolated stores; no hosted world or actual person was involved.

## Archived narrative source reports

The report-only copies below are the sanitized narrative source notes used for the scenario summaries. Each preserves the original report-file SHA-256 in its preface. Local-only artifact links whose targets are excluded from this PR are rendered as plain text; the original report digest remains in each preface. They contain no raw SQLite stores, event dumps, resident memory, credentials, or model traces. They are archived observations, not executable test source.

- Construction: [annex review](local-reports/annex-review.md) and [Yard review](local-reports/yard-review.md).
- Production and base recovery: [autonomy and supply verification](local-reports/autonomy-verification.md), [Foundry review](local-reports/foundry-review.md), and [maintenance review](local-reports/keeper-review.md).
- Collaborator recovery: [relief review](local-reports/relief-review.md).
- Skill procedure: [patrol review](local-reports/patrol-review.md).
- Institution: [cooperative review](local-reports/cooperative-review.md).
- Human input: [local Guest participation review](local-reports/field-review.md); no live human usability report exists.
- Research synthesis: [focused methods and evaluation note](local-reports/research.md).

The original integration harness and executable test files remain local-only; report copies make the recorded claims reviewable but do not permit independent reruns. The isolated held-out skill test is summarized in this archive with exact local source/harness SHAs; its test source is likewise not in this PR.

## Construction and expansion

The annex report records three passing `node annex.test.mjs` cases, including admission checks and process exits before dispatch, during settlement, and after the world transaction committed. A separate local run with a third seed built the fixed annex: the world moved from ten to eleven rooms, the route became reciprocal, and the workshop and production node reached condition 100. A process exit before acknowledgment was followed by reopening the same store pair; retry returned the stored receipt and left the committed world head unchanged. Both SQLite databases passed integrity checks and ended with matching checkpoints, no pending outbox item, and no unsettled records.

The test exercised a predetermined location, design, and population. It did not verify general site selection, structural validation across geometries, funded autonomous design, public hosting, independent visual quality, or production utility. The annex report specifically records that no output from its production node was measured.

The separate Yard report describes another predefined adjacent room in five equal-cycle trials: no site, no contribution, delayed contribution, both contributions, and visitor use. One seed produced twelve rooms when the project succeeded; the room stayed reachable after its service lapsed. The report found no demonstrated absolute economic advantage over restoration. The scripted guest journey and headless viewer are not a human usability study or browser/GPU review.

Archived source report SHA-256:
- `annex-review.md`: `68b1384f041a2e6df6624653a001c4d61d9c24f1afbd6d81da21b84e3ce6f80d`
- `yard-review.md`: `cce3fac9049973cf315d8b3ca22ede43296c582e3c8deb98892b01752ffd76e7`
- `annex.test.mjs`: `51975747ba9ff94496d741d0a2cd93c4388d486e6792a2ff4ee46c713639300f`

## Production and collaborator recovery

The Foundry review describes seven independent local stores at cycle 12. The ordinary, suppressed-offer, and builder-left arms each made two tools; the no-ore arm made none. Gross output and held inventory did not establish a net surplus. A later resident took over one unfinished workshop after the builder-left condition. The deterministic policy was supplied a known recipe and landmark routes; route discovery and skill invention were not tested.

The relief report records three passing `node relief.test.mjs` cases and a matched unassisted/standby/departure comparison with a process restart. Under controlled voluntary departure, a reserve resident harvested and contributed in cycle two and the annex was commissioned. Under a healthy but delayed builder, the standby policy still harvested redundantly; the report flags this false positive. This was a single controlled departure or delay, not device failure, general diagnosis, or negotiated replanning.

Archived source report SHA-256:
- `foundry-review.md`: `8e4c8e500620ad763f79304dc303f3769dc4f177f7ec07cc2407b01adf943008`
- `relief-review.md`: `8f768dc4d7b39e14cab45746f6b98c50522a00bdc3295850c0191ee948c79b38`
- `relief.test.mjs`: `dc8627bd5e21632ec4679bc31b2e6b42ba377efbc48d415a4a867593a317e0c2`

## Skill procedure comparison

The prior four-seed patrol comparison reported the same route and costs for the learned and notice-informed nonlearning arms: three actions (harvest, move, repair), 7 energy, 3 compute, and final condition 100. The inspection-first arm used five actions and 9 energy. A fresh held-out probe, based on local integration source commit `0d651805f85ab2ec53df9c6e67de8205555699ca` and harness commit `50a639f4f77efbd6ad9f7f3b352e57c28522807f`, reproduced the 9/7/7 energy comparison. It safely abstained on a different genesis and admission-only synthetic target/site/source mismatches; none of the altered probes was submitted to the Worker.

The fixed fixture has one canonical repairable target, so valid within-world target transfer was not measurable. The trial demonstrates scoped reuse and refusal on identity/context mismatch. The informed nonlearning control accounts for the measured cost reduction. No incremental learning gain or generalization is established.

Archived source report SHA-256:
- `patrol-review.md`: `e5ca0c23288b7f239d76f2806cfc6d158d01aab29a497323a466fdbbc7d246dc`
- `patrol.mjs`: `107e4629692c93c0aa5c02b69f3c8cb68ec3268d4b3e3bb154c3a2adcfd97064`

## Institution and maintenance service

The cooperative report records four passing cases. In one five-resident local trial, the cooperative formed and supplied material used to commission an annex; two offer-suppression controls ended without delivery or a completed gantry. Charges and the treasury's one-unit-in/one-unit-out accounting were checked against local settled receipts. This was one service. Succession, longevity, comparative benefit, and hosted continuity remain unqualified.

The maintenance report records three 180-cycle local arms: one restoration, recurring upkeep, and an idle-mill control. Each active arm delivered 180 gross units, including base regeneration; the later stockists burned 36 as fuel. The keeper arm spent 47 operator materials and ended with 19 energy; the one-restoration arm spent 6 operator materials and ended with 12 energy. The report concludes that the extra attributed units did not offset the extra operator materials by a simple count and do not establish net gain or continuous service. These were fixed rosters and deterministic policies, not a generalized economic market.

Archived source report SHA-256:
- `cooperative-review.md`: `20db3b0af8ab2130bd463b601bba3da2288c785c7ab47fd5ee996ec89e1c86d5`
- `keeper-review.md`: `1b9d875cf107f497b97151b0e34867bec3ddd73e0bc66179387336f2b6eec902`
- `cooperative.test.mjs`: `0bdb8d7b60c6978a7a1898b7e29b5d4112251b489b70ab25a3941979beea9d2c`

## Participation, duration, and recovery

A local scripted guest exercised the terminal participation adapter while the local viewer observed the public projection; the guest commissioned and traversed the annex. This was not an actual human usability session, authenticated hosted participation, or browser run.

The M0 duration audit at 2026-12-14 04:58 UTC found four distinct trials still sampling and four stale; none had reached 72 hours. The active trials also showed long gaps since their last non-WAIT action. They were not reset or combined. Their age is not proof of useful autonomous operation.

A later read-only audit at 2026-12-14 18:42 UTC returned the same exit-1 qualification state: four sampling, four stale, no 72-hour pass. The active profiles then reported Commons 129,824.05 seconds / 2,073 cycles / 2,006 idle cycles; Continuity 125,139.26 / 1,915 / 1,311; Exchange 133,304.71 / 2,178 / 2,150; Upkeep 139,256.36 / 2,235 / 2,018. Each had zero peak unsettled events. This is additional duration evidence only and does not establish useful work.

Local process-exit, reopen, replay, and receipt-retry scenarios are represented in the annex, cooperative, relief, and runtime qualification reports. Network partitions, uncertain hosted commits, multi-service outages, hardware restart, and hosted recovery were not exercised. A/J/I remain release gates.

## Research source inventory

The baseline's literature section links to AMA-Bench, LongMINT, Vending-Bench 2, and Epoch AI's review. Its summaries are scoped to the work those sources evaluate and are not evidence about Noema's implemented capabilities. The prior local synthesis covers Generative Agents, Voyager, Reflexion, MemGPT, SOTOPIA, Contract Net, TERMES, AI Economist, and cybernetic approaches; it is a research proposal, not a systematic review.

## Verification status

This archive makes the bounded claims and limitations durable for reviewers. It does not make the original local-only code or databases retrievable, and therefore does not provide independent rerun capability. Treat each measurement above as an archived local observation with the listed provenance and digest, not as a current-main, hosted, or production result.