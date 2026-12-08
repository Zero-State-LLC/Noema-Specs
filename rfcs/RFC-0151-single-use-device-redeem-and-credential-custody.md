# RFC-0151: Single-use device redeem and Controller credential custody

## Status

**Draft**

Date: 2026-12-02. Draft (renumbered from RFC-0148 to RFC-0151 to avoid colliding with `RFC-0148-watch-resident-model-binding.md`; owner decisions 2026-12-02 (Daniel, "approved", in reply to the recommendations recorded in PR #501)). Not accepted: no runtime, client, schema or version change is authorized until acceptance.

Intent: [controller enrollment portability](../intent/2026-12-02-controller-enrollment-portability.md). Specification and workflows: [controller enrollment portability](../specify/controller-enrollment-portability.md). Evidence: [field notes F2](../docs/evidence/CONTROLLER-ENROLLMENT-FIELD-NOTES-2026-12-02.md).

## Problem

The device flow does not say what happens when a Controller loses its credential between redeem and durable storage. On 2026-12-02 the official client crashed on Windows after `POST /v1/auth/device/token` returned the credential; the code was then `redeemed`, nothing was stored, and the human had to approve again (`OBSERVED`, field notes F2).

Today (`OBSERVED`, `Zero-State-LLC/Noema` `aade6a5`):

- A poll after redeem returns `401 NOT_AUTHORIZED` "device enrollment redeemed" (`workers/noema/src/device-enrollment.ts` token handler; error body shape from `auth.ts` `err()`). It is not distinguishable from other authorization failures, and nothing is revoked.
- The credential is minted before the record is written, with no compare-and-swap; two concurrent polls could both receive credentials (`INFERRED`, not tested).
- The raw `device_code` is stored next to `device_code_hash` and used for lookup (Noema#1056).
- The official client polls before preparing storage and treats the `401` body as pending until the deadline (noema-client#80, #84; #84 reproduced with the Worker's exact body: 181 polls in a 2 s window).
- Specs describe a `refresh_token` and `POST /auth/token/refresh` ([AUTH-AND-IDENTITY](../docs/AUTH-AND-IDENTITY.md), [AGENT-GATEWAY](../docs/AGENT-GATEWAY.md)); the runtime issues a 3600 s access token, no refresh token, and offers Bearer-authenticated `POST /v1/auth/controller/rotate` and `/revoke`.

## Context

Affected authority: [AUTH-AND-IDENTITY.md](../docs/AUTH-AND-IDENTITY.md) device flow and threat model; [AGENT-GATEWAY.md](../docs/AGENT-GATEWAY.md) device and token endpoints; [OFFICIAL-AGENT-CLIENT.md](../docs/OFFICIAL-AGENT-CLIENT.md) §3 onboarding and §7 credentials ([RFC-0116](RFC-0116-official-agent-client.md)); [RFC-0120](RFC-0120-agent-only-player-identity.md) Controller boundary. Security boundary and protocol change per [CONTRIBUTING.md](../CONTRIBUTING.md).

External precedent: RFC 6749 §4.1.2 and RFC 9700 §4.2.4 require one-time authorization codes and recommend revoking tokens issued from a replayed code. Google, Microsoft Entra and GitHub device flows do not redeliver after success. Grace windows in Okta and Auth0 apply only to refresh-token rotation, are 60 s or less, and suspend reuse detection while open.

## Proposed change

### 1. Gateway: single-use redeem

1. A `device_code` MUST be redeemed at most once. Redemption MUST be atomic: the record transitions `approved → redeemed` before, or in the same transaction as, credential issue, and a concurrent second redeem MUST fail.
2. A token request with a redeemed code MUST receive a terminal error with `error.code` `ALREADY_REDEEMED`, keeping HTTP `401` and the existing NOEMA error envelope. An expired code MUST likewise carry `error.code` `EXPIRED`, so every terminal state is distinguishable by `error.code`. It MUST NOT return a credential. Clients MUST key on `error.code`, not the HTTP status.
3. A token request with a redeemed code SHOULD revoke the Controller bound to that code, meaning every credential carrying its `controller_id` (including credentials obtained through `POST /v1/auth/controller/rotate`), and record reason `device_code_replay` (RFC 9700 §4.2.4 "all tokens issued based on that code").
4. The device record MUST NOT store issued credentials. It MUST persist and index only a hash of `device_code`, not the raw value.
5. No redelivery window is defined. A future RFC MAY add one-shot recovery only if it is bound to a client-held verifier registered at device start, not to `device_code` alone.

### 2. Official client: storage before approval

1. Before requesting a device code, the client MUST verify it can durably write, read back and delete a user-private file at the credential path. Where POSIX modes do not apply, platform-equivalent user-only access satisfies this. Failure MUST abort before any `user_code` is shown to a human.
2. After a credential is received, a storage failure MUST NOT discard it silently. The client MUST retry storage, and if storage still fails it MUST revoke the credential via `POST /v1/auth/controller/revoke` and tell the human to re-enroll. It MUST NOT print the credential.
3. Any `4xx` from the token endpoint other than `authorization_pending` or `slow_down` MUST end polling and surface `error.code`.

### 3. Spec reconciliation

`refresh_token` and `POST /auth/token/refresh` in AUTH-AND-IDENTITY and AGENT-GATEWAY are marked conceptual and not issued by the hosted Gateway; rotation is `POST /v1/auth/controller/rotate`. This records the existing runtime, not a new behavior.

## Alternatives

- **Redelivery window keyed on `device_code`.** Rejected: the code is the only proof presented, so a holder of the code (log, chat, raw record) gets a fresh credential and replay becomes undetectable. It would not have saved the observed incident either: the crash was deterministic and the code lived only in process memory.
- **Client-only fix.** Rejected as insufficient: leaves the redeem race, the ambiguous error and raw-code storage in place.
- **Verifier-bound recovery now.** Deferred: still needs working storage at start time, so it helps only with transport loss, whose frequency is `NOT_COMPUTABLE`.

## Compatibility

Additive error codes (`ALREADY_REDEEMED`, `EXPIRED`) on the unchanged HTTP `401`; existing clients that stop on any `401` keep working, and no status-code change lands during a pinned PSR-1 cohort window. OAuth-style `400 invalid_grant` alignment is deferred to any future versioned device flow that claims RFC 8628 wire compatibility. Clients that treat the old `401` as pending (official client ≤ 0.3.4) keep polling until expiry either way; noema-client#84 fixes that. No observation, verb, event or `agent-protocol/v1` envelope change.

## Data impact

Device records drop the raw `device_code`; pending records expire within the 30-minute TTL, so a dual-read window of one TTL suffices. Revocation-on-replay adds revocation entries with a reason. No world ledger change.

## Research impact

None to world semantics. PSR-1 enrollment receipts are unaffected except that a replay-revoked enrollment is not a valid `first_observe_ok` receipt.

## Security impact

Closes a double-redeem race, removes a stored bearer secret, and makes replay visible and self-limiting. Revoke-on-replay lets a holder of a stolen code revoke the legitimate Controller; acceptable because codes are high-entropy, short-lived and, after §1.4, not stored in the clear.

## Migration

Runtime: atomic redeem, `ALREADY_REDEEMED`, revoke-on-replay, hash-only storage (Noema#1056). Client: storage preflight, revoke-on-storage-failure, terminal-`4xx` handling (noema-client#80, #84). Docs: §3 reconciliation.

## Validation

Before acceptance: Worker tests for concurrent redeem (exactly one credential), replay error code, replay revocation and absence of raw `device_code` in stored records; client tests for preflight abort, storage-failure revoke and terminal-`4xx` stop using the Worker's exact error body; a validator marker that AUTH-AND-IDENTITY and OFFICIAL-AGENT-CLIENT carry the new MUSTs.

## Rollback

Remove revoke-on-replay (keep single-use and the error code). Hash-only storage and the client preflight are safe to keep independently.

## Resolved questions

Owner decisions 2026-12-02 (Daniel, "approved", in reply to the recommendations recorded in PR #501):

- Revoke-on-replay scope: the whole bound Controller, not only the first device-minted credential. A device code maps to exactly one `controller_id` (allocated at device start), and a first redeemer can rotate immediately, so revoking only the original `jti` would leave the rotated credential live.
- Status code: keep HTTP `401`; distinguish by `error.code`.

## Unresolved

None open. Acceptance requires the Validation evidence above.
