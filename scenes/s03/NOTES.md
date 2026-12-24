# s03 The dark wood (10.5 s)

## Sources (names as in research/sources)
- landscapes/david_forest_left, david_forest_right (Gerard David, about 1510): nearly all trunks, leaves, undergrowth, the far wood, the ground and the path, and the small bird on the grass. The dominant hand.
- landscapes/antwerp_rest_flight_met: the giant tree at the left, the stump, the big plants, the mushrooms.
- landscapes/spinola_woods_baptist: the forked trunk at the right and the swirling bark in the curtain.
- landscapes/bles_john_baptist_cleveland: round trees in the middle distance.
- landscapes/phebus_thicket: the stag.
- s03/harley4751_owl (British Library, Harley MS 4751, bestiary, 1230-40, CC0): the owl. Fetched for this scene.
- drolleries/charles_f112r_fox_ribbon (Hours of Charles the Noble, Cleveland, about 1405, CC0): the red fox. Ribbon and bell taken off, head cut free and turned round; the big eye, nose, contour and shading are ours.
- book/border_vegetable_gold (Hours leaf, Cleveland, about 1530, CC0): the red lantern berries.
- assets/plates/s02/closing.png: the trunk that closes s02, copied to assets/cut/s03/in_trunk.png and given a right edge.
- Shared puppets: the Fool, the Marotte, the snail (Ormesby Psalter, Bodleian Douce 366, CC BY-NC: needs its credit line).
- Drawn by us: the pairs of eyes, the owl's shut lids, grass blades along the hill edges and the fine grass over the meadow (g_blades, g_fringe), bark lines on the stump, the gold rays, the stag's shut lid. Shaders: mist, light, cast shadow.

## How it is made
`bake.py` cuts every piece, grades all books to one dusk palette and makes a second picture of each piece as it looks when lit from the left, the right or through the leaves. `scene.py` paints 18 depths and adds that light according to where the piece stands around the glint. `bake_fox.py` makes the parts of the fox and the berries; `bake_r4.py` puts the fox together in one piece and bends its neck for each pose (p_fox_KIND_ANGLE), draws the grass, lines the stump, models the leaves of the berries (p_lamp2) and paints out a cut-off clump of ivy (t_left2). `fit_in.py` corrects in_trunk.png until the first frame equals the last frame of s02 (in_trunk0.png is the uncorrected one). `posecheck.py out.png n,n,n` draws the Fool's poses on the CPU. `dry.py` runs all frames without a GPU to catch mistakes. Contact and cast shadows are made from the Fool's own outline. The standing foot never slides (`lock`).

## Decisions
- IN is the very trunk that ended s02. It slides on out of frame and more trunks part behind it.
- GRANDMOTHER'S FOOTSTEPS (round 5, 2.25 to 5.0): the camera is near (he is about half the frame high) and pale mist stands behind him. First the cause, then the effect, two poses apart, both ways. 2.25 the owl hoots, he stops dead on one leg. 2.50 the cock looks round. 2.625 HE TURNS ROUND: the whole paper figure turns over on his toe (one pose edge on), from 2.75 he faces left with his hand out, his own eyes screwed up. 3.00 he dares to look: on that pose every eye in the wood is shut (10 poses). 3.875 HE TURNS BACK (one pose edge on), from 4.00 he faces right, relieved. 4.25 every eye is open and on him (6 poses, and they stay open). Only the Marotte sees them. The pose numbers are HOOT, TURN, LOOK, BACK, AWAY at the top of the Fool's part in scene.py; turned(n) says which way he faces.
- The fox creeps right behind him, sleeps when he looks, stares when he does not, and backs away from the light (5.9 to 6.7). Most of the eyes slip away too, so the Marotte has the stage for its two noes.
- Places in EYES, LAMPS and the fox are given as screen points during the trick; at() turns them into stage units.
- The snail from s02 follows him along the path, at its own speed.
- The cock's head looks forward while he creeps and snaps backward at 2.50, one pose before he turns.
- The camera flies the last 2.4 s with real motion blur (20 samples a frame). The stag stands still, blinks once (8.88) and watches us pass.
- The glint opens as painters drew holy light: fine gold rays, one straight, one waved, behind the trunks. They are strongest at 5.08 and fade to a whisper.
- The Marotte says no by really turning its head (mirror image on each pose), not by wobbling.

- Round 4 (23:40 to 00:15): the eyes are drawn with a wobbling pen and streaky paint instead of clean vector shapes; the fox and the berries are muted so that the Fool stays the strongest colour; a bush closes the hole under the stag's chin; the owl appears only from 1.125, because at 1.0 its head sat on the Fool's shoulders.
- Round 5 (00:20 to 00:50), contrast on the Fool alone: `so` in the LIT shader (driven by `lift` in fool()): thin ink round the whole cut-out, blue cloth without the white holes, darks darker, lights in their own warm colour instead of the green of the wood, and a soft shadow of his own on the mist (BACKSH). Full strength until 4.85, a little less than half after the glint. Mist and wood are unchanged.
- Round 5, brass pins: two extra parts on his shoulder joints (pins() in scene.py, picture p_pin.png made by bake_r5.py out of the pin on his own sleeve), about 1.7 times the size of the pin in the shared rig and polished. The shared rig is untouched, so the pins are larger in this scene only.
- In the flight all sub-frames of one picture share one pose (tt in fool()); before, the tassels showed five times.
- IN and OUT measured against the neighbours: first frame against out/handover/s02_last.png, last frame against the first frame of s04 (glint 36 px wide at half height in both, centre (0,-40)).

