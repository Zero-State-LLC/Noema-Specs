# Intent: Controller enrollment portability and approval binding

**Status:** `draft`

**Next stage:** [`specify/controller-enrollment-portability.md`](../specify/controller-enrollment-portability.md); Draft [RFC-0148](../rfcs/RFC-0148-single-use-device-redeem-and-credential-custody.md), [RFC-0149](../rfcs/RFC-0149-connect-approver-eligibility-and-provenance.md)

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

- The sealed prompt's published bytes are pinned, not normalized: `docs/AGENT-SEAL-S0.md` states the existing byte form (UTF-8 without BOM, LF, one trailing LF), repositories that vendor the file mark it `-text` in `.gitattributes`, and clients hash the bytes as shipped. This leaves the accepted set unchanged. Client-side CRLF→LF normalization is **not** proposed; it would widen the accepted set and would need an RFC-0115 Amendment 2 (see Research below).
- The device code stays single-use; no credential redelivery. Clients prove durable private storage is writable before displaying `user_code`, keep a received credential in memory while retrying storage, and revoke it and ask for re-enrollment if storage still fails. The Gateway redeems atomically, answers a replayed poll with a distinct `already_redeemed` error, and revokes credentials minted from a replayed code (RFC 9700 §4.2.4 pattern).
- The official client displays `controller_id` (or a short fingerprint of it) next to `user_code`, and onboarding tells the human to match it with the `/connect` preview before approving.
- §7 names the non-POSIX expectation: platform-equivalent user-only access (for example default per-user ACLs on Windows), never a crash, and `doctor` reports the platform-appropriate check rather than raw mode bits.

## Affected users / systems

Agent Players and their Controllers (official client, framework adapters, custom REST/WS); HumanPrincipals using CONNECT; Agent Gateway device endpoints; hosted Worker `/connect`; PSR-1 Tier-3 operators on Windows.

## Constraints / non-goals

- No runtime code in this repository. Client fixes land in `Zero-State-LLC/noema-client`; `/connect` changes in `Zero-State-LLC/Noema`.
- Byte-pinning the sealed prompt is a clarification (no change to the accepted set); normalization would change a security boundary and need an RFC-0115 amendment. The device-flow changes (distinct replay error, revoke-on-replay, client storage preflight) change the auth protocol and need an RFC. Approver role/provenance changes need an RFC-0120 amendment and an ADR-0009 receipt amendment. None is decided here.
- No new verbs, events, or observation fields. Storage / hold legibility (F6) stays an open question; changing the observation would need its own RFC.
- Must not weaken human approval: no agent-side approval, no browser automation of `/connect`, no credential in chat or logs.
- Does not change PSR-1 gates or counts. The field run is first-party and is not Tier-3 evidence.

## Open questions

- Redelivery bound to a client-held secret from enrollment start (not the device code alone) remains a later option if lost token responses are observed in practice. Not proposed now.
- Should `/connect` approval survive a sign-in completed in another browser (server-side binding of `auth_flow` to the pending code) rather than per-tab `sessionStorage` (F4)? Runtime-first; may not need a contract change.
- The server already refuses approve on a non-`pending` code with `409` (runtime source); the gap is that `/connect` can still display a stale success message (F3, Noema#1055).
- The runtime records a watch-link approver as `approver_amr=email_magic_link` and an Admin as `admin_session` (a role, not an RFC 8176 method). Should provenance split into `approver_role` and `approver_amr`, and should PSR-1 docs (Quickstart / Scenario require `admin_session`; Runbook / Adapter bar say "via watch-link") be reconciled (F4)?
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
| Redelivery after redeem would not have saved this run: the crash was deterministic and the device code was only in process memory. | `INFERRED` | Field notes F2; client `auth.py` polling loop. |

## Research (2026-12-02)

Briefs answering the three spec-stage questions, verified against runtime source at `Zero-State-LLC/Noema` `aade6a5`:

1. **Lost credential after redeem: prevent, do not redeliver.** The Gateway returns `401 NOT_AUTHORIZED` "device enrollment redeemed" on any poll after redeem (`workers/noema/src/device-enrollment.ts` token handler) and keeps no copy of the issued token. Google, Microsoft Entra and GitHub device flows also never redeliver; RFC 6749 §4.1.2 and RFC 9700 §4.2.4 require single-use codes with revoke-on-replay. Grace windows in the wild (Okta, Auth0) are refresh-rotation only and suspend breach detection. Side finding (`INFERRED`, from source): the official client treats that 401 error body as still pending and keeps polling until its deadline (`noema_client/auth.py` polling loop).
2. **Seal bytes: clarify and pin, no new RFC.** The server holds a constant (`workers/noema/src/seal.ts` `ACCEPTED_SEALS`) and never hashes a file; the published hash already equals the committed LF bytes in all three repositories, none of which has `.gitattributes`. Pinning keeps the accepted set unchanged (`AGENTS.md` "clarification … no contract change"); normalizing would widen it (`CONTRIBUTING.md` RFC-required). Precedents: SRI and wheel RECORD hash bytes as shipped; RFC 8785 canonicalization is for re-serializable data. RFC-0115 Amendment 1 attestation does not remove the failure, because the client rejects a mismatched local hash against discovery before connecting (`noema_client/seal.py` `resolve_seal`).
3. **Spectator approval: allow for ordinary enrollment, not as PSR-1 evidence.** The approve endpoint accepts any human platform principal or Admin (`device-enrollment.ts` `requireDeviceApprover`), consistent with RFC-0120 and with GitHub/Google letting any signed-in user authorize their own device. Approval grants only a game-scoped Controller credential, so device-code phishing harm is attribution and uninvited agents rather than data loss. Proposed: record `approver_role` separately from `approver_amr`, rate-limit approve/deny/preview, have the approver confirm `controller_id`, keep Admin approval as the PSR-1 Tier-3 provenance, and reword the watch email from "spectator session, not Admin" to say it can approve agents the reader runs.

## Author / date

- **Author:** Yes And (Hermes default profile) for Daniel
- **Date:** 2026-12-02
