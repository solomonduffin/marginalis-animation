# s16 THE GEOMETER (29.5 s)

Files: `give.py` (THE GIVING: poses, faces, the Compass on the hand), `tl.py` (one clock for everything: camera, surfaces, the being, eye, lids, hand; numpy only), `render3d.py` (the plaster, Blender/Cycles), `solid.py` (the solid of s15 and how its paint lets go), `scene.py` (paint points, waves, Fool, measuring, compass, collapse, light). Helpers: `t_points.py` (paint points over the solid, no GPU), `farm.py` (renders the plaster frames named in a plan file, one queue slot at a time), `lo.sh`, `t_pose.py` (pose sheet of the Fool, no GPU), `tween.py` (fills single missing frames in slow parts), `flick.py` (motion check on the CPU), `sheet3d.py`, `at.sh`, `pose.sh`.
Plaster frames: `out/frames3d/s16/hi/NNNNN.png`, number = seconds x 24. `scene.py` lays them under the 2D light, so scene.py changes need no new Blender frames.
If s15's last frame changes: `python scenes/s16/solid.py` (reads `scenes/s15/fold12.npz` and `last.json`), then render plaster frames 0 to 5.3 again.

## Sources on screen (names as in research/sources)
- The Fool: `assets/cut/fool/motley` and `outline`, from the `cloisters_*` playing cards (fool, CC0). The Compass: `dividers_cma_*` (fool, CC0).
- The scrap of valley he stands on (`assets/cut/s16/island_fold.png`, from `island.png`): `lathem_george_castle` (landscapes, CC0), by way of `assets/plates/s02/castle.png`.
- The paint on the solid and its points: `assets/plates/s15/land.jpg`.
- Waves, surfaces and the Geometer are computed; no picture is used. The design is the director's (`geometer.py`), refined.

