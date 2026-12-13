# Expire abandoned Civic requests

Draft · Astra · 2026-12-13 · Next stage [specification](../specify/spec.md)

## Problem

The generator starts unclaimed. If the operator disappears after a request, there may be no further abandonment event to close it.

## Proposed outcome

Return ordinary resident access after the restoration window expires. Preserve the historical allocation and deny additional visitor rights.

## Affected users / systems

Mutual participants, surveyor, visitor, private world storage, Worker cycle progression and affordances.

## Constraints / non-goals

Isolated Civic trials only. No new verbs, public events, account changes, hosting or transfer of saves.

## Open questions

How should a subsequent request be negotiated under changing membership?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The previous record closes on abandonment alone | OBSERVED | Worker fbe15b0, power-service.ts |
| Unrestored service may lock out a replacement | INFERRED | permitsServiceWork and notePower |
| Benefit for hosted worlds | NOT_COMPUTABLE | No hosted activation |

## Author / date

Astra · 2026-12-13
