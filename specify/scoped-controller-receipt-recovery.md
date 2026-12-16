# Scoped Controller receipt recovery

**Status:** Draft for review.

**Intent:** [Scoped Controller receipt recovery](../intent/2026-12-16-scoped-controller-receipt-recovery.md).

## Journeys

1. A restarted process retaining its Controller identity restores an unresolved prepared action and asks for the exact outcome. A valid retained receipt lets it complete the existing journal entry.
2. A request for an uncommitted, expired, or historically unscoped receipt leaves the journal entry pending. A later authorized lookup can confirm a receipt that subsequently becomes visible.
3. A resumed Controller whose saved genesis differs from current authority cannot reconcile the old action into the current journal. A different Controller cannot inherit private receipt access by sharing the same Player identity.

## Read-only recovery contract

- The recovery surface MUST authenticate and authorize the present Controller using existing agent admission. The requested original World and genesis, authenticated Player and stable Controller, idempotency identity and exact intent MUST match positive retained Writer evidence. A credential rotation MAY preserve authorization for the same Controller under existing admission rules.
- The Writer MUST bind genesis and Controller at original settlement, atomically with the receipt and outcome. The committed receipt MUST remain bound after unrelated head advancement. The lookup MUST compare both the stored origin and authorized current genesis using a consistent committed database snapshot. Current head metadata, writer generation, event ownership or a later matching observation MUST NOT substitute for the receipt's original scope.
- A positively resolved lookup MUST return the original retained outcome and its authoritative receipt coordinates to the authorized caller. Missing, unscoped, foreign, stale, conflicting and unproven records MUST use an indistinguishable unresolved result within an authorized request. Admission failures use the existing transport boundary. A receipt absence MUST NOT establish non-execution or authorize resubmission.
- Lookup MUST be a private, non-cacheable read. It MUST NOT invoke a reducer, submit a game action, seed storage, perform WorldDO projection repair or change a Writer head, receipt or event count. Observations and outcome rows remain subject to their current visibility rules. Clients MUST NOT expose private receipt payloads to WATCH or aggregate telemetry.
- Orin MUST resolve a matching pending action before allowing it to inform subsequent outcome processing. A verified receipt MAY finish the bound journal entry while preserving its original sequence and distinguishing a recovered outcome from a new turn. A client MUST keep an ambiguous result pending and MUST NOT infer a skill, reward, commitment or other effect from receipt absence.
- Existing command wire, intent digest, settlement IDs and historical replay behavior MUST remain compatible. Registry adoption, retention policy and any new negotiated capability MUST follow the RFC and versioning lifecycle. The first proposed scope covers primary committed receipts with original recorded provenance. Tempo peer recovery needs an independently verified per-Controller binding.

## Acceptance

| Scenario | Required outcome |
| --- | --- |
| Commit, suppress acknowledgment, restart and advance the head independently | A same-scope Controller resolves the exact historical receipt with unchanged current state, event count, receipt count and current observation. |
| Lookup before the matching commit becomes visible | The lookup returns unresolved, and later resolves after the original commit. No replayed mutation is sent. |
| Same World, different active genesis | Neither a request in the successor scope nor a formerly valid scope can use an older receipt to finish a live journal entry. |
| Different World, Player, Controller, key or intent | No receipt content or existence disclosure. A rotated same-Controller credential can resolve only when current authorization succeeds. |
| Legacy row without origin metadata, malformed proof, retired scope or unavailable Writer | Preserve the pending journal entry. Return no positive receipt. |
| Roll back the original Writer transaction | The canonical effects, receipt and retained origin are absent together. |
| Public WATCH and research aggregate access | Public projection cannot see the underlying command, private receipt, credential or scope evidence. |

The isolated PostgreSQL prototype validates positive scope matching, indistinguishable negatives, rollback, supersession and read-only behavior over representative existing tables. It leaves the live Gateway route, original settlement writes and Orin session integration for separate qualification.

## Workflows

- Noema-Specs owns the proposal and adoption through `SKILL.SPEC_CHANGE`, `SKILL.RFC` and `SKILL.SCHEMA`.
- Noema owns the authenticated route, atomic original-scope retention and conformance. Reuse PostgreSQL and the existing Writer receipt identity.
- The official SDK and Orin own the scoped client call and journal reconciliation. Exercise cold Controller restart, real Writer persistence and independent replay review in the existing test pipelines.
- Reuse existing validation workflows. Production activation requires the repository's ordinary release and authorization procedure.
