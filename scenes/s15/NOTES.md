# s15 THE FOLDED LAND, 18.0 s (second direction)

**State (last round, 24 December).** Finished: all 432 3D frames are there and untouched, story, acting, real forearms, final. Changed in the last round, only in `act.py` and `scene.py` (the version before is in `out/versions/s15_last0`):
- Every pose that touches something is solved again for the new forearms: the point of the Compass on the edge of the valley (6.75), his open hand on the ground beside his knee, hands and Compass on the paper when he clings.
- 6.6: he kneels on both knees (before, one leg stuck up in the air). 6.5 is now a crouch, the pose between standing and kneeling. 5.9 to 6.5: he holds the Compass up in front of his eyes, against the sky.
- 10.5 to 11.9 and 13.9 to 15.75: he really clings, on all fours, then flat on his belly. Before, he hung in the air. 11.9 to 13.9: he sits in the fold.
- From 12 s on he is about a third larger (about 225 px instead of 170).
- The mask of the folds in front of him had holes (front and back faces cancelled each other): white threads lay over his legs from 11 s on. Repaired; the folds now cover him as they should.
- He runs past the lady in red, no longer over her. His shadow no longer falls on the sky (10 to 10.5).
- 7.75 to 8.5: he stands one row further up, so that his front foot is no longer cut by the edge of the picture.
- 15.75: the last scrap comes out from between the folds; he is still on all fours on it, and stands up at 16.0.
- Checked: 432 frames, first frame identical, last frame the same picture (only encoding noise). No event moved. Best still: 6.88.

## Files
`geo.py` where everything is at time t: the paper clock of the first version (`fold`, `cam`, `body`, 0 to 20 s) and at the end THE FILM CLOCK (`told(t)` film time to paper time, three shots A, B, C, their cameras, the first fold `ridge`/`pleat`). `act.py` what the Fool does: poses, faces, where he stands. `world.py` the Blender picture. `scene.py` puts the Fool in: puppet, long shadow carried along the sun to the ground, folds in front of him (mask from the paper mesh), the gold line, the last scrap; also the paper, the grain and the inked moon of s14. `people.py` pop-ups and walkers. `ground.py` the painting on the paper, `plain.py` the painted ground, `etch.py` the brush marks of the sky and the etched paper of the hanging forms, `rocks.py` the two rocks. `sim.py`, `smooth.py`, `settle.py` the paper, see `fold_recipe.txt`; result `fold12.npz` (unchanged). `soft.py` quick pictures without the GPU, now on film time. `pose.py` the Fool on the finished 3D frames without the GPU (seconds, not minutes: use it for poses), `ik.py` and `ikset.py` where his joints are and the arm angles that bring hand or Compass to a point, `crops.py` crops of him out of a video. `fold.py`, `look.py`: the director's first test.

Render: `python tools/blend.py "s15 final" scenes/s15/world.py final out/frames3d/s15_d2 1920 1080 14 0 432 1 112`, then `python render.py s15 --final`. The frame numbers are film frames (24 a second). It renders coarse to fine (every 40th, 8th, 4th, 2nd, then the rest); `scene.py` takes the nearest frame where one is missing. The Fool needs no new 3D frames. The frames of the first version are untouched in `out/frames3d/s15`. Do not edit `geo.py`, `world.py`, `people.py` while it runs.

## The film clock
A 0 to 5.0 (own camera, further back) | B 5.0 to 7.75 (closer shot) | C 7.75 to 18.0: the folding as it was, paper clock 8.6 to 20; rate 1 up to 16.65, then faster, so that the ball does not hang.

## Cuts
- In, from s14: the moon at (0,0), radius 300 px, rising 14 px a second, the speed at which scene 14 lets it go. It never stops: the camera comes down under it.
- Out, to s16: the solid at (0,0), radius about 200 px, on near-black: paper clock 19.96, the same picture as before. Scene 16 keeps its own copy (`assets/plates/s16/solid.npz`), nothing to do there.
- The scrap on which he drifts away is scene 16's island (`assets/cut/s16/island_fold.png`, copied to `assets/cut/s15/last_scrap.png`), same proportion to him. If scene 16 changes it, copy it again.

