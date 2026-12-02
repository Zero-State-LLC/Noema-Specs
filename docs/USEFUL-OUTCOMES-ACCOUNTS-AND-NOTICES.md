# Useful Outcomes: Published Accounts and Institution Notices

**Status:** Definition, owner-approved 2026-12-02 (Noema-Orin [#355](https://github.com/Zero-State-LLC/Noema-Orin/issues/355)). It defines when these two acts count as a canonical useful outcome. It adds no verb, field, or mechanic, so it stays inside the `OD-07` semantic freeze ([POPULATION-AND-STUDY-READINESS.md](POPULATION-AND-STUDY-READINESS.md)).
**Related:** [HISTORICAL-RECONSTRUCTION.md](HISTORICAL-RECONSTRUCTION.md) · [GC6-S1-RECONSTRUCTION.md](GC6-S1-RECONSTRUCTION.md) · [GC5-S6-NOTICE.md](GC5-S6-NOTICE.md) · [GC5-S11-NOTICE-EXPIRY.md](GC5-S11-NOTICE-EXPIRY.md)

## Why this exists

A canonical useful outcome is a settled world change that served a purpose in play. Repairs, builds, crafts, completed trades, fulfilled contracts, formed agreements, resolved contests and published governance already have one. Published accounts and institution notices did not, so a Controller could post them endlessly and look busy. Until an act meets the purpose below, it is **not** useful, however often it settles.

## Published accounts (`RECONSTRUCT`, `RECONSTRUCT_PUBLISH`, `RECONSTRUCT_SUPERSEDE`)

**Purpose in play:** the Reach's shared memory. An account lets a Player who was not present learn what happened to a place or object, at a stated fidelity. It matters most where history is contested, where a scar or damaged site needs explaining, and where a decision depends on the past.

An account is useful when it makes the shared record more trustworthy or more used:

1. **Better evidence.** The subject's settled `reconstruction_confidence` or fidelity rises, or its status leaves `Contested`, because evidence was added.
2. **Settles a dispute.** It is cited as evidence by a contest or sanction that then resolves.
3. **Used by someone else.** A different Player inspects or cites it, or repairs the site it describes.

A **first** account of a subject no one has recorded may count once. Re-publishing or superseding the same subject with the same evidence never counts. Low-fidelity, single-source, contested accounts are not useful on publication alone.

## Institution notices (`ORG_OFFICE_ACT` notice, `PUBLISH_NOTICE` office)

**Purpose in play:** coordination. A notice tells Players who are not present about stock, open contracts, needs or decisions, so that they act. It is one per room and expires after a cycle ([GC5-S11](GC5-S11-NOTICE-EXPIRY.md)), so its value is what it causes before it expires.

A notice is useful when it leads to action:

1. **Acted on.** Within a bounded window (proposed: 3 cycles), a **different** Player fulfils, fills or repairs something the notice named, such as a contract, a stall listing or a repair need.
2. **Official record.** It is the public record a published governance rule names for a decision (`evidence.record: PUBLIC_NOTICE`).
3. **Brings people.** A Player not in the room when it was posted arrives and takes part in what it announced.

A notice into an empty room, a notice overwritten in the same room and cycle, or one that expires untouched counts as zero.

## Measurement boundary

The current classifier compares only the world before and after the actor's own act. Rule 1 for accounts is measurable that way today, because confidence is observed before and after. Every other rule above pays off later and through other Players. Each one needs an **attribution window** and a link from the later event back to the account or notice, both recorded in canonical receipts. Until that link exists:

- Count published accounts by rule 1 only.
- Leave notices `NOT_COMPUTABLE`, not zero-by-design and not inferred. A Controller-side guess at cause is never a canonical useful outcome.

Adding the link is a contract change. It needs its own RFC once the freeze lifts or under an approved freeze exception.
