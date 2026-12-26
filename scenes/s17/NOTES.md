# s17 The blank page. 33.25 s, 798 frames

He comes back out of the hole. The page is empty, he has no colour. He gives up; his jester's stick, the Marotte, finds him. 2D. Times are scene seconds (film time = + 7:32).

## What happens
- 0.0 near black, inside the hole. 0.3 to 1.05 the white heart of the tear burns up, 1.0 we pass the torn edge, by 1.55 the heart is out; low violet flames stay.
- 3.25 to 3.75 the whole page on the dark table: tear, broken gold circle, frame, bare skin, a few rags of old paint (half a gold face, roofs). He sits left of the tear, an ink outline, back to us, one hand on the torn edge. 5.0 the camera is near him; nothing moves to 6.6.
- 6.625 looks over his shoulder into the tear (`sad`), 7.0 to 7.375 turns to it. 7.5 to 8.25 the camera goes close.
- 8.25 hand up, 8.5 on the crown, 8.75 it is off. 9.1 to 10.5 he looks at it, 10.5 to 11.5 holds it over the tear. 11.5 the hand opens; the crown drops and gets small, gone 13.0.
- 12.625 the hand sinks, 13.0 a sigh, the light goes almost out, the camera draws back. 14.0 to 16.0 nothing at all.
- 16.0 a bell we do not see. 16.125 the cock on his cap springs up, 16.625 small `shock`. 17.0 her red head leans in at the left edge. 17.375 he turns to her.
- 17.875 to 19.125 she hops in twice, the light comes back. 19.25 her foot slips, 19.625 flat on her back. 19.875 he holds out his hand. 20.5 to 20.875 she gets up.
- 21.0 `happy`, arms open. 21.875 she jumps, 22.5 his hand closes round the stick, 23.0 draws her in, 23.25 cheek to cheek.
- 23.35 to 25.5 colour soaks into him from where he holds her. 23.75 to 30.1 `cry` that is a smile: squeeze, breath, squeeze. One tear 25.125 to 27.2.
- 27.25 to 28.125 the camera draws back. 28.125 two paws over the edge of the tear, 28.375 the hare with the daisy in its mouth, 28.875 to 29.375 lays it at his knee. 29.5 to 29.75 cat, horned worrier, gong monk, dog, cock.
- 30.125 he turns and sees (`calm`). 30.5 they duck. 31.0 his open hand goes down beside the flower, 31.125 he smiles, 31.5 they come up again. 31.8 to 32.5 camera back. 32.625 he looks at them all, held to the end.

## First and last frame
First: nearly black, after s16 which ends nearly black. Last: s18 goes on from it without a cut to be seen (mean difference 4 of 255). s18 loads `scene.py` live and calls its functions, so **if s17 changes, render s18 again.** The contract, in page units: camera (-190, 100, 0, 1.05); tear at (0, 80), radius 370, glow .25; he sits at x -640, ground y 372, 450 high, in colour, `calm` smile, left fist round her stick, right hand open on his knee; the Marotte 358 high in his lap; daisy head at (-376, 354); six small ones on the lower edge: hare, cat, worrier, monk, dog, cock (`FOLK` in scene.py).

## Sound events
0.0 deep, almost nothing | 0.3 to 1.05 fire of the tear, muffled, rising | 1.0 torn edge passes: dry breath | 1.05 to 1.55 roar falls to an ember hum | 1.0 to 3.25 air widens | 3.25 to 6.6 only embers | 6.625, 7.0 dry paper, head, turn | 8.25 sleeve | 8.5 fist on crown, tick | 8.75 crown off | 10.5 sleeve | 11.5 hand opens | 11.75 crown brushes the edge (tick); it never lands | 12.0 to 14.0 embers sink | 12.625 hand on knee | 13.0 one sigh | 14.0 to 16.0 SILENCE | 16.0 BELL, small, from the left, out of the picture | 16.125 to 16.5 cock creaks up | 17.0 bell, five quick shakes to 17.5 | 17.375 cloth | 17.875 jump, 18.5 land, 19.125 land: wood on skin, bell | 19.25 scrape | 19.625 falls flat: wood, jangle; bounce 19.75 | 19.875 sleeve | 20.5 to 20.875 scrabbles up | 21.0 sleeves | 21.875 jump | 22.5 hand closes on wood | 23.0 drawn in | 23.25 they touch | 23.35 to 25.5 colour: a warm chord opens | 23.75, 25.75, 26.6 squeeze, breath, squeeze | 25.0, 26.4 thumb strokes | 28.125, 28.25 paws grip | 28.375 hare shuffles | 29.375 flower laid down | 29.5 to 30.125 more paws, held breath | 30.125 head turns, one little bell | 30.5 they duck, tiny gasp | 31.0 sleeve | 31.5 up again | quiet to the end.

