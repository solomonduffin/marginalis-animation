# s03 The dark wood. VERSION 4 (24 December, repairs round 2, 14.5 s). This part holds over everything below it.

**In one line:** he is a little afraid, and then the light wants him; she says no, he smiles at her and goes. Faces: `worry` (eyes up when he looks up) | `wonder` | once `curious`, down at the Marotte | `wonder`. No others.

| s | what happens |
|---|---|
| 0 to 1.1 | The trunk of s02 slides off, the trunks part. Nobody is there yet. |
| 1.1 to 3.4 | He comes out from behind the great dark trunk at the left, one step every 0.75 s, a wait after each. Seven pairs of eyes open, one after another, a little faster towards the end (1.25 to 3.125), and follow him. |
| 3.2 to 4.0 | The camera goes in to him (knees up). 3.375 his foot comes down and stays. All eyes are on him, nothing moves. |
| 4.375 to 4.625 | He lifts his head. On the pose his eyes arrive up there (4.5) all the lids fall, 4.625 they are shut. |
| 4.625 to 5.6 | Dead still, tassels too: he holds his breath, all the eyes pretend to sleep. From 5.35 they sink into the dark. |
| 5.625 | The light begins and only grows. 5.75 to 6.125 the cock on his cap, which has looked back over his shoulder all the time, turns round to it. 5.55 to 6.2 the camera goes in to the two heads and stands there until 11.55. |
| 6.375 to 8.25 | His face opens: wonder, held. From 5.9 to 11.0 a road of gold comes creeping over the dark grass from the light to his feet. |
| 8.25 to 9.75 | The Marotte turns to him, looks at him, and shakes her head with open eyes: away, to him, away, to him. |
| 9.875 to 11.0 | He looks down at her and smiles a little. |
| 11.0 to 11.75 | Back to the light: she sinks under his chin, his free hand goes out past her. He stands so for half a second. |
| 11.75 to 13.8 | He goes and does not stop again: up the hill, on the brow at 13.25, over it. His back and front darken step by step, his edge towards the light stays gold. |
| 13.0 to 14.1 | We fly after him and past him into the light (he passes the lens at about 13.7). |
| 14.1 to 14.5 | The lone glint on near-black. Last frame as before. |

**Sound events (seconds from the start of the scene)**
- 0.0-0.6 the big trunk slides off, fast; 0.2-1.4 the trunks part (low creaks); insects and a held low note from 1.0
- his careful steps, the foot is put down at 1.125, 1.875, 2.625, 3.375 (the last one stops dead)
- eyes open, a tiny click each: 1.25 1.625 2.0 2.375 2.625 2.875 3.125
- 4.375 he looks up, a small rustle. 4.5-4.625 all eyes shut at once: one click, and everything goes silent, insects too, until 5.625
- 5.625 the light begins: one soft tone that only swells, never flickers, until 13.8. 5.75-6.125 the cock's head clicks round (3 tiny clicks)
- 6.375 his small gasp of wonder (he breathes again). Then nothing but the light to 8.25
- 8.25 the Marotte turns to him, two small bells. Her shake, bells on each turn: 8.75 away, 9.125 to him, 9.5 away, 9.875 to him again. Then her bells are still
- 9.875 a small rustle, he looks down at her
- 11.0-11.4 he looks up again, his arm goes out: sleeve, her bells once, muffled
- 11.75 he goes: feet come down at 12.0, 12.5, 13.0, 13.5 (soft grass)
- 13.1-14.0 rushing air, we fly past him (13.7); the tone of the light is loudest at 13.8, from then on everything sinks; near silence at 14.5

