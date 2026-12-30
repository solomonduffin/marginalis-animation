# s22 July, the hay. 7.25 s, 174 frames (version 4: the woman and all that follows half a second earlier, the tail shorter)

Second of the four calm pictures. The July page of the Spinola Hours: a meadow is mown, hay goes on a cart, a woman brings a jug, the fat man in red drinks, a hare runs between his legs. Work that never stops.

## What happens (scene seconds)
Everybody works from the first to the last picture. One thing leads at a time, and from 3.5 to 7.0 it all happens at the same place, on the man in red:
- **0 to 3.4 the two mowers in turn.** The blade starts through the grass, red at .125, 1.625, 3.125 (this one takes two rows), the second man at .75, 2.25, 3.75, 5.25, 6.75; three poses each. Every stroke takes a row of standing grass and lays it down as a pale swath.
- **0.625 to 2.75 the woman** comes out from behind the hay (basket on her head, a pale stoneware jug in her hand), walks behind the boy down into the meadow and grows, stops an arm's length from red. **2.875 to 4.0 she lifts the jug** high while he makes his last stroke; from 4.125 she holds it out to him.
- **3.5 red stands up**, hat towards her. **3.75 to 4.375 he wipes his brow** with the sleeve (on the brow 3.875 to 4.25, the hat is pushed up). The other mows on.
- **4.375 to 4.625 both hold the jug** (contact 4.5 and 4.625). 4.75 he has it before his breast, **4.875 to 6.125 he drinks**, head back, jug tipped up, and lets nothing disturb him (Solomon likes the drinking).
- **5.0 the hare.** The grass shakes from the second man's blade to the left (4.5 to 4.95); two ears and a head come up between the men (5.0 to 5.375), the butterflies get up, it leaps (5.5), runs across the mown swath and **between red's legs** (5.75 to 6.0: before the rear leg, behind the front leg).
- **He drinks on while it runs through under him**; 6.25 the jug sinks to his belly. **The woman only turns her head after the hare**: to the right 5.625 to 6.0, to the left 6.375 to 6.625, one hand on the basket, the other hanging, mouth shut. Nothing is spilled. (Splash, thrown-up arm and round mouth of version 3 are out: Solomon wants no exaggerated reactions.)
- The hare goes under the horses' noses (6.125 to 6.5) and out at the left (6.875). The grey throws up its head (5.875 to 6.75), the bay lifts its nose.
- **6.625 to 6.875 he gives the jug back** (contact 6.75 and 6.875), 7.0 bends down to his scythe: the cut falls into this. 6.75 the second man's blade goes through the grass.
- All the time: boy and cart one forkful every 2.5 s (hay reaches the cart at .75, 3.25, 5.75; the fork comes up with new hay at 2.0, 4.5, 7.0), the raker one pull every 1.25 s, the grey crops, the bay nods. Two butterflies 1.5 to 2.75 and 5.0 to 7.1. The shadow of one cloud goes over the meadow from left to right.
- Camera: almost still, a very small push.

## First and last frame
Hard cuts on both sides, nothing to match. First: red with the blade drawn back, all grass still standing, the woman not there yet. Last: both bays are mown down to pale swaths, the grass between them still stands, the second man is through his stroke, red bends down to his scythe, the woman beside him has the jug again.

## Sound events
- All through: larks, grasshoppers, a light warm wind
- a long hiss of a scythe through grass, 0.3 s each. Red (middle): .125, 1.625, 3.125. Second man (right): .75, 2.25, 3.75, 5.25, 6.75
- hay pulled off the fork and pressed down (far left): .75 to 1.1, 3.25 to 3.6, 5.75 to 6.1; hay rustles up on the fork: 2.1, 4.6, 7.1
- the rake, very soft (right, far): every 1.25 s from .4
- the grey horse crops grass: small tugs about every 0.6 s until 5.7
- 0.75 to 2.75 her steps in grass, soft, one every 0.25 s; a little water in a jug at 3.125 and 4.25
- 3.5 to 3.875 red sets the scythe upright: wood, iron on the ground at 3.875; 3.875 to 4.25 cloth over skin, a breath out
- 4.5 his hand on the stoneware; **5.0 to 6.0 five gulps**, one every 0.25 s; 6.3 he breathes out
- 4.5 to 4.95 a rustle running from right to left; 5.0 it stops, ears up; **5.5 the hare leaps out**, stalks fly; paws land at 5.75, 6.25, 6.75, from the middle to the left edge
- 5.875 to 6.125 the grey throws up its head: snort, harness; 7.0 it is down again
- 6.75 the jug changes hands; 7.0 red bends to the scythe

