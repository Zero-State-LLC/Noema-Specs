# Exact-exit qualification for resident-built topology

The hosted Workerd and PostgreSQL qualification demonstrated that the Writer can commission a fixture annex and that a second signed resident can traverse its exact outbound and return exits across Worker evictions. The run qualifies the commissioned-exit portion of the isolated topology path. [Noema draft PR #1208](https://github.com/Zero-State-LLC/Noema/pull/1208) · [Passing job at 278428afed2a279b248de0692b6be518db892486](https://github.com/Zero-State-LLC/Noema/actions/runs/49784295081/job/153375238251)

## Contract and evidence

[RFC-0153](../../rfcs/RFC-0153-resident-built-topology-and-commissioning.md#deterministic-spatial-representation) maps the commissioned edge ID to the exact legacy exit ID. The current permission-aware observation and resolver establish which mapped exit the resident can traverse. Direction labels can repeat, so the qualification checks the selected exit and destination, then reads the authoritative movement outcome.

| Check | Hosted observation |
| --- | --- |
| Staged construction | A fixture Writer checkpoint staged the owner’s project in `VALIDATING` at revision 3. Public WATCH omitted the annex and a signed move targeting the future exit was rejected without changing the head. |
| Commission recovery | An injected database failure after the Writer staged its changes rolled back the transaction. The subsequent request committed at revision 4. The response was dropped and an exact replay returned the original receipt without advancing the head. |
| Exact outbound selection | Public WATCH showed two east destinations. After Worker eviction, a second signed resident selected the commissioned east exit and arrived at the annex. |
| Persisted return | Following another eviction, the same resident selected the exact west return exit. The round trip spent two energy and the run ended at sequence 5. |

The hosted log ended with `SIGNED_ANNEX_WRITER_ROUND_TRIP_OK`. The runner asserted the resident’s settled destination for both legs. [Qualification runner at the passing head](https://github.com/Zero-State-LLC/Noema/blob/278428afed2a279b248de0692b6be518db892486/workers/noema/scripts/annex-commission-verification.mjs#L276-L351)

## Release boundary

For future regression runs, keep the duplicate-direction fixture and require both exact movement outcomes after persistence recovery. [Specs PR #567](https://github.com/Zero-State-LLC/Noema-Specs/pull/567) investigates this distinction further with missing or misleading labels in an isolated research profile. Its proposed destination-kind hints and `wayfinding/1` profile remain open research.

Gate B still needs admitted catalog digests and authoritative qualification of the full project lifecycle, permissions, and reservation accounting. Gate C still needs a repeatable, usable service and client qualification covering Godot projection, reconnect, and historical replay. The hosted fixture established commission and signed traversal. The gate decisions remain open. [RFC-0153 gate criteria](../../rfcs/RFC-0153-resident-built-topology-and-commissioning.md#gate-b--isolated-registry-and-runtime-admission)