## Decisions
- Every surface shares one sheet of (u,v), so each becomes the next without a cut or a dissolve. Three are held: saddle (catenoid), spiral (helicoid), knot (Boy's surface), which closes into the eyeball. Enneper, Kuen and Dini are only passed through, at three times the speed.
- The plaster looks engraved: `scene.py` (shader PL) hides the thin grid of the 3D frames, warms the white like parchment and draws ruled ink lines that bend with the light on the form.
- The scrap of land stands on a piece of the folded ball (`assets/cut/s16/island_fold.png`, made from the first plaster frame).
- The being takes his colour, not his crown.
- The waves are spectral because each colour really has its own wavelength in the shader. The same wave heights then drive the plaster, so the light turns into plaster in place.
- The inner ring of the halo has a gap at the top. It is the Compass's home. The ring closes when the Compass is back.
- The Compass keeps its gold when the Fool loses his paint: the one colour left is the thing he gives away.
- THE GIVING (20.125 to 25.875) is its own close, locked shot with its own plaster frames. He is unflipped there (from 18.1 on), head mirrored, so the Compass hand is on the side of the eye. The forearm of the open hand is mirrored: thumb up, the palm is a cradle. The being's own plaster hand is left out of this shot: it would compete with his.
- The measuring lines stay faintly round him and fade away as the Compass leaves his hand.
- He sees himself in the pupil, and sees the Compass go there too.
- The crown becomes a drawing together with him, and stays on.
- The last page is drawn by scene 17's own code (`World.page`, its first camera and grade), so the cut to s17 is the same picture. If that import fails the page is flat, as before, and the log says so.
- The last camera puts the pupil at exactly (0,0). The full stop is the pupil.
- The Fool moves at 8 poses a second. Everything from outside is smooth.

## Three clocks
- T, the old clock (31 s): the plaster frames up to 713, `tl.py`, most times inside `scene.py`. `scene.py` turns screen time into T with `WARP`.
- From 20.125 to 28.22 (`tl.G0`, `tl.G2`) there is a second clock: 100 + screen seconds. Plaster frames 02883 to 03077 in `out/frames3d/s16/hi`. Camera, eye, lids, lean and the path of the Compass for these two shots are in `tl.py` (look for `t>90`), the acting in `give.py`.
- Paper moves at 8 poses a second of screen time everywhere.
All times below are SCREEN times.

## Sound cues (second: what is heard)
- 0.0: the first grains leave the seam, very quiet. 0.6 to 0.9: the seam opens. 0.75: the paint begins to come off in clouds. 3.0: the last paint leaves.
- 3.15 to 3.9: the bare ball shrinks to nothing.
- 3.9: rings of light. 4.3: a second source. 5.0: a third.
- 5.8 to 6.5: the light becomes plaster.
- 7.95: first form, the saddle. 8.95: second form, the spiral, faster.
- 9.65 to 10.9: a rush through many forms.
- 10.9: third form, the knot. 11.85: it is a closed ball.
- 12.15 to 13.95: wings open. 12.95: hands. 13.15: the Fool drifts in on his scrap of folded land; 14.05 he stops.
- 13.65: the empty place in the ring begins to glow faintly, in the shape of the Compass. 14.9: it flares once.
- 14.2 to 14.8: the eye opens. 15.4: blink. 15.7: the Fool starts back.
- 16.2 to 17.2: the great head tilts.
- 17.25: a line of light from the eye. 17.55 to 18.1: circle. 18.15 to 18.65: triangle. 18.75 to 19.25: square.
- 18.9 to 20.05: his paint falls away.
- 20.125: CUT, close: silence round him. 20.125 to 21.25: he looks at the Compass (blinks at 20.75).
- 21.25: he looks up at the eye. 21.35 to 21.9: the eye closes and opens once, slowly.
- 22.125: he draws the Compass to his chest, a breath. 22.375: his hand opens, the Compass lies on it.
- 22.75: he holds it out to the eye.
- 23.5: the Compass lifts off his palm, by itself. 23.5 to 25.3: it floats up past the pupil and out of the picture; the eye follows.
- 24.25: his face is calm; the hand stays open and empty (blinks at 24.875).
- 25.875: CUT, wide: the Compass rises to the ring.
- 26.6: CLICK, it is home; light, the ring closes, a light runs round it.
- 26.9 to 27.35: the eye comes down and looks at us.
- 27.42: a line from the Compass. 27.6 to 28.2: it draws a circle round the pupil.
- 28.22: everything goes, a spiral of ink. 29.22: the dot. Silence to 29.5.

## How the plaster frames were made
- Every even frame is rendered. In slow parts (surfaces while they are held, the still close-ups T 23.3 to 25.6 and 26.8 to 27.6, the opening of the wings up to T 20.1 except where the halo comes in, the hold T 29.2 to 29.7) the odd frames are made from their two neighbours by optical flow (`tween.py`; list in `out/frames3d/s16/hi/tween.txt`). Blinks, hands and quick moves break up that way, so those frames must be real: `farm.py` with a plan. A frame that is missing altogether shows its neighbour.
- The solid (0 to 5.3), part of the surfaces, the halo coming in and the opening of the eye were rendered on the CPU through the CPU queue, on purpose, because the GPU line was long. Close-ups cost over a minute each on the CPU: use the GPU for those.

- The giving and the click: `farm2.py` with `plan_dir2.txt` (GPU queue), a part of the wide shot on the CPU queue (`CPU=1`). Odd frames between slow even ones are made by `tween.py`; the blink and the wide move are real.
- `t_give.py`: every pose of the giving on the CPU, over a plaster frame, no GPU.

## Known weak spots
- Director's note 3b asked for three forms at different sizes and places, much closer. Closer is done by enlarging finished frames up to 1.62 times, not by new renders.
- The ruled lines are drawn on the picture, not on the form: in fast turns they slide over the surface a little.
- On the saddle (7.8 to 8.6) a few ink lines smear like small flames along the inner lip, where bright and dark forms touch.
- The 31 s version made before the director's notes of 21:51 is kept as `out/frames3d/s16/s16_31s_2210.mp4`, with its code beside it (`scene_31s.py`).
- The version before the close shot (22:30) is in `out/versions/s16_dir2/`, code and video.

## Where the work stands (00:11, pause for power)
- Done: the giving as a close shot (code, acting, plaster frames), the click as a wide shot, first grains on frame 1, the last page drawn with scene 17's page. `out/scenes/s16.mp4` is still the OLD version (22:30).
- Half done: 19 slow plaster frames between 02883 and 03077 are still missing; `python -m kit.gpuq cpu "s16 tween" -- .venv/Scripts/python.exe scenes/s16/tween2.py` makes them. A missing frame shows its neighbour, so the scene runs as it is.
- Next: tween2, stills and strips of 20 to 29.5 s, then `render.py s16 --final`, check first and last frame, export `out/handover/s16_*.png`.