## Sound now
`audio/cues/s22.json`, 33 cues, for version 4 (the table of version 3: `out/versions/s22_v4_before/cues_s22.json`). Temporary, heard by nobody.
- Warm wind, one lark, grasshoppers all through.
- Lute: **0.375 the last G of the tune of home that began at 5.125 of s21**, then B 1.375, A 2.375, B 2.875, high D 3.375 (the jug is up), D 3.875, home on G 4.875 (he drinks). No string for the hare. 6.75 G and D (the jug goes back), rings 1.45 s into s23.
- Every scythe stroke of the list above; hay on the cart .75, 3.25, 5.75; her steps 0.75 to 2.75; water in the jug 3.125; scythe upright 3.875, a breath out 3.95; hand on the jug 4.5, rustle 4.5 to 5.0, five gulps 5.0 to 6.0, a breath out 6.3; hare 5.5, paws 5.75, 6.25, 6.75; the grey snorts 6.16; jug 6.75; scythe 7.1.
- Left out: rake, hay on the fork, cropping, iron ring, harness (small bells belong to the Marotte). Snort, breath and scythes are synthetic.

## How it is built
- `scene.py` (all times except the strokes), `grass22.py` (RS and BS: the moments of the strokes; standing, falling and lying grass, wind, the shaking where the hare is, splash), `warp22.py` (bends an arm, a neck or a body smoothly as one piece). Nothing else is loaded in a render.
- Work is a cycle: `cyc()` makes a mower's round of 1.5 s, `CK` the forkful of 2.5 s, `raker()` 1.25 s. Nobody shares a round.
- **Red's free arm:** at the scythe one piece bent by `warp22` (`red/armRw5`). Else two pieces, `red/foreR5` first and `red/armR5` over it: the puffed upper sleeve ends over the forearm, as painted, and melts into the body at the shoulder (no contour, no pale slit: `red/torso5`). Poses in `red()`, table q; the elbow stays outside (last argument of `arm()`).
- **The jug** (`woman/jug5`, drawn in `bake_r5.py`): `jugm(mouth, turn)`. `wjug()` is the place of its mouth when she holds it out; there both hands meet, so it does not jump when it changes hands. `jugpos()` is its way while he has it. HJ, HD, HL: where his hand lies on it.
- The woman: `wmat()` places and scales her; DR is how far she comes down into the meadow.
- **The hare:** the painted hare of `florilegium_f7_snail_dog_hare` (Cleveland, CC0), taken apart and bent by `pose()` in `bake_hare.py`; `bake_r5.py` has the six drawings in use (`hare5/`) with its own fine fur. Its way pose by pose: HK; its three depths: `hare(S,p,where)`. `HX` in `grass22.py` is the place where it comes out. Red's front leg is a layer of its own (`red/legF`).
- The second man and his grass stand 100 px nearer to the middle than painted (SX in `grass22.py`), so that his blade and swath are in the frame. The uncut grass between the men ends earlier for this (`grass/q0..3`). `right/stub5`, `right/thumb5`: the handle goes through his far fist.
- Standing grass: his own painted edge, set down again nearer to us in rows (`bake_v3.py` -> `assets/cut/s22/grass/r0..3, b0..5, m0..3`), each row in three pieces. A piece vanishes in the pose in which the blade passes, blades drawn by `grass22.py` tip over there and stay as a swath. The rows between the men are never cut: they show how high it stood. RB and BB must be the same in `grass22.py` and `bake_v3.py`.
- **Order of the layers: the scythe always lies BEFORE the grass that still stands** (it cuts the nearest row first), only a few falling blades cross it. `redlegs` (behind the rows), then the hare, then `red`. Each mower's grass comes in three parts: `front(..., 'lying' | 'up' | 'over')`.
- Bakes of version 3 in order: `bake_v3.py`, `bake_hare.py`, `bake_r4.py`, `bake_r5.py` (2 to 10 seconds each, no graphics card; `SC=folder` gives check sheets of r5). Corners: `parts3v.json`, `parts4.json`, `parts5.json`. `bake_hare4.py` and `hare4/` are no longer used.
- The canvas is a crop of the scan `research/raw/landscapes/spinola_jul_mowing.jpg`: 3144 x 1633 from (1202, 3918), saved as `assets/plates/s22/P.png` (no script makes it). All coordinates are in this crop; KS .690 brings it to the screen.
- Live picture files: `assets/plates/s22/land3.png`, from `land2.png` (the empty meadow, widened, with added sky) and the parts in `assets/cut/s22`.
- First bakes, in order: `tools_mask.py`, `plate.py`, `cut1.py`, `land.py`, `parts.py`, `parts2.py`, `parts3.py`. The first three need the cut server (`tools/cutserver.py`). Trap: `plate.py` needs the masks of `cut1.py` and `cut1.py` needs the `P_ns2.png` of `plate.py`; from nothing, run plate (it stops half way), cut1, plate.
- `bake_turn.py`: `woman/body6_l`, `body6_r` = her body with the painted face turned a little to the left or right edge (features moved round the head, outline unchanged). `woman/oh5` and `drops()` in `grass22.py` are no longer used.
- `cpu.py`: stills without the graphics card, `python scenes/s22/cpu.py out.jpg 0,1.25 --w 1920 --cols 2 [--crop x0,y0,x1,y1]`.