## Sound cues (seconds from the start of the scene). Changed in round 5 between 2.5 and 5.0 (the eyes now open at 4.25, not 4.0); the rest is as before
- 0.0-0.9 the big trunk slides off (wood, air); 0.3-1.7 trunks part (low creaks); insects and a held low note from 1.0
- creeping steps, soft leaves: 0.5 1.0 1.5 2.0 (seen from about 1.1). The fox pads after him: 1.625 1.875 2.125, lighter
- 2.25 one owl hoot, he gasps and stops dead. 2.50 cock's head clicks round
- 2.625 he turns round on his toe: a quick swish of stiff paper with small bells, down by 2.75. 2.75-3.0 nothing, he holds his breath
- 3.00 everything goes silent, one tiny click of all eyes shutting at once. SILENCE to 3.875 (at most a small false snore of the fox at 3.4)
- 3.875 he turns back: the same paper swish, softer. 4.00 a small breath of relief
- 4.25 all eyes open: the same click, a little brighter, and the insects start again. 4.625, 4.875 two pads of the fox. 4.875 his foot is set down, very soft
- 5.00 the glint: one soft bell, light comes up. 5.0-5.4 his gasp. 5.875-6.7 the fox pads backwards, quick and light; eyes click shut one by one
- 6.00 the Marotte turns to him. First no 6.25-6.75 (4 small shakes, small bells). 6.75-7.1 he shows it the light, delighted. Second no 7.13-7.63 (4 larger shakes)
- 7.88 he leans back; 8.13 he goes: steps 8.375, 8.625 (he lands on the brow of the hill and reaches for the light), 9.1 over the brow and away between the trees
- 8.1-8.9 only a breath of air; 8.9-10.3 rushing air as we fly after him; brush of leaves 9.1-9.3; from 9.3 on everything sinks evenly; near silence at 10.5 with the bell's ring left over

## Round 8 (05:47 to 06:15, after the blind critic of round 1). This holds over everything older
- **One body** (bake_r8.py body, newparts() in scene.py; in the memory of this scene only, the shared rig is untouched): a doublet with a waist, belt and hem instead of the egg-shaped chest; the near sleeve lies over it from a real shoulder; the far arm comes from behind the chest, without a pin; folds at elbow and waist; one pen line of the same weight round every part; the shared new fist (handL_v4) round the stick; an open palm of our own (p_palm8), thumb up, drawn like that fist. The red cross-like strokes on the thigh are painted out. It is the same body in every shot.
- **The gold lies on him** (bake_r8.py masks, keyparts(), km/kk in LIT): every part has a picture of where light from the front falls (brow, nose, cheek, palm, front of chest and sleeves), its edge hatched. The back of the head stays cool.
- **Acting 5.4 to 8.1 with the whole body** (lean() in scene.py): he leans to the light, looks down at the Marotte, shows it the light, sags with bent knees, straightens, winds up. The Marotte holds still except for the two noes, one shake on each bell.
- **Why he droops:** at 7.05 to 7.5 the light sinks and pales; from 7.58 it jumps up twice (hop(), gold()). No sound cue was moved for it.
- Brow: he lands, flings his arm up, leans out; thin broken rim, tufts before his soles. Then down behind the crest in poses (knee 9.125, hip 9.25, chest 9.375). From there his place and size move with the camera, only his limbs step (way()).
- The bush that smeared through the lens slides out of the way (8.72 to 9.36). The fox is back when the camera draws out (from 7.6) and stares after him.
- **Meadow** (bake_r8.py turf): drawn grass combed by the wind, leaning blades on the ridge, small flowers. g_slope8, g_blades8.
- Pale ring in the leaves and scratches on the middle trunk covered (bake_r8.py spots; originals in assets/cut/s03/before_r8). The two mushrooms, which looked like discs, are gone. A hint of brow and muzzle at the eyes. Rays of uneven weight, some lying over trunks.
- Not done: the stag, owl and fox are still from different hands; the hills in the flight (9.4 to 10) are still plain strips of grass; the first half second is still only bark; the shut lids are still one design.
- **State (06:13):** final rendered 06:12, 252 frames, 10.5 s. First and last frame equal to the version of 05:20 (mean difference 0.009 of 255); last frame against the first of s04 (05:50) 0.08. Best still: 5.29. s02 is being rendered again: if its last frame changes, see fit_in.py.
- Version before this round: out/versions/s03_r1_0547 (s03_r1 holds the still older one of 04:56 and was left alone).