## Sound now
Temporary (`audio/cues/s17.json`). The draught of the hole breathes from the start and runs 1.3 s into s18; at 1.0 the ghost of the tear sound of s09. Real silence 14.0 to 15.95, no music before 23.1. Then a warm chord on G and from 23.5 her tune (the string of s07), seven notes; the last note is left out on purpose at 28.1 and comes in s18. Loudest: his hand closing round her, 22.5.

## How it is built
- `scene.py` times (constants at the top), camera, light, page, acting, small ones. `fig17.py` the Fool (three views; ink, colour, and a map of when the colour arrives; `reach()` puts a hand on a point). `poses.py` rest poses, the cock crest.
- **`scene_v1.py` and `world.py` are still live: `scenes/s18/scene_v1.py` loads them.** They read `vellum*.png`, `sdf.png`, `skin.png` and `hole_contour.npy` in `assets/plates/s17/`.
- Page and tear: `kit/tear.py`. Cut-outs: `assets/cut/s17/` (`back_line`, `turn_line`, `emb_*`, `sit_*`, `crest_*`, `others/`), `assets/cut/cast/`. t_tear and t_arm borrow `sit_line` and `emb_col`.
- Makers, in this order: `build_fool.py`, `build_turn.py`, `build_hug.py` (targets emb sit crest bust back), `build_arms.py` (real arms), `build_peak.py` (hugging arms), `build_down.py` (resting arm in colour), `build_r2.py` (arm back eyes border rags), `build_dome.py`. They change the same rigs in place: after an early one, run the later ones again. Their inputs are in `assets/cut/_inputs/s17/` and `assets/cut/s17/_motley0/`.
- Plates: `border17.png` and `rags.png` (`build_r2.py`; rags from `lost.png`, which `lost_pic.py` renders out of s09), `vellum*.png` (`plate.py`, `tears.py`, `build_dome.py`). `place_folk.py` prints `FOLK`.
- Look without the graphics card: `python scenes/s17/cpu2.py out.jpg 6 22.0:23.5,30.0` (uses `look_fool.py`).

## Learned the hard way
- Never call `page_after()` twice in one picture, also not in a cross-fade: the flames at the left edge flicker on every second frame. Stills do not show it.
- s18 adds up the flame speed of this scene. Keep `ember()` at .25 at the end, or s18 starts with a jump.
- The border of leaves changes at 28.125, when it is out of view. Change nothing in view.
- Colour: a full red first wash read as blood or a devil. Gold first, then blue; the face blushes.
- A picture that crumbles while we look read as "the world is being lost now". So the rags stand still.
- A daisy rising out of the hole alone was not understood. The hare brings it.
- The back view without arms looked like a vase. Blank skin tiles show as a grid; so there are rags.
- `fig17` does not draw through `Puppet.draw`; the acting check needs the invisible draw in `people()`.
- A dark wedge at the left edge was seen once, in a still at 26.6. Cause never found. After a new render look at the left margin from 23.5 to 28.
- No holy figures among the small monsters. No zigzag that looks like letters.

## Weak points
- 7.0 and 17.4: the turns are swaps between two drawings with one narrow pose between.
- 14 to 23: he is half the picture high and the left third is empty skin; his face is small when he hears her.
- 8.5 to 13: his bare ink arms with pin discs look like planks.
- 28.4 to 32: small ones dark violet on dark violet; the dog is nearly hidden, the ducking hard to see.
- 25.1 to 27.2: the tear drop is large and smooth, like glass.
- 3.25 to 3.75: the whole page stands only half a second.
