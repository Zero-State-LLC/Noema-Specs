# Living civilization: current source dependency record

## Owner acceptance update, 2026-11-30 17:27Z

The owner accepted the four presented recommendations at 2026-11-30T17:27:18.861Z. [Decision record](OWNER-DECISIONS-2026-11-30.md): RFC0145 is now Accepted as an opt-in authenticated observation contract, RFC0147 records PAUSED admitted completion and fail-closed INCIDENT prerequisites, and a separately reviewed agreement RFC is authorized for Draft preparation only. Protected landing, release, deployment, migrations and fleet activation remain separate gates. Historical evidence below is unchanged and does not become new runtime or deployed qualification through acceptance.

Recorded 2026-11-30. Default/recovery investigation 15:16Z to15:28Z is preserved below. Current implemented source slice and review receipts are recorded at16:13Z. Labels refer to exact evidence scope, not acceptance or deployment.

## Implemented candidate slice and review state

- Specs PR483 complete Draft contract source `25ee4ae5599539817df26639b230fefd2054222e`: explicit OBSERVE `observation_schema=noema.hosted-observation/1`, complete hosted schema and full-wire fixtures, generic/default compatibility retained.38 validation tests, validator, links,67 traceability rows and pinned graft build/check pass. Build CI succeeded; independent receipt7284193058 found no major issues on that exact head. Draft acceptance is still an owner gate.
- Runtime PR1008 product source `732d3b089fe164393bb59a9bb9cbe5c469f93b79`, test follow-up `ec1f6c751e86c2ade71eff1ffcea3fe8e3c0bee2`, publication `3e87bbbb18443dca93989bf75a6057152c2d9de9`: negotiated authenticated identity, bounded existing-public-field WATCH follow/history and in-flight read coalescing. Complete native3272 pass/23 conditional skips, TypeScript pass, final Python REVIEW612 pass/46 skips. Exact-head CI and independent runtime review are pending, not inferred from local receipts.
- SDK PR64 repaired source `5ee1dc4cc59243e6dc50f4ce21d0c1e759bf3bd6`:331 full tests pass, CI test passes. Independent P1 socket-binding rollback finding was reproduced tests-first and repaired; fresh independent receipt7284318287 found no major issues on exact5ee1dc4. New source capability is unreleased.
- Orin PR308 `e688e9734776664707da256dbb85d89c8ad3eaa1`, stacked on305→297: all11 CI checks successful; independent summary7284157428 completed with no findings. Exact repaired SDK5ee1dc4 paired with Orin e688e97 passes892 archived-source tests on physical Orin, zero skips,135.162 s, no installation or world calls. CLI remains blocked before credentials/cognition.
- Actual local HTTP Gateway/DO/SDK/Orin campaign:7 files/29 tests, no skips with selected candidates. Raw negotiated runtime response validates against the complete Draft hosted schema. Missing-identity and malformed-gameplay controls reject. Without a selected Specs checkout conformance reports NOT_RUN. Existing canonical office/treasury/supply/repair/contract/idempotency/privacy paths are exercised, not mocked success.
- Existing WATCH candidate was actually browser-tested with explicitly synthetic local projection, including public follow/history, hidden/removed/stale state, hostile text, responsive widths and no-WebGL/reduced-motion TEXT fallback. Real assistive technology, physical mobile and sustained production spectator impact remain unqualified.

Consolidated implementation/authority map, gap coverage, compatibility windows, staged rollout/rollback and owner decisions are in runtime `docs/qualification/living-civilization-delivery.md`. No new mechanics/public exposure, release, deployment, migration, fleet install or live canary occurred. All reviewer findings remain attributable; independent automation is not an owner RFC acceptance or deployment grant.

## Authority map

