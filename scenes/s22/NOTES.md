# s22 July, the hay. 8.5 s, 204 frames

Second of the four calm pictures. The July page of the Spinola Hours: a meadow is mown, hay goes on a cart, a woman brings a drink, a hare runs out of the last grass. Work that never stops.

## What happens (scene seconds)
Everybody works from the first to the last picture. One thing leads at a time:
- **0 to 3.4 the two mowers in turn.** The blade starts through the grass, red at .125, 1.625, 3.125, 7.5, the second man at .75, 2.25, 3.75, 5.25, 6.75, 8.25; three poses each. Every stroke takes a row of standing grass and lays it down as a pale swath.
- **1.125 to 3.375 the woman** comes out from behind the hay (basket on her head, flask in her hand), walks out of the background into the meadow and gets larger, stops at 3.375, lifts the flask 3.5 to 4.0, beckons with it from 4.375.
- **4.125 to 6.0 red alone** straightens up, hat towards her (4.25), wipes his brow with the forearm (on the brow 4.75 to 5.125, the hat is pushed up), **lifts his hand to her (5.25 to 5.75)**. The other mows on.
- **5.375 to 8.5 she lowers the flask and comes on towards him** (steps from 5.75 to the cut).
- **5.5 to 7.5 the hare.** The grass shakes from the second man's blade to the left (5.0 to 5.45); two ears and a head come up out of the uncut grass between the men and look back at the blade (5.5 to 5.75), the butterflies get up (5.5 and 5.625), stalks fly, it leaps (5.875), runs past red's foot (6.25; he starts back 6.125 to 6.375, his hat goes from right to left after it until 7.0), under the noses of the horses (6.625 to 7.0) and is out at the left at 7.5. The grey throws up its head (6.5 to 7.25), the bay lifts its nose.
- 7.0 to 7.25 red bends down, 7.5 he mows again. 8.25 the second man's blade goes into the grass: the cut falls in this stroke.
- All the time: boy and cart one forkful every 2.5 s (hay reaches the cart at .75, 3.25, 5.75, 8.25; the fork comes up with new hay at 2.0, 4.5, 7.0), the raker one pull every 1.25 s, the grey crops, the bay nods. Two butterflies 2.0 to 3.25 and 5.5 to 7.1. The shadow of one cloud goes over the meadow from left to right.
- Camera: almost still, a very small push.

## First and last frame
Hard cuts on both sides, nothing to match. First: red with the blade drawn back, all grass still standing, the woman not there yet. Last: both bays are mown down to pale swaths, the grass between them still stands, the second man in his stroke, red drawn back for the next one, the woman walking towards him with the flask in her hand.

## Sound events
- All through: larks, grasshoppers, a light warm wind
- a long hiss of a scythe through grass, 0.3 s each. Red (middle): .125, 1.625, 3.125, 7.5. Second man (right): .75, 2.25, 3.75, 5.25, 6.75, 8.25 (cut off by the end)
- hay pulled off the fork and pressed down (far left): .75 to 1.1, 3.25 to 3.6, 5.75 to 6.1, 8.25; hay rustles up on the fork: 2.1, 4.6, 7.1
- the rake, very soft (right, far): every 1.25 s from .4
- the grey horse crops grass: small tugs about every 0.6 s until 6.4
- 1.25 to 3.375 and 5.75 to 8.5 her steps in grass, soft, one every 0.25 s; a little water in leather at 3.875, 4.5 and 5.625
- 4.125 to 4.375 red sets the scythe upright: wood, iron on the ground at 4.375; 4.75 to 5.125 cloth over skin, a breath out; 5.25 a short friendly "hey" would fit, not needed
- 5.0 to 5.45 a rustle running from right to left; 5.5 it stops, ears up; **5.875 the hare leaps out**, stalks fly; paws land at 6.125, 6.625, 7.125, from the right to the left edge
- 6.125 red starts back: a grunt, iron ring on the scythe
- 6.5 to 6.75 the grey throws up its head: snort, harness; 7.4 it is down again
- 7.0 to 7.25 red bends, picks up the scythe

## Sound now
The table `audio/cues/s22.json` still has the times of version 2 (scythes together at 1.0 and 2.25, the flask at 3.5, quiet from 5.5). All of these have moved: see the list above. The lute goes on from s21; its high D fell on the flask, which is up at 4.0 now.

