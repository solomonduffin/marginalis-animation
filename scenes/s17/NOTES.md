# s17 The blank page. 23 s, 552 frames

He comes back out of the hole. The page is empty, he has no colour. He gives up; his jester's stick, the Marotte, finds him. 2D. Times are scene seconds; all moments have names at the top of `scene.py`. Version 4 (after the third critique, "speed up the end"): 23 s instead of 33.25. Fewer waits and beats, the same gestures. Out: her second hop, the small ones ducking and coming up again. The version before: `out/versions/s17_v4_before/`.

## What happens
- 0.0 near black, inside the hole. 0.3 to 1.05 the white heart of the tear burns up, 1.0 we pass the torn edge, by 1.55 the heart is out; low violet flames stay. 2.25 to 2.5 the whole page on the dark table; 3.75 the camera is near him: ink outline, his back to us, left of the tear.
- 4.125 looks over his shoulder into the tear (`sad`), 4.5 to it. 4.625 to 5.125 camera close.
- 5.125 hand up, 5.375 on the crown, 5.625 it is off, he looks at it and holds it over the tear. 6.75 the hand opens; the crown drops. 7.5 the hand sinks, 8.625 a sigh, the light goes almost out.
- **9.375 to 10.375 nothing at all** (one second).
- 10.375 a bell we do not see; the cock on his cap springs up, small `shock`. 11.125 her red head leans in at the left edge. 11.5 he turns to her. 11.875 to 12.5 she hops in, once; the light comes back. 12.75 her foot slips, 13.125 flat on her back. 13.375 he holds out his hand, 13.75 she gets up.
- 14.25 `happy`, arms open. 14.875 she jumps, 15.5 his hand closes round the stick, 15.875 draws her in, **16.125 cheek to cheek**, colour soaks into him from where he holds her, one tear from 17.875. The hug stands alone until 19.125, cheek to cheek until 20.6.
- 19.125 the camera draws back. 19.5 two paws over the edge of the tear, 19.75 the hare with the daisy in its mouth, 20.25 to 20.875 lays it at his knee. 21.0 the others come up: cat, horned worrier, gong monk, dog, cock; he looks at them, 21.5 smiles.

## First and last frame
First: nearly black, after s16 which ends nearly black. Last: s18 goes on from it without a cut to be seen (mean difference 4 of 255). s18 loads `scene.py` live and calls its functions, so **if s17 changes, render s18 again.** The contract, in page units: camera (-190, 100, 0, 1.05); tear at (0, 80), radius 370, glow .25; he sits at x -640, ground y 372, 450 high, in colour, `calm` smile (the small ones have calm faces already, too), left fist round her stick, right hand open on his knee; the Marotte 358 high in his lap; daisy head at (-376, 354); six small ones on the lower edge: hare, cat, worrier, monk, dog, cock (`FOLK` in scene.py).

## Sound events
0.0 deep, almost nothing | 0.3 to 1.05 fire of the tear, muffled, rising | 1.0 torn edge passes | 1.05 to 1.55 roar falls to an ember hum | 4.125, 4.5 dry paper, head, turn | 5.375 fist on crown | 5.625 crown off | 6.75 hand opens | 7.0 crown brushes the edge; it never lands | 7.5 hand on knee | 8.625 one sigh | 9.375 to 10.35 SILENCE | 10.375 BELL, small, from the left, out of the picture; cock creaks up | 11.125 bell, five quick shakes | 11.5 cloth | 11.875 jump, 12.5 land: wood on skin, bell | 12.75 scrape | 13.125 falls flat: wood, jangle | 13.375 sleeve | 13.75 to 14.125 scrabbles up | 14.25 sleeves | 14.875 jump | 15.5 hand closes on wood | 16.125 they touch | to 18.4 colour: a warm chord | 19.5 paws | 20.75 the flower is laid down | 21.0 the others.

## Sound now
Temporary (`audio/cues/s17.json`, 31 lines), moved to the new times on 29 December, not heard and not mixed. The draught breathes from the start and runs 1.4 s into s18. Real silence 9.375 to 10.35, no music before 16.0. Then the warm chord on G and from 16.375 her tune, seven notes; the last note is left out on purpose and comes in s18. Loudest: his hand closing round her, 15.5.

## How it is built
- `scene.py` times (constants at the top), camera, light, page, acting, small ones. `fig17.py` the Fool (three views; ink, colour, and a map of when the colour arrives; `reach()` puts a hand on a point). `poses.py` rest poses, the cock crest.
- **`scene_v1.py` and `world.py` are still live: `scenes/s18/scene_v1.py` loads them.** They read `vellum*.png`, `sdf.png`, `skin.png` and `hole_contour.npy` in `assets/plates/s17/`.
- Page and tear: `kit/tear.py`. Cut-outs: `assets/cut/s17/` (`back_line`, `turn_line`, `emb_*`, `sit_*`, `crest_*`, `others/`), `assets/cut/cast/`. t_tear borrows `sit_line` and `emb_col`.
- Makers, in this order: `build_fool.py`, `build_turn.py`, `build_hug.py` (targets emb sit crest bust back), `build_arms.py` (real arms), `build_peak.py` (hugging arms), `build_down.py` (resting arm in colour), `build_r2.py` (arm back eyes border rags), `build_dome.py`. They change the same rigs in place: after an early one, run the later ones again. Their inputs are in `assets/cut/_inputs/s17/` and `assets/cut/s17/_motley0/`.
- Plates: `border17.png` and `rags.png` (`build_r2.py`; rags from `lost.png`, which `lost_pic.py` renders out of s09), `vellum*.png` (`plate.py`, `tears.py`, `build_dome.py`). `place_folk.py` prints `FOLK`.
- Look without the graphics card: `python scenes/s17/cpu2.py out.jpg 6 22.0:23.5,30.0` (uses `look_fool.py`).

## Learned the hard way
- Never call `page_after()` twice in one picture, also not in a cross-fade: the flames at the left edge flicker on every second frame. Stills do not show it.
- s18 adds up the flame speed of this scene. Keep `ember()` at .25 at the end, or s18 starts with a jump.
- The border of leaves changes at 20.0 (CAMIN), when it is out of view. Change nothing in view.
- Colour: a full red first wash read as blood or a devil. Gold first, then blue; the face blushes.
- A picture that crumbles while we look read as "the world is being lost now". So the rags stand still.
- A daisy rising out of the hole alone was not understood. The hare brings it.
- The back view without arms looked like a vase. Blank skin tiles show as a grid; so there are rags.
- `fig17` does not draw through `Puppet.draw`; the acting check needs the invisible draw in `people()`.
- A dark wedge at the left edge was seen once, in a still at 26.6. Cause never found. After a new render look at the left margin from 23.5 to 28.
- No holy figures among the small monsters. No zigzag that looks like letters.

## Weak points
- 4.5 and 11.5: the turns are swaps between two drawings with one narrow pose between.
- He is half the picture high when he hears her and the left third is empty skin.
- 5.4 to 8.5: his bare ink arms with pin discs look like planks.
- 21 to 23: small ones dark violet on dark violet; the dog is nearly hidden.
- 17.9 to 19.5: the tear drop is large and smooth, like glass.
- 2.25 to 2.5: the whole page stands only a moment.
