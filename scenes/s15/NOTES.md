# s15 THE FOLDED LAND, 18.0 s (second direction)

**State (after critic round 1, 24 December).** The 432 3D frames are untouched; no new 3D. The version before is in `out/versions/s15_r1` (with its video as `s15.mp4`). New:
- `ink.py` (run by `inkall.py`, CPU only, about 6 minutes) goes over every finished 3D frame with the pen and writes `out/frames3d/s15_ink`. `geo.py` knows where everything stands, so the masks are exact: engraved lines and small stones on the plain in true perspective (lines keep their distance on the page, they double and thin out with depth), ink contour and hatching on the hanging stones and the far rocks, the people in their own colours with half the pale rim, no black slots in the castle, from 15.0 on the small 3D Marotte painted out. `scene.py` takes these frames and falls back on the bare ones.
- The moon keeps its outline and hatching to the end.
- The turning point is caused now. He drives the Compass into the crest to hold on; from its point the gold line runs round him and the castle, as at 6.75; the cap comes off along that line with him and the castle on it and leaves a scar; he finds his balance, flies, and looks where he is going. The island keeps its light and leaves the picture at the upper right.
- The Marotte (2D, large) comes over the edge of the ball too late, looks up at him, and the folds take it.
- On the crest he is larger, the page comes 20 percent nearer (11 to 16 s), and he has three thoughts: how high; what lies under him; what he has done.
- He kneels earlier and holds the Compass over the land before it touches. The climb has even footholds.
- New closed hands (`kit.hands.fists`); the points of the Compass touch the same places as before (measured).
- Checked in the finished video: 432 frames, first frame identical, last frame the same picture, no jump between frames except the two cuts (5.0 and 7.75). Best still: 14.95; also 6.9 and 16.3.
- The gold line is burnished leaf in a scored groove. His shadow bends over the folds. A little clear air behind him in the busiest shot (7.75 to 10.4).

## Files
`geo.py` where everything is at time t: the paper clock of the first version (`fold`, `cam`, `body`, 0 to 20 s) and at the end THE FILM CLOCK (`told(t)` film time to paper time, three shots A, B, C, their cameras, the first fold `ridge`/`pleat`). `act.py` what the Fool does: poses, faces, where he stands. `world.py` the Blender picture. `scene.py` puts the Fool in: puppet, long shadow carried along the sun to the ground, folds in front of him (mask from the paper mesh), the gold line, the last scrap; also the paper, the grain and the inked moon of s14. `people.py` pop-ups and walkers. `ground.py` the painting on the paper, `plain.py` the painted ground, `etch.py` the brush marks of the sky and the etched paper of the hanging forms, `rocks.py` the two rocks. `sim.py`, `smooth.py`, `settle.py` the paper, see `fold_recipe.txt`; result `fold12.npz` (unchanged). `soft.py` quick pictures without the GPU, now on film time. `pose.py` the Fool on the finished 3D frames without the GPU (seconds, not minutes: use it for poses), `ik.py` and `ikset.py` where his joints are and the arm angles that bring hand or Compass to a point, `crops.py` crops of him out of a video. `fold.py`, `look.py`: the director's first test. `ink.py`, `inkall.py`: the pen (see above); run again after any change to the 3D frames, `geo.py` or `people.py`.

Render: `python tools/blend.py "s15 final" scenes/s15/world.py final out/frames3d/s15_d2 1920 1080 14 0 432 1 112`, then `python render.py s15 --final`. The frame numbers are film frames (24 a second). It renders coarse to fine (every 40th, 8th, 4th, 2nd, then the rest); `scene.py` takes the nearest frame where one is missing. The Fool needs no new 3D frames. The frames of the first version are untouched in `out/frames3d/s15`. Do not edit `geo.py`, `world.py`, `people.py` while it runs.

