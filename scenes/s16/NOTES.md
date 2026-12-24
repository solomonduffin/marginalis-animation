# s16 THE GEOMETER (31.0 s)

Files: `tl.py` (one clock for everything: camera, surfaces, the being, eye, lids, hand; numpy only), `render3d.py` (the plaster, Blender/Cycles), `solid.py` (the solid of s15 and how its paint lets go), `scene.py` (paint points, waves, Fool, measuring, compass, collapse, light). Helpers: `t_points.py` (paint points over the solid, no GPU), `farm.py` (renders the plaster frames named in a plan file, one queue slot at a time), `lo.sh`, `t_pose.py` (pose sheet of the Fool, no GPU), `tween.py` (fills single missing frames in slow parts), `flick.py` (motion check on the CPU), `sheet3d.py`, `at.sh`, `pose.sh`.
Plaster frames: `out/frames3d/s16/hi/NNNNN.png`, number = seconds x 24. `scene.py` lays them under the 2D light, so scene.py changes need no new Blender frames.
If s15's last frame changes: `python scenes/s16/solid.py` (reads `scenes/s15/fold12.npz` and `last.json`), then render plaster frames 0 to 5.3 again.

## Sources on screen (names as in research/sources)
- The Fool: `assets/cut/fool/motley` and `outline`, from the `cloisters_*` playing cards (fool, CC0). The Compass: `dividers_cma_*` (fool, CC0).
- The scrap of valley he stands on (`assets/cut/s16/island.png`): `lathem_george_castle` (landscapes, CC0), by way of `assets/plates/s02/castle.png`.
- The paint on the solid and its points: `assets/plates/s15/land.jpg`.
- Waves, surfaces and the Geometer are computed; no picture is used. The design is the director's (`geometer.py`), refined.

## Decisions
- Every surface shares one sheet of (u,v), so each becomes the next without a cut or a dissolve: wave, catenoid, helicoid, Enneper, Kuen, Dini, Boy, and Boy closes into the eyeball. Wings, collar, spire and hands grow from behind the ball.
- The waves are spectral because each colour really has its own wavelength in the shader. The same wave heights then drive the plaster, so the light turns into plaster in place.
- The inner ring of the halo has a gap at the top. It is the Compass's home. The ring closes when the Compass is back.
- The Compass keeps its gold when the Fool loses his paint: the one colour left is the thing he gives away.
- The Fool is reflected in the pupil from 21.8.
- The last camera puts the pupil at exactly (0,0). The full stop is the pupil.
- The Fool moves at 8 poses a second. Everything from outside is smooth.

## Sound cues (seconds in the scene)
1.15 first paint lifts, 4.15 last paint lifts | 4.35-5.25 the bare solid shrinks to nothing | 5.25 rings | 6.0 second source | 7.3 third source | 8.75-9.5 light becomes plaster | 11.0 catenoid | 12.05 helicoid | 13.0 Enneper | 14.05-15.0 Kuen (longest hold) | 15.65 Dini | 16.6 Boy | 17.9 closed ball | 18.2-20 wings open | 19.0 hands | 20.1 the Fool stops drifting | 20.25-20.85 eye opens | 21.45 blink | 21.75 the Fool starts back | 22.25-23.25 the head tilts | 23.30 line of light | 23.62-24.15 circle | 24.22-24.72 triangle | 24.78-25.32 square | 24.95-26.1 paint falls | 25.95 blink | 26.75 hand arrives | 26.75-26.9 he turns his face away from the eye to the Compass in his raised hand, and keeps looking until 27.6 (his own eyes close at 27.25) | 27.7 he faces the eye again | 27.85 slow blink | 28.2 he gives it, 28.33 it leaves his hand | 29.22 it is home, 29.24-29.42 the ring closes | 29.44-29.70 a circle is drawn round the pupil | 29.72 everything goes | 30.72 the dot, then silence.

## How the plaster frames were made
- Every even frame is rendered. In slow parts (surfaces while they are held, the still close-ups 23.3 to 25.6 and 26.8 to 27.6, the opening of the wings up to 20.1 except where the halo comes in, the hold 29.2 to 29.7) the odd frames are made from their two neighbours by optical flow (`tween.py`; list in `out/frames3d/s16/hi/tween.txt`). Blinks, hands and quick moves break up that way, so those frames must be real: `farm.py` with a plan. A frame that is missing altogether shows its neighbour.
- The solid (0 to 5.3), part of the surfaces, the halo coming in and the opening of the eye were rendered on the CPU through the CPU queue, on purpose, because the GPU line was long. Close-ups cost over a minute each on the CPU: use the GPU for those.

## Known weak spots
- The bright tip of a lower wing stands close behind the Fool while he gives the Compass away and pulls the eye a little.
- When the Fool looks at the Compass he is small (about 420 pixels tall); the pose carries it, not the face.
- The measuring lines pass over his face until 26.8, then they step back.
