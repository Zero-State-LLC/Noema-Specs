# Scoped Controller receipt recovery

**Status:** Draft for review.

**Intent:** [Scoped Controller receipt recovery](../intent/2026-12-16-scoped-controller-receipt-recovery.md).

## Journeys

1. A restarted process retaining its Controller identity restores an unresolved prepared action and asks for the exact outcome. A valid retained receipt lets it complete the existing journal entry.
2. A request for an uncommitted, expired, or historically unscoped receipt leaves the journal entry pending. A later authorized lookup can confirm a receipt that subsequently becomes visible.
3. A resumed Controller whose saved genesis differs from current authority receives a genesis-not-current result. It cannot reconcile the old action into the current journal. It can move the unchanged entry into historical custody and then begin the current journal. A different Controller cannot inherit private receipt access by sharing the same Player identity.

## Read-only recovery contract

- The recovery surface MUST authenticate and authorize the present Controller using existing agent admission. The requested original World and genesis, authenticated Player and stable Controller, idempotency identity and exact intent MUST match positive retained Writer evidence. A credential rotation MAY preserve authorization for the same Controller under existing admission rules.
- The Writer MUST bind genesis and Controller at original settlement, atomically with the receipt and outcome. The committed receipt MUST remain bound after unrelated head advancement. The lookup MUST compare both the stored origin and authorized current genesis using a consistent committed database snapshot. Current head metadata, writer generation, event ownership or a later matching observation MUST NOT substitute for the receipt's original scope.
- A positively resolved lookup MUST return the original retained outcome and its authoritative receipt coordinates to the authorized caller. Except under the genesis rule below, missing, unscoped, foreign, stale, conflicting and unproven records MUST use an indistinguishable unresolved result within an authorized request. Admission failures use the existing transport boundary. A receipt absence MUST NOT establish non-execution or authorize resubmission.
- The Writer MUST return a distinct genesis-not-current result when, in the lookup snapshot, the authorized World's committed head names a genesis other than the requested genesis. It MUST decide this by exact identifier comparison of that head's genesis and the requested genesis alone, before any receipt, Player, Controller, key, intent or origin comparison. On that path the Writer MUST NOT read receipt, settlement or origin records, and the result's content, size and timing MUST NOT depend on them. Every authorized caller for that World and genesis therefore receives the same result whether or not a receipt exists. The result MUST carry no receipt, origin, Controller or current-genesis value. It discloses only whether the requested genesis is the Writer head's genesis for the caller's own admitted World. During a switch the Writer head can change before observation reports the new genesis. A request naming a World outside the present admission fails at the transport boundary and receives no genesis comparison. A World without a committed head, a head that names no genesis, and a current-genesis request whose matching receipt has a different origin use the unresolved result. A Gateway or other intermediary MUST NOT create this result. It MAY relay the result only as a validated Writer reply, and MUST map an unavailable Writer or an invalid, oversized or unverifiable reply to the unresolved result.
- Lookup MUST be a private, non-cacheable read. It MUST NOT invoke a reducer, submit a game action, seed storage, perform WorldDO projection repair or change a Writer head, receipt or event count. Observations and outcome rows remain subject to their current visibility rules. Clients MUST NOT expose private receipt payloads to WATCH or aggregate telemetry.
- Orin MUST resolve a matching pending action before allowing it to inform subsequent outcome processing. A verified receipt MAY finish the bound journal entry while preserving its original sequence and distinguishing a recovered outcome from a new turn. A client MUST keep an ambiguous result pending and MUST NOT infer a skill, reward, commitment or other effect from receipt absence.
- A genesis-not-current result MUST NOT establish non-execution, authorize resubmission under any genesis, or finish, reorder or inform the current journal. The client MAY move the unchanged pending entry into historical custody: durable client storage outside every live journal that keeps the exact envelope, origin genesis and stable journal ID. It MAY then begin the journal for the current genesis. A custody entry remains a pending action for every rule in this section. A client MUST NOT replay, retry or resubmit it automatically. A client MUST NOT begin or resume a journal for a custody entry's origin genesis until it has restored that entry there as pending. A restored entry follows the normal lookup rules, so a verified receipt MAY then finish it. Otherwise the entry stays unresolved until a separately authorized historical disposition contract decides it. The result describes only the lookup snapshot. A later lookup MAY return another result if the authorized genesis changes again.
- Existing command wire, intent digest, settlement IDs and historical replay behavior MUST remain compatible. Registry adoption, retention policy and any new negotiated capability MUST follow the RFC and versioning lifecycle. The first proposed scope covers primary committed receipts with original recorded provenance. Tempo peer recovery needs an independently verified per-Controller binding.

## Acceptance

| Scenario | Required outcome |
| --- | --- |
| Commit, suppress acknowledgment, restart and advance the head independently | A same-scope Controller resolves the exact historical receipt with unchanged current state, event count, receipt count and current observation. |
| Lookup before the matching commit becomes visible | The lookup returns unresolved, and later resolves after the original commit. No replayed mutation is sent. |
| Same World, request names the formerly valid genesis after the head moves to a successor | Genesis-not-current, identical for every authorized Controller with or without a matching receipt and carrying no receipt fields. The live journal entry does not finish. Writer state and counts are unchanged. |
| Same World, successor-genesis request for a receipt retained under the older genesis | Unresolved. No receipt content or existence disclosure. |
| Writer unavailable, or its reply invalid or oversized, after the head moves | Unresolved. The intermediary does not report genesis-not-current. |
| Writer head moves before observation reports the successor genesis | The lookup for the origin genesis returns genesis-not-current. A client holding that entry in custody cannot resume the origin journal without restoring it, so the entry stays pending until lookup and observation agree. |
| A custody entry's origin genesis becomes current again | The client restores the entry as pending before resuming that journal and does not replay it. A verified receipt may then finish it. Otherwise it stays pending. |
| Different World, Player, Controller, key or intent | No receipt content or existence disclosure. A rotated same-Controller credential can resolve only when current authorization succeeds. |
| Legacy row without origin metadata, malformed proof, retired scope within the current genesis or unavailable Writer | Preserve the pending journal entry. Return no positive receipt. |
| Roll back the original Writer transaction | The canonical effects, receipt and retained origin are absent together. |
| Public WATCH and research aggregate access | Public projection cannot see the underlying command, private receipt, credential or scope evidence. |

The isolated PostgreSQL prototype validates positive scope matching, indistinguishable negatives, rollback, supersession and read-only behavior over representative existing tables. Current hosted fixtures still return the unresolved result for a formerly valid genesis and must change when this contract is adopted. It leaves the live Gateway route, original settlement writes and Orin session integration for separate qualification.

## Workflows

- Noema-Specs owns the proposal and adoption through `SKILL.SPEC_CHANGE`, `SKILL.RFC` and `SKILL.SCHEMA`.
- Noema owns the authenticated route, atomic original-scope retention and conformance. Reuse PostgreSQL and the existing Writer receipt identity.
- The official SDK and Orin own the scoped client call and journal reconciliation. Exercise cold Controller restart, real Writer persistence and independent replay review in the existing test pipelines.
- Reuse existing validation workflows. Production activation requires the repository's ordinary release and authorization procedure.