## The film clock
A 0 to 4.25 (own camera, further back) | the wish 4.25 to 5.875 (`wish.py`, over frames 120 to 141 of B) | B 5.875 to 7.75 (closer shot) | C 7.75 to 18.0: the folding as it was, paper clock 8.6 to 20; rate 1 up to 16.65, then faster, so that the ball does not hang.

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
| 3.875 to 4.25 | he sees what it is |
| 4.25 | cut: his face, large, over the valley. HOME: the valley's music of scene 2, two or three notes |
| 4.375 to 5.125 | fond: soft eyes on the small people, a small smile, his open hand goes out to them and does not touch |
| 5.125 | he blinks |
| 5.25 | the ring eyes are back. The tune breaks off |
| 5.375 to 5.6 | the hand goes, the Compass comes up between him and them. Metal, small; bells |
| 5.875 | cut, back to the closer shot: he stands with the Compass raised, the ring eyes stay until 7.0 |
| 6.25 to 6.4 | he crouches, goes down on his knees |
| 6.4 to 6.75 | he holds the Compass over the edge of the land. Nothing is heard |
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
| 14.25 | he lifts the Compass |
| 14.5 | he drives it into the crest to hold on: metal on paper, as at 6.75 |
| 14.6 to 14.95 | the gold line runs round him and the castle, the sound of 6.75 |
| 15.0 | the cap tears off along the line: one dry crack, then a long tear to 15.6 |
| 15.4 to 16.0 | he finds his balance. Bells |
| 15.9 to 16.1 | the Marotte hops up on the ball. One small bell, not his |
| 15.2 to 17.4 | it folds smaller, fastest at 17.2. Dry clicks, closer and closer together |
| 16.0 to 17.5 | he drifts out of the picture at the upper right, in full light. One bell, far away |
| 16.9 to 17.2 | the folds take the Marotte |
| 17.4 to 18.0 | nearly nothing |

## Scans on screen (all recorded as use "film", CC0 or public domain)
- New: patinir_circle_wide_rijks (pale rock), patinir_penitence_jerome_met (blue rock), bles_john_baptist_cleveland (brush marks and clouds of the sky, colour ours), ruin_piranesi_maecenas_vault and ruin_piranesi_apollo (the hanging forms, no lettering). The ground is the ploughed fields of scene 2, bleached to bone.
- Land and pop-ups, by way of the plates and cut-outs of s02: spinola_apr_milking, spinola_may_music, spinola_jul_mowing, spinola_sep_plowing, spinola_nov_threshing, spinola_plough_sow, cleres_flora_garden, lathem_patmos, lathem_george_castle, lathem_martin_castle, lathem_christopher_river, and the other landscapes named in `scenes/s02/NOTES.md`.
- People: nine sheets of the Weltchronik (Getty Ms. 33): golden_image, grapes_giant, log_hut, kneeling_brothers, temple, manna, slavery, two_walkers, astronomer. Ploughman: spinola_plough_sow. Poet: cleres_joanna. The Fool and the Marotte: Cloisters Playing Cards, the shared rigs.
- Drawn in code: moon, line of light, gold line, creases, light.

## Decisions
- The line is ruled dead straight, as in scene 6; where the paper rises, it becomes the edge of the first fold.
- He is not swallowed by the ball. He cuts himself loose with his own line, without meaning to; scene 16 finds him standing on that piece.
- The Marotte follows him up the land from 7.75 s (lane 19) and nearly reaches him. In the closer shot it is hidden: it would have stood behind his back.
- Shadows of ships nobody sees are gone; every shadow now has an owner in the picture.
- The folding screens on the plain are gone, two rocks stand there instead. The walkers are muted a little so that he stays the strongest colour.
- The castle is four strips on four ridges; the first fold runs through its foot and pushes the tall tower up.

