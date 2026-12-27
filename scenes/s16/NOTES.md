# s16 THE GEOMETER: 28 s, 672 frames (version 3)

All times are scene seconds. From 14.0 on the scene is version 2 frame by frame: old second = new second + 1.

## What happens
- **0 to 11.25, no Fool on the stage.** 0 the last picture of s40 goes on: its 1200 white rings of light. 0.1 to 1.45 the light becomes plaster: 246 real rings, each through every other one. To 3.3 they turn once through each other. 2.35 to 4.25 they lie down as petals: eighteen feathers, a ball, two thin halos. **4.6 to 5.3 the shut Geometer, made of rings.** 4.15 to 5.75 plaster runs in between them; 5.3 to 6.1 the lens goes in. **6.2 to 6.95 the lids part.** 6.95 to 8.55 it looks at US: still, white, silent.
- 8.55 to 9.45 we fall into the pupil. In it stands he, tiny, carved, `shock`. **9.4 to 11.2 it sees him from all sides at once:** his parts open round him in a circle, turn once, and close.
- **11.25 cut, close:** he, carved, before the great eye, `wonder`; behind him a dark sheet of vellum. 11.625 the eye grows bright. **11.75 the light hits: his shadow stands on the vellum**, he starts back, `shock`. 12.375 to 13.0 the wood goes to dust, from the side of the light. 12.75 to 13.375 the golden Compass does not go to dust: it goes from his belt into the hand of the shadow and opens. 12.875 to 13.25 the shadow pales to ink. **13.25 it opens its eyes.** 13.5 to 14.0 the sheet drops away.
- **14.0 to 28, the giving, as it was:** 14.0 he looks at his empty hand, `sad`; 14.45 to 16 the last grains; **15.75 the Marotte lights up in the pupil**; 16.0 `cry`; 17.5 to 18.25 the third hand; 18.25 he looks at it, 19.25 at the Compass, 20.125 at her; 21.0 holds it out, 22.25 it lies in the palm, 22.625 lets go; 23.5 to 24.375 the hand closes; 24.5 she glows; 24.75 to 25.5 the spark; 25.625 `calm`; 26.25 to 27.25 the eye closes; black from 27.75.

## First and last frame
- **First:** the last picture of s40 (its rings, drawn by its own code: `bake_rings40.py`). If s40 changes its clock or its rings, run that script again and render s16 again.
- **Last:** plain near-black (8,7,12), as before. s17 begins inside the hole.

## Sound events
0.1 to 1.45 light turns to plaster, a very high ringing gets a body | 0 to 3.3 the great turning, slow, no beat | 2.35 to 4.25 the rings lie down, one soft touch for every petal, about eighteen | 4.15 to 5.75 plaster closes, a dry breath | **6.2 to 6.95 the lids part** | 6.95 to 8.55 SILENCE | 8.55 to 9.45 the fall into the pupil | 9.4 to 9.95 his wooden parts come apart, fourteen small clicks clockwise | 10.76 to 11.2 they go together again, one last click at 11.2 | 11.25 cut | 11.625 to 11.75 the light grows | **11.75 it hits: one hard bright note; his bells** | 12.375 to 13.0 wood to dust, sand running, to 13.9 | 12.75 to 13.375 the Compass rises, 13.375 a small click: it is in the hand, open | **13.25 the shadow opens its eyes: the paper sound of his faces** | 13.5 to 14.0 the sheet drops, a sail falling | then everything of version 2 minus 1.0: 14.5 last grains | **15.75 her one small bell** | 16.42 one tear | 17.6 to 18.25 the arm | 21.0 one breath | **22.25 the Compass touches the palm** | 22.625 his fingers let go | 23.6 the great hand closes | 24.04 a small click | **24.5 she glows, her bell fuller** | 25.48 the spark in his hand | 27.25 the lids are shut | 27.75 nothing.
**18.6 to 21: he decides. Do not fill it.**

## How it is built
- `scene.py`: `first` (0 to CUT), `inside` (the pupil), `second` (CUT to HOME), then `close` and everything it calls: version 2 on its own clock o = t + SHIFT. `act.py`: his poses in the old clock; SHADE is the pose of the shadow, the same as P2 in `render_fool.py`.
- `rings.py`: all numbers of the rings, pure numpy: `hopf` (circles of the 3-sphere, stereographic, turned in the fourth dimension, held in a ball of radius R0, so that they stay linked and never leave the picture for ever), `assign` (which ring is which line of which feather), `lay`, `clock` (new second to the old plaster clock T of `tl.py`), `cam` (with the fall into the pupil).
- `render_rings.py` (Blender, 1 to 3 s a frame at draft): reads the first part of `render3d.py` (plaster, lights, the being) and adds the rings; the wings are transparent except near a ring line, and that border grows. -> `out/frames3d/s16/v3/`, number = second x 24.
- `render_fool.py` (Blender, 2 s): `stand` -> `v3s/` (0 to 2 poses, 12 the Compass alone), `open` -> `v3o/`. Rig: `rig/`, a copy of `scenes/s37/rig`; parts in `assets/plates/s37/rig`.
- The dust is his own rendered picture, released grain by grain (`dustmap`).
- Close shot and giving: the old frames `hi`, `li2`, `swg`, `arm`, `fing3` in `out/frames3d/s16/`. `scr`, `q` are not shown any more. s18 uses `hi/03055.png`: keep it.
- `assets/cut/s16/island_fold.png`, `solid.py`: no longer used by the picture (`render3d.py` still imports solid.py).

## Learned the hard way
- **Two old clocks:** the screen of version 2 (o) and the plaster (T, `tl.W_`, 100 plus seconds in the close shot).
- The eye that opens needs no old frames: new ones cost 2 s each, and the lens can fall into it without a cut.
- A drawn cone of light burns the sheet out: a weak shader wedge is enough.
- The Compass must not cross his face. He holds it by one leg and lays it flat. He is never mirrored.
- The being's hand is seen in action only once. The lower right wing has a hard step in its form: it stays in shade (`dk2`).

## Weak points
- see the end of this file after the final.
