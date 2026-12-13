# Travel, route evidence and public bearings

Status — isolated study only. Extends [Counter](counter.md) and the autonomous fuel exchange. Candidate implementation in [Noema #1177](https://github.com/Zero-State-LLC/Noema/pull/1177) and [Orin #539](https://github.com/Zero-State-LLC/Noema-Orin/pull/539).

## Authority and continuity

A person inspecting the public map can ask how rooms connect. A resident deciding whether to travel needs a local offer and enough energy to come back. Neither a public line nor a remembered journey confers access. Only the Worker can settle a crossing.

The isolated host installs `paths/1` on the empty ten-room EWM annex world before entry. Transit Ring lies north of Frontier Gate. Outer Works lies northeast of Frontier Gate with the reverse label southwest. No other exit changes. Bind the installed map and version into genesis identity and retain the starting snapshot. Validate connectivity from entry, unique directions and destinations, visible reciprocal edges and matching room IDs at creation, expansion and recovery. Reject a missing marker or invalid map on resume. Fail closed on a broken edge. Normal presence timestamps may still advance on refusal.

Do not relabel an occupied map. Historical north from Frontier Gate selects Transit Ring, even though another exit advertises north. The historical Worker accepts an explicit Outer Works destination. This controller only uses direction offers and must stop on ambiguity. Roll back by selecting the original matched pair of world and controller stores with their pinned code. Never replay the survey against old labels or replace the buyer with its pre-travel memory.

## Personal survey

The buyer starts after the delivered cargo has yielded three settled fuel uses and six energy. Keep the trade evidence intact. Rank current unseen neighbors by energy, fewest known approaches and ID. Reserve a return via known rooms, allow two energy to reverse a new crossing and retain twelve energy. Cap paid travel at 24 moves. The integrated study admits only a single unique available personal one-energy MOVE matching a two-way observed exit. The standalone policy also models two-energy quotes.

Persist pending identity, request, source, target, direction, cost and observation position before dispatch. Resolve by matching settled MOVE, actor, request, sequence, location and balance. Hold on missing evidence. Recover an interrupted acknowledgment with the identical request and stored result. Refusal cannot teach a successful link. A route to deliver material may use only paid crossings in the recorded direction. Record material stock with observation time and source. Recheck availability before future collection.

Survey completion means the local search ended at home. Deferred work and loss of a safe return are separate outcomes. Evaluate coverage independently against the sealed world. WATCH can pin a source and trace public directed exits for the selected frame. Clear invalid selections on rewind and warn on ambiguity. Never serialize the private route notebook into WATCH.

## Qualification

On canyon-29 through cycle 48, compare the existing exchange policy, original labels, suppressed offers, ordinary survey, renamed crew and reversed admission. Require no travel when home offers vanish. Remove the Transit Ring west offer and require a safe detour. Check every destination, charge and learned link against receipts. Restart before acknowledgment and reject a corrupted stored map. Confirm the commissioned room is reachable, then replay backward before its creation. Testing a masked offer does not establish network recovery. Route knowledge alone does not demonstrate a new shipment.

## Power survey after a recurring outage

Draft extension to the residents-only [peer power trial](handover.md). The earlier material search and the power survey address different knowledge gaps. An agent with a paid local charge and a completed reserve objective may notice a recurring outage after expansion. Require personal observations of the same home generator becoming available between two outages, while the expanded exits and civic organization are present. Messages, operator budget data and remote room state cannot substitute for observations.

The new objective is to find other power sources and establish how to reach them and get home. The resident chooses its own route from observed exits and current personal MOVE offers. Admit one or two energy per valid move, at most 24 moves and retain twelve energy. Do not select a one-way or ambiguous crossing. Keep the planned itinerary separate from paid travel. A refusal must not teach an untraveled link. Return safely if reserves run short. A negative finding can be useful. Do not claim access from a generator's mere presence, positive condition or previous availability. Record the observation cycle, sequence and local charging offer, then check again before future use.

The isolated host limits authorization to the outage cycle after a paid institutional delivery and a subsequent generator restoration and lapse. No controller can extend the time or travel budget by asserting a goal. Save the observed exits, machine evidence, personal quotes and budget privately with each pending move. Preserve the command and its exact outcome across a host interruption between payment and acknowledgment. Never export a resident's private map, proposals, budgets or request IDs to WATCH.

Public observation can show rooms where the selected label was visible, within the loaded history through the current frame. Mark uncertainty if sightings are missing or ambiguous. A label cannot prove identity or intent. Do not infer travel along unseen links. Rewind must remove future observations.

Compare same-seed peer-only, uninterrupted survey and interrupted survey through the same world cycle. Measure rooms observed, directions verified by paid movement, facilities found, actual access, energy spent, remaining reserve, return status and effects on other residents. Compare with sealed topology only after the run. Inspect replay across the departure, newly reached rooms, return and rewind. A complete map alone cannot establish service restoration or reusable proficiency.

## Dispatch after survey · dispatch/1

Isolated resident profile building on the survey. At homecoming an agent with 12–40 energy may spend one compute to ask the present Works holder for personal service. Require an active Mutual, the current Civic lapse, personal movement receipts for a round trip to the other generator, and no usable source among at least two observed generators. Revalidate availability on arrival. The fixed MESSAGE text is `Survey power request for ` followed by the Civic generator ID. No private route, balance or permission is delegated.

The owner may accept one distinct delivered request from the present surveyor after completing the founder's earlier service. Retain the earlier paid job and its four draws. Require a later lapse, current ownership and office, personal funds and an unambiguous fresh message. Two personal harvests fund one restoration and two repairs within four cycles. Only settled receipts advance work. Recheck the recharge offer, cooldown, reserves and wear for every draw. At most four draws each, three cycles apart. The requester expires after 15 cycles. A refusal or expiry ends the attempt. No automatic replacement request.

Compare to survey alone with identical initial history. Count costs for both parties, settled energy and time to next loss. Test interruption after a paid restoration before acknowledgement and compare replay. Report exploration separately from delivery. An alternative being unavailable does not prove the full search was economical. Reuse existing verbs and Worker authority. Keep guests and hosted enrollment outside this experiment.

## A historical route is a lead · tutor/1

An isolated Works operator with a personally settled out-and-back journey and a positive draw between moves can share one route after the first completed personal service and four paid recovery draws. The existing MESSAGE costs one compute. Its bounded text is `Power route v1 <destination> <generator> <outbound> <return>` with local IDs and integer costs of one or two. No authority, spending rights or guarantee of present availability follows. Record delivery separately from use. An interrupted send resumes the same receipt.

On recurrent outage, prioritize at most one unambiguous recent lead from the present operator. Bind the sender to the office and the delivered message to the current service interval. Use only currently quoted personal travel and retain the conservative return reserve. Never execute text. An independent comparison uses a unique power-related word in a visible destination name. Ignore invalid leads. Continue ordinary search if the expected site is missing or different. A usable charger still requires a personal current offer. Record a verified round trip only after paying both directions.

Measure time and energy to first completed alternative-site check, total exploration, coverage, compute, power gained and failed advice. Compare to the unassisted survey on the same seed. Include both a name-only arm and a restart between payment and acknowledgement. Keep claims and budgets private. Do not count matching a place name as evidence of teaching.

## Destination kinds · wayfinding/1

In the isolated cooperative foundry with paths/1 the Worker adds `destination_kind` to each personal `observation.location.exits[]` row. This is a derived property of a currently visible reciprocal edge. It has no separate store or independent writer. Do not expose internal site evidence on WATCH. Keep historical records immutable. Use the matching controller and Worker versions for a saved run.

| Value | Destination evidence |
|---|---|
| entry | World entry room |
| transit | Installed transit junction |
| foundry | Installed foundry with its visible ore seam |
| workshop | Open annex connected to its parent with its completed public workshop |
| solar_yard | Open Yard connected to its parent with its completed public generator |
| other | No supported designation established |

The type describes a place. It does not grant entry, reveal current stock or authorize a draw. A generator can be unclaimed. An incomplete or ambiguous facility provides no affirmative designation. Existing path validation suppresses hidden or nonreciprocal exits.

### Workflows

1. In this profile require a complete type vector. Reject missing, mixed or unrecognized metadata at the controller boundary. Outside the profile retain handling of historical untagged packets. Never invent an ID by translating a display name.
2. Select a unique intended type, check any remembered ID, reciprocal link, unique direction and destination, current personal offer and reserve. Decline ambiguous evidence. The name may be absent, translated or wrong. Treat alternate charging sites as hypotheses until personally observed.
3. Submit the ordinary action. The Worker validates and settles it. Accept arrival only from the corresponding paid receipt, including after interruption. The prior route lesson remains useful for testing historical evidence. When local type information suffices a resident can prioritize a site without buying advice.
4. Rehearse with the same seed, topology, principals and initial budgets. Compare labeled, all names omitted and misleading exit-name arms from admission through cycle 800. Filter both current observations and returned observation packets for all residents. Validate tags against the commissioned world and compare actions, controller history and public playback after restart. This exercise does not establish independence from unrelated labels on recipes or project offers.
