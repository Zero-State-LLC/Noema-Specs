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
