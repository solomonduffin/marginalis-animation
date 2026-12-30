# s16 THE GEOMETER: 40.0 s, 960 frames (version 4, 29 December)

**Two halves, one offset.** 0 to 15.4 is new (second round, 29 December, night): the void and the way into the being (below). **From 15.4 on the scene is version 3, moved by exactly 11.5 s** (`SHIFT`, done once, in `draw()`): the eye, the giving. Every constant in scene.py and act.py is still a second of version 3; so are all times under "What happens in version 3" and "Clocks" below: **add 11.5 to get the scene second of today.** Lids part 15.5 to 16.2, it looks at us to 17.625, he is in the pupil 17.625, cut close 19.375, light hits 20.625, shadow alone 22.65 to 23.625, its eyes open 24.125, Marotte 26.75 to 27.25, hand 27.75 to 28.5, close view of his face 29.25 to 31.75, Compass in the palm 33.4, spark goes in 38.2 to 38.45, black from 39.875.

## The void (scene seconds of today; no Fool)
The idea: **the same 246 threads run through everything.** Rings, then the circles of the first wave, then the engraved lines of every form, then rings again, then wings.
- **0 to 1.1** the 1200 rings of light of s40 set into plaster (`first`, `v3r`), but the plaster rings under them are new: the ring torus stands wide open from the first picture (`OP0`), seen nearly along its axis (`TURN`, `_open`).
- **1.1 to 1.95 we come right onto the axis** (`hopf_open`, `OA`, `OS`: every shell is wide, one round the other). The hole is about 28 % of the picture height at the beginning and 44 % at 1.95. **No small dark hole with threads running into it at any moment: it was read as an anus.** The other axis of the torus, where the hole is small, is never shown. A thread is at most 1.75 units thick on the screen, however near it is.
- **2.0 to 3.3 the threads lie down one by one** as flat circles, the innermost first, and the circles close the empty middle: the first wave.
- **3.3 to 5.5 the waves of version 1** (`waves`, shader): one source, two, three; the crossings are a field of dots.
- **5.05 to 5.95 the relief** rises in place, full frame, out of the dots. 5.8 to 6.4 the plane tips away and is a disc; **6.4 to 7.3 the middle opens: disc, hole, funnel, saddle.**
- **7.4 to 8.45 the saddle opens into the spiral**, which climbs and turns evenly (about 180 degrees a second) all the time.
- **8.45 to 9.5 the plaster draws back into the threads** (`glass`), every fourth stays; as threads the spiral swings over into Enneper (a skin would cut through itself); the inner two thirds of them are away from 8.97 to 9.1, so that no small hole closes there; and the plaster runs in again. Enneper is held, turning, to 9.9.
- **9.9 to 11.2 Enneper becomes the knot, ring for ring**, so near that it is a landscape of lines. 10.85 to 11.35 black and white lines, the lens goes on in.
- **11.1 to 11.75** the dark skin turns to glass (`see`), the far lines shine through. **11.4 to 13.1 THE CLIMAX: the net opens slowly over the whole frame** (`SLOW`, `GROW`).
- **12.5 to 13.88 every thread flies to its place in the being** (`lines`, `folded`), eye first, all wings together; the lens draws back only while they land. There is no ring torus and no being with few wings any more: the wings have their own clock (`WK`, `wings`). **13.97 to 15.1** plaster runs in (`R.FILL`). 15.4: over to `v5`.