**How:** the pose numbers stand at the top of the Fool's part of scene.py (STOP UP SHUT LIGHT COCK OPEN NO DOWN BACK GO BROW), FLY and TE next to the camera. ACT is the list of his held poses, SHAKE the list of her head: turn, tilt, eyes, brows, mouth. `bake_c2.py` makes the far arm anew in two pieces that join without a disc, and the light masks of his face and of the cock. ROAD is the gold on the grass (g_slope8 and g_blades8 drawn once more, added, under a mask). Once he is over the brow he is painted before the hill, so that it hides his feet. eye() draws three states with one outline: open, half, shut (a lid with one dark line below). `eyecheck.py out.png` shows them large, `posecheck.py` the poses.
**Taken out:** the stump, the red lantern berries, the hand on his breast, laying the Marotte on his shoulder, standing still on the brow, the second push of the camera.
**Weak spots:** in the wide view (1.1 to 3.3) his face is small and only his posture tells that he is afraid; the flight past him is short (he is large for about a quarter of a second, 13.5 to 13.75); the pair of eyes at the far right touches the edge of the picture from 4.0 to 5.6 (EYES, 872: about 845 would clear it); the grass hills in the flight are still plain strips; tools/acting.py counts his walk up the hill as movement, as it should.
**State (15:40, 24 December):** final rendered 15:38, 348 frames, 14.5 s (before 18.0). acting.py: PASS, 5 faces, none too short, at rest 54 % of the time. First frame against the last frame of s02 (video of 14:50): same picture, no shift, only the grain differs. Last frame against the first of s04 (video of 13:51): mean difference 0.08 of 255, glint at the same place. Version before: out/versions/s03_c1r2. Nothing is half done. If s02 changes its last frame: fit_in.py.

---
# Version 3 (24 December, repairs round 1, 18.0 s), older

**In one line:** he is a little afraid, and then the light wants him; she says no, and he puts her aside. Faces: `worry` (eyes up when he looks up) | `wonder` | once `curious` with a straight mouth, down at the Marotte | `wonder`. No others.

| s | what happens |
|---|---|
| 0 to 1.5 | The trunk of s02 slides off at the speed it had in s02 (gone at 0.6; before, it stood nearly still for half a second), the trunks part. |
| 1.5 to 4.4 | He creeps in, one step every 0.75 s, a wait after each. Seven pairs of eyes open, one every 0.375 s, the last before the camera moves. |
| 4.2 to 5.05 | The camera goes in to him (knees up). 4.375 his foot comes down and stays. |
| 5.25 to 6.0 | He looks up. All eyes are open and look at him. Nothing moves for 0.4 s. |
| 6.0 | All the eyes shut at once, in two poses: the lid half way, the lid down. He does not move. |
| 6.375 to 7.1 | Only his free hand moves: to his breast. He holds his breath. |
| 7.125 | The light begins and only grows. 7.25 to 7.625 the cock on his cap swings over to it in four poses. The shut eyes sink into the dark. 7.45 to 7.95 camera to the waist. |
| 8.0 to 10.1 | His face opens: wonder, held 2 s. |
| 9.5 to 10.05 | The camera goes in to the two heads, then stands. |
| 10.125 to 10.75 | The Marotte turns her face to him and looks at him, worried. |
| 10.75 to 12.375 | She shuts her eyes, mouth down, and shakes her head slowly: away, to him, away, to him. |
| 11.375 | He looks down at her while she still shakes it. 12.375 she opens her eyes and looks up at him. Both hold to 13.25. |
| 13.25 to 14.0 | Back to the light: he puts her aside, down against his shoulder, leans out, his arm goes to the light. 13.4 to 14.35 the camera lets him go. |
| 14.0 to 15.5 | Three large steps up the hill, turning black. |
| 15.5 to 16.5 | On the brow, both feet still, his open hand goes out to the light and stays there. The camera stands. |
| 16.5 to 18.0 | We fly past him into the light: it grows, its rays and its glow pass us on all sides, and in its heart remains the glint. Last frame as before. |

