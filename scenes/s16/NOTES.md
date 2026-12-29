# s16 THE GEOMETER: 28 s, 672 frames (version 3, finishing order done, 29 December)

All times are scene seconds. **Two inner clocks:** `early(t)` in scene.py turns the scene second into the clock of `first` and `second` (0 to 15): the waiting eye passes twice as fast from 6.25 to 6.75, everything after that comes 0.5 s sooner, and from 12.625 to 13.125 that clock stands still (the shadow alone); from 13.125 on it is the scene second again. All constants of the first half in scene.py (CUT, HIT, D0, PALE ...) and in rings.py are in that inner clock. From 15.0 on the scene is version 2 on its own clock o: `old(t)` gives o, `new(o)` the way back.

## What happens
- **0 to 9.125, no Fool on the stage.** 0 the last picture of s40 goes on: its 1200 white rings of light. **0.06 to 1.1 the light sets into plaster from the dark middle outwards**: 246 real rings, each through every other one, near ones thick and white, far ones thin and dark. To 2.3 they turn once through each other. 1.3 to 3.65 they lie down as petals, one pair after the other: the ball, the upper wings, the long ones, the lower ones. 3.65 to 4.3 the shut Geometer, made of rings. 3.5 to 4.85 plaster runs in between them; 4.3 to 5.15 the lens goes in. **5.25 to 5.95 the lids part. To 7.375 it looks at US**: still, white, silent, nearly a second and a half. **7.375 it finds something: the lids go wide, he stands tiny in the pupil**, carved and whole.
- 7.65 to 8.45 we fall into the pupil. He looks about him; **8.45 he raises his head: he sees what looks at him**, `wonder`.
- **9.125 cut, close:** he stands before the great eye, alone; the same small man is his reflection in it. 9.5 to 10.0 a sheet of vellum comes down behind him. 10.25 the eye grows bright. **10.375 the light hits: his own shadow stands on the vellum, sharp and black**; he starts back, `shock`. 11.0 to 12.125 the wood goes to dust, grain by grain, from the side of the light; behind the dust (11.3 to 12.2) the shadow takes the drawn man's shape, also in grains; the gold grains of the Compass at his belt fly into its fist. 11.4 to 12.4 the lens goes a little nearer. **12.4 to 13.375 the shadow alone, still, one full second.** 13.375 to 13.75 it pales to ink, its Compass turns to gold, a dark breath stays round him on the sheet; **its eyes are shut. 13.875 it opens them** (one pose half open, 14.0 wide and white). 14.625 to 15.35 the sheet drops away and the lens goes back.
- **15.0 to 28, the giving, as it was**, his eyes, brows and mouth firmer in line; the arm of the being comes out from behind the ball of the eye. One sleeve and the hand are still painted: he holds them up and looks, `sad`; 15.6 to 16.55 the paint leaves them. **16.5 the Marotte lights up in the pupil**; 17.0 `cry`; **17.875 to 18.625 the third hand comes in from the right, open**; 18.625 he looks at it, 19.375 at the Compass, 20.25 at her; 21.025 holds it out, 21.9 lays it into the palm, 22.65 lets go, the palm gives way a little, 22.96 he takes the empty hand away; 23.35 to 24.4 the hand closes; 24.5 she glows; 24.75 to 25.7 the spark; her light is weaker from then on; **25.8 `calm`, he smiles**; 26.57 to 27.67 the eye closes; black from 27.875.

## First and last frame
- **First:** the last picture of s40 (its rings, drawn by its own code: `bake_rings40.py`). If s40 changes its clock for t >= 13 or its rings, run that script again and render s16 again. (Checked on 27 December against the final of s40 of 04:10: no difference.)
- **Last:** plain near-black (8,7,12), as before. s17 begins inside the hole.

## Sound events
0.06 to 1.1 light sets into plaster, a very high ringing gets a body, from the middle outwards | 0 to 2.3 the great turning, slow, no beat | 1.3 to 3.65 the rings lie down: ball 1.3 to 2.2, upper wings from 1.5, long wings from 1.95, lower wings from 2.35 to 3.65, one soft touch for every feather | 3.5 to 4.85 plaster closes, a dry breath | **5.25 to 5.95 the lids part** | 5.95 to 7.375 SILENCE | **7.375 the lids go wide: one tiny click, it has seen him** | 7.65 to 8.45 the fall into the pupil | 8.45 his wooden head clicks up | 9.125 cut | 9.5 to 10.0 the vellum comes down, a cloth sound, stops at 10.0 | 10.25 to 10.375 the light grows | **10.375 it hits: one hard bright note; his bells** | 11.0 to 12.125 wood to dust, sand running, to 12.5 | 11.5 to 12.4 the gold grains, a thin shimmer to the right | **12.5 to 13.375 nothing: the shadow alone** | 13.375 to 13.75 ink, and a small click: gold | **13.875 to 14.0 the shadow opens its eyes: the paper sound of his faces** | 14.625 to 15.35 the sheet drops, a sail falling | 15.6 to 16.55 the paint runs from his sleeve, fine sand | **16.5 her one small bell** | 17.4 one tear | 17.875 to 18.625 the arm | 21.025 one breath | **22.3 the Compass touches the palm** | 22.65 his fingers let go, the palm gives way | 23.35 to 24.4 the great hand closes | 23.75 a small click, the Compass is shut | **24.5 she glows, her bell fuller** | 24.75 to 25.7 the spark flies, 25.7 it is in his hand | 26.57 to 27.67 the lids close | 27.875 nothing.
**18.6 to 21.0: he decides. Do not fill it.**

