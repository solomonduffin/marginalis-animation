# s22 July, the hay

7.0 s. The lower picture of the July page of the Spinola Hours comes alive. No letter, no frame, no calendar.
`scene.py` (timing, poses), `grass22.py` (standing and falling grass, horse's tail), `parts.py` (cuts), `plate.py` + `land.py` (the empty picture), `tools_mask.py` (scythes, rake), `cpu.py` (quick stills without the GPU queue: `python scenes/s22/cpu.py out.jpg 0,1.25 --w 1920 --cols 2`).
All positions are pixels of `assets/plates/s22/P.png` (P = the scan cropped at 1202,3918, 3144 x 1633).

## What happens when
| s | on screen |
|---|---|
| 0-0.375 | rest: the painting as it was painted, without the woman (she is still behind the hay) |
| 0.375-3.0 | two swings of the two mowers in step. Scythes back .375 / 1.625, sweep .875-1.125 / 2.125-2.375, then held. With each sweep one row of grass before each man lies down |
| .5-.75 | the boy lifts the forkful to the man on the cart; 1.375-1.625 the man pulls it in; 1.75-2.0 the empty fork comes down |
| 1.25-1.75 and 2.875-3.375 | the grey's tail flicks |
| 1.875-3.5 | the woman with the basket walks out from behind the hay to her place at the fence |
| 3.125-3.375 | the mowers bring their scythes back to the first pose |
| 3.5-4.0 | she lifts the jug |
| 4.125-4.625 | first mower: scythe upright, hand to the hat, pushes it back, his eyes are seen |
| 4.625-5.0 | second mower leans on his scythe and turns his head to her |
| 5.0-5.5 | the man on the cart sits down in the hay |
| 5.25-6.25 | two butterflies get up out of the grass and sit down again; the meadow has grown lighter (3.3-5.8) |
| 6.25-7.0 | rest, only the grass moves |

Camera: 9 px sideways and a push of 36 units over the whole scene, eased.

## Sound events
- .375, 1.625 cloth and wood, a breath in (scythes go back)
- .875, 2.125 long hiss of two scythes through grass, .25 s; the grass falls just after (1.0-1.4, 2.25-2.6)
- .5 hay rustle, pole creak (forkful up); 1.4 dry rustle (pulled in); 1.8 fork slides down the cart
- 1.25, 2.875 tail swish; the grey crops grass softly at .25, .9, 2.0, 2.6, 4.0, 5.0
- 1.9-3.5 her steps in grass, one each .25 s, far away
- 3.75 jug: a small slosh; 4.6 straw hat creaks; 4.9 wood takes weight; 5.3 a body drops into hay
- background: July noon, crickets, one lark high up, light wind in grass; after 4.1 the work is silent and the crickets are clearer

## Sources (all CC0, in research/sources)
- `spinola_jul_mowing` Getty Ms. Ludwig IX 18, fol. 4v: everything you see
- `spinola_jun_sheep` same book, fol. 4: brow and eyes under the first mower's hat (hidden in the July picture)
- butterflies: `assets/cut/s02/bfly.png` from `border_isabella_8v_blue` (Cleveland Museum of Art); read only

## Made new, not painted by the master
Extra standing rows of grass (2 for each mower), the grey's tail, the fork (his was repaired, its two prongs are new), the rake's head, sleeves where they were hidden, the ground behind the figures (clones of his own strokes), sky above and field at the right edge.

## Decisions
- 7.0 s, the longest length in the brief. A first version had three swings and 8.5 s; the third swing went out, so the stops keep their holds.
- The stops follow each other closely (the second mower starts as the hat has landed), not .5 s apart.
- The first mower's far foot stays in the grass as painted.
- The second mower's turned head is his own profile mirrored.
- The raking woman goes on standing at the right; she only rocks a little with the rake.

## Weak spots
- First mower at 4.25 (one pose, 1/8 s): the arm flies out straight on its way to the hat.
- Elbows of the red sleeves show a seam when seen large.
- The second blade runs out of the frame at the right.
- The man on the cart sits partly behind the forkful, small and close to the left edge.