## Weak spots (older)
- The fox walks on two poses only (LEGS and stride() in bake_r4.py); a plant in front hides half of it.
- His face is about 70 px high during the trick: it reads, but it is not a close-up. The joke is carried by the turn of the whole figure and the eyes of the wood. (In the quarrel, 6.1 to 7.7, he is now seen from the knees up, face about 145 px high.)
- Bushes and tussocks come from four cuts and repeat if one looks for it. The left end of the meadow is a mirror image for the first two seconds.
- The painted ground under the drawn grass is still David's panel enlarged about 1.4 times.

## Commands
`python scenes/s03/bake.py [names]`, `python scenes/s03/bake_r4.py [fox grass stump ivy lamp]`, `python scenes/s03/bake_r5.py` (pin), `python scenes/s03/dry.py`, `python render.py s03 --final` (about 0.13 s a frame)

## Round 6 (begun 01:07, finished in the last round, 05:00)
- **His body** (bake_r6.py, newparts() in scene.py; only in the memory of this scene, the shared rig is untouched). A closed three-quarter chest; the near ochre arm hangs from the near shoulder and its one fist, at the end of the sleeve, holds the stick; the far blue arm comes from a second shoulder that stands out beyond the chest. One brass pin on each shoulder. Shoes stand flat on their soles; the stick stands on the ground when he stands. Arms are given as one sees them (`far`, `grip` in film()), limbs() turns that into joint angles.
- The near forearm p_foreN is the shared ochre forearm of 21:58 (foreR_open: fitted sleeve, gold cuff) with the shared fist at its end, not the shorter foreR_v3 of 01:24: with v3 the near arm is a fifth shorter than the far one and cannot reach a stick that stands on the ground. Same cloth, cuff and fist. The far hand p_foreF is the shared open hand; its own pen lines are darker and the paper between the fingertips is cut out, so that it is a hand and not a mitten against the light.
- Grey letter-like show-through on the ochre cloth of chest and skirt is painted out (ghosts() in bake_r6.py).
- **The quarrel** (6.1 to 7.7) is now near: the camera goes in to him between 5.45 and 6.15 and out again while he runs. **He is not left behind any more**: up the hill, four poses on the brow, black against the light and reaching for it, over it, and on before us between the trees until the light has him (way()).
- He turns round at 2.625 with his head still turned away and his eyes screwed up; at 3.00 the head comes round and on that very pose every eye is shut.
- **The fox** is drawn with a pen now (bake_r7.py): contour as thick as the Fool's, slanted hatching on the shadow side, short hairs along the back, no soft shading, no lashes.
- bake_r7.py also: strokes instead of the woven smear on the meadow, bark on the near trunk, solid leaves on the lantern plant, chance letters of pale ivy taken off the trunks. The pictures as they were before lie in assets/cut/s03/before_r6.
- The darkening of the end starts at 9.3 (was about 9.7) and falls in a straight line of screen brightness.

## State (05:20, 24 December)
- Final rendered 05:20: 252 frames, 10.5 s. First frame identical to the one before; last frame the same (mean difference 0.003 of 255) and equal to the first frame of s04 of 05:08 (0.12). s02 is still the video of 01:14: if its last frame changes, see "fit_in.py" below.
- Brightness of the end (0 to 255): 9.29 45, 9.54 35, 9.67 29, 9.79 24, 9.92 18, 10.04 14, 10.17 9, 10.29 4, 10.42 0.
- Not done: the eyelids of the wood are still one design in several sizes; the hills in the flight are still plain strips of grass; the snail and the stump are as before. Nothing is half done in the code.

## State (01:05), older
- Final rendered 01:02 with round 5, 252 frames, 10.5 s. First frame against the last frame of s02 (video of 00:09): same picture, only the film grain differs. Last frame against the first frame of s04 (video of 00:10): glint 37 px wide at half height in both, centres within 0.3 px.
- Measured on the video: he starts to turn at 2.625 and the eyes shut at 3.00; he starts to turn back at 3.875 and the eyes open at 4.25 (9 frames both times). Brightness (0 to 255) at 3.6: mist 101, tunic 66 (was 111), hood 155, face 160.
- s02 and s04 were still being worked on at 01:02. If the last frame of s02 changes: `python render.py s03 --at 0`, then `python scenes/s03/fit_in.py`, then `--final`.
- out/handover/s03_first.png and s03_last.png are exported from this final. Nothing is half done in the code.

## Moved events (last round)
MOVED: 8.9 -> 8.625, his second step (he lands on the brow of the hill and reaches for the light; 9.1 he is over it)
MOVED: 8.1 -> 8.9, start of the rushing air (the camera now waits until he is on the brow, then flies after him)
MOVED: 9.7 -> 9.3, start of the darkening at the end, even until 10.44
MOVED: none in round 8. New without a cue: 7.05 the light sinks, 7.58 it jumps up again (a very soft swell of the glint would fit, not needed)
