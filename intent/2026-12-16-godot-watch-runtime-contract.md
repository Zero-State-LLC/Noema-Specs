# Intent: Godot Web embodiment within public WATCH

**Status:** `draft`

**Next stage:** `specify/spec.md`

**Author:** Astra

**Date:** 2026-12-16

This record is process only. It is not a spec, not a plan, and not an RFC. It does not authorize implementation.

## Problem

The next-generation Noema goal requires the Godot embodiment to support browser export and native desktop builds. The current WATCH contract selects a lazy Three.js renderer with explicit chunk ceilings in [`specify/watch-single-3d-stage.md` D5](../specify/watch-single-3d-stage.md#d5-budgeted-lazy-chunks-amended-2026-11-25-for-pass-3-room-view). It also requires the shared `layoutPublicTopology`, public-only `watch-live/1.0` projection, and a complete semantic list (`WS3-01`, `WS3-02`, `WS3-07`). D5 does not define Godot Web as a renderer or assign a WebAssembly runtime budget.

Local Godot evidence shows a material delivery question, not a measured violation of D5's individual chunk ceilings: at local `Noema-Godot` source HEAD `967f7322dddd8098e544cd3a3cc08ad98743a8a0`, Godot 4.7.2 Web export files were measured at 39,514,754-byte WASM (10,084,297-byte gzip), 279,815-byte JavaScript (68,400-byte gzip), 61,628-byte PCK (57,275-byte gzip), and 5,337-byte HTML (2,158-byte gzip). D5's figures apply to Three.js vendor/overview/room chunks and WATCH HTML. The WASM is a separate runtime artifact; comparing it directly to one D5 chunk ceiling would be unsupported. Current Godot browser execution, startup time, memory, device performance, and live Worker projection remain unverified.

## Proposed outcome

Establish a versioned, measurable presentation contract that reconciles the explicit Godot browser/native objective with public WATCH's current routing, fallback, privacy, accessibility, payload and performance requirements.

The later specification work should compare viable browser delivery options, including a lazily loaded Godot Web renderer within the existing `/watch` route and a separate native-only Godot profile. It should choose the path that satisfies the authorized Godot browser objective or explicitly record the constraint that prevents it, then set evidence-based payload/startup/device budgets and fallback behavior. It should retain a complete semantic WATCH experience when WebAssembly, WebGL2, threading, memory, network, or device constraints prevent mounting the graphical stage.

## Affected users / systems

HumanPrincipals observing public WATCH; Godot Web and native clients; Noema's public `watch-live/1.0` projection and any selected `watch-map/1.0` presentation input; the existing Three.js stage; browser hosting and CI qualification; visual and performance evaluation.

## Constraints / non-goals

- Godot is an embodiment only. The authoritative runtime retains world semantics, state, action validation, causality, persistence, identity, permissions and history.
- Keep one public `/watch` route. Do not create a second world or authoritative simulation.
- Draw only the authorized public projection; hidden rooms, exits, entities, identities and private data remain absent.
- Preserve `layoutPublicTopology` semantics and an equivalent accessible representation.
- Preserve the complete semantic list and the applicable reduced-motion and low-noise behavior.
- Do not add human command paths, new resident actions, protocol fields, event types, or privileged credentials to the exported client.
- No production deploy, migration, data load, expenditure, or browser-runtime choice is authorized by this intent alone.
- Do not claim Godot Web readiness from export output alone; exact-head browser execution, resource measurements and representative-device qualification are required.
- The later specification must state whether the existing D5 Three.js renderer is replaced, retained as an optional profile, or excluded from the selected Godot route. It must reconcile any D5 changes through the applicable review and versioning process.

## Qualification update, 2026-12-18

The [Draft RFC-0156](../rfcs/RFC-0156-public-watch-facility-class.md) example separates an authoritatively typed Workshop from a lookalike label. The base WATCH branch and its facility-class extension passed 13 and 14 headless suites respectively on Windows with Godot 4.7.2. Both passed the public feed adapter tests. The hosted 4.8 retry reported no executed steps. Browser startup, display-backed rendering and export qualification remain open. These checks leave the renderer selection and D5 limits unchanged.

## Open questions

- Is Godot Web the sole public graphical renderer, or is a separately qualified native profile needed alongside the browser stage?
- What download-size, time-to-first-use, memory, frame-time and device budgets are acceptable for the Godot runtime? They are `NOT_COMPUTABLE` from export size alone and need explicit scenarios and measurements.
- Must Godot Web remain a lazy stage under D5, and what cache, retry, offline, unsupported-browser and semantic-fallback behavior is required?
- Which browser environments are release targets, including whether threaded WASM is allowed given hosting headers and browser restrictions?
- Which baseline device classes and network profiles will be used for qualification?
- Does replacing the selected Three.js stage require a new presentation-version boundary, or can the semantic `watch-live/1.0` contract remain unchanged?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| D5 selects lazy Three.js vendor, overview and room chunks with stated gzip ceilings; WS3-01/02/07 require shared public layout, public-only projection and a complete semantic list. | `OBSERVED` | Noema-Specs main `8b41b77951f1bc42206811fa743153ebf6dcba62`, `specify/watch-single-3d-stage.md` D5 and WS3 requirements. |
| The local Godot 4.7.2 Web artifacts at HEAD `967f7322dddd8098e544cd3a3cc08ad98743a8a0` have the exact sizes listed above. | `OBSERVED` | Local export artifacts in `/home/myslef/projects/noema-generation/Noema-Godot/build/web`, measured 2026-12-16 using `wc -c` and `gzip -c -9`. Separate local checkout; not GitHub main or PR #1. |
| The existing D5 budgets do not directly establish whether a separately delivered Godot runtime is acceptable. | `INFERRED` | D5 names Three.js chunks and HTML, not a Godot WASM runtime. |
| Godot Web can satisfy Noema's startup, accessibility and supported-device expectations at a viable size. | `NOT_COMPUTABLE` | No successful browser run, live Worker integration, startup/performance measurements or representative-device evidence yet. |
| The client must not become a world authority or infer hidden topology. | `OBSERVED` | Initiative architecture requirements; current WATCH public-projection contract WS3-02. |

## Author / date

- **Author:** Astra
- **Date:** 2026-12-16
