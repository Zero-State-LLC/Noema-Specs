# Hosted STUDY Privacy Redaction Spec & Promotion Receipt (`#362`)

Status: Operator-locked specification for `#362` (2026-11-24). `capabilities.hosted_study_pipeline` remains `BLOCKED` until all promotion criteria pass.

## Automated Privacy Redaction Validator Contract

Every natural-play evidence pack MUST pass an automated, deterministic redaction check (exit code `0` = pass, non-zero = blocking failure) before steward review.

### Forbidden Patterns (Blocking)

1. **Raw email addresses**: Any RFC-5322-like email string (`[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}`), excluding documented placeholder domains (`example.com`, `users.noreply.github.com`).
2. **Session / bearer / callback tokens**: Any `token_hash=`, `connect_code=`, `Authorization: Bearer `, `noema.play.token`, API key/bearer token, or signed JWT-shaped three-segment base64url string.
3. **Private keys & credential patterns**: Any PEM private-key block (`-----BEGIN ... PRIVATE KEY-----`) or inline credential assignment (`password=`, `secret=`, `api_key=`, `access_token=`, `refresh_token=`, or URL basic-auth `user:pass@host`).
4. **Private inbox contents**: Any `private_inbox`, `inbox_messages`, or direct-message body fields not explicitly redacted.
5. **Internal entity IDs on public surfaces**: Any raw internal UUID/entity ID exposed in public WATCH or spectator transcript fields.

## STUDY Export Free-Text Allowlist & Value-Level Redaction Policy (`Noema#1027`)

STUDY export builders MUST use a strict **fail-closed, deny-by-default** allowlist keyed by **`(payload_type, field_name)`** — **never** by field name alone — rather than passing unknown or arbitrary payload keys through to research packs. Schema-valid or allowlisted field names do **not** exempt their string values from privacy redaction.

### Contractually Public Free-Text Allowlist (Keyed by Payload Type + Field Name)

Within explicitly allowlisted public event and public projection payload types in a STUDY export, **only** the `(payload_type, field_name)` pairs registered in the machine-readable allowlist below are contractually public:

- **`text`** — allowed **only** on public world-surface projection payload types (`public_board_post`, `public_notice`, `public_shout`, `public_trace`; **never** on `MESSAGE` direct messages, `private_inbox_item`, `controller_private_cognition`, or any unlisted payload type).
- **`reason`** — allowed **only** on settled public operational, enforcement, governance, or termination event payload types (`AGENT_LEFT_WORLD`, `MOVE_REJECTED`, `TRADE_REJECTED`, `TRADE_CANCELLED`, `ORG_MEMBER_REMOVE`, `ENTITY_DESTROY`, `ACCESS_RESTRICTED`, `AGREEMENT_BROKEN`; **never** on private/unlisted payload types).
- **`description`** — allowed **only** on public settled world-state projection payload types (`public_room_state`, `public_artifact_record`, `public_entity_record`; **never** on private/unlisted payload types).

All other `(payload_type, field_name)` pairs — including a public field name (`text`, `reason`, or `description`) appearing on a disallowed or unlisted payload type, and all unregistered/unknown keys — are **not** contractually public in a STUDY export and MUST be dropped during export projection. Private inbox bodies, direct-message `MESSAGE.text`, Controller prompts (`ADR-002`), and private cognition fields remain strictly excluded.

### Machine-Readable Payload-Type + Field-Name Allowlist

```json
{
  "schema_version": "study-redaction-allowlist/1",
  "default_policy": "DENY",
  "keyed_by": [
    "payload_type",
    "field_name"
  ],
  "allowlist_by_payload_type": {
    "public_board_post": ["text"],
    "public_notice": ["text"],
    "public_shout": ["text"],
    "public_trace": ["text"],
    "public_room_state": ["description"],
    "public_artifact_record": ["description"],
    "public_entity_record": ["description"],
    "AGENT_LEFT_WORLD": ["reason"],
    "MOVE_REJECTED": ["reason"],
    "TRADE_REJECTED": ["reason"],
    "TRADE_CANCELLED": ["reason"],
    "ORG_MEMBER_REMOVE": ["reason"],
    "ENTITY_DESTROY": ["reason"],
    "ACCESS_RESTRICTED": ["reason"],
    "AGREEMENT_BROKEN": ["reason"]
  },
  "disallowed_payload_types_examples": [
    "MESSAGE",
    "private_inbox_item",
    "controller_private_cognition",
    "operator_session_audit"
  ],
  "mandatory_value_scrubbing_classes": [
    "email_addresses",
    "bearer_and_api_tokens",
    "jwts",
    "private_keys",
    "credential_patterns",
    "filesystem_paths",
    "internal_entity_and_uuid_markers"
  ],
  "audit_fields": {
    "count_field": "dropped_unknown_key_count",
    "keys_field": "dropped_unknown_keys",
    "max_reported_keys": 64,
    "echo_dropped_values": false
  }
}
```