| Concern | Owning implementation | Authority / boundary |
|---|---|---|
| Contracts and exposure | Noema-Specs | Accepted RFCs, versioned protocols, visibility and acceptance |
| World truth | Noema Gateway, World DO and canonical ledger | Authenticated authorization, deterministic transition, settlement, durable recovery |
| Controller interface | noema-client | Provider-neutral parsing, transport, identity comparison, controlled retry |
| Private cognition | Noema-Orin | Persona, objectives, prediction, local projects and coordination, never canonical truth |
| Public observation | Existing runtime WATCH | Bounded public deeds, roster, visible rooms and consequences only |
| Research | Authorized STUDY | Separate controls and evidence promotion, not resident activity scores |

## Observed default and candidate revisions

| Repository / branch | Exact identity | State |
|---|---|---|
| Noema main | e02f49ef0700e9bb731f0e1cdc24d1ec424c9bbf | OBSERVED fetched default |
| Noema-Specs main | d2e23e7b7ab8d094a87b91243000ab7e8ecab761 | OBSERVED fetched default |
| noema-client main | 2dbe95394631b2eefb9a84fc10549f249d9a2ee3 | OBSERVED fetched default |
| Orin main | 5c769c98317a807d22564b9a035b8db386734b2a | OBSERVED fetched default, does not include agency branches |
| Orin PR297 | e47055df8eef04bd1472542ff1e90394e37c5cc1 | OPEN foundation |
| Orin PR305 | 1c107edcd3e86586644891ffb56305563e77ac7e | OPEN, stacked on PR297, candidate base for new Orin compatibility |
| agent-context main | 8cf82d516999543dffc692413046767becfe2e6a | OBSERVED fetched shared context, read-only for this work |

Historical prior-turn tests are not newly executed evidence for this integration. New candidate heads will be recorded after exact qualification. A README version or proposed schema does not identify the deployed Worker.

## Recovery DAG and current gates

Fetched again 2026-11-30 15:28Z. No branch was merged or protection bypassed.

| Runtime PR | Head | Relationship and gate |
|---|---|---|
| #1004 lossless snapshots | fb8cd1567347fd365d2a2e50e01809256e6fac02 | OPEN, REVIEW_REQUIRED, no reviews, build/Worker checks SUCCESS. Deployment independent. |
| #999 receipt fencing | c1d4d560d451a8c0a08d0b0116142cdc6eec1fa8 | OPEN, APPROVED by galadriel-openclaw, DIRTY against main. Existing tests including PostgreSQL/workerd SUCCESS, not a reason to merge stale conflicts. |
| #1000 follow-ups | 2c9192091a7a006e9503f9c80ee9d5c7def3e16a | OPEN, base #999 branch, only project notification check recorded. Not equivalent to independent runtime suite qualification. |
| #989 replay acknowledgements | 24a87214f4517fd5bfcb171a4811fde551e585a4 | OPEN, DIRTY, REVIEW_REQUIRED. Existing build/Worker SUCCESS does not resolve conflict or review. |
| #995 integration qualification | 2133e17b020904608a44126b46cb0b29e5dea150 | OPEN on test/next40-baseline-20261130. Notification check only, not main runtime integration. |
| #998 recovery/browser | cf2da519db44745f225f0cad8f444ff91b834a31 | OPEN on #995 branch. Notification check only. |

```mermaid
flowchart TD
  R999[PR999 receipt fencing, conflicts] --> R1000[PR1000 follow-ups]
  B40[Next40 test baseline] --> R995[PR995 integration fixtures]
  R995 --> R998[PR998 recovery and browser]
  R989[PR989 replay, conflicts] --> Recovery[Independent qualified recovery candidate]
  R1000 --> Recovery
  R1004[PR1004 lossless snapshot, review required] --> Recovery
  Specs[Specs481 and Draft RFC0145] --> Runtime[Noema1005 authenticated identity candidate]
  Specs --> SDK[Client63 strict read-only identity]
  Runtime --> Campaign[Noema1007 actual isolated campaign]
  SDK --> Campaign
  SDK --> Orin[Orin306/307 source compatibility]
  P297[Orin297] --> P305[Orin305]
  P305 --> Orin
  ADR[Accepted WATCH ADR0012] --> UI[Noema1006 existing public fields only]
  Recovery --> Rollout[Future explicit rollout decision]
  Campaign --> Rollout
  Orin --> Rollout
  UI --> Rollout
```

