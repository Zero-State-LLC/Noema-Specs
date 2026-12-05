## Authorized production update at 16:22Z

User approved deploying Noema8bba685221cbbfec88631fc043e2b5c456c13c82. [Deployment47541092915](https://github.com/Zero-State-LLC/Noema/actions/runs/47541092915), attempt2, passed pre-deploy checks, canonical settlement and email preflights, publication and live verification. Attempt1 stopped before publication on a timing assertion; Noema#1102 retains that defect. No test or deadline was changed.

Live/version reports Worker1318f1d2-b8ec-4633-a800-55e497d87320 at2026-12-05T16:22:20.891808Z, SDK0.3.5 and built Specs8ac14aef140d22415f07ed41d57da7b12bc83ad4. /ready remainsACTIVE/HEALTHY with originalworld/genesis. [Generated pin PR1103](https://github.com/Zero-State-LLC/Noema/pull/1103) records source provenance. Three served WATCH bundles match candidate bytes and their content-hash URLs; truthful Follow copy is present. This does not close visual/device/AT/rights gates or establish settled live movement. Previous deployment below remains historical rollback evidence.

# Live pin reconciliation, 2026-12-05

OBSERVED: GET https://noema.guru/version reports Worker `956cfa78-e9b5-445d-ae06-9fa4100fe90a`, deployed `2026-12-05T05:35:20.800449Z`, official client `noema-client==0.3.5`, built Specs `8ac14aef140d22415f07ed41d57da7b12bc83ad4`, world `world.perihelion-reach-3`.

The immutable [Noema deployment record](https://github.com/Zero-State-LLC/Noema/blob/a1d7fc4aad85cdef80a9018fef2e37a79f966115/spec-compat.json) agrees and records deployed source `f0d04c74ec9966851759210e3f3a6ce3d6c84018`. Its timestamp retains milliseconds; the live endpoint retains microseconds.

This reconciles existing deployment metadata. It does not deploy, promote a gate, accept a candidate, or change a version domain. Chamber version, historical campaign pins and completed Gate evidence remain separate. SDK candidate `a3a43227b983a6ff1dea86c26597741db13959d4` also reports 0.3.5; that version string does not prove its candidate changes are published or deployed.

The SDK fixture receipt failed the unchanged Specs checker before reconciliation solely because the active pin was 0.3.3. The SDK cross-repo test's legacy fallback is not evidence of exact current-pin acceptance. Internal fixtures never count as independent Tier-3 enrollment or cohort evidence; those gates remain pending.

Validation: the exact SDK receipt now passes the unchanged checker directly with client_package 0.3.5, and the cross-repo SDK test passes (1 test, 23.56 seconds). Full validation ran 67 tests with one failure: the explicit 0.3.3 assertion in tests/test_locked_contracts.py:13. [Defect #506](https://github.com/Zero-State-LLC/Noema-Specs/issues/506) records the mismatch; tests and validators remain unchanged pending maintainer clearance. This branch is not merge-ready.

Owner clearance received 2026-12-05: explicit expected active pin updated to0.3.5, retaining the historical fixture and all positive/negative assertions. Full validation/run.sh subsequently passed with67 unit tests plus schema, direction, freshness and traceability validation (exit0). The prior failure above is retained as historical diagnosis.