**Sound events (seconds from the start of the scene)**
- 0.0-0.6 the big trunk slides off, fast; 0.2-1.5 the trunks part (low creaks); insects and a held low note from 1.0
- his careful steps, the foot is put down at 1.375, 2.125, 2.875, 3.625, 4.375 (the last one stops dead)
- eyes open, a tiny click each: 1.875 2.25 2.625 3.0 3.375 3.75 4.125
- 5.25 he looks up, a small rustle; then nothing
- 6.0-6.125 all eyes shut at once: one click, and everything goes silent, insects too. 6.4-6.6 his hand goes to his breast, one short breath in; silence to 7.125
- 7.125 the light begins: one soft tone that only swells, never flickers, until 17.4. 7.25-7.6 the cock's head clicks round
- 8.0 his small gasp of wonder (he breathes again). 8.0-10.1 nothing but the light
- 10.125 the Marotte turns to him, two small bells. Her shake, bells on each turn: 10.75-10.9 away, 11.25-11.4 to him, 11.75-11.9 away, 12.25-12.4 to him. Then her bells are still
- 11.375 a small rustle, he looks down at her
- 13.25-13.6 he puts her aside: the stick slides, her bells once, muffled
- 14.0 he goes: feet come down at 14.25, 14.75, 15.25 (soft grass); 15.5 he stands
- 16.5-17.7 rushing air, we fly past him (he passes the lens at about 17.2); the tone of the light is loudest at 17.4, from 17.4 on everything sinks; near silence at 18.0

**How:** the pose numbers stand at the top of the Fool's part of scene.py (UP SHUT BREATH LIGHT COCK OPEN NO DOWN BACK GO BROW), FLY and TE next to the camera. ACT is the list of his held poses, SHAKE the list of her head: turn, tilt, eyes, brows, mouth. `bake_r9.py` makes her head in five turns (the hood keeps its outline, the face slides round inside it: nothing is mirrored any more) and takes the pale paper rim off cap, ears, tassels and Marotte. front() lays his far forearm over the chest while he holds his breath. eye() draws three states with one outline: open, half, shut. `eyecheck.py out.png` shows them large, `posecheck.py` the poses.
**Stump:** p_stump9 has a drawn cut face with rings; the owl used to hide a flat brown disc there.
**Weak spots:** in the wide view (1.5 to 4.3) his face is small and only his posture tells that he is afraid; in the black figure on the brow one no longer sees the Marotte, only her stick; the grass hills in the flight are still plain strips.
**State (13:35, 24 December):** final rendered 13:34, 432 frames, 18.0 s (before 14.5). First frame lies on the last frame of s02 (video of 13:00) with a shift under 0.02 px; last frame against the first of s04: mean difference 0.08 of 255. Version before: out/versions/s03_c1r1. Nothing is half done. If s02 changes its last frame: fit_in.py.
**Taken out:** the man-faced owl, the stag, the eighth pair of eyes, all mirrored flips of the cock's head.

---
# Version 2 (24 December, 14.5 s), older

**In one line:** he is a little afraid, and then the light wants him. Faces: `worry` (with eyes up when he looks up) | `wonder` | once `curious`, down at the Marotte | `wonder`. No others.

| s | what happens |
|---|---|
| 0 to 1.5 | The trunk of s02 slides off, the trunks part (unchanged). |
| 1.5 to 4.4 | He creeps in from the left, one step every 0.75 s, a wait after each step, a third of the frame high, the Marotte close to his cheek, the other hand feeling its way. Pairs of eyes open one after another: 2.0 2.375 2.75 3.125 3.375 3.625 3.875 4.125, and look at him. |
| 3.6 to 4.75 | The camera goes in to him (knees up). 4.375 his foot comes down and stays: he feels it. |
| 5.125 | He looks up. On that very pose all the eyes, the owl and the stag are shut. He holds his breath until 6.25. |
| 6.25 | The light begins between the trunks and only grows. 6.5 the cock on his cap turns to it. 6.45 to 7.15 the camera goes in (waist up) and stands still. |
| 7.25 to 9.1 | His face opens: wonder, held. |
| 9.125 to 9.875 | The Marotte turns to him, away, to him: no. One shake. She goes on looking at him. |
| 10.125 to 11.1 | He looks down at her. |
| 11.125 | Back to the light; his hand comes up. |
| 11.625 to 12.6 | He goes: three large steps up the hill, turning black. |
| 12.75 to 13.2 | On the brow, black against the light, open hand stretched out to it. |
| 13.0 to 14.5 | We fly past him to the glint. Last frame as before. |