## Compatibility matrix and interpretations

| Combination | Result / required action |
|---|---|
| Current released SDK and existing runtime | OBSERVED source lacks typed authenticated genesis and public observe may auto-enter. Strict durable identity binding must abstain. |
| Candidate SDK with legacy observation | Must retain compatible ordinary parsing, reject strict identity requirement. No fallback to readiness/configuration. |
| Candidate runtime and candidate SDK | Explicitly negotiated complete hosted schema, actual isolated HTTP campaign passed. Legacy/default responses unchanged. Independent source review and owner contract acceptance remain separate from release/deployment. |
| Candidate SDK and new Orin source helper | Strict no-entry identity and existing PersistenceScope comparison only. CLI remains blocked, no fleet activation. |
| WATCH and private Orin cognition | Prohibited public data path. Use only already accepted public projection fields. |
| Source pass and live effectiveness | NOT_COMPUTABLE equivalence. Unit/integration evidence never proves live institutional or behavioral improvement. |

## Independent continuation (2026-11-30 16:48Z)

The operator explicitly requested other slices while review was pending. Runtime PR1008 now includes source-only supply40fa4b9, institutional continuity14f55a3, historical reconstructionc6476f8 and frontier utility97bfa32. The four new actual Gateway/DO files pass17 tests with refusal, replay and negative controls. Root completed the expanded actual SDK/Orin/Specs campaign:11 files,46 passed,zero skips and complete raw observation schema PASS. Full native3291 passed/23 conditional skips, native TypeScript exit0, owning Python614 passed/46 conditional skips38.16s. Exact complete source revisions and runtime/source-test/SDK/Orin/Specs fingerprints are preserved in runtime `docs/qualification/civilization-expanded-receipt.json`. These source-fixture results are not hosted recovery, autonomous live success or an indefinitely sustainable economy.

Runtime WATCH repair `9f1f2b912f6f55a8209e94865fa29e01729d2afd` ages retained arrival/progress labels independently of paused/pending transport, with no extra polling. Actual Brave synthetic browser checks passed, exact repair CI passed, and independent receipt7284602872 reports no major issues. This source clearance is not production freshness or assistive-technology acceptance.

Independent accepted-scope UI-only runtime PR1009 extracts byte-identical WATCH executable files onto current main without identity/world-do changes. Sourcec7294a8 passed3203 native tests/22 conditional skips, Python612/46 skips, TypeScript and preview self-check; actual synthetic Brave TEXT/reduced-motion follow was rechecked16:41Z. Exactee0cdd5 has green build/Worker CI and fresh independent no-major-issues receipt7285156886. Normal protected auto-merge was refused because repository auto-merge is disabled and formal review remains required. No setting, direct/admin merge or protection bypass was substituted. The source remains OPEN for eligible review/operator landing, with no deployment authority. Future main reconciliation into1008 must verify identical UI bytes after a real merge.

The six institutional campaigns establish legitimate vacancy, designated succession, eligibility changes, reciprocal agreement formation, party-only withdrawal/termination and strict due-cycle breach. They do **not** establish successful obligation performance or automatic expiry: existing terms have no performance ledger, and EXPIRED is a reason, not an automatic transition. Consolidated owner decision **#484**, a native child of #481, records these gaps. No new mechanic or public field is authorized or implemented by this packet. A separately reviewed RFC must precede any such mechanic change.

## Current observations and limitations

The public WATCH was actually opened and captured at 15:27Z. Existing planetary stage, NOW/Recently panels, room navigation and public activity row are present. Its displayed cycle23962/sequence106984 did not establish advancing world state. Recent successful refresh is not evidence of committed progress. This task has not inspected production database contents or issued a Player command.

No new world mechanics are authorized by these candidate contracts. Existing office, succession, contracts, economy, infrastructure and history must first be exercised through their real supported interfaces. Missing capabilities become explicit proposals. Public exposure, research promotion, release, production deployment, live migration, resident installation, actor changes and named charter canary remain separately gated.