## How it is built
- `scene.py`: `first` (0 to CUT), `inside` (the pupil), `second` (CUT to HOME), then `close` and everything it calls: version 2 on its own clock o. `act.py`: his poses in the old clock; SHADE is the pose of the shadow.
- `rings.py`: all numbers of the rings, pure numpy: `hopf` (circles of the 3-sphere, stereographic, turned in the fourth dimension, held in a ball of radius R0), `far` (depth of every point: thickness and tone), `assign` (which ring is which line of which feather), `lay`, `lid`, `clock` (new second to the old plaster clock T of `tl.py`), `cam` (with the fall into the pupil). It sets `tl.V3`: the lower pair of wings is the upper pair in a mirror.
- `render_rings.py` (Blender, 1 to 3 s a frame at draft): reads the first part of `render3d.py` (plaster, lights, the being) and adds the rings. -> `out/frames3d/s16/v5/`, number = inner second x 24 (0 to 232). `v4/` is round 1.
- `front`: the edge that runs outwards when light sets into plaster: a mask for both pictures, so two nets never lie over each other.
- `render_fool.py mirror` -> `v5p/` (0 looks about, 1 looks up: in the pupil, and 1 also as his reflection). `render_fool.py open` makes `v4s/` (0 to 2 poses, 12 the Compass alone; only the piece BOX of the screen). `v4o/` (the parts in a circle) is not shown any more. Rig: `rig/`, a copy of `scenes/s37/rig`.
- The shadow (`field`, `shade`) is a distance field: the true outline of the carved man, brought over the drawn man's outline, then exchanged grain by grain with one noise map. At `pal` 1 only the dark breath outside the outline is left.
- `goldgrains`: the grains of the Compass at the belt, sorted by height, fly to the same height of the Compass in the fist.
- `PL` is the engraver: the line swells from nothing to nearly black, every second line begins only in the half-shade, a grey half-tone lies under it. Chips and scrapes (`chip`) are switched off.
- `second` draws the plaster into a layer and moves the lens over it (`lens3`), so the vellum and the drawing stay sharp.
- `great_hand`: the hand is frame `arm/00000`, it slides in; its old elbow is cut off in `big`. **`sleeve`: from the wrist on a new arm** (`render_sleeve.py` -> `out/frames3d/s16/slv/`, 0 to 18: the hand comes in while the root stays; 18 at rest; about a minute for all): thinner and thinner, grooved like the wings, it goes behind the ball of the eye. The ball is cut out in the shader (`ec`, `lim`), with a dark breath at its edge. `swg` is not shown any more.
- His drawn face: `assets/cut/s16/firm/`, made by `firm_face.py` from the outline set: the same strokes, thicker, darker, without pin holes.
- When he reaches out (`ca` > 60) the leg of the Compass runs behind forearm and fist (`ink`: `over`).
- Close shot and giving: the old frames `hi`, `li2`, `arm`, `fing3` in `out/frames3d/s16/`. s18 uses `hi/03055.png`: keep it.
- `assets/cut/s16/island_fold.png`, `solid.py`: no longer used by the picture (`render3d.py` still imports solid.py).

## Learned the hard way
- **Four clocks:** scene second t, `early(t)` of the first half, version 2 o, plaster T (`tl.W_`, 100 plus seconds in the close shot).
- His parts opening round him in a circle (rounds 0 and 1) were read as "the eye takes him apart" and had no consequence: thrown out, as the order allows. The time went to the empty look and to the shadow.
- Turning one distance field into another cuts arms to stumps. Grain by grain works, and it is what the wood does too.
- Chips and scratches drawn over the plaster looked like dirt.
- All feathers at once is an unravelling; pair after pair is petals.
- A drawn cone of light burns the sheet and the wing out: only the core of the lens may be white.
- The shadow of the drawn figure behind the carved one is seen as wrong at once. It must be his own.
- A cream drawing on cream vellum disappears: the ground round him must be darker than he is.
- When the Compass is folded its arc must go (`leg_a`), else it stands alone in the air. The hand folds it first, then turns the single rod.
- The Compass must not cross his face. He holds it by one leg and lays it flat. He is never mirrored.
- The being's hand is seen in action only once, and its arm is not drawn before.

## Weak points
- The being's arm has no elbow: it bends like a neck and goes behind the ball.
- He stands on nothing in the giving, his lower legs are below the picture (as in version 2).
- While the shadow changes its shape (11.5 to 12.1) both outlines are there in grains. It is behind the dust, but whoever looks only at the shadow sees two arms for a moment.
- The body of the drawing carries the blots of its scan; it is not hatched.
- 7.375 to 9.125 he has only two poses in the pupil.
- What the being wants the Compass for is not told. That the spark is HER light rests on its colour, her smile before, and that she is dimmer after it.
- The rings of the angels are only two thin circles and a scale round the pupil.
- `tools/acting.py` says FAIL (11 faces instead of 10): the shut and half-open eyes of the shadow are short on purpose (the drawing wakes up). It does not see the carved Fool.
