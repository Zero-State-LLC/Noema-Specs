# WATCH Foundry Corridor and settlement presentation

**Status:** Draft decision packet and qualification specification, 2026-12-04.
**Intent:** [WATCH Foundry](../intent/2026-12-04-watch-foundry.md).

See [asset production and delivery](watch-asset-production.md), [trusted resident binding](../rfcs/RFC-0148-watch-resident-model-binding.md) and the [rollout runbook](../docs/integration/WATCH-FOUNDRY-RUNBOOK.md).

## Authority and candidate decisions

[Chamber D1–D8](watch-single-3d-stage.md) controls the graphical stage. D8 permits procedural environment lighting, PBR materials, articulated automatons, slow machinery, breathing, head tracking and active verb effects. Earlier event-only or idle-stage rules apply to legacy Phosphor and to graphical treatments outside the accepted Chamber amendments. The [fluid-mode choice](watch-fluid-modes.md) governs transient event-derived elevation. Modelled building height and optical depth encode no event history or world metric. [Visual Design](../docs/VISUAL-DESIGN.md) governs shared chrome and accessible interaction. In-world materials, silhouettes, lighting and composition belong to the [WATCH visual direction](../docs/WATCH-VISUAL-DIRECTION.md). Noema's `site/design.md` describes the marketing door and shared chrome.

| Decision | Recommendation | Disposition |
|---|---|---|
| D9-A, spatial composition | Author static settlement geography, architecture and aligned apertures scoped to the current public graph. Preserve a deterministic fallback. Keep pulse-derived depth transient. | Use accepted placement and disclosure constraints. Review any persistent map treatment whose semantics extend beyond static scenic geometry. |
| D9-B, asset and light pipeline | Use editable modular GLB assets alongside procedural structure, IBL and local lighting. Support stable rig and scene interfaces and per-Place lazy loading. | Qualify under current D5 transfer ceilings. Submit measured limits before any ceiling replacement. |
| D9-C, direction and activity | Default to the accepted normal-motion stage with visible-tab ambience and public verb cues. Extend to expressive blended action and responsive camera direction under the evidence and interruption rules below. | D8 scope may proceed. Expanded sustained motion or new automatic camera triggers require owner review. |
| D9-D, rendering tiers | Add desktop, mainstream, mobile and semantic fallback tiers with identical public evidence. Compare selective heat glow or depth treatment at equal legibility and measured GPU cost. | Tier qualification requires actual measurements. D6/D8 exclude post-processing until the owner accepts a scoped exception. |
| D9-E, progressive inspection | Use one contextual surface with explicit live, paused and historical state. Inspect admitted evidence and public consequences under [progressive WATCH inspection](watch-progressive-inspection.md). | Preserve that draft's review and acceptance status. New relationships and exposure require their own change control. RFC-0148 proposes trusted resident identity binding. |
| D9-F, rollout | Qualify Foundry first, then Archive, then all actual public districts. Require independent review using current captures, performance receipts and both supplied benchmarks. | Record review for each gate. Deployment requires separate authorization. |

## Workflows

| Spectator action | Required behavior |
|---|---|
| Open WATCH | Frame the public settlement, show world status and the deed-first headline. Camera and graphic details carry no unique information. |
| Enter Foundry Corridor | Preserve Place selection. Frame a readable furnace, molten channel, crane and baffles where present in the scenic design. Align public exits to the overview and keep labels, machines and circulation readable on narrow screens. |
| Observe several residents | Distinguish occupants through silhouettes and stable appearance. Render concurrent public actions in bounded space and preserve readable text. Show a quiet room as quiet. |
| Follow an actor or Place | Use the same selection across views, prioritize manual orbit, pan and zoom, and permit explicit reset. On loss of an unambiguous target, stop automatic tracking until it resolves. Never animate across a gap in public evidence. |
| Inspect current or past activity | Distinguish observation, admission, in-progress activity and outcome wherever the projection does. Keep live geometry labelled separately from event-only history. |
| Enable reduced motion or Low noise | Reduced motion snaps the camera and draws still poses on demand with equivalent evidence. Low noise unmounts graphics. WebGL failure keeps semantic navigation and controls usable. |

