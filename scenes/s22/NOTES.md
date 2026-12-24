# s22 July, the hay

8.5 s (204 frames). The lower picture of the July page of the Spinola Hours comes alive. No letter, no frame, no calendar.
Round c1r1 (24 December, 15:30, after a stranger's first look). The film before it: out/versions/s22_c1r1/ (code, cuts, video).

`scene.py` (timing, poses), `warp22.py` (limbs in one piece, bent smoothly), `grass22.py` (standing and falling grass, horse's tail), `parts.py` (first cuts), `parts2.py` (the cuts of this round, run after parts.py), `plate.py` + `land.py` (the empty picture), `tools_mask.py` (scythes, rake), `cpu.py` (quick stills without the GPU queue: `python scenes/s22/cpu.py out.jpg 0,1.25 --w 1920 --cols 2`; no paper, no grade).
All positions are pixels of `assets/plates/s22/P.png` (P = the scan cropped at 1202,3918, 3144 x 1633).

## What happens when
| s | on screen |
|---|---|
| 0-0.375 | rest: the painting as it was painted, without the woman (she is still behind the hay) |
| 0.375-3.0 | two swings of the two mowers in step. Scythes back .375 / 1.625, sweep .875-1.125 / 2.125-2.375, then held. With each sweep one row of grass before each man lies down and stays there pale |
| .5-.75 | the boy lifts the forkful to the man on the cart; 1.0 his hands are on it; 1.375-1.625 he pulls it in; 1.75-2.0 the fork comes out of the hay, its prongs are seen; 2.25-2.75 he presses the hay down twice; his hands stay on it |
| 1.25-1.75 and 2.875-3.375 | the grey's tail flicks |
| 1.875-3.5 | the woman with the basket (three loaves in it) walks out from behind the hay and stops at the fence |
| 3.125-3.375 | the mowers bring their scythes back to the first pose |
| 3.625-4.25 | she lifts the jug into the clear sky, five poses; then she stands so to the end |
| 4.625-5.125 | the first mower lifts his head, looks round and up to her; his face is seen for the first time; held to the end |
| 5.0-5.5 | his scythe comes up and leans on his shoulder, both hands on it |
| 5.5-5.875 | the boy turns his head to her |
| 5.75-6.25 | the second mower turns his head (four poses) and leans on his scythe |
| 6.0-6.5 | the raking woman looks up |
| 6.5-7.0 | the man on the cart lets himself down in the hay, hands on the forkful |
| 6.75-8.0 | two butterflies get up out of the grass, turn round each other once, sit down on the tips of the grass |
| 8.0-8.5 | rest; only the grass moves and the butterflies open and close their wings. The meadow grows a little lighter (4.6-7.2) |

Camera: 9 px sideways and a push of 36 units over the whole scene, eased.

## Sound events
- .375, 1.625 cloth and wood, a breath in (scythes go back)
- .875, 2.125 long hiss of two scythes through grass, .25 s; the grass falls just after (1.0-1.4, 2.25-2.6)
- .5-.75 hay rustles up on the fork; 1.375-1.625 hay pulled over hay; 1.75 the fork slides out; 2.375, 2.625 two pats on the hay
- 1.25, 2.875 swish of a horse's tail; the grey crops grass: .25, .875, 2.0, 2.625, 4.0, 5.0
- 1.875-3.5 her steps in grass, one every .25 s, soft, from the left
- 3.625-4.25 she lifts the jug: a little water in clay at 4.125 (a call from far away is possible, no words)
- 5.0-5.5 the first scythe comes up: wood on cloth, a drop of iron on the ground at 5.375
- 6.0-6.25 the second scythe: wood creaks under his weight
- 6.5-7.0 a man sits down in hay
- 6.75-8.0 nothing for the butterflies: here the quiet begins
- All through: larks high up, grasshoppers, a light wind; from 6.5 only these

## Made new, not painted by the master of this page
The first mower's turned head and hat: the August reaper of the same book (landscapes/spinola_aug_reaping), mirrored, 1.14 times his size, skin matched. The brow under his hat (never seen now) from June. The jug and the three loaves, the fork, the butterflies, the grey's tail, two rows of grass for each mower, the rake's head, the cloth under the first mower's left arm, the second mower's far sleeve, the ground behind the figures (clones of his own strokes), sky above and field at the right edge.

## Decisions
- 8.5 s: allowed at 14:46 for the look and the rest at the end.
- The leather flask in the woman's hand became a jug with neck and handle, in the same reds and golds: the flask could not be read at 60 px. She stops 60 px left of her painted place so that the jug stands in clear sky and not before the tree.
- The first mower does not touch his hat any more ("pushes back his hat" in the brief): the new head wears it pushed back, and he looks. His hands stay on the scythe.
- At the end of a sweep his left hand slides from the grip to the pole; else the arm folds into a lump.
- The pale band on the grey's rump is the painter's (root of the tail).
- Colour: measured against the scan. The meadow now starts at the depth of the scan and gains a tenth in light, not a sixth.

## Weak spots
- tools/acting.py measures nothing here: the figures are the painting's own, not kit puppets. The holds were checked by eye, pose by pose.
- The man on the cart: his far shin ends in a small cut stump above the hay until he sits (0-6.5).
- Seven things happen one after the other from 3.6 to 8.0; the raking woman's look (6.0) is small and is easily missed.
- The first mower's face is another model's face: rounder and younger than the mouth seen before.
- The second mower's turned head is his own profile mirrored.
- The second blade runs out of the frame at the right.
- The man on the cart is small and close to the left edge.
- The woman walks as one figure with a swinging skirt; her steps are two small shoes.

MOVED: 3.5 -> 3.625 jug; 4.125 -> 4.625 first mower looks; 4.625 -> 5.75 second mower; 5.0 -> 6.5 man on the cart sits; 5.25 -> 6.75 butterflies; end 7.0 -> 8.5 (docs/ACTING.md still says 7 for s22; DIRECTOR.md, 14:46, allows 8.5)
