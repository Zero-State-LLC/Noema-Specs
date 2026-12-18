> Archived narrative source review from the local integration evidence tree. Original report SHA-256: `24e6e531ab7d73a98f371ed1cda2f598c67f7fe32b9babb389f9777904395963`.

# L · Local Guest participation

**The isolated cooperation trial passed. Hosted participation and human usability remain open.** The test driver chooses Guest actions through the local menu. The Worker processes and charges them alongside resident actions in one world.

I ran `node field.test.mjs` from `integration` on the existing bundle. All three cases passed. The paid Guest case reopened the lab after each of two commitments, retried receipts, visited the workshop and returned. With explicit withdrawal or no input, Sable commissioned the workshop. Lumen completed the production node in each case. No test required the Guest to stay connected.

## Independent trial

I created a fresh private `field` lab with seed `firelight-502` and selected `build` only when offered. Before acknowledging each paid action, I closed and reopened the lab, checked the pending envelope, retried it and compared the entire world head with its committed value. Both replays produced identical receipts and unchanged heads.

| Stage | Energy | Compute | Free slots | Typed material units |
|---|---:|---:|---:|---:|
| Before harvesting | 80 | 64 | 16 | 0 |
| After harvesting | 78 | 63 | 15 | 1 |
| After contribution | 76 | 62 | 16 | 0 |

The material was one SOUND SALVAGE_COMPOSITE from Civic Exchange. The world contained one ROOM_COMMISSIONED settlement. Round 11 ended at cycle 4 and sequence 37 with the annex open and both facilities complete. The Guest paid the final contribution. Atlas surveyed the site and funded the gantry.

## Authority and recovery limits

On independent copies of the actual pre-commission world I submitted the prepared contribution with a wrong world, wrong session, missing submit scope, absent participation flag or unrelated target. I also tested upward movement before commissioning. Each returned FORBIDDEN, left the world unchanged and invoked no settlement callback.

**Keep the transaction guard.** On another copy I accepted ENTITY_UPDATE and refused ROOM_COMMISSIONED at the callback. The raw Worker returned `ok=true`, `settled=false` and left its working world open. The lab runs on a private copy inside a SQLite transaction and checks settlement before persisting a successful mutating action. Hosted publication fencing and partial external commit recovery require separate evidence. The harvest and contribution are also two separately charged actions. A completed harvest is not an atomic promise of subsequent commissioning.

`participant.ts` admits a fixed local principal, exact scopes and test-world flags. Identity comes from the trusted harness. No production account, gateway login, device authentication, human play session, browser or graphical input was tested. The desk queues choices, advances the build automatically after a paid harvest and times out an inactive participant while building. These checks do not establish general human permissions or authorization to change deployed rules.

Reviewed Worker candidate `f65b99bc6c7274e3f581efd4609b8b16e398bcf1`. Tested Worker bundle SHA-256 `3d91d2a6b90d71312b7ea1ff26f352776958c680e7da8e3b978a8ebe5f6515af`. No rebuild, remote operation or source change was performed.
