# Offline world upgrade v1

Draft implementation profile of [generation.migration/1.0](spec.md). The operator owns an isolated Linux account. The target is [shared participation](handover.md) or continued [adaptive service](maintenance-mutual.md). Public clients have no upgrade operation.

## Supported transitions

| Adaptive source | Shared target | Allowed changes |
|---|---|---|
| Three residents and one local visitor, personal generator service available | Same roster with shared/1 selected | Replace the two software configuration bindings. Add empty survey and reserve evidence tables. |
| Three residents using adaptive plant service | Same occupancy and decision policy | Replace the two software configuration bindings. |

Pin both complete release archives and exact source and target configurations. Require the same genesis, identities, scopes, controllers, world, chronology and pair identifier. The visitor now uses Yard power and cannot request Civic power. Require explicit operator selection. Refuse incompatible service records, pending guest input, an incomplete scheduling round, outstanding requests or unsettled effects. An unconsumed outcome is a record to preserve.

## Workflows

1. Stop the original host, retain the original pair and make a private checkpoint under its matching kit. Keep its digest separately. Never import an untrusted save.
2. Require private canonical paths, exclusive ownership of the save, matching digest, exact schemas, a supported profile and a whole scheduling boundary. Verify the Worker object, receipt chain, projection and replay under the source version.
3. Copy into an unpublished private directory on the same filesystem. Verify every file. Apply only the specified changes there. Never create historical observations for newly enabled policies.
4. Load with the target verifier. Independently compare typed rows, record order, material state, institutions, sessions, resident memories and outcomes, commitments, evidence, replay and every public frame. Retain counts and hashes. Application identity mapping is the identity function.
5. Flush data and directories. Publish with one non-replacing directory rename and flush both parent directories. Bind the destination name to the checkpoint so that retry after a lost response cannot issue another copy. Refuse collisions. Leave incomplete staging directories outside the accepted world namespace.
6. Advance only the selected copy. On rollback, stop the candidate, preserve its history for investigation and restore the old checkpoint using its matching release. A divergent branch requires explicit reconciliation before any promotion.

## Acceptance

Prove continuity with an open resident project, post-upgrade participation, a later shortage response, a separate learned decision, and resumption under the prior release. Reject wrong digests, overlapping writers, altered bindings, schema drift and pending actions. Interrupt between database commits and immediately after publication. Verify an unchanged source, no partial publication and no duplicate on retry. Process loss does not establish power-loss durability. Production enrollment, service transfer, account migration and recovery of a diverging production tail remain separate qualifications.