## Sound cues (seconds)
| time | what |
|---|---|
| 0 to 2.4 | the moon rises, the camera comes down. Air, very wide |
| 1.3 | he comes into the picture, small. One tiny bell of the cap |
| 2.1 to 3.7 | the line of light runs from the horizon to his feet, faster and faster. A thin drawn-out breath |
| 2.7 to 3.7 | the valley stands up behind the line, far trees first, then castle, houses, sheep: a riffle of card, the castle the largest snap (about 2.9) |
| 3.5 | he hops back. Bells |
| 3.7 | the light stops at his feet |
| 3.9 to 4.4 | he sees what it is: HOME. The valley's music of scene 2, two or three notes |
| 4.4 to 5.0 | he jumps for joy. Bells |
| 5.0 | cut, closer |
| 5.4 to 5.9 | his foot over the edge, not set down. The tune waits |
| 5.9 to 6.5 | he stops, looks at the Compass. The tune breaks off |
| 6.5 to 6.6 | he crouches, goes down on his knees |
| 6.75 | the Compass touches the paper: metal on paper, small and dry |
| 6.75 to 6.95 | the gold line runs over the land to the castle, the sound of the line in scene 6 |
| 6.92 | the first fold rises along the line: one hard crack of card |
| 7.0 | he jumps back. Bells |
| 7.1 to 7.75 | the next folds, two by two, about ten a second |
| 7.75 | cut, wide |
| 7.75 to 8.5 | he reaches after it with the open hand |
| 8.5 to 10.25 | he runs up the folding land, 8 poses a second, bells at every step |
| 8.0 to 10.5 | folds run over the land from the far side. Many small creases, growing |
| 10.25 / 10.5 | he throws himself down / holds on |
| 11.1 to 12.5 | the fastest gathering, strongest at 11.75. Heavy card, creaking |
| 11.9 to 13.9 | the mountain stands. He sits on top and sees what he has done. SILENCE, only wind |
| 14.1 | the land leaves the ground. No thud, a weight taken away |
| 14.4 to 17.1 | night comes from everywhere at once |
| 14.6 to 15.7 | the castle folds shut |
| 15.75 | the last scrap breaks loose with him on it. A small tear |
| 15.2 to 17.4 | it folds smaller, fastest at 17.2. Dry clicks, closer and closer together |
| 16.0 to 17.7 | he drifts off to the upper right, into the dark. One bell, far away |
| 17.4 to 18.0 | nearly nothing |

## Scans on screen (all recorded as use "film", CC0 or public domain)
- New: patinir_circle_wide_rijks (pale rock), patinir_penitence_jerome_met (blue rock), bles_john_baptist_cleveland (brush marks and clouds of the sky, colour ours), ruin_piranesi_maecenas_vault and ruin_piranesi_apollo (the hanging forms, no lettering). The ground is the ploughed fields of scene 2, bleached to bone.
- Land and pop-ups, by way of the plates and cut-outs of s02: spinola_apr_milking, spinola_may_music, spinola_jul_mowing, spinola_sep_plowing, spinola_nov_threshing, spinola_plough_sow, cleres_flora_garden, lathem_patmos, lathem_george_castle, lathem_martin_castle, lathem_christopher_river, and the other landscapes named in `scenes/s02/NOTES.md`.
- People: nine sheets of the Weltchronik (Getty Ms. 33): golden_image, grapes_giant, log_hut, kneeling_brothers, temple, manna, slavery, two_walkers, astronomer. Ploughman: spinola_plough_sow. Poet: cleres_joanna. The Fool and the Marotte: Cloisters Playing Cards, the shared rigs.
- Drawn in code: moon, line of light, gold line, creases, light.

## Decisions
- The line is ruled dead straight, as in scene 6; where the paper rises, it becomes the edge of the first fold.
- He is not swallowed by the ball. The last scrap breaks off with him, because scene 16 finds him standing on it.
- The Marotte follows him up the land from 7.75 s (lane 19) and nearly reaches him. In the closer shot it is hidden: it would have stood behind his back.
- Shadows of ships nobody sees are gone; every shadow now has an owner in the picture.
- The folding screens on the plain are gone, two rocks stand there instead. The walkers are muted a little so that he stays the strongest colour.
- The castle is four strips on four ridges; the first fold runs through its foot and pushes the tall tower up.

## Weak spots
- The paper still passes through itself in places from 11 s on, as before (`seen.py`).
- The first fold is exact across the sheet, but its running front stretches the paper a little for a tenth of a second.
- His shadow is cast on a flat ground plane; over the pleats it does not bend.
- Walkers are in the 3D frames: some pass right behind or in front of him (12.5, 14.0 to 14.7) and touch his outline; at 15.75 the scrap covers the head of one of them for a few frames.
- Nobody in the valley reacts to the folding; that would need new 3D frames.
