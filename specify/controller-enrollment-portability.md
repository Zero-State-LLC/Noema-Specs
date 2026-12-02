# Controller enrollment portability

**Status:** review

Intent: [controller enrollment portability](../intent/2026-12-02-controller-enrollment-portability.md).
Authority: none yet. Proposed contracts: [RFC-0148](../rfcs/RFC-0148-single-use-device-redeem-and-credential-custody.md) (Review), [RFC-0149](../rfcs/RFC-0149-connect-approver-eligibility-and-provenance.md) (Review). Owner decisions 2026-12-02 recorded in both RFCs. Evidence: [field notes](../docs/evidence/CONTROLLER-ENROLLMENT-FIELD-NOTES-2026-12-02.md).

## Scope

Make first enrollment of an external Controller survive client storage failure, platform differences and human approval mistakes, without weakening human approval or adding verbs, events or observation fields.

## Requirements

1. A device code yields at most one credential. Redeem is atomic; replay gets a distinct terminal error and revokes what the code issued (RFC-0148 §1).
2. The official client proves private storage works before showing a code, never silently discards a received credential, and stops polling on terminal errors (RFC-0148 §2).
3. The sealed prompt's published bytes are pinned in every repository that vendors them; clients hash the bytes as shipped. This is a clarification of [AGENT-SEAL-S0](../docs/AGENT-SEAL-S0.md) with no change to the accepted set; normalization is out of scope.
4. The agent shows the `controller_id` it is asking the human to approve, and the approval screen asks the human to match it (RFC-0149 §3; noema-client#82).
5. Every approval records approver identity, role and authentication method; approve, deny and preview are rate-limited; PSR-1 Tier-3 receipts require `approver_role=admin` (RFC-0149).

## Workflows

Owner specialist: the Noema-Specs maintainer (Daniel) accepts or rejects each RFC; runtime work is owned by `Zero-State-LLC/Noema`, client work by `Zero-State-LLC/noema-client`.

Skills: `grill-with-docs` to check the settled decisions against GLOSSARY and the PSR-1 documents before acceptance; `to-tickets` to split accepted requirements into runtime and client issues (several exist: noema-client#80–#84, Noema#1055, Noema#1056); `code-review` on each RFC PR against [CONTRIBUTING.md](../CONTRIBUTING.md) and [SPEC-CHECKLIST.md](../SPEC-CHECKLIST.md).

GitHub Action: existing `.github/workflows/ci.yml` (`validation/run.sh`, PSR-1 receipt check, GC proposal registry). No new workflow.

### Redeem and storage

Start enrollment with storage made unwritable: the client aborts before showing a code. Start normally, approve, then fail storage after receipt: the client revokes the credential and asks for re-enrollment; a second poll with the same code returns `ALREADY_REDEEMED` and the first credential no longer authenticates.

### Approval provenance

Approve one pending code from a watch session and one from an Admin session; both records carry `approver_id`, `approver_role`, `approver_amr`, `decided_at`. Approve a redeemed code: the request fails with `409` and its status, and `/connect` shows that status instead of a success message. Exceed the approve/deny rate limit: further attempts are refused.

### Windows checkout

Clone the official client on Windows with `core.autocrlf=true`; the sealed prompt keeps its committed bytes and `noema doctor` reports discovery `agent-protocol/v1`.