## Public geography

1. Match the authored scene against the disclosed world and room keys. Each anchor can carry district membership, local coordinates, elevation, heading, footprint, declared apertures and camera envelope in the runtime's presentation data. Fixed composition is independent of occupancy, activity history and ordering of inputs. Use the same public room keys across overview, room cutaways, selection and semantic views.
2. Construct each path only from a currently disclosed directed exit. Match its endpoint apertures and carry its actual direction and visibility. Only public egress is interactive. Decorative terrain and distant infrastructure convey no additional sites, apertures or route hints. Art excludes hidden topology even through silhouette, spacing, collision or accessibility metadata.
3. Validate non-overlapping footprints, finite camera bounds, safe arrival framing and route clearance. Preserve valid authored anchors when topology changes. Place unknown public rooms and disconnected components deterministically in reserved space from public keys, with tie-breaking independent of input order and bounded framing for every component. An invalid anchor receives deterministic fallback placement. Keep rooms atomic under [ADR-007](../docs/adr/0007-atomic-rooms-intra-room-depth-and-seed-ownership.md).
4. Render persistent condition, construction and civic effects only from matching public fields. Preserve band granularity, distinguish scenic appearance from status and avoid inferring causal or historical ties from sequence or proximity.

## Resident qualification and public identity

Trace each expected resident from Controller runtime availability through scheduler, enrollment, entry, authoritative public room presence, snapshot, normalization, Overview, Place and Follow. Record exact boundary and reason for each loss. Availability and connection belong to operator evidence. Census, presence and activity are separate. [OD-02](../docs/adr/0012-watch-live-agent-activity-and-deed-priority.md) excludes system actors from the inhabitant census. [RFC-0134](../rfcs/RFC-0134-watch-room-view-and-resident-visibility.md) governs authorized resident activity in public rooms.

Use labels as display text. Trusted character binding and repair outcome are proposed under RFC-0148. Existing label-only projections follow the fallback below. Distinct public-presence rows with identical labels remain separate, and weaker fallback lists cannot duplicate an already matched authoritative row. Match Follow across heads only where already-public evidence unambiguously establishes that association. A renderer-local display key may stabilize drawing within a view without asserting cross-snapshot identity. When public data is ambiguous, preserve text and presence, suspend tracking, and seek separate review for a stable public identifier if needed. Use only public identity cues for mechanical silhouette, materials, proportions and equipment. Render nothing about private roles or reasoning.

Qualify six residents using legitimate Controller enrollment, entry, observe and act paths in an isolated world. Follow [OD-09](../docs/integration/OWNER-DECISIONS-2026-12-03.md) for test scope, provenance and production-invalid credentials. Use [RFC-0141](../rfcs/RFC-0141-orin-system-fleet-and-client-v02-contracts.md) for the six role playbooks. Treat functional fixture evidence separately from physical Orin, heterogeneous cohort and external validation evidence. Record availability, scheduling, admission, entry, room membership, projection and absence/reconnection. Collect outcomes per role from accepted postconditions and project evidence only where the existing public contract permits. Distinguish absent opportunities, unreached opportunities, planner choices, rejected actions, accepted actions without settled outcomes, settled outcomes and projection gaps. Preserve resident autonomy and existing production identity.

## Asset and animation pipeline

Use metres, a Y-up right-handed runtime basis, a documented front axis and floor-centred scene origins. Place doors, tools, limb articulation and machinery at documented local pivots. Retain source Blender assets or a versioned, reproducible generation recipe and the export settings. Ship a manifest with asset digest, source, provenance, licence, units, coordinate basis, bounds, pivots, material slots, UV requirements, texture dimensions, compression, LOD geometry counts, rig and clip names. Prefer reusable beams, decking and industrial mechanisms alongside bespoke landmark silhouettes. Verify normals, UV seams and texel density at the default spectator framing and record runtime transfer and memory. Generation services may supply source assets within approved cost and licence terms. The viewer loads built, versioned outputs from its asset host.

