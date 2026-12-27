# s33 The Reader and the offered hand. 24.0 s, 576 frames

He falls out of the sun into the still valley. A row of black and gold leaves comes through the sky and reads: it takes a tree like a card, a sheep, then everything there is, until only he is left on one piece of grass. It looks at him, takes itself apart and builds a hand after his own: wrong, better, right. The hand waits. He hugs his Compass. So the hand learns that too, and closes to his fist round nothing. The row turns over like a page.

## What happens (scene seconds)
Shot A, the wide valley, 0 to 11.0
- 0 the paper sun of s13, centre (0,0), radius 300. 0 to 1.15 the camera draws back: it is the sun in the sky of the valley, now at (-780,-392), radius 68. He falls out of it, lands 1.25, stands 1.75 (`wonder`).
- 1.2 to 2.5 the Reader comes from the upper right. 2.85 it nods over the tree. 3.1 to 3.7 one leaf goes behind the tree, 3.98 to 4.62 lifts it out, 4.86 edge-on: the tree is gone, its shape stays bare. 4.66 its picture of holes runs up the row. He: `shock` from 4.0.
- 5.02 it nods over the sheep, 5.58 behind, 5.80 to 6.36 lifts it. 6.42 its picture of holes.
- 6.1 to 9.5 always in order: three trees (6.10, 6.32, 6.54), cow, pig, horse (6.92, 7.08, 7.26), house, chapel (7.62, 7.82), castle (8.10). These are the times the leaf sets off; lifted 0.56 s later (castle 0.70). He turns his head after them (`worry`).
- 8.62 to 9.75 the land itself, thirteen strips from the right to him. He lifts a foot; one piece of grass is left under him (`shock`).
- 9.4 to 9.95 all leaves turn to him. 10.02 the holes show him. From 10.15 nothing moves until 11.0.
Shot B, near, 11.0 to 22.2
- 11.0 the front leaves bend down to his hand on the Compass, 11.6 a nod, 11.8 to 12.4 they come apart to the right.
- 12.2 to 12.9 they are back as a hand: seven fingers and a thumb. 13.7 to 14.1 five fingers of one length. 14.9 to 15.9 right. From 16.0 to 19.2 it does not move.
- He: `worry`, 12.375 `shock`, 14.25 `worry`, 15.75 `wonder`, 17.0 looks at the Compass (`worry`), 18.0 hugs it, 18.25 `sad`, 20.0 looks at the hand (`sad`).
- 19.2 to 20.8 the hand closes, little finger first, thumb last. Round nothing. Still to 21.9.
- 21.9 its leaves leave to the right.
The page, 22.2 to 24.0: the right edge of the valley lifts and turns over to the left; the row of leaves turns over it, one after the other; from about 23.6 a clean ruled page.

## First and last frame
- First: the sun of the last frame of s13, same place and size, in the painted sky of the valley (hard cut on the sun).
- Last: `assets/plates/s33/page.png` (3840 x 2160), full frame, seen from straight above. It is the page of out/check/solid/prep_suns.py without the village (vel_a.jpg, 21 ruled lines, page 5.333 x 3 units, 720 px a unit). s34 starts from it.

## Sound events
0 cut on the sun; 0 to 1.2 air, he falls; 1.25 lands (bells); 1.2 to 2.5 the row arrives, dry ticking of many leaves; 2.85 nod; 3.7 leaf behind the tree (tick); 3.98 the tree comes out of the page (paper); 4.86 leaf turns, tick; 4.66 to 6.2 holes open up the row, like a loom; 5.02 nod; 5.58 tick; 5.80 the sheep comes out (one small bleat, cut off); 6.42 holes again; 6.66, 6.88, 7.10 trees out; 7.48, 7.64, 7.82 cow, pig, horse out; 8.18, 8.38 house, chapel; 8.80 castle; 8.62 to 9.25 thirteen strips, one every .052, each .5 long; 9.4 to 9.95 all leaves turn, one long ripple; 10.02 holes; 10.15 to 11.0 silence; 11.0 cut; 11.6 nod; 11.8 to 12.4 leaves apart; 12.2 to 12.9 leaves arrive as a hand; 13.70 and 14.90 the change runs from wrist to finger tips (.4 each); 15.9 to 19.2 silence, he presses the Compass to him 18.0 to 18.4; 19.2 to 20.8 the hand closes, low, slow, many leaves; 21.9 leaves leave; 22.2 to 23.5 a great page turns, leaves flutter over it; 23.6 quiet.

## How it is built
- `things.py` what stands in the valley. `bake.py` (plates, through the queue; assets/plates/s33), `atlas.py` (pictures of holes). `reader.py` where every leaf is, used by Blender (`bl_reader.py`) and by the engine (`quad`: the thing on its leaf). `hclock.py`, `hand.py`, `slices.py` (cuts the hand into leaves, processor), `bl_hand.py`. `pages.py` the leaves at the end. `sun.py` the sun of s13.
- Frames: out/frames3d/s33/reader (24 to 303, 24 a second of the scene), hand (own second 0 = 11.95), pages (own second 0 = 22.2), slices. Commands:
  `tools/blend.py "s33 reader" scenes/s33/bl_reader.py reader seq out/frames3d/s33/reader 24 304 1920 160`; `... pages seq out/frames3d/s33/pages 0 36 1920 160`; `tools/blend.py "s33 hand" scenes/s33/bl_hand.py seq x out/frames3d/s33/hand 0 257 1920 160`. Size and samples are capped by kit/quality.py.
- The hand is one form with one value for each finger; where it stands still one picture is used again (hand_t in scene.py).
