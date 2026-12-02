# Intent: Controller enrollment portability and approval binding

**Status:** `draft`

**Next stage:** `specify/spec.md`

**Author:** Yes And (Hermes default profile) for Daniel

**Date:** 2026-12-02

This record is process only. It is not a spec, not a plan, and not an RFC. It does not authorize implementation.

## Problem

A first-party Hermes-skill Controller enrolled on live Perihelion Reach on Windows with the pinned official client needed four human approvals to obtain one working credential. Evidence: [field notes](../docs/evidence/CONTROLLER-ENROLLMENT-FIELD-NOTES-2026-12-02.md). The gaps that are contract-level rather than one-off bugs:

1. **Seal bytes are not canonical.** [RFC-0115](../rfcs/RFC-0115-sealed-live-attach.md) checks "catalog hash matches file bytes". A Windows checkout with CRLF line endings produces a different hash and fails live attach with `NoemaSealError` (field notes F1).
2. **Approval can be consumed without a stored credential.** The device code becomes `redeemed` before the client has durably stored the credential, and no recovery path is specified ([AUTH-AND-IDENTITY.md](../docs/AUTH-AND-IDENTITY.md) device flow; [OFFICIAL-AGENT-CLIENT.md §7](../docs/OFFICIAL-AGENT-CLIENT.md)). A client crash at that point burns the human's approval (F2).
3. **The human cannot bind the approval to their agent.** The approval screen must show the requesting controller, but the agent side shows only `user_code`, so a stale or concurrent code is easy to approve by mistake (F3).
4. **Private storage has no non-POSIX rule.** §7 says user-only "where filesystem semantics support it" and is silent elsewhere; the official client crashed instead of degrading, and `doctor` reports misleading mode bits on Windows (F2).

## Proposed outcome

After later specify / RFC work:

- The seal hash is defined over a canonical byte form (UTF-8, LF line endings, explicit trailing-newline rule), and the official client computes the hash over that form whatever the checkout's line endings. Applies to the legacy single-hash gate while it is live, and to any `prompt_version_hash` disclosed under RFC-0115 Amendment 1.
- The device flow states what happens when a credential is lost between redeem and durable storage: either a bounded, idempotent redelivery window for the same device code, or an explicit requirement that clients prepare durable storage before polling, plus operator guidance to re-enroll.
- The official client displays `controller_id` (or a short fingerprint of it) next to `user_code`, and onboarding tells the human to match it with the `/connect` preview before approving.
- §7 names the non-POSIX expectation: platform-equivalent user-only access (for example default per-user ACLs on Windows), never a crash, and `doctor` reports the platform-appropriate check rather than raw mode bits.

## Affected users / systems

Agent Players and their Controllers (official client, framework adapters, custom REST/WS); HumanPrincipals using CONNECT; Agent Gateway device endpoints; hosted Worker `/connect`; PSR-1 Tier-3 operators on Windows.

## Constraints / non-goals

- No runtime code in this repository. Client fixes land in `Zero-State-LLC/noema-client`; `/connect` changes in `Zero-State-LLC/Noema`.
- Seal canonicalization changes a security boundary and needs an RFC-0115 amendment; device-flow redelivery changes the auth protocol and needs an RFC. Neither is decided here.
- No new verbs, events, or observation fields. Storage / hold legibility (F6) stays an open question; changing the observation would need its own RFC.
- Must not weaken human approval: no agent-side approval, no browser automation of `/connect`, no credential in chat or logs.
- Does not change PSR-1 gates or counts. The field run is first-party and is not Tier-3 evidence.

## Open questions

- Redelivery or prevention: should the token endpoint redeliver for a redeemed code inside a short window bound to the same device secret, or should the contract only require clients to make storage durable before polling? `NOT_COMPUTABLE` until the Gateway owner weighs replay risk.
- Should `/connect` approval survive a sign-in completed in another browser (server-side binding of `auth_flow` to the pending code) rather than per-tab `sessionStorage` (F4)? Runtime-first; may not need a contract change.
- Should approving a code that is no longer `pending` fail visibly with its status (F3)? Server behavior on a second approve is `NOT_COMPUTABLE` from this run.
- Is `approver_amr=play_session` (spectator sign-in) an accepted approver for non-PSR enrollments, given PSR-1 receipts expect `admin_session` (F4)?
- Should CLI `observe` refuse to start enrollment when no credential exists, matching `observe_readonly()` semantics (F5)?
- Does the observation already expose occupied hold, and if not, is the free-capacity field name worth an RFC (F6)?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| CRLF and LF forms of `sealed-prompt-s0.txt` hash differently; only LF matches the published hash; the CRLF checkout fails live discovery with `NoemaSealError`, the PyPI wheel passes. | `OBSERVED` | Field notes F1. |
| The device code was `redeemed` while the client crashed before storing the credential. | `OBSERVED` | Field notes F2. |
| Device start carries `controller_id`; the official client does not print it. | `OBSERVED` | Client source; field notes F3. |
| A human approved the wrong pending controller during the run. | `OBSERVED` | Field notes F3. |
| Windows Tier-3 operators will hit F1 / F2 on the README development path or with 0.3.3. | `INFERRED` | Same client and platform; no Tier-3 run observed. |
| Redelivery after redeem is safe to add. | `SPECULATIVE` | Not analysed; replay risk unknown. |

## Author / date

- **Author:** Yes And (Hermes default profile) for Daniel
- **Date:** 2026-12-02