## Weak spots
- The paper still passes through itself in places from 11 s on, as before (`seen.py`).
- The first fold is exact across the sheet, but its running front stretches the paper a little for a tenth of a second.
- Walkers are in the 3D frames: some pass right behind or in front of him (12.5, 14.0 to 14.7) and touch his outline; from 15.0 the cap covers some of them.
- Nobody in the valley reacts to the folding; that would need new 3D frames.
- 7.75 to 10.3: he is still small against a busy land; the clear air behind him helps but does not solve it. His shadow there falls in pieces, because it only lies on the facets the sun reaches, and it also lies over sheep and people.
- 15.0: the 3D castle changes to the drawn one on the cap in one frame, under the last flash of the line. The cap is brighter than the land it comes from, and brings a tree that did not stand there.
- From 11 to 16 s the 3D picture is enlarged by up to a fifth, so it is a little softer there than the figures.
MOVED: 6.5 -> 6.25, he crouches and kneels (the touch stays at 6.75)
MOVED: 15.75 -> 15.0, the last scrap tears loose
MOVED: 17.7 -> 17.5, he is out of the picture
NEW: 14.5 the Compass goes into the crest; 14.6 to 14.95 the gold line round him; 15.9 to 17.2 the Marotte on top of the ball

## 06:27, the cut of the crown repaired (14.2 to 17.1 s; no event moved)
- The cap is now cut out of frame 359 itself (`lid.py`): the same folded castle, the same man in yellow and man in green, the same folds, along a plane through the folded paper. The gold line lies on that cut, the Compass stays in sight down to the paper, and the woman in orange stays behind on the ball. His folds spring out below the cap from 15.25 on. The drawn island `last_scrap.png` is no longer used here (only its underside, `lid_under.png`): scene 16 still shows the unfolded one.
- Under the cap is a real hole: frames 360 to 412 were made again without the cap (`inkcut.py`, into `out/frames3d/s15_ink2`; the old ones are untouched in `s15_ink`), one sees into the pleats, and the hole closes from 16.3 to 17.1. The big Marotte stands behind its rim.
- The page comes closer for the cut (1.6 times, from 13.8 to 15.7 s), so the 3D picture is softer than he is there. Open: the straight gold drop from the point of the Compass to the cut does not follow the folds. Old state: `out/versions/s15_peak/`.

## 10:20, the wish before the fold, and the Fool set free from the folds (old state: `out/versions/s15_heart/`)
- `wish.py`, 4.25 to 5.875 s: his face large over the little valley. First fond (own eyes `assets/cut/s15/eyes_fond.png`, made by `softeyes.py` out of the shared `left` and `half` eyes; shared brows and mouth), his open hand goes out to the small people and does not touch them; he blinks; the ring eyes come back; the hand goes and the Compass comes up, its two points round the valley. The picture behind him is shot B nearer (1.5 times), the people in it are drawn again sharp in their exact places. The jump for joy (4.4 to 5.0) and the foot over the edge (5.4 to 5.9) made room for it. Kneeling, touch and fold stay at their times; he keeps the ring eyes until the land cracks.
- 7.75 to 11.9 s (`calm`, `calm_k` in `scene.py`): the pale haze is gone; the folds behind him lie in quiet shade (only the paper, never the sky); a dark paper edge all round him and a close shadow; he is a little lighter.
- `fewer1.py` (frames 186 to 235) and `fewer.py` (236 to 405), both run by `fewerall.py`, CPU, into `out/frames3d/s15_few`, which `scene.py` looks at first: the astronomer in red (ridge 15) and the lady in orange (ridge 17) are gone from the whole folding shot. What they covered is painted again facet by facet, in the colours of the painting of the land and the light of that facet; sky, castle and trees behind them likewise. `s15_ink` and `s15_ink2` are untouched. The two are still there in the shots before the cut at 7.75.
- Open: from about 10.5 s on, some mended patches of paper are a little rough when one stops the picture, and the shadows of the two are still there (before that they are gone).
MOVED: 5.0 -> 5.875, the cut to the closer shot
MOVED: 5.9 -> 5.25, the tune breaks off (now on the ring eyes)
MOVED: 3.9 -> 4.25, HOME, the tune of the valley (now on his face)
GONE: 4.4 to 5.0 the jump for joy (its bells); 5.4 to 5.9 the foot over the edge
NEW: 4.25 cut to his face; 5.25 the ring eyes; 5.5 the Compass comes up