## How it is built
- `scene.py` (all times except the strokes), `grass22.py` (RS and BS: the moments of the strokes; standing, falling and lying grass, wind, the shaking where the hare is), `warp22.py` (bends an arm, a neck or a body smoothly as one piece). Nothing else is loaded in a render.
- Work is a cycle: `cyc()` makes a mower's round of 1.5 s, `CK` the forkful of 2.5 s, `raker()` 1.25 s, the woman's beckoning 1.5 s. Nobody shares a round.
- Standing grass: his own painted edge, set down again nearer to us in rows (`bake_v3.py` -> `assets/cut/s22/grass/r0..3, b0..5, m0..3`), each row in three pieces. A piece vanishes in the pose in which the blade passes, blades drawn by `grass22.py` tip over there and stay as a swath. The rows m are never cut: they show how high it stood. RB and BB must be the same in `grass22.py` and `bake_v3.py`.
- **Order of the layers: the scythe always lies BEFORE the grass that still stands** (it cuts the nearest row first), only a few falling blades cross it. `redlegs` (behind the rows) and `red` (before them) are two functions for this reason. Each mower's grass comes in three parts: `front(..., 'lying' | 'up' | 'over')`.
- The hare: the painted hare of `florilegium_f7_snail_dog_hare` (Cleveland, CC0), taken apart and bent by `pose()` in `bake_hare.py`; `bake_hare4.py` has the six drawings now in use (POSES), makes one clean contour and lays the fur on again in strokes as broad as the page's (`hare4/`). Its way pose by pose: HK in `scene.py`. `HX` in `grass22.py` is the place where it comes out.
- Red's free arm: at rest one piece bent by `warp22`; for the brow and the greeting two pieces (`red/armR`, `red/foreR`, by `arm()`), elbow outside. Poses in `red()`, table q.
- `bake_r4.py` (after `bake_v3.py`): `land3.png` (the grey's painted head and the pale scratches before the gate are gone), `hay/horses4`, `red/legs4` (the rear leg goes on down) with `grass/leg` before it, `grass/n0..3` (softer ends), `red/head4`. Corners: `parts4.json`.
- The bay's head is a layer of its own now, the grass behind the grey's head is filled (`hay/bhead`, `hay/horses3`, by `bake_v3.py`). Corners of the new layers: `parts3v.json`.
- New bakes in order: `bake_v3.py`, `bake_hare.py`, `bake_r4.py`, `bake_hare4.py` (2 to 5 seconds each, no graphics card).
- The canvas is a crop of the scan `research/raw/landscapes/spinola_jul_mowing.jpg`: 3144 x 1633 from (1202, 3918), saved as `assets/plates/s22/P.png` (no script makes it). All coordinates are in this crop; KS .690 brings it to the screen.
- Live picture files: `assets/plates/s22/land3.png`, from `land2.png` (the empty meadow, widened, with added sky) and the parts in `assets/cut/s22` (`parts.json`, red, right, woman, man, boy, hay, raker, fly).
- Bakes, in order: `tools_mask.py` (scythes, fork, rake, and the picture without them), `plate.py` (`P_ns2.png`, empty picture, hay), `cut1.py` (figures), `land.py`, `parts.py`, `parts2.py`, `parts3.py`. The first three need the cut server (`tools/cutserver.py`). Trap: `plate.py` needs the masks of `cut1.py` and `cut1.py` needs the `P_ns2.png` of `plate.py`; from nothing, run plate (it stops half way), cut1, plate.
- Unused parts of a richer version lie in `assets/cut/s22` (other heads, bread, a sitting man).
- `cpu.py`: stills without the graphics card, `python scenes/s22/cpu.py out.jpg 0,1.25 --w 1920 --cols 2 [--crop x0,y0,x1,y1]`.

## Learned the hard way
- Keep the painted heads and only tilt them (10 degrees at most). Heads from other pages, mirrored or squeezed ones, looked wrong every time.
- Cause before effect: the flask is up before the first man reacts. When both came together nobody understood it.
- Arms with a pin at the elbow broke. One-piece limbs that bend (`warp22.py`) hold.
- The second mower's far hand must stay at its painted place on the pole; the scythe turns about that hand. Else a grey stump shows.
- Taken out because it was too much: bread, a man sitting down, the horse's tail (every flick looked like a scratch on the film).
- The grass that falls must be paint: drawn blades alone looked thin, a second copy of his own painted edge does not.
- The hare touched the grey's muzzle at first and looked bitten: keep the gap at 6.5 to 6.75. The grey must be down again at 7.375, or red's scythe goes through its muzzle. In the grass it needs blades in front of its feet (`fringe`).
- The grey's neck gets shorter when it goes up (k in `horses`), else he is a giraffe.
- The rake is shortened to .62, so that it stays clear of the scythe.
- A picture box of `grass22.paint` that is too narrow cuts the swath off in a straight vertical line.
- The flask must not come near red's lifted hand: it looks as if he took it out of the air (STOP keeps them apart).
- The hare may not hold a pose in the run, and no drawing may stand upright: it stutters. It looks best with the grass before it when it comes up.
- `tools/acting.py` finds nothing to measure here.

## Weak points
- The men stay on their spot; they only shift about 4 px into the grass each round, their feet do not step.
- The second mower turns only a little; his blade still runs out of the frame, so half of his cut is outside. He does not notice the hare.
- The woman is painted from the front while she goes sideways; her walk is half a slide. She does not arrive: the cut comes first.
- Red's eyes are under the hat: he answers with hand, hat and body only. When he stands he still looks half kneeling.
- The arm is one pose long bent like a wing on its way up (4.5).
- The hare's run is five drawings, seen three times.
