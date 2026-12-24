# s16 THE GEOMETER (29.5 s)

Files: `tl.py` (one clock for everything: camera, surfaces, the being, eye, lids, hand; numpy only), `render3d.py` (the plaster, Blender/Cycles), `solid.py` (the solid of s15 and how its paint lets go), `scene.py` (paint points, waves, Fool, measuring, compass, collapse, light). Helpers: `t_points.py` (paint points over the solid, no GPU), `farm.py` (renders the plaster frames named in a plan file, one queue slot at a time), `lo.sh`, `t_pose.py` (pose sheet of the Fool, no GPU), `tween.py` (fills single missing frames in slow parts), `flick.py` (motion check on the CPU), `sheet3d.py`, `at.sh`, `pose.sh`.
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
- The being takes his colour, not his crown. The page at the end is measured against the first frame of s17.
- The waves are spectral because each colour really has its own wavelength in the shader. The same wave heights then drive the plaster, so the light turns into plaster in place.
- The inner ring of the halo has a gap at the top. It is the Compass's home. The ring closes when the Compass is back.
- The Compass keeps its gold when the Fool loses his paint: the one colour left is the thing he gives away.
- The Fool is reflected in the pupil from 17.6.
- The last camera puts the pupil at exactly (0,0). The full stop is the pupil.
- The Fool moves at 8 poses a second. Everything from outside is smooth.

## Two clocks
The plaster frames, `tl.py` and most times inside `scene.py` use the old clock T (31 s). `scene.py` turns screen time t into T with `WARP` (one table). All times below are SCREEN times. Paper still moves at 8 poses a second of screen time. `half.py` makes the half frames for the stretch where T runs slowly.

## Sound cues (second: what is heard)
- 1.15: the first paint lifts off the ball. 3.58: the last paint leaves.
- 3.67 to 4.5: the bare ball shrinks to nothing.
- 4.5: rings of light. 5.1: a second source. 6.2: a third.
- 7.4 to 8.15: the light becomes plaster.
- 9.65: first form, the saddle. 10.7: second form, the spiral, faster.
- 11.45 to 12.7: a rush through many forms.
- 12.7: third form, the knot. 13.7: it is a closed ball.
- 14.0 to 15.8: wings open. 14.8: hands. 15.0: the Fool drifts in on his scrap of folded land; 15.9 he stops.
- 15.5: the empty place in the ring begins to glow faintly, in the shape of the Compass. 16.75: it flares once.
- 16.05 to 16.65: the eye opens. 17.25: blink. 17.55: the Fool starts back.
- 18.05 to 19.05: the great head tilts.
- 19.1: a line of light from the eye. 19.4 to 19.95: circle. 20.0 to 20.5: triangle. 20.6 to 21.1: square.
- 20.75 to 21.9: his paint falls away. 21.75: blink.
- 22.55: a hand arrives under him. 22.6 to 23.8: he looks at the Compass (blinks at 23.2).
- 23.9 to 24.9: he looks up at the eye. 24.6 to 25.1: the eye blinks slowly.
- 25.2: he holds the Compass out. 25.85: it leaves his hand; the hand stays open.
- 25.85 to 27.3: the Compass floats up; from 26.45 the view draws back and the eye follows it.
- 27.34: click, it is home; light, the ring closes and a light runs round it.
- 27.7 to 28.2: a circle is drawn round the pupil.
- 28.22: everything goes, a spiral of ink. 29.22: the dot. Silence to 29.5.

## How the plaster frames were made
- Every even frame is rendered. In slow parts (surfaces while they are held, the still close-ups T 23.3 to 25.6 and 26.8 to 27.6, the opening of the wings up to T 20.1 except where the halo comes in, the hold T 29.2 to 29.7) the odd frames are made from their two neighbours by optical flow (`tween.py`; list in `out/frames3d/s16/hi/tween.txt`). Blinks, hands and quick moves break up that way, so those frames must be real: `farm.py` with a plan. A frame that is missing altogether shows its neighbour.
- The solid (0 to 5.3), part of the surfaces, the halo coming in and the opening of the eye were rendered on the CPU through the CPU queue, on purpose, because the GPU line was long. Close-ups cost over a minute each on the CPU: use the GPU for those.

## Known weak spots
- Director's note 3b asked for three forms at different sizes and places, much closer. Closer is done by enlarging finished frames up to 1.62 times, not by new renders.
- The ruled lines are drawn on the picture, not on the form: in fast turns they slide over the surface a little.
- While he gives the Compass away the Fool is about 40 percent of the frame high; a real close-up would need new plaster frames (a new camera in `tl.py` for T 26.3 to 28.4).
- Between holding up and holding out the Compass there is only one pose (25.0).
- On the saddle (9.5 to 10.3) a few ink lines smear like small flames along the inner lip, where bright and dark forms touch.
- The slow blink (24.6 to 25.1) moves at about 12 pictures a second, because its half frames could not be made by optical flow.
- The 31 s version made before the director's notes of 21:51 is kept as `out/frames3d/s16/s16_31s_2210.mp4`, with its code beside it (`scene_31s.py`).
