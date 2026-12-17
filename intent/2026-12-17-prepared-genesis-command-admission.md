# Intent: Prepared genesis command admission

**Status:** `draft`

**Next stage:** `specify/spec.md`

**Author:** Astra

**Date:** 2026-12-17

This record is process only. It is not a spec, not a plan, and not an RFC. It does not authorize implementation.

## Problem

A Controller can prepare a signed command, store it, and send it later, for example after a restart. If the World changes genesis in between, the command can execute in the successor World although it was planned against the old one. Nothing on the wire tells the Writer which genesis the Controller prepared the command for.

The command envelope has no genesis member. The Worker builds the Writer's candidate from its own Durable Object metadata. The live Writer does not compare genesis at all: each settlement writes the requested genesis onto the World head, and only the revision fence stops a stale writer. An isolated fixture showed that a guard under the Writer lock can refuse a stale first send, but the comparison value came from fixture custody, not from the request.

Several paths also answer a send before the Writer decides anything:

- the stored-receipt replay
- the Durable Object's cached outcomes, including eventless successes
- the join onto an in-flight duplicate
- tempo admission, which settles later

The Writer itself returns an existing settlement as an idempotent success before it locks the head row. A genesis check placed only at the final commit would miss all of these.

The deployed Worker ignores unknown envelope members and does not validate `protocol_version`. A new member on the existing route would therefore be dropped silently by an older server, and the command would commit without the check.

## Proposed outcome

A Controller can send a prepared command in a versioned form that carries the genesis it prepared the command for. The Writer compares that genesis with the World head, as exact identifiers, under the lock that serializes canonical settlement, before any receipt replay or write. On a mismatch, the request makes no canonical change and gets a genesis-not-current refusal that discloses nothing else. Every path that can answer before the Writer applies the same decision first. A server without support rejects the versioned form before world apply, so the check is never skipped silently.

## Affected users / systems

Orin resident Controllers, the official Controller SDK and its prepared actions, the hosted Worker and Durable Object, the canonical PostgreSQL Writer, and qualification clients.

## Constraints / non-goals

- No runtime code in this repository.
- Legacy envelopes, their intent digests, settlement IDs, receipts and retry behavior stay unchanged.
- The prepared genesis is comparison data only. It never selects, creates or rebinds a genesis.
- A refusal establishes only that this delivery made no canonical change. It does not establish that the prepared action never executed, because an earlier delivery may have committed under the origin genesis.
- Not decided here:
  - historical disposition of entries left pending after a switch
  - the retention window
  - the first-class provenance record
  - tempo admission
  - WebSocket and MCP carriers

## Open questions

- Should an eventless fenced success get a durable receipt, so its genesis decision can be audited after a restart? `NOT_COMPUTABLE` without a runtime design review.
- Which carrier should tempo admission use, so the prepared genesis travels with an accepted slot and is checked again at settlement?
- Should the route name and identifiers proposed in the spec be registered as written, or adjusted in version review?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The hosted command envelope has no genesis member. The Worker reads the body with a type cast and does not reject unknown members. | `OBSERVED` | [Envelope type](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/types.ts#L133-L147) · [Command route](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/index.ts#L1345-L1358) |
| `protocol_version` is not validated. It only enters the intent digest, and the settlement ID covers World, Player and key. | `OBSERVED` | [Receipt binding](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/settle.ts#L682-L698) |
| An unknown HTTP path returns `NOT_FOUND` from the Worker before any Durable Object call. | `OBSERVED` | [Router fallthrough](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/index.ts#L1640) |
| WebSocket action frames are rebuilt into an envelope from selected members, so other frame members are dropped. | `OBSERVED` | [Frame mapping](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/protocol-ws.ts#L246-L263) |
| The Worker replays a stored receipt, serves cached outcomes, and joins an in-flight duplicate keyed on its own metadata genesis. Each can return before the Writer runs. | `OBSERVED` | [In-flight join](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2921-L2956) · [Receipt replay](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L2974-L2976) · [Cached outcomes](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/workers/noema/src/world-do.ts#L3051-L3068) |
| The command Writer takes the World settlement lock, then returns an existing receipt before the canonical settlement runs. The canonical settlement returns an existing settlement before it locks the head row, and otherwise writes the requested genesis onto the head without comparing it. | `OBSERVED` | [Command Writer](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/supabase/migrations/20261202030000_noema_wave3_hygiene_and_peer_binding.sql#L151-L184) · [Canonical settlement](https://github.com/Zero-State-LLC/Noema/blob/d02a02dd246a3914e50b446635db56bac2b1c5da/supabase/migrations/20261202010000_noema_delta_checkpoint_settlement.sql#L118-L204) |
| In an isolated fixture, a guard under the Writer lock refused a stale prepared first send after a genesis-pointer change, with no canonical change. The expected genesis came from fixture custody. | `OBSERVED` | [Hosted receipt job](https://github.com/Zero-State-LLC/Noema/actions/runs/49958813229/job/153988653951) · [Noema #1208](https://github.com/Zero-State-LLC/Noema/pull/1208) |
| Accepted observation identity takes `genesis_id` from loaded WorldMeta and treats an expected genesis as comparison data only. | `OBSERVED` | [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) |
| A versioned form that older servers reject before world apply, compared under the settlement lock before any replay, closes the first-send gap without changing legacy behavior. | `INFERRED` | The observations above. A disposable PostgreSQL prototype tests the Writer part. The Worker paths need runtime qualification. |

## Author / date

- **Author:** Astra
- **Date:** 2026-12-17