## Learned the hard way
- Keep the painted heads and only tilt them (10 degrees at most). Heads from other pages, mirrored or squeezed ones, looked wrong every time.
- **A drink is only understood when somebody drinks.** The brown leather flask was read as a sack or a ham, and the woman far away was not understood. A pale jug, near, that goes from hand to mouth, needs no explanation.
- Two events at the same time in two places: the eye gets one. Now the hare runs between the legs of the man everybody looks at.
- Arms with a pin at the elbow broke while the forearm lay over the upper arm. Upper sleeve on top, elbow outside.
- A new brushwork for the hare (`hare4`, broad strokes, bright eye) looked like a sticker; its own fur is better.
- skia here does not multiply colours by the opacity: multiply before shrinking, or thin strokes glow (UNPRE in `bake_r5.py`).
- The second mower's far hand must stay at its painted place on the pole; the scythe turns about that hand.
- Taken out because it was too much: bread, a man sitting down, the horse's tail.
- The grass that falls must be paint: drawn blades alone looked thin, a second copy of his own painted edge does not.
- The hare must not touch the grey's muzzle (looks bitten): the grey is up before it comes (TOSS). The grey must be down again when red's scythe is drawn back (BENT + .25), or it goes through its muzzle.
- The grey's neck gets shorter when it goes up (k in `horses`), else he is a giraffe.
- The rake is shortened to .62, so that it stays clear of the scythe.
- A picture box of `grass22.paint` that is too narrow cuts the swath off in a straight vertical line.
- The hare may not hold a pose in the run, and no drawing may stand upright: it stutters.
- `tools/acting.py` finds nothing to measure here.

## Weak points
- At full size, since version 3: a square edge at red's right shoulder while he holds the jug at his belly (6.375, 6.5), and a pale scrap of cloth at the right rim of the woman's basket.
- Red mows only three strokes; from 3.5 he is busy with the drink and bends to his scythe at the cut.
- She raises the jug while he is still in his last stroke: two movements side by side for half a second. The second man mows without a stop.
- The men stay on their spot; their feet do not step. When red stands he still looks half kneeling. His eyes are under the hat: he acts with arm, hat and body.
- The woman is painted from the front while she goes sideways, and she is a little softer than the men (his smallest figure, now 1.3 times as large).
- The second man does not notice the hare.
- The hare's run is five drawings, seen three times.
