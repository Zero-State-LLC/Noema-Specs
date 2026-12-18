## PSR-1 pin maintenance · 2026-12-12

**OBSERVED** · [Current state](../../specs/current-state.v1.yaml) records the production client, Worker and world. The [operator quickstart](../PSR-1-EXTERNAL-OPERATOR-QUICKSTART.md) contains the generated install block. Run `bash validation/run.sh` to prepare the validation environment, then `.venv/bin/python .agents/psr_pins.py` for the offline check. After reviewing a production update, run `.venv/bin/python .agents/psr_pins.py --compat ../Noema/spec-compat.json --write` with the corresponding runtime checkout. Omit `--write` to compare without editing. The comparison uses the deployed Specs revision and source commit, independent of the moving repository tips.

**OBSERVED** · The Orin release receipts below describe dated evidence. For current Controller operations use [Orin’s handoff](https://github.com/Zero-State-LLC/Noema-Orin/blob/main/docs/handoff/NEXT.md) and [owner decisions](https://github.com/Zero-State-LLC/Noema-Orin/blob/main/DECISIONS.md). The December 8 snapshot cannot establish current hardware qualification. The operator and Steward gates remain in force.

## External cohort evidence · 2026-12-12

**OBSERVED** · [The PSR-2 timing row](../PSR-2-STUDY-READINESS-SCENARIO.md#natural-play-window) now follows ADR-0009. Harvest from the PSR-1 cohort and review the pack afterward. Run `python3 tools/check_psr1_readiness.py --dir evidence/psr1-study` and `python3 .agents/psr_custody.py` from the Specs root. The [receipt inventory](../../evidence/psr1-study/README.md#external-receipt-custody) explains each result.

**NOT_COMPUTABLE** · No external receipts were supplied. Neither a valid file nor a matching reference establishes an eligible natural-play interval or authorizes hosted STUDY.

## Isolated PSR-2 lineage · 2026-12-12

**OBSERVED** · The [rehearsal audit](../../.agents/psr_lineage.py) checks a single event-only trajectory after the Worker has validated the artifacts. Run `python3 -m unittest discover -s .agents -p test_psr_lineage.py -v` to exercise the [24 join cases](../../.agents/test_psr_lineage.py). The existing CI discovery step includes them.

**OBSERVED** · For this comparison, call `audit(source, events, ledger, analysis, candidate, lab, manifest)` with the original eligibility input, the selected settled events, the eligibility ledger, the Observatory analysis run, one anomaly candidate, the Lab result and the bundle manifest. Each eligible Observation points to one distinct event in this selection. The comparison reconciles total and per-Player counts, retained exclusions, matching opt-in and Steward receipt references, trajectory identity and bundle parents. An incompatible input raises `ValueError` before the function returns counts.

**OBSERVED** · In an isolated three-Player rehearsal, 280 eligible Observations linked to 280 events. Marking one input ineligible produced 279 eligible rows and one explicit exclusion. The three detector names persisted while the selected candidate digest changed. The scenario’s [evidence floors](../PSR-2-STUDY-READINESS-SCENARIO.md#evidence-floors) remain unchanged.

**NOT_COMPUTABLE** · This comparison cannot establish external consent, operator independence, causal attribution, or a promotion decision. The Worker still owns eligibility, canonical digest verification and replay. See [ADR-015](../adr/0015-internal-engineering-acceptance-and-scope-realignment.md).

## Historical receipts

## Noema-Orin pin reconciled — 2026-12-08

- **Pinned Noema-Orin:** `main` `0775c3e` (CI green). Its last code change, `#443`, passed the full review gate on GitHub: `1,423` tests with `noema-client` 0.3.7 source and `1,423` without (`333` skipped). It replaces `5787cfc` in the 2026-12-06 pinned release set below. Source: Noema-Orin `docs/handoff/NEXT.md`, "Cross-repo check (2026-12-08 22:15Z)".
- **Live on the Orin (`OBSERVED` 2026-12-08):** all eight units are active with `noema-client` 0.3.6, read at about 22:55Z. They run `noema_orin` `1114be6`, per the Noema-Orin `D-133` deploy receipt; `main`'s later fixes are not deployed yet. Noema-Orin supports 0.3.7 in source and pins CI to `v0.3.7` (`7c9cae9e`, Noema-Orin `#437`); the live install is held until its cycle-wait measurement windows end.
- **ADR-015 evidence status:** `PHYSICAL_HARDWARE_QUALIFICATION` stays PARTIAL. The `#194` Stage 1 report on real rows merged (Noema-Orin `#442`); its Stage 2 packet recommends no veto yet and takes no decision. Noema-Orin's vocabulary links now follow this repo's `main` (`e42851f6`).
- **Contract boundary:** zero RFC, ADR, schema or MUST changes.

## Packaged V1 RC deployed (af32ebd8) and pinned across repos — 2026-12-06

- **Pinned release set:** `Noema` `8fadb0f2` (`#1154` merged, deployed via run `47751979462` as Worker `af32ebd8-7b13-4a88-8b5a-807c33fb0673`, pin `#1155` merged); `Noema-Specs` `9ab9887` (`#523`); `noema-client==0.3.6` (`f211ef04`, PyPI verified); `Noema-Orin` `5787cfc` (synthetic `1,139` ✓; physical Orin PARTIAL during `#355` 24h soak).
- **ADR-015 evidence status:** `SYNTHETIC_DETERMINISTIC` PASS; `INTERNAL_HETEROGENEOUS_COHORT` PASS (`test.isolated-m2-cohort-001`); `INTERNAL_CIVILIZATION_RESEARCH` PASS (cold-verified + tamper-fail); `PHYSICAL_HARDWARE_QUALIFICATION` PARTIAL (`#355`/`#336`/`#337`/`#194`/`#310`); `INDEPENDENT_EXTERNAL_VALIDATION` BLOCKED (`#421–#423`).
- **Contract boundary:** Zero RFC, ADR, schema, or MUST changes.

## noema.guru Home portrait and the normative-change gate — 2026-12-05

- **VISUAL-DESIGN §10.1.1, Home portrait.** Below the door, `/` shows residents, sites, organisations and time, from the public `/v1/watch/live` record only, server-rendered with static fallbacks. The route graph replaces the table photo as the world still and the social card. Sites link to `/watch?place=<slug>`. Motion happens only on world events. The amendment adds no requirement to §10.1 or HOSTED-FIRST-ENTRY. Source: Noema `docs/redesign/baseline-and-recommendations.md`, owner decisions 1–3, 10, 11, 18 and 19.
- **HOSTED-FIRST-ENTRY.** The quoted runtime line now reads "MUDs for Agents." to match the runtime fix (decision 8). No requirement changed.
- **Standing grant (decision 17).** A PR that changes an RFC or an ADR, or adds, changes or removes a MUST, now waits for the owner's review after it goes green. Docs that change no requirement merge on green.
- **Next in Noema.** S3/S4 builds the portrait. Its deploy needs the owner.

## WATCH production continuation — 2026-12-05

Approved [deployment47550032734](https://github.com/Zero-State-LLC/Noema/actions/runs/47550032734) succeeded from Noema `be937e4087e9a97235f2238d5b21248664d9820f`. Live `/version`: Worker `356116b2-c53d-46fd-8a6a-6f1cf3a09f8f`, deployed2026-12-05T17:51:07.478017Z, officialSDK0.3.5, builtSpecs8ac14aef140d22415f07ed41d57da7b12bc83ad4. `/ready` ACTIVE/HEALTHY, ready=true, play_blocked=false, unchanged world/genesis. [Pin1106](https://github.com/Zero-State-LLC/Noema/pull/1106) merged as2203003f8c15d845ed46d5b653cc7a443ad2cf01. Allthree served WATCH bundles match their content hashes. Production mobile capture verifies map-first placement; final preview desktop/mobile captures are retained. Independent visual/device/AT/rights gates remain open. Rollback is prior1318f1d2.

SDK#91 merged as122deafd8efc1fb04515c86414b5d3b6f5684108; no new published package. m06#377 completed28 accepted outcomes,zero rejected,zero MOVE,allCivicExchange. This verifies unavailable-route avoidance, not settled movement; fleet expansion remains gated.

# Authorized Worker deployment pin

Worker1318f1d2-b8ec-4633-a800-55e497d87320 is live from Noema8bba685221cbbfec88631fc043e2b5c456c13c82, deployment47541092915 attempt2. Reconcile both active Worker fields, timestamp and source; retain independent SDK0.3.5, built Specs8ac14aef and GateA492ccc9. Historical acceptance unchanged. Full WATCH and canary movement qualification remain open. Run validation before landing this metadata slice.

# Reconciliation ready for main-branch CI

Parent505 merged as5e476cb2de8399e85002de6c393491009849e63c. PR507 now targets main and is ready for review. Approved source8213ea7 passes full local validation; this handoff update triggers normal PR validation after retargeting. Fetch exact-head CI/review before merge. No runtime deployment or gate promotion.

# Approved pin reconciliation validated

Owner approved exact active-pin assertion update. Full validation/run.sh now exits0:67tests pass, schema, direction, freshness and traceability pass. Historical fixture and all negative assertions retained. PR507 remains stacked on505; fetch final CI/review before landing.

# Approval applied (2026-12-05)

Owner approved the explicit active SDK pin assertion update and resumed WATCH/SQL diagnosis. Changed only expected_pin0.3.3→0.3.5; historical fixture and all positive/negative assertions retained. Full validation rerunning; do not claim passing until terminal result.

# Live deployment pin reconciliation (2026-12-05)

Branch fix/live-pin-reconciliation stacks on WATCH docs505. Production endpoint and immutable Noema deployment record agree on Worker956cfa78, official SDK0.3.5 and built Specs8ac14aef. Current-state and active operator instructions are reconciled; historical completed gates stay fixed. Direct SDK fixture validates without fallback. Full validation:67tests,1failure because tests/test_locked_contracts.py:13 explicitly expects0.3.3. Defect506 requires maintainer clearance to update that assertion; tests/validators untouched. Do not merge while validation is red. No deployment, external enrollment or gate promotion.

# Machine Handoff: Offline PSR-2/LEARN Spine & `noema-client==0.3.4` Ready (2026-12-02 14:55Z)

- **Status (`[OBSERVED]`):** No canonical schema, `specs/current-state.v1.yaml`, `event-catalog/0.2` (`OD-07`), or production deployment changed in this wave. Live production remains Worker `d28b974a-ea19-470d-868a-020d5bbee5ac` (`official_client: noema-client==0.3.3`, `world.perihelion-reach-3`, zero resets, `STUDY_ADMIN_UI_ENABLED` unset).
- **Draft PR `#494` (`spec/1040-governance-publication-offer`, commit `fda50ce`, CI green):** Tightened Draft negotiated `governance_publication` contract and added 3 v1 `additionalProperties: false` regression tests (`validation/test_hosted_observation_v1_compat.py`) with zero canonical schema mutations. Kept strictly in **Draft** per the owner decision deferring `#1040`.
- **Companion repos synced on `origin/main`:**
  - `Zero-State-LLC/noema-client` (`57e885e`): `v0.3.4` published to PyPI (run `46878164336`, `noema_client-0.3.4-py3-none-any.whl` & `.tar.gz`, 58/58 wire templates zero drift). Promoting `official_client_pin` to `0.3.4` remains a separate explicit deploy gate.
  - `Zero-State-LLC/Noema` (`4e42b88`): merged `#1048` (`N08` Compiler + `N09` Reproducibility Bundle), `#1049` (`N06` Observatory + `N07` non-mocked TS Lab), `#1050` (`N10` full offline `PSR-2` E2E dry-run), `#1051` (`N12` `PSR-1` candidate packet generator/validator), `#1052` (`N28` `v0.7 LEARN` capability graph projection), and `#1053` (`N29` full `PLAY -> NOTICE -> TEST -> CAPTURE -> BUNDLE -> LEARN` dry-run), validated offline against 14 canonical `Noema-Specs/specs/` JSON Schemas and `validate_study_privacy_redaction.py`.
  - `Zero-State-LLC/Noema-Orin` (`ba83743`): runtime untouched (`OD-05` freeze intact; `m01`/`m04`/`m05` live `0.3.3` canary active on physical Orin).
- **Next gates for the receiving machine:** (1) evaluate physical Orin `0.3.3` canary closed-session receipts (`N04`/`N05` → close `Noema-Orin#355`), (2) decide separately whether to promote `official_client` to `0.3.4`, (3) enroll 2 outside Tier-3 operators (`N11`, closing `#383`/`#421`) and execute live `PSR-1` (`N12–N15`, `#422`/`#363`) and `PSR-2` (`N16–N20`, `#423`/`#362`).

---

## Historical: Owner-accepted civilization continuation (2026-11-30 17:27Z)

Owner accepted the four recommendations at 2026-11-30T17:27:18.861Z. See [decision record](../integration/OWNER-DECISIONS-2026-11-30.md). RFC0145 now Accepted, explicit opt-in only and legacy/default unchanged. Accepted RFC0147 clarifies admitted PAUSED completion, generic INCIDENT fail-closed unless explicit policy and unambiguous authority, pending identity retention and verified resume. Separate agreement RFC preparation is authorized as Draft only, no new mechanic accepted. Root and isolated runtime worker are qualifying source changes, not deploying. Fresh source review/protected landing, recovery dependency integration, release, installation and canary remain gated. Keep historical proposal bytes and old receipts unchanged.

## Historical candidate handoff (2026-11-30 16:48Z)

- Latest operator work order: evolve existing runtime/official client/private Orin cognition and the existing WATCH door, retaining canonical authority, privacy and separate acceptance/rollout decisions. Spec #481 and child #482, runtime #1005/#1006/#1007, SDK #63, Orin #306/#307 track this isolated source work. Native dependency edges are published.
- Specs PR #483 source `25ee4ae5599539817df26639b230fefd2054222e` remains **Draft**, not accepted. Independent compatibility P1 `4741427079` is repaired with explicit OBSERVE `observation_schema=noema.hosted-observation/1`, complete closed hosted schema, full-wire fixtures and unchanged generic/default responses. Seven focused tests are included in38 full validation tests, not45 distinct tests. Validator/links/67 traceability rows and pinned graft rebuild/check pass. Exact build CI and independent no-major-issues receipt7284193058 are verified.
- Implemented cross-repository packet and DAG: `docs/integration/LIVING-CIVILIZATION.md`. Runtime PR1008 expanded source97bfa32 has complete native3291-pass/23-conditional-skip, TypeScript exit0, Python614-pass/46-skip38.16s and actual46-test/11-file HTTP SDK/Orin/full-schema campaign, zero skips. Runtime `docs/qualification/civilization-expanded-receipt.json` preserves full revisions/source fingerprints and explicit fixture limits. SDK PR64 source5ee1dc4 has331 full tests, green CI and fresh independent no-major-issues receipt7284318287 after socket-binding rollback repair. Orin PR308 e688e97 has11 successful checks and completed independent no-findings summary7284157428, on unmerged305→297 stack. Paired repairedSDK/Orin physical qualification passes892 tests, zero skips,135.162 s without installation/live calls.
- Runtime WATCH finding4742002824 is repaired in9f1f2b9 with tests-first paused/pending evidence-age checks and actual Brave browser proof; exact repair CI passed and fresh independent no-major-issues receipt7284602872 is verified. Operator-requested continuation shipped supply40fa4b9, institution14f55a3, historical reconstructionc6476f8 and frontier route utility97bfa32, with root17-test/four-file acceptance plus complete expanded qualification. Independent accepted-scope UI-only runtime PR1009 sourceee0cdd5 has green build/Worker CI and fresh no-major-issues receipt7285156886, with3203 native/612 Python passes. Normal auto-merge is disabled and formal review required, no bypass/settings/direct merge substituted. Fetch final documentation-only CI and fresh runtime1008 review before any landing. Specs source review clearance does not make RFC0145 Accepted and does not authorize client release/runtime deployment/fleet installation.
- Consolidated staged rollout/rollback, genuine accepted-mechanic campaign gaps, exposure/research limits and owner decisions are in runtime `docs/qualification/living-civilization-delivery.md`. Existing recoveryPR1004 remains OPEN/REVIEW_REQUIRED at16:13Z. Preserve canonical Players/history/pending action identity. No production migration, deploy, release, new public exposure or canary occurred.
- Next work: finish fresh final documentation-head CI/source review, then obtain eligible protected source landing and contract owner acceptance/revision decisions. Native child #484 records demonstrated missing successful RESOURCE_COMMITMENT performance and automatic expiry semantics; do not fabricate either as a passing campaign or add a mechanic before its own RFC. New mechanics/public fields/paid infrastructure, independent cohort/research promotion and real assistive-technology acceptance remain separately gated. Do not restart unrelated historical study control-plane work below or rewrite its settled decisions.

## Historical handoff and live reconciliation, preserved

## Live Worker reconciliation (2026-11-30 08:38Z)

Production deployment run `46382287547` succeeded after the user's explicit deploy authorization. OBSERVED `/version`: Worker `ab2fa321-7f17-4d7d-893e-4c6a0e52a0de`, deployed `2026-11-30T08:31:31.582635Z`; source `c8fe41828ff119e484f440d5a638293dbf1e37cb` is recorded by generated Noema#1002, merged `e02f49ef0700e9bb731f0e1cdc24d1ec424c9bbf`. At 08:38Z `/ready` was ACTIVE/HEALTHY, ready true and play_blocked false. `specs/current-state.v1.yaml` reconciles only current live provenance. Built Specs `81ca8c1`, official client `noema-client==0.1.24`, historical promotion evidence and study/auth qualification boundaries remain unchanged. This is not new acceptance or a second deployment. Continue the preserved work order below.

# Current handoff — authentication-event witness source evidence

The issuer/target package landed in [PR412](https://github.com/Zero-State-LLC/Noema-Specs/pull/412) as `cbf29e05f836fe8bf1fe85bda7101bd7f960ed62`; [literal mainCI43660587192](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/43660587192) succeeded at that merge. Both repaired technical axes passed; original BLOCKs and source cohorts remain history, not active reviews. Its missing-review occurrence is consumed, not eligible approval/security acceptance.

The [witness source research](../../specify/study-admin-ui/SOURCE-NOTES.md#authentication-event-witness-source-research) pins runtime `5ed9635f7fbd73bbab6dbc5bd3fad6ffbe51d627` and public Supabase Auth `3e79d8513b67d7dc3f234153aacc074daf82db5f`. Public `/token` does not accept Noema’s literal code grant; PKCE requires a verifier absent from the inspected request. This is source/version-bound, not a demonstrated deployed failure, and changing one literal or switching to `/oauth/token` is not a qualified repair. HTTP200, request type, schema property, later user/session/refresh or mailbox label alone cannot establish every selected same-event witness predicate. No authentication/tenant/resource call, runtime-helper execution or Noema runtime source change is claimed by this evidence.

Next evidence gate is a separately scoped non-production provider build/route and fresh-event/control probe, then mounted/record/consumer/durable/browser qualification under a separate Noema implementation work order. No new auth factor, confirmation default, flow exclusion, witness format, numeric freshness/retention, transport or registered schema/version is adopted. Source evidence is not actual event qualification. Both latest operator choices and four prior models stay settled; do not ask again.

## Preserved qualification plan and study boundaries

## Earlier qualification plan — preserved cutoff

The [identity qualification plan](../../specify/study-admin-ui/contracts-draft/api-proposal/IDENTITY-QUALIFICATION-PLAN.md) consolidates thirteen local obligation/evidence rows from bounded source-only issuer/Account, invitee/contact and currentness/seam inspection. Baselines are Specs `52689df4ba70f28986412c70b786bbe8d384ed9a` and runtime `5ed9635f7fbd73bbab6dbc5bd3fad6ffbe51d627`. That plan landed in PR411 as `a0619af764b2793bed22a6ffd8fdf2d472eacfa1` with literal main-CI43651528589 SUCCESS; it is not completed D02 qualification or runtime authority. Its own exact-head CI/review/publication state belongs to its live PR and mutable evidence ledger.

Next coherent packages: issuer/registry admission predicates and real configuring-actor proof; invitee targeting/contact normalization/reassignment/recovery; shared replay/lifetime/privacy/durable/output and mounted/browser qualification. Selected models stay settled. The later [issuer/target contract](../../specify/study-admin-ui/contracts-draft/api-proposal/ISSUER-TARGET-CONTRACT.md) now fixes the producer family and initial target scope through explicit separate answers; actual witness/policy/adapter qualification stays open. The management-issuer existing-Account-only selection does not rewrite canonical human onboarding or intended-invitee resolution; the earlier staging suggestion was not selected at PR411, but the later explicit answer now chooses existing stable HumanPrincipals first/contact-only deferred. Necessary identity-state reads and reviewed bookkeeping are not falsely called forbidden study-data reads or zero writes.

## Verified predecessor and host recovery

[PR #410](https://github.com/Zero-State-LLC/Noema-Specs/pull/410) landed as `52689df4ba70f28986412c70b786bbe8d384ed9a`; [literal main-push CI 43639193194](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/43639193194) succeeded. The fixture repair preserves the original recorder body, assertions, injected failure and timeout and adds the spaced-host-interpreter regression. After a later observed host-wide native-import stall, normal reboot recovery was independently verified in both existing environments: focused4/full27, unchanged validators/offlinefreshness/67GateB and direct startup/native-import controls passed at that merge. Those are 27 unique tests replayed twice, not54; focused4 overlaps. No reinstall/source change or weakened OS protection was needed. Pre-reboot failures remain history; exact OS trigger and permanent nonrecurrence are unproved. Do not reopen this cleared incident without new evidence.

The earlier substantive study-model cutoff remains [PR #409](https://github.com/Zero-State-LLC/Noema-Specs/pull/409), merge `4c25bb4e6c641394a4fe6f95e44fee4a79ba2e23`, with [literal main CI 43630619582](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/43630619582). [Roadmap](../ROADMAP.md#study-administration-draft-preparation) records eleven bounded study publications #399–#409; tooling410 is separate, not a twelfth study operation. Historical pins are not moving docs tips.

## Settled Draft selections

- [Registry model](../../specify/study-admin-ui/contracts-draft/api-proposal/IDENTITY-AUTHORITY-DESIGN.md): owner-authorized out-of-band seed/change/recovery, with no registry-configuration UI yet.
- [Account resolution](../../specify/study-admin-ui/contracts-draft/api-proposal/ACCOUNT-RESOLUTION-DESIGN.md): existing uniquely qualified eligible Account link only for initial management; missing, ambiguous or unavailable linkage refuses without implicit provisioning. The inspected combined offline binder also has Player/Controller/credential effects and is not a qualified hosted Account-only resolver. Canonical human onboarding and invitee-contact flows remain separate.
- [Same-actor binding](../../specify/study-admin-ui/contracts-draft/api-proposal/SAME-ACTOR-BINDING-DESIGN.md): one server-established relation between verified identity, qualified existing Account and that SAME actor's valid existing Admin admission. Unbound/shared legacy contexts and independently paired credentials refuse the new boundary; existing legitimate Admin, isolated Player-plus-Admin and device approval remain unchanged. Account equality alone does not prove one actor or one natural person.
- [Carrier](../../specify/study-admin-ui/contracts-draft/api-proposal/BINDING-CARRIER-DESIGN.md): server-side record plus opaque credential/reference, with authoritative revalidation per management request. The later explicit “do as recommended” selected this Draft model; the earlier form timeout remains unanswered history. No installed machine fields, accepted protocol, transport/crypto/lifetime/adapter or live session follows. The separate read-only study credential is unchanged.

These choices remain settled for Draft preparation, not installed runtime authority. Study membership is admin-invited, least-privileged and exact-study/world scoped; it neither grants nor removes separately legitimate Admin authority. Steward designation can be added later through the Admin interface.

## Authority, tracking and remaining gates

[Project18](https://github.com/orgs/Zero-State-LLC/projects/18) remains the board; [parent #396](https://github.com/Zero-State-LLC/Noema-Specs/issues/396) stays OPEN / In Progress / not runtime-ready, with its existing ready-for-human implementation gate. [RFC-0131](../../rfcs/RFC-0131-study-access-control-plane.md) stays Draft / unaccepted / unimplemented. All occurrence-specific review exceptions through412 are consumed and not eligible submitted approval; a future exception needs its own exact target/head/gates/readback record. Static PASS, hosted/native CI, submitted eligible review and formal security acceptance remain different claims. Neither this document nor a previous consumed exception supplies new merge authority.

D01–D10, including full D02, remain unresolved for complete contracts/qualification. Concrete trust/link/eligibility/uniqueness/recovery, same-actor producer/currentness, configuring authority, target/contact policy, complete wire/schema/error/privacy/bounds and finite validity, durable adapter/clock/replay/transaction/output, recorded security review and mounted Worker/browser proof remain required. The plan’s thirteen local rows are obligations, not registered or executed test cases. Preserve D03’s missing-indicator exception and provenance, read-only `study.setup.read`, separately legitimate Admin and no invented two-Admin rule. Membership, management, Controller enrollment, steward designation/acceptance, consent, research, runs and export remain separate.

Implementation owner is **Zero-State-LLC/Noema**, not Specs. No live Account/Player/Controller/credential/session/role/configuration/registry/provider/resource/data/migration/deployment/enrollment/research/export/hosting or partner-coding action follows. Preserve runtime882/Q6,851,777frozen/source0,733OPEN, RFC0128, PSR, consent/steward/hosting and protected `noema-733-c9` scratch. Source-audit lanes are completed and consumed, not active observers or future proof. Previous report/review/watch completions do not restart themselves.
