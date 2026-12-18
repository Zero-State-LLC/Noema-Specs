# RFC proposal · Isolated cooperative construction evidence

## Status

**Draft** · [Intent](../intent/2026-12-12-generation.md) · [Candidate contract](../specify/generation/spec.md)

## Decision requested

Review a private versioned evidence format for the existing BUILD_CONTRIBUTE operation. Test correspondence between a settled effect and visible construction while preserving the public redaction boundary. Public snapshots omit the internal identifiers needed for attribution. Sending private receipt data to spectators would create a disclosure risk.

## Scope and compatibility

No change to accepted RFC-0120 or RFC-0137, published schemas, live actions, credential admission, settlement, world history or public projection. Proposed human participation and dynamic topology are separate future reviews. Accepting this evidence format alone would grant neither.

## Security, replay and rollback

Restrict evidence to authorized isolated reviewers. Require authenticated scope and ordered receipt checks independently of the schema. Preserve observations for reproducibility with consent and documented retention. To withdraw, disable the experimental exporter and retain the underlying ledger. No conversion of existing events or cleanup of production state is required.
