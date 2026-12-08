# WATCH asset production and delivery

**Status:** draft

Candidate specification for the [Foundry qualification](watch-foundry.md).

## Workflows

| Workflow | Required result |
|---|---|
| Recover an existing model | Locate its source, review status and rights. Hash and inspect the export before recreating it. Keep generation IDs, recovered files and costs in the production record. |
| Build a resident | Preserve a recognizable silhouette, validate common biped conventions and document deviations. Normalize root and ground alignment. Support independent left/right hands, grip, belt, back, head and carry sockets where applicable. |
| Build a public district | Author separate exterior and interior compositions with shared coordinates, apertures, public scene anchors and consistent materials. A reused kit retains each district's functional silhouette, landmarks and circulation. |
| Integrate a hosted asset | Resolve through a versioned allowlist. Request only the selected view or resident LOD. Share resources where safe and retain procedural placeholders and accessible controls through failure or context loss. |
| Publish evidence | Capture the actual Worker-backed WATCH at normal spectator scale. Record approval and measured ceilings per slice. Retain the editable source or a reproducible production recipe. |

## Art direction

Perihelion Reach is a clockwork settlement on columnar basalt mesas. Place elevated pedestrian spans only on disclosed routes. Give warm industrial interiors and cool open air distinct lighting. Reuse aged brass, oxidized or burnished copper, blued steel, ivory ceramic, petrol enamel, refractory brick, worn leather and visible textiles. Use material and silhouette to distinguish residents and landmarks. Give heat, wear and grime a source. Reserve UI chrome for navigation and evidence.

Foundry needs a smelter, refractory lining and channel, hoist and gantry, individually articulated dynamo and flywheel, baffles, workbench, valves, practical lights and a coherent exterior. Author workstations with equipment and approach pivots. Verify clearance and hand, tool and floor contact at gameplay scale. Distinguish a public repair event from full recovery under [RFC-0148](../rfcs/RFC-0148-watch-resident-model-binding.md). Preserve vendor rights and separate editable production sources from optimized distribution.

| Resident alias | Design and signature action |
|---|---|
| aphelia | Tall ceramic silhouette, broad hat and embroidered teal mantle. Present a charter. |
| tallow | Broad industrial shoulders, ochre apron and modular cargo frame. Handle and carry supplies. |
| rivet | Compact maintenance chassis, amber goggles, teal mantle and tool apron. Inspect, kneel and repair. |
| vellum | Indigo hood, dark face and two amber lenses. Consult and record a ledger. |
| cantor | Fluted acoustic assemblies, ivory mask and oxblood coat. Speak and gesture. |
| perigee | Wiry silhouette, monocular optic and sage poncho. Deploy survey equipment. |

## Manifest contract

Maintain a versioned, machine-readable production manifest with one stable asset key per row. Record applicable role, room or public reference, production owner, generation provider, task ID/settings/credits, pinned source path or recipe, export references, rights and evidence. Record scale and basis, origin and pivot, bounds, material and texture sets, skeleton and clips, attachment sockets, public interaction anchors, variant and LOD metrics, decoded resource estimates, compressed transfer, content hash, known defects and disposition. Geometry and camera envelopes are presentation inputs.

Track PLANNED → REFERENCED → GENERATED → INSPECTED → REFINED → RIGGED → ANIMATED → OPTIMIZED → INTEGRATED → VERIFIED → ACCEPTED, skipping rig and animation where inapplicable. Record reasons for BLOCKED and REJECTED entries. Reuse recoverable accepted work. Keep private production metadata and credential material outside the hosted asset index. Validate every hosted reference, digest and dependency against exported files.

## Hosted delivery

Use an allowlist that maps public district slugs to `/assets/world/<slug>-{room,overview}.glb` and resident aliases to `/assets/residents/<slug>/{overview,room,inspection}.glb` or content-addressed equivalents. Use same-origin optimized exports and a lazy GLTF decoder that supports `EXT_meshopt_compression` and `EXT_texture_webp`. Preserve a fallback for unsupported renderers, absent models and failed assets. Do not derive fetch paths from a handle or arbitrary snapshot strings. Cache and invalidate by build or content hash. On context loss or leaving a scene, cancel obsolete insertions, release scene leases and dispose unused GPU resources. Use one cached decoded asset per version and reference-count shared resources. A stale request cannot mount into another room or world.

Preserve separately measured JS and model budgets. The current candidate reports a roughly 162 KiB gzip shared Three vendor chunk. A scoped D5 amendment would set a 166 KiB gzip shared-vendor ceiling with other existing D5 limits retained. Verify the size from reproducible local builds and require decision review before adoption. Record loader/decoder transfer separately and measure first meaningful frame, first Place visit, cache reuse, CPU/GPU frame time, visible triangles, draw calls and decoded memory for production GLBs. Include the recovered Foundry reference when accessible and report any metrics that cannot be reverified.

Starting triangle hypotheses are 25–40k for resident inspection, 8–18k for room residents and 0.5–3k for overview silhouettes. Start hero architecture at 15–50k and overview landmarks at 2–10k. Optimize and qualify on actual desktop and representative mobile devices. Viewport emulation supports layout and interaction evidence only.

## Animation integration

Use compatible rooted biped rigs, share authored locomotion where proportional contacts can be preserved, manage mixers and choose finite clips by valid canonical public action cues. Preserve local ground and anchor orientation. Use the phases approach, align, prepare, contact, active motion, completion, recovery, and cancellation as appropriate. Ambient idle, observation, conversation and machinery coexist with authoritative action tracks without suggesting unobserved outcomes. Reduced motion presents a stable pose and text. Suspend looped rendering while hidden. Replay overlays must be explicitly identified as historical.

## Verification

Reject invalid files, manifests, transforms, scales, unsupported compression, unresolved maps, broken materials, missing clips, bad rig mappings, public route mismatches and ambiguous identities. Validate insertion failure, teardown, offscreen suspension, repeat transitions and context recovery. A reviewer independent of asset authors captures desktop and mobile WATCH and rates recognition, ceramic and metal material treatment, mechanics, contacts, terrain, composition, architecture, lighting, motion, legibility and atmosphere. Target at least 9/10 overall, no major category below 8/10, no severe visual defects and no simulated activity reported as live evidence. [Rollout and smoke tests](../docs/integration/WATCH-FOUNDRY-RUNBOOK.md).

Use the scores above for draft asset feedback. For hosted release qualification, record the independent district and experience scores required by the [runtime visual acceptance matrix](https://github.com/Zero-State-LLC/Noema/blob/main/docs/WATCH-DISTRICT-PRODUCTION.md#visual-acceptance-matrix) against the exact release candidate.