**Sound events (seconds from the start of the scene)**
- 0.0-0.9 the big trunk slides off; 0.3-1.7 the trunks part (low creaks); insects and a held low note from 1.0
- his careful steps, the foot is put down at 1.375, 2.125, 2.875, 3.625, 4.375 (the last one stops dead)
- eyes open, a tiny click each: 2.0 2.375 2.75 3.125 3.375 3.625 3.875 4.125
- 5.125 all eyes shut at once: one click, and everything goes silent; silence (he holds his breath) to 6.25
- 6.25 the light begins: one soft tone that only swells, never flickers, until 13.3. 6.5 the cock's head clicks round
- 7.25 his small gasp of wonder. 7.25-9.1 nothing but the light
- 9.125, 9.5, 9.875 the Marotte's bells: to him, away, to him (one shake)
- 10.125 a small rustle, he looks down at her; 11.125 he looks up again
- 11.625 he goes: feet come down at 11.875, 12.25, 12.625 (soft grass)
- 13.0-14.3 rushing air as we fly past him (he passes the lens at 13.4); from 13.3 everything sinks evenly; near silence at 14.5
- Gone: the owl's hoot, his gasp of fright, the paper swishes of the two turns, the fox's pads, the eyes opening again, the second no, the light sinking and jumping.

**How:** the pose numbers UP, COCK, OPEN, NO, DOWN, BACK, GO, BROW, OVER stand at the top of the Fool's part of scene.py; ACT is the list of his held poses (kit/acting.py beats). The eyes have their own list EYES: place as seen from the near camera, size, opening time. climb() and way() take him up the hill by his own strides. The light is gold(), one rising line. Taken out: the fox, the snail (it lay just between his feet), the hop on one leg, the turns, the owl's hoot, the second quarrel, his run between the trees. The big trunk, the hanging branch and the dock plant at the left stand 100 units further out, so that he comes in clear. `posecheck.py out.png n,n [cols] [scale] [w h] [dy]` draws poses large on the CPU. The shut lids are drawn anew (eye() in scene.py): round, with one dark line and lashes. bake_fox.py and the p_fox pictures are not used any more.

**Weak spots:** in the wide view (1.5 to 3.6) his face is small and only his posture tells that he is afraid; the Marotte's no is a mirrored head, not a drawn turn; owl and stag are still from other hands than the wood; the flight at the end has plain strips of grass.

---
# Version 1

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

## Temporary sound, round 1 (24 December, 15:48; picture of 15:38, 14.5 s)
Table: audio/cues/s03.json, 32 cues; the one before: out/versions/cues_before/s03.json. The owl, the fox and every pose of the old picture are out.
What plays: wind in trees from 1.5 s before the cut, two slow creaks as the trunks part, crickets and a held low G from 1.0; his steps; seven tiny clicks for the seven pairs of eyes; 4.625 one click, all lids shut, and nothing at all until 5.625. Then one tone, G and D (`syn:ringtone`, the closed circle of the Compass heard from far away), which only swells and is loudest at 13.8; over it his gasp (6.375), the Marotte's bell four times for her NO (8.75, 9.125, 9.5, 9.875), his sleeve (11.0), four steps in the grass, the air as we fly past him (13.7). A thread of the tone runs 0.8 s into s04.
For a composer: two halves, fear and wanting, with the silence between them; the light must never flicker or pulse. The swell carries the scene from 5.6 to 13.8. The scene may not end on a chord: it sinks into the glint.
For the neighbours: s02 needs no wind of its own in its last second; s04 may bring its high tone for the glint at 0.0.
