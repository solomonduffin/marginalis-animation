# s19 The book closes. 16.0 s, 384 frames

The painted snail puts out the last light, walks out of the page onto the real table; the book closes; the snail kisses it and blows out the candle. 2D page in a 3D room. Times are scene seconds (film time = + 9:02).

## What happens
- 0 to 0.17 the whole page, as s18 ends. To 1.2 one way in to the foot of the page. The Fool lets his brush sink (0.125 to 0.75) and only watches, `calm`; the child behind him, the Marotte at his side.
- A violet pinhole with rays glows at the end of the seam. 1.0 the snail sets off, 1.75 stops and looks at it, 2.25 crawls on, 2.625 lifts its front, 3.0 lays its foot on it. 3.125 to 3.6 the light shrinks step by step, 3.75 out. It shuts its eyes 3.5 to 4.125.
- 4.125 it turns, 4.75 goes left, camera a little down. 5.1 its head comes over the edge of the page: paper becomes wet golden flesh. 5.875 it stands on the wood, 6.0 looks at us.
- 6.25 to 10.0 one single movement back; the room, the table and the candle appear. From 7.5 the picture is 3D frames. The snail creeps left round the corner of the book. 7.9 to 8.2 the painted page itself turns. 8.3 to 9.0 ape and green beast. 9.2 to 9.6 three leaves in a rush. 9.6 to 10.4 the school of apes in candlelight. 9.25 the snail turns right.
- 10.0 to 10.17 the modelled 3D snail takes over from the painted one. 10.04 to 11.5 the board lifts and closes; 11.5 thud, the snail ducks. 11.92 and 12.29 the clasps.
- 12.17 to 12.83 it comes up again. 13.04 nose at the book, eyes shut 13.25 to 13.67: the kiss. 14.08 it draws breath, 14.58 blows, 15.0 to 15.2 the candle goes out, smoke, an ember. 15.3 it lies down. 15.5 to 15.9 to black.

## First and last frame
First = last picture of s18, the whole page, `S.camera(0,80,0,.4655)`; mean difference 3 of 255. Last: pure black. **The page is drawn from a kept copy of scene 18's code, `out/versions/s19_s18page4`. It is live although it lies in `out/versions` and is not in git: do not delete it.** After a new s18: `python scenes/s19/keep18.py` (makes the copy again out of s18, s17, s02, s12, s13), render s19, `python scenes/s19/join.py` (measures the cut). No new 3D frames are needed for that. Without the copy scene.py uses `scenes/s18` itself.

## Sound events
0.125 to 0.75 cloth | 0 to 3.125 thin high tone of the tear, nearer until 1.2 | 1.0, 1.375, 2.25 to 2.625 slow wet slides | 2.625 small wet sound | 3.0 foot on the light, soft | 3.125 to 3.75 the tone gets thinner in five steps, then gone: no hiss, no fuse | 3.75 to 4.125 SILENCE | 4.125 to 4.5 it turns | 4.75, 5.25 slides | 5.1 the sound becomes real (wood), 5.875 stands | rest to 6.25 | 6.3 the room opens: table, candle | 6.5 to 10.0 slides every half second, further and further away | 7.9 to 8.2 one slow leaf | 8.95 to 9.6 three leaves, a rush | 10.04 to 11.5 board, creak, leaves settle | 11.5 THUD, 11.71 second knock, air, dust | 11.92, 12.29 clasps | 12.17, 12.25 horns | 12.38 to 12.67 small step | 13.04 nose at the book | 13.25 to 13.67 quietest moment | 14.08 breath in, held 14.3 to 14.5 | 14.58 blows to 15.0 | 15.08 candle out | ember and smoke to 15.9 | 15.7 one small bell in the dark, rings on after the film.

## Sound now
Temporary (`audio/cues/s19.json`, 43 lines). No melody: the tune ended in s18. The last D of s18 rings until 1.35 and the hum of the pinhole (a D) grows out of it. Real silence 3.79 to 4.11. From 5.05 everything is real and has a room. Loudest: the thud, then the bell. Weakest: snail, foot and breath, machine-made. Table and candle are s01's.

## How it is built
- `scene.py` camera, light, 3D pictures, candle, fade. `margin.py` Fool, Marotte, snail, pinhole, initial, table (**also loaded by s18**). `pull19.py` the movement back and the snail's way on the table (**also by s18 and inside Blender**). `clock19.py` clock of the 3D set. `book19.py` light and grade (its own copy of s01's). `slime.py` read by book19.
- Borrows `scenes/s01/path.py` (the room), `scenes/t_*`, `kit/`, the page of s18.
- 3D frames `out/frames3d/s19_p` (7.5 to 16 s; number = 1000 + film frame), made by `pull3d.py`, which runs Blender with `book3d19.py`. All are there. Folders `s19`, `s19_f`, `s19_r2` are older and only a fallback that scene.py lists.
- Plates `assets/plates/s19/`: `plate.npz` (light on the table from above; Blender mode `plate`, then copied there), `wood_close.npz` (mode `s19wood`), `desk.png` (`desk.py`), `page_s18.png` (`pagebake.py`), snail skin and shape (`prep3.py`), pages of the turning leaves (`prep.py`, then `wordless.py`, then `prep3.py`; order of leaves in `leaves2.json`).
- Cut-outs `assets/cut/s19/`: pinhole and rays (`pinbake.py`), brush, colour dabs, initial (`props.py`).
- Look: `posecpu.py out.jpg 2.75 3` (snail poses, no graphics card), `look19.py` (stills).
- The apes and beasts on the leaves come from the Ghent Psalter (Bodleian, Douce 5); see `docs/CREDITS.md`.

## Learned the hard way
- `margin.py` at t <= 0 IS the last picture of s18. Change its places (HX, HY, IX, IY) only together with a new s18.
- Never mix two 3D frames: a leaf is seen twice, parchment turns to glass. From 10.04 the 3D time stands on whole frames.
- The light must not look like a fuse: no gold rays, spark or smoke. A wet trail read as dirt and torn film; it is gone.
- The snail's shell must not come over the light.
- The snail needs a layer of its own; shared layers leave a veil.
- One way in, one movement back. More moves were seen as jerks.
- The time of the flames runs on from s18, so rays do not jump at the cut.
- `fists()` once only, in margin.py. Texture repeat off for the glow.
- No writing on the leaves (`wordless.py`).
- A full set of 3D frames takes about three turns of two minutes.

## Weak points
- 6.5 to 9: the snail is a flat side view on a table seen from above, like a sticker.
- 9.25: its turn is one very thin picture.
- 7.9 to 11.5: leaves and cover move by themselves, no hand and no wind.
- 9.2 to 9.6: three leaves too quick to see their pictures.
- 11.9 to 12.3: the clasps close at the dark right edge.
- 14.6 to 15.0: the breath is a few thin bright threads near the candle, not clearly from the snail's mouth.
- 0 to 4: the gem in the initial is brighter than the last light. The Fool's face is small.
- 0 to 1: a small gap between the red thread and the green vine.