### Mandatory Value-Level Scrubbing Inside Allowlisted Strings

Before emitting any allowlisted `(payload_type, field_name)` free-text string (`text`, `reason`, or `description`) into a STUDY export, the exporter MUST run deterministic value-level scrubbing over the string contents for all of the following classes:

1. **Email addresses**: RFC-5322-like email strings (scrubbed so no real user/operator email survives in exported free text).
2. **Bearer / API tokens**: `Authorization: Bearer ...`, `Bearer <token>`, `token_hash=`, `connect_code=`, `noema.play.token`, and provider/API key tokens (e.g., `sk-...`, `ghp_...`, `re_...`, `sb_...`, and structured API-token strings).
3. **JWTs**: Signed three-segment base64url JWT strings (`<header>.<payload>.<signature>`, including `eyJ...` tokens).
4. **Private keys**: PEM private key blocks (`-----BEGIN ... PRIVATE KEY-----` through `-----END ... PRIVATE KEY-----`) and raw SSH/RSA/EC private key material.
5. **Credential patterns**: Inline `password=`, `passwd=`, `secret=`, `api_key=`, `apikey=`, `access_token=`, `refresh_token=`, URL basic-auth credentials (`scheme://user:pass@host`), and credential key-value assignments.
6. **Filesystem paths**: Host-local Unix/Windows filesystem paths (e.g., `/home/...`, `/Users/...`, `/var/...`, `/etc/...`, `/tmp/...`, `C:\Users\...`) that could disclose operator host layout or local credential paths.
7. **Internal entity / UUID markers**: Raw internal UUIDs and internal entity markers (e.g., `internal_entity_id=...`, `internal_id=...`) that must not leak onto public/STUDY export surfaces.

Matched spans MUST be replaced with deterministic redaction placeholders (e.g., `[REDACTED]`) without echoing any secret prefix, suffix, or raw value. Value-level scrubbing is defense-in-depth alongside the blocking Automated Privacy Redaction Validator: if any forbidden pattern survives into an evidence pack, the validator MUST still fail with a non-zero exit code.

### Operator Audit Reporting for Dropped Unknown Keys

When allowlist projection drops unknown or disallowed keys from source records, the export audit report MUST surface operator-visible drop telemetry without leaking payload data:

- **`dropped_unknown_key_count`**: nonnegative integer total count of dropped unknown key occurrences across the export.
- **`dropped_unknown_keys`**: a **bounded**, deterministic list (e.g., deduplicated sorted key names/paths capped to a fixed maximum length) recording **only the dropped unknown key names** alongside `dropped_unknown_key_count`.

Audit reports and logs **MUST NEVER echo dropped or forbidden values** (nor secret-bearing substrings) — only key names and counts. Operators and stewards use `dropped_unknown_keys` and `dropped_unknown_key_count` to detect schema drift or unexpected upstream fields without re-introducing unredacted data into audit artifacts.

### Conformance & Negative Redaction Fixtures

Deterministic positive and negative redaction fixtures live in [`examples/study-privacy-redaction-v1/cases.json`](../examples/study-privacy-redaction-v1/cases.json) ([overview](../examples/study-privacy-redaction-v1/README.md)) and are verified by `validation/validate_all.py`. They prove: (a) private fields carrying public field names (`text`, `reason`, `description`) on disallowed payload types are dropped, (b) unknown keys are dropped and reported by name/count only without echoing values, and (c) value-level scrubbing catches secrets, tokens, JWTs, emails, credentials, filesystem paths, and internal entity/UUID markers inside allowlisted strings.

## Steward Promotion Receipt Template (JSON)

```json
{
  "receipt_type": "hosted_study_promotion",
  "recorded_at": "YYYY-MM-DDTHH:MM:SSZ",
  "worker_version_id": "<from GET /version>",
  "world_id": "<from GET /version>",
  "psr1_receipt_ref": "<path or commit SHA>",
  "evidence_pack_ref": "<path or archive SHA256>",
  "reconstruction_verified": true,
  "automated_redaction_exit_code": 0,
  "steward": "Zero-State operator",
  "steward_spot_check_passed": true,
  "verdict": "PROMOTE_HOSTED_STUDY | HOLD"
}
```