### How the void is built
- `void.py`: all numbers, pure numpy, in scene seconds. `POSE` tilt, turn, size, place; `FULL` and `CUT3` how much plaster lies between the lines (all of them / every third gap: the engraver's grooves). `render_void.py` (Blender): `at 9.6,10.1` stills into `v6at/`, `run a b` into `v6/` (number = scene second x 24). 3 to 6 s a picture. `void_sketch.py scan`: quick look at the forms from many sides on the processor.
- `v6/` skips pictures that exist: move old ones away before you render changed numbers (`v6_old1/` to `v6_old3/`: earlier tries, not used). From 13.6 the plaster of the being comes from render_rings.py (`being`), with the wing clock of void.py. `run a b` does not make b. scene.py needs 0 to 86 and 122 to 369.
### Learned
- **The knot (Boy's surface) seen whole, or two of its lobes with the cleft between, looks like a body; so do Kuen from behind and an Enneper arch that stands upright.** Only one lobe may fill the frame; `POSE` keeps it there.
- The disc has less damping than in version 1, so that the relief is as strong at the edge of the frame as in the middle.
- 246 threads side by side are still a skin to the eye: to see through a form, let every fourth stay.
- In `dive` the depth must stay true (`soft`): squashed depth looks right to the lens but puts everything in its own shadow.
- The dark skin may not go line by line (over in two pictures: a flash), nor with an edge that moves over the frame (a wipe, and the loosening lines sink into it). It must become transparent everywhere, and stand a little behind the lines.
- Turning a form round its own axis moves its lines along themselves: on the landscape that is standing still. Only the lens moves it.
- Neighbouring threads must begin at neighbouring points (`al`), else the opening net is a tangle.
- The sketches and the first code: `out/versions/s16_v4_before/`.

### Measured
The final of 29 December, 20:38 (draft settings).
- flash.py: 2.5 flashes a second at worst, at 7.8 s (the saddle turning), red 1.0; under the limit of 3. The slow climax alone: 1.5.
- chaos.py 0 to 15.5: half of the poses change more than 54 % of the picture. LOOK: no rest in 15.5 s (on purpose), 4 light-dark changes at 2.8 s (the circles lying down).
- Mean light: 1.9 to 3.4 s at most 83, climax 11.3 to 13.2 at most 115; the pale disc at 6.4 is 137, the brightest picture of the void.
- acting.py says FAIL as in version 3 (two short shadow faces, on purpose).
- From 15.5 on equal to the first round (difference at most 0.41, grain). Cut from s40: difference 7.3, its own last steps are 7.2 to 7.4.
- The cues were only checked by adding up their loudness (steady rise from 2.5 s, loudest at 12.5 to 13.0); nobody has listened to them.
- Weak: the spiral swings into Enneper in about 0.3 s (8.85 to 9.15), at 8.92 it is small and thin; 13.1 to 13.35 is a ball of threads for a quarter of a second; from 13.6 to 14.8 the being is nearly still while the plaster runs in.
- The state of the first round: `out/versions/s16_v4_first/`.

## Clocks of version 3
**Clocks.** `early(t)` in scene.py turns the scene second into the inner clock of `first` and `second` (0 to 15): until 3.25 it runs up to 1.45 times as fast (`RUN`, `SOON`), from there on it is 1.25 s ahead; the waiting eye still passes twice as fast (5.0 to 5.5 s) and the shadow alone still stands (11.375 to 11.875). All constants of the first half in scene.py (CUT, HIT, D0, PALE ...) and in rings.py are in that inner clock. From 13.75 on the scene is version 2 on its own clock o: `old(t)` gives o, `new(o)` the way back. The close view of his face (17.75 to 20.25) has its own list of poses in scene seconds: `act.NB`.

## What happens in version 3 (add 11.5)
- **0 to 7.875, no Fool on the stage.** 0 the last picture of s40 goes on: its 1200 white rings of light. **0.06 to 0.8 the light sets into plaster from the dark middle outwards**: 246 real rings, each through every other one. To 1.65 they turn once through each other. 0.95 to 2.55 they lie down as petals, one pair after the other: the ball, the upper wings, the long ones, the lower ones. 2.55 to 3.05 the shut Geometer, made of rings. 2.45 to 3.6 plaster runs in between them; 3.05 to 3.9 the lens goes in. **4.0 to 4.7 the lids part. To 6.125 it looks at US**: still, white, silent. **6.125 it finds something: the lids go wide, he stands tiny in the pupil**, carved and whole.
- 6.4 to 7.2 we fall into the pupil. He looks about him; **7.2 he raises his head: he sees what looks at him**, `wonder`.
- **7.875 cut, close:** he stands before the great eye, alone; the same small man is his reflection in it. 8.25 to 8.75 a sheet of vellum comes down behind him. 9.0 the eye grows bright. **9.125 the light hits: his own shadow stands on the vellum, sharp and black**; he starts back, `shock`. 9.75 to 10.875 the wood goes to dust, grain by grain, from the side of the light; behind the dust (10.05 to 10.95) the shadow takes the drawn man's shape, also in grains; the gold grains of the Compass at his belt fly into its fist. 10.15 to 11.15 the lens goes a little nearer. **11.15 to 12.125 the shadow alone, still, one full second.** 12.125 to 12.5 it pales to ink, its Compass turns to gold; **its eyes are shut. 12.625 it opens them** (one pose half open, 12.75 wide and white). 13.375 to 14.1 the sheet drops away and the lens goes back.
- **13.75 to the end, the giving.** One sleeve and the hand are still painted: he holds them up and looks, `sad`; 14.35 to 15.3 the paint leaves them. **15.25 the Marotte lights up in the pupil**; 15.75 `cry`; **16.25 to 17.0 the third hand comes in from the right, open**; 17.0 he looks at it, `sad`.
- **17.75 to 20.25 CLOSE TO HIM.** His drawn face large, three quarters to us, the golden Compass in his fist, the eye with the Marotte soft behind it at the upper right, its light on him from the right. Three held poses: **17.75 he looks at the Compass; 18.5 up at her; 19.25 his face lets go**: the brows sink, the mouth is quiet, the lids come down a little, he goes on looking at her, one second.
- 20.25 back to the wide picture, the same face, he stands still; 20.625 holds the Compass out, 21.5 lays it into the palm, 22.25 lets go, the palm gives way a little, 22.55 he takes the empty hand away; 22.95 to 24.0 the hand closes; 24.1 she glows; 24.35 to 25.3 the spark; her light is weaker from then on. **25.4 he looks at what he has got in his palm and smiles (`calm`); 26.3 to 26.7 the hand goes up and over and lies down on his breast; 26.7 to 26.95 the spark goes in there; the seam of the drawn jacket lights up once from behind**, under his hand, brightest 26.95 to 27.4, then a last ember. 27.2 to 28.3 the eye closes; black from 28.375.

## First and last frame (of the scene)
- **First:** the last picture of s40 (its rings, drawn by its own code: `bake_rings40.py`). If s40 changes its clock for t >= 13 or its rings, run that script again and render s16 again.
- **Last:** plain near-black (8,7,12), as before. s17 begins inside the hole.
- **For s18:** the spark goes in at the pixel (330,330) of his torso, the middle of the open seam of `scenes/s18/bake_seam.py` (AT). If s18 moves the seam, change `SEAM` in scene.py.

## Sound events (seconds of version 3, add 11.5; the first four lines are replaced by the void)
0.06 to 0.8 light sets into plaster, a very high ringing gets a body, from the middle outwards | 0 to 1.65 the great turning, no beat | 0.95 to 2.55 the rings lie down: ball 0.95 to 1.55, upper wings from 1.1, long wings from 1.4, lower wings from 1.7 to 2.55, one soft touch for every feather | 2.45 to 3.6 plaster closes, a dry breath | **4.0 to 4.7 the lids part** | 4.7 to 6.125 SILENCE | **6.125 the lids go wide: one tiny click, it has seen him** | 6.4 to 7.2 the fall into the pupil | 7.2 his wooden head clicks up | 7.875 cut | 8.25 to 8.75 the vellum comes down, a cloth sound, stops at 8.75 | 9.0 to 9.125 the light grows | **9.125 it hits: one hard bright note; his bells** | 9.75 to 10.875 wood to dust, sand running, to 11.25 | 10.25 to 11.15 the gold grains, a thin shimmer to the right | **11.25 to 12.125 nothing: the shadow alone** | 12.125 to 12.5 ink, and a small click: gold | **12.625 to 12.75 the shadow opens its eyes: the paper sound of his faces** | 13.375 to 14.1 the sheet drops, a sail falling | 14.35 to 15.3 the paint runs from his sleeve, fine sand | **15.25 her one small bell** | 16.125 one tear | 16.25 to 17.0 the arm | **17.75 cut, close to his face: everything goes quiet** | 18.5 his head goes up, one small bell of his cap | **19.25 his face lets go: one breath out** | 20.25 cut back | 20.625 he holds it out, one soft sleeve | **21.9 the Compass touches the palm** | 22.25 his fingers let go, the palm gives way | 22.95 to 24.0 the great hand closes | 23.35 a small click, the Compass is shut | **24.1 she glows, her bell fuller** | 24.35 to 25.3 the spark flies, 25.3 it is in his hand | 26.3 to 26.7 sleeve, 26.7 the hand on the breast, soft | **26.7 to 26.95 the spark goes in: warm, low, once** | 27.2 to 28.3 the lids close | 28.375 nothing.
**17.0 to 20.6: he decides. Do not fill it.**

**What plays now, version 4** (temporary): everything from the feathers on is moved by 11.5; the low G lies from -0.5 to 26.6. For the void, simple, from the sounds of version 1: 0.55 a low breath, the torus opens | 2.05 small high touches, the threads lie down | 3.05 `waves`, a tone for each source 3.3, 3.85, 4.6 | 4.55 `points` | 5.05 `surfaces` carries all the forms, loudest at 13.0 | short swells that end when a form is there: 7.32, 8.45, 9.3 | **9.9 to 13.0 one long rise, the loudest moment is the open net** | 13.1 to 13.76 the threads land, 13.4 a low G: the being stands there | 13.0 the bed of awe until 16.2.
**What played in version 3** (`audio/cues/s16.json`, 29 December, made for that picture; the table before it is in `out/versions/cues_before_v3c/`). 25 hits, one ambience, one bed, three silences with nothing in them and one with almost nothing.
- **Under it:** a very low G from 0.5 s before the cut to 15.1; the bed (`presence`, awe) 0 to 4.7 and softer 6.4 to 11.25; from 15.7 only a thin D, the note of her bell; 24.1 to 28.0 the warm chord on G.
- **Silent:** 4.7 to 6.1, 11.25 to 12.1, from 28.375. **17.1 to 20.6 only the thin D, about -47 dB:** also in the close view of his face no cap bell and no breath (the events at 18.5 and 19.25 above are left silent on purpose).
- **Hits:** -0.2 to 1.9 the high ringing goes dull | 0.95 to 2.55 thirteen soft touches, the feathers | 4.46 the circle locks, the eye | 6.125 one tiny click | 6.4 the fall | 7.2 his head | 8.25 vellum | **9.125 the light, one bright G** | 9.75 to 11.2 dust | 12.3 gold | 12.6 the shadow's eyes | 13.375 the sheet | 14.35 the sleeve | **15.58 her bell** | 16.125 tear | 16.3 the hand comes | 20.65 sleeve | **21.9 the Compass in the palm** | 22.25 he lets go | 22.95 the hand closes | 23.33 the Compass shut | **24.12 her bell, fuller** | 25.3 the spark in his hand | **26.72 the spark goes into his breast, a low warm D, once** | 28.17 the lids meet.
- **Seen on the finished picture, different from the list above:** at 15.25 the pupil is still empty; the Marotte can be seen from 15.5 and is full at 15.75, so her bell is at 15.58. The lids meet at 28.17, not at 28.3.
- **Silent, though in the list above:** the great turning, the plaster closing, his cap bells at 9.125, the gold grains, his sleeve at 26.3.
- **Cuts:** the G and the high ringing begin before the cut from s40, so its last sound should ring to 11.25 or a little over. The `mute` at 28.375 keeps the first 0.3 s of the wind of s17 out of the black; s17 comes up at its own 0.0.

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
- **`near` (the close view):** plaster, eye and Marotte in one layer, enlarged a little and made soft (`NSOFT`, 7 px), then he, drawn by the same `ink` with the camera at `NZ`, `NC`, then the light of the eye over him (`NLIT`). The being's hand is left out there. Faces: `near_face.py` makes the eyes with whites (`eyes_ndown`, `eyes_nup`) and the face that lets go (`eyes_soft`, `brows_let`) in `assets/cut/s16/firm/`.
- **The spark:** `gift` (flight, palm, way into the breast), `heart` (how bright), `seamlight` (the light, drawn between jacket and forearm in `ink`). `act.ikp` lays the palm on a place of the torso. Its forearm turns a full turn less (-360), so that the hand goes UP and over: the short way led the glowing hand down past his lap.
- The tear runs in scene seconds (`tears(S,ts,M)`), everything else of the giving in o.
- The lids: `tl.LID0`, `LID1` (28.4, 29.5 in o).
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
- While the shadow changes its shape (10.25 to 10.85) both outlines are there in grains. It is behind the dust, but whoever looks only at the shadow sees two arms for a moment.
- The body of the drawing carries the blots of its scan; it is not hatched.
- 6.125 to 7.875 he has only two poses in the pupil.
- What the being wants the Compass for is not told. That the spark is HER light rests on its colour, her smile before, and that she is dimmer after it.
- The rings of the angels are only two thin circles and a scale round the pupil.
- `tools/acting.py` says FAIL only because of the two short faces of the shadow (shut 0.5 s, half open 0.125 s): on purpose, the drawing wakes up. It does not see the carved Fool.
- Between 16.0 and 16.25 the old clock runs five times as fast (the shorter wait): the hand comes in while his tear is still running.
- His open hand on the breast is the small shared one (a mitten with drawn fingers).
