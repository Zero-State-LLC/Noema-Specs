# RFC-0149: CONNECT approver eligibility and provenance

## Status

**Review**

Date: 2026-12-02. Moved Draft → Review on owner instruction after the open questions were settled (Owner decisions 2026-12-02 (Daniel, "approved", in reply to the recommendations recorded in PR #501)). Not accepted. Amends [RFC-0120](RFC-0120-agent-only-player-identity.md) §5 and [ADR-0009](../docs/adr/0009-psr1-and-study-promotion-evidence.md) only on acceptance. No runtime, client, schema or version change is authorized by this draft.

Intent: [controller enrollment portability](../intent/2026-12-02-controller-enrollment-portability.md). Specification and workflows: [controller enrollment portability](../specify/controller-enrollment-portability.md). Evidence: [field notes F3/F4](../docs/evidence/CONTROLLER-ENROLLMENT-FIELD-NOTES-2026-12-02.md).

## Problem

Who may approve a device enrollment, and what is recorded about them, is unspecified, and the PSR-1 documents disagree.

Runtime today (`OBSERVED`, `Zero-State-LLC/Noema` `aade6a5`):

- `requireDeviceApprover` accepts any HumanPrincipal (every HumanPrincipal carries roles `spectator` and `authorizer`) or an Admin session (`workers/noema/src/device-enrollment.ts`, `auth.ts`). Watch sign-in has no allowlist.
- `approvalActor` records a human as `approver_id=<identity_id>`, `approver_amr=email_magic_link`; an Admin as `approver_id=approver_amr=admin_session`, dropping the real `operator_id`. The emailed-review approve path records no approver.
- Admin sign-in is also an email magic link plus allowlist, so the two sessions share one authentication method and differ only in authority.
- Approve on a non-`pending` code is refused with `409` on both paths.
- Approve, deny and preview have no rate limit; preview is unauthenticated; any signed-in human can deny any pending code; user codes carry 32 random bits with a 30-minute TTL.
- `/connect` says "A watch link or Admin session can approve"; the watch email says "This is a spectator session, not Admin."
- `scripts/psr1_candidate_packet.mjs` rejects receipts unless `approver_amr=admin_session`.

Specs today (`OBSERVED`): RFC-0120 §5 starts CONNECT from "human account" with no extra authorization; [AUTH-AND-IDENTITY.md](../docs/AUTH-AND-IDENTITY.md) requires a "Human (already authenticated)" and specifies what the approval screen shows, not who approves or what is recorded. PSR-1 Quickstart, Scenario and Operator Handoff require `approver_amr=admin_session`; ADR-0009 says the Tier-3 operator has no Admin allowlist access and enrolls "without admin bypass"; the Tier-3 Runbook and Adapter bar say the operator approves "via watch-link".

## Context

`amr` (RFC 8176) names authentication methods; `admin_session` names authority, so it is the wrong kind of value. RFC 8628 §5.1 asks servers to rate-limit user-code attempts; §5.4 asks that users confirm they possess the device. GitHub and Google let any signed-in user authorize a device for their own account. NOEMA approval grants a game-scoped Controller credential, not access to the approver's data, so the harm from a phished approval is attribution, uninvited agents and research contamination rather than data loss (`INFERRED`).

Security boundary and protocol change per [CONTRIBUTING.md](../CONTRIBUTING.md); claims-policy change for PSR-1 receipts.

## Proposed change

### 1. Eligibility

Any authenticated HumanPrincipal holding `authorizer` MAY approve or deny a pending device enrollment. An Admin session MAY also approve. Approval MUST NOT create Player ownership, rebind or revocation rights; those require a separate RFC.

### 2. Provenance

Every approval and denial, on every path (signed-in `/connect` and emailed review), MUST record:

| Field | Meaning |
|---|---|
| `approver_id` | HumanPrincipal identity id, or Admin `operator_id` |
| `approver_role` | `authorizer` or `admin` |
| `approver_amr` | RFC 8176-style method, e.g. `email_magic_link`, `operator_token` |
| `decided_at` | Server time of the decision |

`approver_amr=admin_session` is a legacy alias for `approver_role=admin`; readers MUST accept it for records written before acceptance, and writers MUST NOT emit it after acceptance.

### 3. Abuse limits

Approve, deny and preview MUST be rate-limited per principal and per source address. Initial values: approve and deny 10 per hour per principal and 30 per hour per source address; preview 30 per 10 minutes per source address; excess requests get `429` with `Retry-After`. Values are operational and MAY be tuned without an RFC; removing the limits needs one. Deny on a pending code MUST be limited to the approver who later approves it or to Admin. The approval screen MUST show the `controller_id` and ask the human to confirm it matches what their agent displays (client display is RFC-0148 / noema-client#82). Approve on a code whose status is not `pending` already fails with `409` and that status (`approveDevice`, `approveDeviceReview`); this MUST be retained, and `/connect` MUST show the looked-up status and disable Approve unless it is `pending` (Noema#1055).

### 4. PSR-1 evidence (ADR-0009 amendment on acceptance)

A Tier-3 enrollment receipt records `approver_role`, and PSR-1 receipts require `approver_role=admin` (selected, Owner decisions 2026-12-02 (Daniel, "approved", in reply to the recommendations recorded in PR #501)). The outside operator starts enrollment on their own host; a Zero State Admin approves on `/connect`, and the record carries that Admin's real `operator_id` as `approver_id`. A watch-session approval is a valid enrollment but not PSR-1 evidence.

This is the route the locked [PSR-1 Scenario Contract](../docs/PSR-1-COMPATIBILITY-AT-SCALE-SCENARIO.md) already chose (#381, #383). ADR-0009's "without admin bypass" means an Admin minting a credential out of band, which the Scenario contract defines as not this route; Admin approval on `/connect` is not a bypass. Operators send their `user_code` to Zero State only through the agreed channel and confirm on the approval screen that the `controller_id` matches what their agent shows (RFC 8628 §5.4).

### 5. Copy (runtime, non-normative)

The watch email sent with a connect code says it signs the reader in to watch NOEMA and approve agents they run, that it is not an Admin session, and that humans never play.

## Alternatives

- **Admin-only approval.** Rejected: contradicts RFC-0120 self-service CONNECT and adds no assurance, since both sessions use the same email factor.
- **Status quo.** Rejected: ambiguous provenance, contradictory PSR-1 documents, unthrottled approve/deny.
- **PSR-1 approval by an outside `authorizer` (watch link).** Rejected for PSR-1 evidence: it would reopen locked Scenario criteria mid-campaign, and outsider self-approval proves self-service, which RFC-0120 already provides, not that Zero State vetted cohort membership.
- **Stronger approval factor (passkey).** Deferred: right direction against device-code phishing, but needs new authentication infrastructure.

## Compatibility

Additive record fields; legacy `admin_session` accepted on read. No `agent-protocol/v1`, observation, verb or event change. `psr1_candidate_packet.mjs` and `tools/check_psr1_readiness.py` change with the selected §4 rule.

## Data impact

Device records gain `approver_role` and `decided_at`; existing records keep their values. No backfill of identities for past emailed-review approvals (recorded as `NOT_COMPUTABLE`).

## Research impact

PSR-1 and PSR-2 receipts gain an explicit approver role, removing an ambiguity in who authorized each Controller. No world semantics change.

## Security impact

Throttles code enumeration and denial griefing, makes approval attribution honest, and keeps ownership out of approval so a stolen `user_code` cannot become a Player takeover.

## Migration

Runtime: record the fields on both paths, add rate limits, show the looked-up status in `/connect` (Noema#1055), fix the email copy. Specs on acceptance: RFC-0120 §5 amendment note, AUTH-AND-IDENTITY device-flow section, ADR-0009 amendment, PSR-1 document set per §4.

## Validation

Before acceptance: Worker tests that both approve paths record all four fields, that rate limits trigger, that deny by a non-approver is refused, that the existing non-pending `409` is kept, and that a Supabase `amr` array is stored as a method string rather than `[object Object]`; receipt-checker tests for the selected §4 rule; a validator marker that the PSR-1 documents agree.

## Rollback

Drop the rate limits and status check independently; provenance fields are additive and can be left in place. Reverting §4 restores the current PSR-1 wording.

## Resolved questions

Owner decisions 2026-12-02 (Daniel, "approved", in reply to the recommendations recorded in PR #501):

- §4: rule (a), Admin approval for PSR-1 Tier-3 receipts.
- Approver revoke rights: none. Approval grants no ownership, rebind or revocation rights, so a stolen `user_code` cannot become a Player takeover. Revocation stays with the agent itself and Admin; human-side ownership needs its own RFC.
- Rate limits: initial values in §3.

## Unresolved

None open. Acceptance requires the Validation evidence above.