| Animation track | Inputs and bounds |
|---|---|
| Ambient | Local machinery, subtle weight shifts, breathing and head tracking run only on visible normal-motion views. Ambient movement carries no claim about activity. |
| Public activity | Apply clips for travel, harvest, supply, build, repair, recharge, trade, restore, commemorate and other explicitly supported public verbs. Animate travel only along an evidenced public edge. Bind object actions to public resolved targets or use a stationary cue. Event-only evidence gets a finite acknowledgement. In-progress animations require current evidence and stop on completion, interruption, stale or missing evidence. |
| Presentation | Blend finite selection and follow moves, action captions and focus transitions. Reset clears offsets. Manual input has priority. Drop superseded camera cues. Respect accepted tier director bounds and one MAJOR treatment. |

Separate simultaneous actions into readable poses or finite cues, preserving all disclosed text even when graphic effects are capped. Hidden tabs draw nothing. Resume from the latest valid projection without replaying completed actions. Reduced motion maintains still-camera operation, static poses and readable activity. Low noise and WebGL failure retain a complete semantic alternative.

## Performance and acceptance

| Tier | Qualification target |
|---|---|
| High desktop | 60 FPS at 1080p on measured capable desktop hardware. |
| Balanced | Stable 45–60 FPS on measured mainstream hardware. |
| Mobile | Stable 30 FPS on measured representative mobile hardware. |
| Fallback | Complete keyboard-accessible semantic experience with the graphical stage unmounted. |

Record source/build fingerprint, fixture identity, device, viewport, browser, pixel ratio, quality settings and capture steps. Capture cold and warm startup, first Place visit, transfer by asset group, draw calls, triangles, texture memory, CPU/GPU load, frame-time p50/p95/p99, and long-run memory and draw behaviour. Evaluate instancing, culling, LOD, compressed textures/geometry, shader reuse, bounded shadows and resolution scaling. Use the D5 budgets until a reviewed replacement explicitly sets cold load, first Place load and memory ceilings and names the evidence supporting them.

| Check | Reproducible evidence |
|---|---|
| Geography | Reorder input, append/remove rooms or exits, add disconnected components, force conflicting footprints and exercise camera bounds. Compare Overview, room exits and semantic routes. Assert absence for withheld sites and routes. |
| Continuity | Exercise six residents, duplicate handles, empty and crowded rooms, simultaneous and completed actions, public status changes, reconnect and ambiguous Follow. Compare projection to rendered and text evidence. |
| Access and stability | Keyboard selection/focus and reset, narrow mobile and landscape, reduced motion, Low noise, forced context loss, hidden-tab draw count, long-running resource stability and historical-versus-live behavior. |
| Visual | Capture matching baseline and candidate stills and recordings at normal spectator scale. Include overview, every public room, Follow, transitions, simultaneous activity, quiet, crowded, desktop, portrait, landscape and static states. |

Score each category from 0–10 against the supplied settlement and Foundry references: geographic coherence, architectural quality, environmental depth, material realism, lighting, resident recognition, animation quality, action readability, camera composition, interface restraint, mobile usability and visual consistency. Require 8 or higher in every category with specific render comparisons, reviewer identity and repaired discrepancies. Stage expansion proceeds after the preceding slice meets the visual and performance evidence requirements.

## Integration and rollout

Land the public-only spatial model, resident qualification, observation and optimized assets in the runtime repositories. Keep the first fallback usable throughout. Link qualification evidence to exact repository revisions. The renderer and asset manifest require no world or Agent Protocol bump. RFC-0148 proposes optional WATCH wire additions with separate compatibility review. Runtime pin changes follow normal integration review. Rollback restores the previous presentation/build; smoke checks cover readiness, world identity, public projections, Find/Follow, accessibility and stale state without modifying Players or history.
