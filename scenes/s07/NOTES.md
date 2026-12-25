# VERSION 5 (24 Dec, after the second viewing of the whole film). 23.0 s, 552 frames. This part holds over everything below
Before: out/versions/s07_finish/ (version 4, 22.0 s). Only one change: when she has dropped, the camera stays with him (18.75 to 20.0, nearer: zoom 1.7, was 1.22), then the same fall as before, 1.0 s later. Up to 18.875 every frame is the same as in version 4.
Version 4, before: out/versions/s07_c1r2/ (28.0 s). New art: `bake_c2.py` (blocks, stone_grey, halo_saw, sky_c2); arms painted again with `bake_v2.py` (king3).

**The story in one line:** a thing on a throne, one golden stare from first to last; his old friend nestles against him, he looks at her like at an object he has never seen; then the Compass flares, he turns to it, and the hand that still holds her out over the edge opens by itself.
**His face: ONE, `blank` with the great golden rings, in every frame.** It does not change for her and does not change when she falls. No grin any more: the grin that closed at her and came back at the drop was read as spite.

## What happens when, and what is heard
| s | on screen | sound |
|---|---|---|
| 0.0 | the gold line of s06, x=0, rest black (first frame unchanged) | |
| 0.25 to 0.5 | HIS HAND comes in, red sleeve, ermine | cloth |
| 0.5 | the point of the Compass is set on the line, stands to 0.75 | steel point |
| 0.75 to 2.375 | the point runs up the line; the light opens; the stones jump out under it, 0.9 to 3.1 | one rising scratch; stones clap into place, low to high |
| 1.2 to 4.2 | three men carry stones **in at the door**: the first is swallowed by the dark at 2.75 to 3.0, the second at 3.9 | slow heavy steps, two a second |
| 3.25 | the planks land like a lid; the rope has come down with them to three stones that wait on a board | heavy wood; the rope tightens |
| 3.4 to 9.5 | THE RISE, one movement: slower beside the wheel (4.6 to 5.5) and beside the trumpeters (6.8 to 7.4), it never stops (director, 15:10) | |
| 4.0 to 6.4 | the treadwheel hoists the stones; they go up beside us | creak of the wheel, steps, rope |
| 5.6 | the hem of the red robe | |
| 6.75 to 8.25 | two trumpeters, one long blast | trumpets, TWO |
| 7.5 to 8.3 | nothing but the robe | |
| 8.2 to 9.2 | up through the gold cloud; he appears | soft wind |
| 9.5 to 10.75 | THE THRONE, wide and still; the halo is a saw blade and turns | ratchet of the saw, low, from 9.0 as long as we are at the throne |
| 9.75 to 10.125 | the three on the left bow together, once, and stay bowed | cloth, three together |
| 10.75 to 11.375 | nearer: his face and hers. From here the camera stands still until 17.75 | |
| 11.375 | she stretches up to him: look at me. Held | small bells, a question |
| 12.125 to 12.625 | his head turns to her in five poses. The same face. Held | cloth, a tassel |
| 12.75 to 13.125 | his open hand comes up from his lap behind the stick; 13.25 the fist closes | hand on wood |
| 13.375 to 13.75 | he lifts her | bells, happy |
| 13.875 to 14.125 | **she lays her cheek against his**, eyes shut, laughing. Held 1 s. He does not move | bells, warm, soft |
| 15.125 to 15.375 | he moves her off, upright before his face; she opens her eyes, still laughing | cloth |
| 15.5 to 15.875 | **his head tilts slowly to one side**, 15.875 to 16.25 the cock's head falls over the crown after it. He stares | slow creak; one bell |
| 16.25 | **HER SMILE FALLS**, ears down. Held | the bells stop. Only the ratchet |
| 17.125 | **the Compass flares** | a thin steel note, swelling |
| 17.25 to 17.75 | his head turns to it and stays there | tassel |
| 17.75 to 18.25 | his other arm drifts out, she hangs beyond the edge of the dais over the dark; the camera draws back | cloth |
| 18.625, 18.75 | the hand opens, she drops. He looks at the Compass | almost nothing |
| 18.75 | she screams | one bell, a thin scream falling |
| 18.875 to 19.25 | she drops out of the picture (gone at 19.2); meanwhile the camera comes nearer to him | the scream goes down and away |
| 19.25 to 20.0 | **THE CAMERA STAYS on him**: the same golden stare at the Compass, the empty open hand still out. Nothing moves but the saw and the tassels | only the ratchet and the thin note of the Compass |
| 20.0 to 23.0 | the fall: the camera lets go of him and catches up with her, she comes in from below at 20.45; cloud 20.6, trumpeters 21.1, wheel 21.7, yard 22.1 | wind, growing; trumpets 21.1, wheel 21.7 |
| 22.2 to 22.8 | the ground of the yard ends in a torn vellum edge; stones in the earth; she is under the ground | 22.25 a tearing thud, then the wind swallows all |
| 22.9583 | last frame: the contract with s08, unchanged (rot -126, 300 tall, centre, streaks y=400 moving 1760 a second) | no cut in the sound |

## How the new second is built
`NR0 NR1` (the camera comes nearer), `ZN XN YN` in `camera`, `T0` (the camera lets go), `WAIT` = 1.0 s between the drop and the fall in `tumble`. The fall hangs on `T0` and `DUR`: move both together.

## Changed against version 3, and why
- Director, 15:10 ("one grin on the throne is enough before he touches the Marotte; the rise should not stop at the wheel"): there is no grin at all now, one stare; from the throne to his hand on her it is 3.75 s (was 5.1). The rise is a table of speeds (`_RV`).
- One face; the Compass, not a grin, is the reason: flare, turn, and only then the arm and the hand.
- She rests larger and nearer beside him (680) and is 920 in his hand (was 640 to 1150): no swelling. The two faces share one still frame for 6.4 s.
- The tilt goes towards her, like a bird that looks at a thing; the cock's head falls over the crown where one can see it.
- The dais ends just behind her (`PX`), nobody stands on the right any more: she hangs over nothing.
- The open hand lies BEHIND the stick (it is drawn in `top`, so it is blurred with him) and she drops straight away from it. The single pointing finger is out.
- Out: the man in the basket, the grey ring, the bucket, the two courtiers on the right, the red spikes behind the clouds (`sky_c2.jpg`).
- The smear of the fall has a soft kernel: no double outlines. She gets smaller all the way down, not in the last half second.

## Weak
- The turn of his head is still a card that gets narrow for two poses.
- The stones in the earth are all the same stone.
- The last picture is small and brown: the contract with s08.
- `python tools/acting.py s07`: PASS, 1 face, at rest 84 %.

# VERSION 3 (24 Dec, 13:30, round 1 of repairs after the stranger). 28.0 s, 672 frames. This part holds over everything below
Before: out/versions/s07_c1r1/ (21.5 s). New art: `bake_c1.py` (wheel_rim, marotte_c1, king3/arm_long, hedge_c1). `python tools/acting.py s07`: PASS.

**The story in one line:** the tower comes out of his Compass; on the throne his old friend nestles against him, he pulls his head away and does not know her; he looks at the Compass, the grin comes back, and his other hand lets her go.
His faces: `mad` to 15.625, `blank` to 23.25, `mad` again (at the Compass). Gold eyes in every frame.

## What happens when, and what is heard
| s | on screen | sound |
|---|---|---|
| 0.0 | the gold line of s06, x=0, rest black (first frame unchanged) | |
| 0.25 to 0.5 | HIS HAND comes in: red sleeve, ermine, blue cuff, the same arm as on the throne | cloth |
| 0.5 | the point of the Compass is set down on the line; stands still to 1.0 | steel point |
| 1.125 to 2.625 | the point runs up the line, slowly; the light opens round it (full at 2.5); **the stones jump out of the line just under the point**, first 1.2, last 3.2 | one long rising scratch; stones clap into place, low to high, 1.2 to 3.5 |
| 1.5 to 4.9 | three carriers (stone; tub; three stones) walk along the foot of the tower | slow heavy steps, two a second |
| 1.5 to 4.1 | on the left somebody sits in a striped basket on the ground, waiting | |
| 3.5 | the planks land on top like a lid; from now on a rope goes up from the basket | heavy wood; the rope tightens |
| 4.1 to 5.75 | we leave the ground | |
| 4.1 to 9.0 | the basket leaves the ground and goes up beside us; from 4.6 the reason: the treadwheel. The man walks inside, tired, the wheel turns, the rope runs. Camera stands 5.75 to 7.25. No stop, no rolling back any more | creak of the wheel, steps inside, rope; even, no accident |
| 7.4 | the hem of the red robe comes into view | |
| 8.25 to 9.75 | two trumpeters, one long blast together | trumpets, TWO |
| 9.3 to 10.2 | nothing but the robe | |
| 10.2 to 11.5 | up through the gold cloud; he appears | soft wind |
| 11.75 to 12.5 | THE THRONE, wide and still, only the halo turns | ratchet of the halo from 11.5 to the end of the scene on the throne, low, every pose |
| 12.5 to 13.5 | nearer, to his eyes | |
| 13.625 | she lifts head and ears: look at me. Held | small bells, a question |
| 14.5 to 15.0 | his head turns to her in five poses, still grinning. Held | cloth, a tassel |
| 15.625 | **the grin goes out**: blank. Nothing else moves | (silence but for the ratchet) |
| 16.375 to 16.625 | open hand behind the stick; 16.875 the fist closes | hand on wood |
| 17.0 to 17.375 | he lifts her before his face; camera in to 17.625 | bells, happy |
| 18.0 to 18.375 | **she leans over and lays her cheek against his**, eyes shut, laughing. Held 0.9 s | bells, warm, soft |
| 19.25 to 20.0 | **he slowly draws his head away from her**, staring; 20.0 she opens her eyes; 20.0 to 20.375 the cock's head falls the same way | slow creak; one bell |
| 20.625 | **HER SMILE FALLS**, she starts back, ears down. Held 1.1 s | the bells stop. Only the ratchet |
| 21.75 to 22.25 | he holds her out over the edge at arm's length, still staring | cloth |
| 22.5 to 23.0 | his head turns away, to the Compass; 22.875 the Compass shines | tassel; a thin steel note |
| 23.25 | **the grin comes back**, at the Compass. Held | the steel note swells |
| 24.0, 24.125, 24.25 | forefinger up, hand half open, open: she slips. He does not look | almost nothing |
| 24.25 | she screams | one bell, a thin scream falling |
| 24.5 to 28.0 | the fall, one movement, faster and faster, never waiting: cloud 25.4, trumpeters 25.9, wheel 26.4, yard 27.0 | wind, growing; trumpets 25.9, wheel 26.4 |
| 27.0 to 27.6 | the ground of the yard ends in a torn edge and she falls on under the earth (the red-brown streaks); full from 27.6 | 27.1 a tearing thud, then the wind swallows all |
| 27.9583 | last frame: the contract with s08, unchanged (rot -126, 300 tall, centre, streaks y=400 moving 1760 a second) | no cut in the sound |

## Changed against version 2, and why
- The hand: 0.75 s before, 2.0 s now, in the king's own sleeve; the tower is born under its point, so it is HIS.
- Out: the laughing man at the window, the gag of the wheel rolling back, the snail, two of the four trumpeters, the man with the beam (nobody held it), the tub in the yard, the arms of the courtiers at the end (they stay bowed: nobody sees her go).
- The wheel has a near rim (`wheel_rim.png`) that goes over his feet: he walks inside.
- Every turn of the king's head has five poses (`FLIP`), upright, never in one frame, never while tilted. The grin goes out half a second after the turn.
- Blank: mouth straightened and brows a little up (`poseF`), because the slanting line looked like a smirk. He tilts AWAY from her, not towards her.
- The Marotte is cut tight (`marotte_c1`), the brown border is gone. The last four poses use the shared one again (s08).
- The fall is one curve (`VF VE TV`), light even smear; the streaks are now the earth under the yard, tied to the tower (`EARTH`).

## Weak
- The cock's head falls behind the Compass, so its following is hardly seen.
- In the yard, at the end of the fall, the tower is lightly smeared and the Marotte is sharp (the eye follows her).
- The fall passes each floor in about half a second: the shocked faces of the trumpeters and the wheel man are there but small.
- The Marotte still grows from 640 to 1150 while he lifts her (nearer to the lens; a cheat).

## Where to shorten if the film needs it
15.0 to 15.625, 16.875 to 18.0 and 22.25 to 22.5 can lose a quarter second each; all times are constants at the top. fR/sz of `BF` unchanged, so `bake_v2.py` need not run.

# VERSION 2 (24 Dec, after Solomon's first critique). 21.5 s, 516 frames. This part holds over everything below
Before: out/versions/critique1_before/ (scenes/s07, finals/s07.mp4). Brief: DIRECTOR.md. `python tools/acting.py s07`: PASS, 2 faces in the whole scene.

**What he is:** a thing on a throne. Two faces only: `mad` until 13.125, then `blank` with the wide gold eyes. The tenderness, the Compass that wakes and the halo that stops are gone.

## What happens when
| s | on screen |
|---|---|
| 0.00 | the gold line of s06, x=0, rest black |
| 0.25 to 1.25 | HIS HAND: the blue sleeve and gold cuff of the end of s06, the Compass in the fist. 0.375 the point stands on the line (two poses), 0.625 to 1.125 it runs up; the line burns under it |
| 1.25 | the line opens like a door on the yard; a man with a stone walks through it, two more behind him |
| 1.8 to 3.6 | stones jump out of the line and build the tower. 2.35 the camera leaves the ground. 3.125 the platform is let down, 3.625 the treadwheel |
| 4.25 to 5.75 | the camera stands. The man in the wheel: 4.5 out of breath, bent double, 5.125 the wheel rolls back with him, arms up, 5.625 he runs |
| 6.0 to 8.4 | the hem of the red robe, four trumpeters (one blast together, 6.75 to 8.25) |
| 7.8 to 9.0 | the robe goes on and on; a snail beside it |
| 8.75 to 10.0 | through the gold cloud; he appears |
| 10.25 to 12.0 | THE THRONE. Wide and still to 10.95, then slowly in to his eyes. `mad`. Only the halo turns |
| 12.25 | she lifts her head and ears: look at me (held 0.9 s). He does not notice |
| 13.125 | his head turns to her. `blank`, held |
| 13.625 to 14.125 | open hand behind the stick; 14.125 the fist closes (two poses) |
| 14.375 to 15.0 | he lifts her before his face; the camera goes in with it and then stands still |
| 15.125 to 16.125 | his head tilts slowly to one side; 16.125 to 16.5 the cock's head falls the same way |
| 16.625 | HER SMILE FALLS: fear, ears down. Held 1 s |
| 17.625 to 18.125 | he looks away and carries her out over the edge at the same time |
| 18.375, 18.5, 18.625 | forefinger up, hand half open, hand open: she slips |
| 18.875 to 21.1 | the fall: throne, cloud 19.6, trumpeters 20.0 to 20.3 (her face close), wheel 20.6 to 20.8, yard 21.0. She falls upright and tips over slowly |
| 21.10 to 21.30 | the red-brown streaks take over. Last frame 21.4583: the contract with s08, unchanged (rot -126, 300 tall, centre) |

## Sound: second: what is heard
0.375 steel point set down | 0.625 to 1.125 one rising scratch, brightening | 1.25 the dark opens, breath of air, feet | 1.8 to 3.6 stones clap into place, faster and higher | 3.125 heavy wood | 3.625 the wheel lands | 3.6 to 4.375 wheel creaks | 4.5 to 5.125 it stops; two heavy breaths | 5.125 the wheel groans backwards, one small cry, a man laughs | 5.625 running feet, creaking | 6.75 to 8.25 one long trumpet blast, four together | 8.75 to 10.0 soft wind in the cloud | 10.0 to 18.5 slow ratchet of the halo, every pose, low; it never stops | 12.25 small bells of the Marotte: a question | 13.125 cloth, one big tassel | 14.125 hand closes on wood | 14.5 bells, happy | 15.125 to 16.125 a slow creak as his head tilts | 16.25 the cock's head flops, one bell | **16.625 the bells stop. Only the ratchet for one second** | 17.625 cloth | 18.5 hand opens (almost nothing) | 18.625 one bell, a thin scream falling | 18.875 to 21.1 wind; trumpets rush past 20.0, wheel 20.6 | 21.1 to 21.5 wind swallows all.

## How it is built
- The tower is lower: storeys 1 (slap, ladder, hoist) and 3 (ring of carriers, doorways) are out, also stretcher, moon man, birds, second to fourth snail. Everything above is still drawn in its old coordinates and let down by `SB` and `SU`; `camera(t)` returns the new ones (the climb ends at `YE` = -3100).
- All times are constants at the top (`NOD TURN REACH GRAB LIFT TILT CREST FEAR AWAY OP TR T0`). His poses are the list `BF`, hers `BM` (kit/acting.py beats).
- **After a change of fR, sz or foreL run `bake_v2.py`** (every arm pose is a painting, now in assets/cut/s07/king3, 15 of them).
- The arm of the first second uses assets/cut/s06/sl_up2.png and sl_fore2.png (read only).

## Weak
- The Marotte grows from 640 to 1150 while he lifts her (nearer to the lens; a cheat).
- The end of the fall is still fast: yard to streaks in 0.3 s.
- In the two-shot the hand that holds her sits at the lower edge of the frame.
- The lover in the basket hangs still while the wheel stands and is not explained.

# ROUND OF THE BLIND CRITIC, 05:18 to 05:50 (24 Dec). Where this part and the older text below differ, this part holds
Old version: out/versions/s07_r1_0518/ (s07_r1 was already taken by the version of 00:28). New art: `bake_r2.py` (torso train arms hands compass). king2/rig.json now uses aged/head_r2.png.

- **The emperor is painted by the hand of his face.** All his cloth is the real robe of the shared rig (`assets/cut/fool/motley/robe.png`, Cloisters card, CC0), the same garment as in s08: chest = the scan; lap and train = that cloth led over the old knees; and **every arm pose is one drawing** (28 of them, `king2/arm_NN.png`, index `arms.json`): shoulder to cuff in one piece, the folds of the scan follow the bent arm and bunch at the elbow, cuff = the ermine of his own hem. No joint, no black felt-pen lines, no coral.
  **If a key of armR/foreR/armL/foreL or mh changes in scene.py, run `bake_r2.py arms` again**, or `sleeve()` finds no drawing.
- Hands: closed and open hand in one skin colour and one brown line; the wristbands are gold with pearls (the zigzag read as letters).
- At rest his right hand lies on his knee, away from the Compass. The reach is in the frame now (13.5 to 13.875).
- **The turn has five poses:** 15.375 the Compass is wide open, gold on his cheek, his eyes are gold and he is STILL smiling at the Marotte's cheek | 15.5 the smile is gone | 15.625 the head lifts | 15.75 it has turned away | 15.875 upright. The Compass stays open to the end. From 15.0 he smiles with closed eyes (was the wavy mouth).
- The arc of the Compass ends at its second leg at every opening; a larger hub covers the raw ends.
- **The fall goes in steps** with a quarter of the blur: throne to 17.1, cloud 17.35 to 17.5, trumpeters 17.75 to 18.0 (the Marotte's screaming face comes close, 1300 high), carriers 18.2 to 18.4, wheel 18.52 to 18.7. The streaks come up as torn strips from 18.60 and are full at 18.80. First and last frame unchanged (contract with s08).
- After the hand opens the stick stands one beat in clear air, sinks upright, tips slowly, then spins; it no longer swings back to his cuff.
- Gone: the dark patches on the wall beside the robe and the braces without posts at 10.5; the row of white dots at 3.0; the blue veiled woman among the courtiers (now a bearded pilgrim); the pale notch under his chin.
- The red cloud banks step back (flatter, darker); the man with the tub has his hands on its rim; the snail of storey 3 sits higher, so two are hardly ever in one frame; the thin ring behind the head of the tub passenger is erased (basketman_r2.png).
- Not done: stretcher group (rear bearers without legs), repeated carriers and trumpeters, hands of the ladder man, the shape of the round clouds, tower width, the man with the moon; the gold line still ends behind the robe; why he wakes at 12.875 is still only the cock's head and a blink.
- Checked on the final of 05:45 (456 frames, 19.0 s): first frame identical to the old video; last frame the same picture (stick, streaks, colour; only the paper grain lies differently). out/handover/s07_last.png exported again.

**Event times are the same** (SN 15.375, hand opens 16.375, slips 16.5). Only the storeys of the fall moved, see the last lines of this file.

# THE LAST ROUND (24 Dec, 04:35). Where this part and the older text below differ, this part holds
Old version: out/versions/s07_last0/. New art: `bake_last.py` (train cushion aged planks; it also points king2/rig.json to the aged cap parts).

State found: the round of 00:28 was complete, nothing half done (video 01:20 = code 01:16). CRITIC.md speaks about the version BEFORE that round; what it says about the cream cloud bank, the ladder man, the praying hands, the hinge at 14.88 and the birds had been answered there.

- **The emperor sits.** `train_last.png` replaces `train.png`: two knees apart, each King Avenir's own drawn knee (`throne_getty_josaphat_avenir`, CC0; the second one turned and with one fold more), the cloth hanging in bows between them, thighs coming from the belt, folds going on into the train where his folds end, no straight join, no blurred bar. The mantle now goes up behind his back.
- **A seat:** planks on the stone block and, sticking out on both sides, the king's own green bolster with tassels from the same leaf (`cushion.png`).
- **Real forearms:** out of each wide ermine sleeve comes the fitted sleeve of the shared rig with its gold cuff (blue on the left, ochre on the right: foreL_open.png, foreR_open.png, read only). The open hand is now the shared one. The card's open palm is no longer used. KEPT on purpose: the private closed fist (king2/fist.png), because it has fingers, nails and a thumb and the shared one is an oval.
- His hand closes on the Marotte where it stands (13.75 open palm behind the stick, 13.875 fist). Before, the Marotte jumped to the hand.
- **They react:** the six courtiers stop bowing when he wakes (12.875, amazed, then happy) and throw up their arms when he lets go (16.375 to the end of the fall).
- The clouds behind the throne are darker and cooler, so the red king stands out.
- The man in yellow now looks at something: from 6.3 to 9.2 the gold line on the tower is bright, with sparks running up it.
- Marotte, ribbons, ear, cock's head: the bare pale paper is aged brown (`marotte_aged/`, `king2/aged/`). From 17.9 on the shared Marotte is used again, so the last picture is the contract with s08.
- Planks: the small dark stamps that looked like script are painted over (`plat*_l.png`).

**All event times are unchanged.** Sound: nothing new is needed; possible extras: a small gasp of six people at 12.9 and at 16.4, a faint shimmer 6.3 to 9.2.

Checked on the final of 05:02: 456 frames, 19.0 s; first frame identical to the old video, last frame the same picture (mean difference 0.05 of 255, compression); out/handover/s07_last.png exported again.

For the director: the gold cuff of the shared forearms has a zigzag that, very large, comes near to V and A shapes (seen here from 13.75 to 16.9, about 60 px high). It is in the shared rig, so it was not changed here.

Not done: the faster climb right after the wheel (it would move the times of all storeys, and they are locked); stretcher group; repeated carriers; the men in the doorways and the man with the moon stay unexplained; tower width; the Compass is still a photograph of metal; no bounce in the fall; the stick is small in the last frames (contract).

# ROUND 1 OF THE BLIND CRITIC (24 Dec, 00:28 to 01:20). Where this part and the older text below differ, this part holds
Old version: out/versions/s07_r1/. New art: `bake_r1.py` (sleeve torso fist train rig clouds redbank throne), new folder assets/cut/s07/king2.

- **The emperor is one drawing in one pen.** Lap, knees and falling folds are King Avenir's own (`throne_getty_josaphat_avenir`, Getty Ms. Ludwig XV 9, CC0). Chest, sleeves, cuffs, fists and the long train are painted in his two reds, his grain and his line. Gold cord and horn are still those of the card, sharp, with an ink line. lap.png, robe.png, king/ are no longer used on screen (king/open.png, the open palm, is).
- The bars of blurred shade across lap and chest are gone. A gold belt closes the chest over the lap.
- Orange cloud, gold bank and red bank: painted new, every cloud another shape. The BLUE banks of the rise are the old ones.
- No angels, no crosses over the throne (dark grilles). No praying hands: six small courtiers bow and look up.
- Ladder man climbs with both hands on the rails, the stone on his back. The wings of the birds that fly to the right hang on the body again (their hinge was mirrored twice).
- Smear of the fall: 56 samples in place of 30.

New times: camera goes in from 12.0 (1.52 at 12.7), so the gold eyes are seen before he wakes at 12.875; before that, at 12.75, a blink with a dip of the head | 13.5 one pose more in the reach | **14.625 the Compass stirs and glows, 14.75 his smile goes and he looks towards it, 15.0 he shuts his eyes and presses against the Marotte, 15.375 it springs open and takes him** (was 15.125) | the Marotte: laughing to 15.5, puzzled 15.625 to 16.125, horrified from 16.125 | 16.375 the hand opens | **16.5 it slips (was 16.625)**, spins from 16.625 | the last frame is unchanged.

Sound, moved or new: 14.625, 14.875, 15.125 a faint steel tick, each louder | 15.0 to 15.375 the warm note thins out | **15.375 clunk, steel snap, ratchet starts (was 15.125)** | 15.625 and 15.875 one questioning bell each | 16.5 bell, thin scream falling away (was 16.625).

Still weak: the stretcher group; the brick carriers look alike; the two men in the doorways and the man with the moon stay unexplained; tower width and side planks as before; blue clouds are of another hand than the red ones; the open palm is the card's; the stick is small in the last frames (that is the contract with s08); no bounce in the fall.

# s07 The tower (19.0 s)
**Round of 23:38 (director's notes 23:38 and 23:41).** Changed: the first second, the carriers, the throne from 12.5 to the end of the fall. The rise itself, its speed and the last picture are as before. Before this round: out/versions/s07_dir2/.

Files: `scene.py` (everything on screen), `bake_dir2.py` (NEW: gripping hands, lap, hedge end), `bake_king.py` (the emperor: robe with real sleeves, own rig in assets/cut/s07/king), `lib.py`, `bake_wall.py`, `bake_wood.py`, `bake_top.py`, `bake_veil.py`, `bake_birds.py` (plates and cut-outs), `cpu.py` (layout preview without the GPU: `cpu.py out.jpg 3.25,9 2`).

## What happens
- 0.00 the gold line of s06 at x=0, the rest dark. **From the second frame (0.04) the slit of light opens sideways like a door, and a man with a stone on his shoulder is walking through it:** he crosses the line from 0.12 to 0.5. 0.50 he hears something and turns; 0.625 the first stones jump out of the line behind him, 0.75 he jumps aside (three poses), from 1.0 he stands and stares up at the tower. The light comes up; the tower builds itself outward and upward.
- 1.00 the camera leaves the ground: mortar man, three different carriers (a stone; a plank; three stones and a straw hat), tub. 1.45 a load of stone comes down on a rope. 1.87 the snail is on the right edge of the tower. It is there again on every storey.
- 2.0 platform 1 claps on, 2.12-2.6 its people stand up like figures in a pop-up book. 3.25 **the slap**: mortar on the bricklayer's hat, a man at the window has come to watch and laughs. Ladder man, hoist, a lover going up in a basket.
- 4.0-6.6 storey 2, **the climb stops with the man in the treadwheel**. He runs until 4.5, slows, stands bent and out of breath from 4.875 while the man at the window laughs; at 5.125 the wheel rolls back and carries him up its side, arms up, shocked; at 5.5 he runs for his life and the whole climb shoots off with him. (The wheel pulls the basket, and us.) The camera is slower than 110 units a second from 4.85 to 5.6, then faster and faster: 550 at 6.0, 570 at 9.0, 740 at 11.0. Four carry a fifth who has had enough, two birds.
- 6.3-8.8 storey 3: eleven carriers round and round the tower, five kinds of men with their own steps: a stone (white hood or the hat of Order), three stones and a straw hat, a plank, a tub in both arms, and **the man in yellow with the mauve hat, who has seen the gold**: from 6.6 his head goes back, his arm goes up, he falls behind and the one with the red hat walks into his back (8.1). The overseer in the doorway beats time for nobody. The sky turns from blue to crimson.
- 8.6-10.4 storey 4: four trumpeters, six birds go up at 9.0. The hem of the robe hangs down to here.
- 9.6-11.0 a man holds up a very small moon and moves it aside for us (9.75-10.75).
- 10.6-11.9 we go through a gold cloud; its upper edge uncovers the Fool.
- 12.10 the camera stops. The Fool: crown, red sleeves with ermine cuffs, a real hand round the Compass, the other open on his lap, gold eyes. The lap now grows out of his waist (shaded under the belly, rounded over the knees).
- 12.62 the cock's head on the cap turns first. 12.75 he blinks. **12.875 his whole head turns to the Marotte and the eyes are human; the light of the Compass goes out.** 13.00 the halo stops.
- 13.50 he reaches with the open hand, 13.875 he holds the Marotte, 14.0 laughs, 14.25-14.875 tenderness, cheek to cheek, eyes shut from 14.5; the camera goes in to 2.18. 14.875 his face falls.
- **The Marotte's three faces, hood not counted, measured on the final: laughing about 170 px, puzzled about 180, horrified about 185:** LAUGHING 14.5 to 15.375 (it does not notice that he has changed), PUZZLED 15.375 to 16.125 (it blinks, looks at him, tilts its head one way, then the other; from 15.875 it leans in to see his eyes, brows and mouth already worried), HORRIFIED from 16.125 (looks down, then the scream from 16.25, shivering, ears up; it goes on screaming in the air until 17.25).
- **15.125 the Compass springs open with a blow of gold light**, his head snaps back to the front, gold eyes, the halo starts with a clunk. From 15.375 his arm carries the Marotte out over the edge and towards us (it gets larger). He looks straight ahead the whole time.
- **16.375 the hand opens** (open palm). The Marotte stands there for two poses with nothing to hold it. **16.625 it drops.**
- 16.70-19.0 the fall, past everything again in reverse, faster than before (2.3 s in place of 3.1). 18.36-18.76 the red-brown streaks take over, once; after 18.76 nothing else.

## Handover
- IN: line at x=0, full height, everything else at about a tenth of its light.
- **OUT (for s08, 21:55; this is now the only dissolve of the fall).** From 18.76 s to the cut the picture is nothing but the red-brown streaks of `assets/cut/s08/streak.png` at full opacity, with the Marotte in front. s08 must not show blue or daylight again.
  - Marotte on the last pose (k=25, t 18.875 to 19.0): centre **(0,0)** of the screen, **300 tall**, turning point .52 from the foot, `rot` **-126 degrees** (= 234; the head points down to the left, the stick up to the right), face `shock`.
  - Spin: **anticlockwise, 48 degrees a pose** (8 poses a second), formula `rot = -6 - 48*k`, `k = (p-15.75)*8` (the count is the old one, although it now drops at 16.625, k=7). The first frame of s08 is the next pose: **k=26, rot -174**.
  - Head, crest and ears: `dict(head=16*sin(k*1.7), crest=24*sin(k*2.1), earL=26*sin(k*1.3), earR=-26*sin(k*1.9), thread=40*sin(k*1.1))`, seed 9, shadow .5 off (10,16) blur 18, rim .5.
  - Streaks: `S.sprite(S.streak,0,y,w=1940,sy=1.35,screen=True)`; on my last frame (18.9583) y=400, and they move up 1760 a second, so s08 goes on with **y = 327 - 1760*t**. The sprite covers the screen while y > -688, so until t = .57; the city can come up through them from the first frame.
  - Grade on the last frame: vig .44, vcol (.32,.17,.18), sat 1.03, expo 1.06, bloom .55, gain 1.
  - Picture: `out/handover/s07_last.png`.

## Sources (names in research/sources)
babel_getty_ms33 (stone, mortar, windows, doors, masons, hoist, wood), weltchronik_ark_carpenters, weltchronik_golden_image, alexandre_tomb_builders, manesse_basket_hoist (basket), manesse_poet_among_birds_flowers (birds), miracles_three_moons (moon), getty_ms101_rebel_angels_gold (cloud bands), throne_frondenberg_coronation (throne), gold_worn_luke (gold ground). king_nooses open hand (cloisters_king_nooses, CC0, the cut of scene 13) for the open palm. **The gripping hands: cloisters_king_tethers (CC0), the king's hand round his sceptre, mirrored.** Shared: villagers, trumpeters, snail, Fool, Marotte, valley planes of s02. Streak plate: assets/cut/s08/streak.png (read only).

## Decisions
- The walls are painted anew from washes, mortar strokes and openings taken from the Getty leaf, because no scan has a tower of 5000 units. Platforms, wheel, ladder and halo are drawn.
- The emperor's sleeves are painted from the folds of his own robe (Cloisters card); the empty sleeves of that robe are cut away. The shared rig is not touched. If s08 or others want the same emperor: `Puppet(S,'assets/cut/s07/king')`, `show=('robe','crown')`, plus 'open' for the open palm, `hide=('handR','handL')` to draw the fists later over a prop.
- His head turns by mirroring the head part (pose `head=(deg,0,0,-1,1)`).
- The Marotte is 640 units at the throne; in his hand it grows to 880 (at his cheek) and 960 (held out), together with his forearm and hand: nearer to the lens.
- The shared fists are the same oval lump the critics named, so the hands on the throne are cut new from another card of the same painter. `gripL.png` is the same hand with the gap for the staff painted shut (for the Compass, whose legs stand apart).
- `edge=.85` on all single cut-out people, birds, tools and loads; not on walls, boards, ropes, clouds, landscape.

## Weak spots
- **The horror is short before the hand opens: 2 poses (16.125, 16.25), 4 before the drop (16.625).** It goes on in the air until 17.25. The director asked for at least 6 poses for a feeling; the 19 s and the fall leave no more room unless the tenderness gets shorter.
- The laughing face is slightly under the 180 px asked for (about 170).
- The hands are not the motley fists the director named (they are the same oval lump), see Decisions.
- Three of the carriers' five kinds wear the same green coat (one drawing with other hats and loads).
- The carriers no longer walk in step, so the old joke of the lockstep is gone.
- The fall is 2.3 s (was 3.1): the storeys going backwards are harder to read.
- His head turns in one pose, as a mirrored picture: the point of the hood jumps from right to left with it. It reads as a turn because the cock's head goes first and he blinks.
- The Compass is held by its legs, so the brass arc stands out to the left like a hook.
- Both hands are one drawing. In his left fist a painted patch closes the gap; at full size its line is a little smoother than the rest.
- The throne behind the two faces is enlarged about 1.9 times from 14.9 to 16.5 and softer than the figures.
- The man with the plank: his raised hand is behind the plank, one does not see him grip it.
- The ladder man carries a block with both hands and so climbs without holding on.
- The four men with the stretcher are one picture: they rock, their legs do not walk.
- The bricklayer is one picture too; he reacts by squash and tilt only.
- The wood is drawn, not scanned, and looks a little cleaner than the figures.

## Sound cues (times marked * are NEW or moved since 23:38)
*0.04-0.50 quick steps on earth, one man | *0.75 he jumps: small yelp, feet land 1.0 | 0.50-2.40 stones clicking into place, faster and faster, low to high | 2.00 wooden clap (platform), 2.12 2.25 2.37 small pops | 3.25 wet slap, 3.37 a laugh inside the wall | 2.4-4.5 pulleys, rope | 3.6-4.5 wooden wheel, running feet, eight steps a second | 4.5-4.875 wheel and feet slow down and stop, the music may drag with them | 4.875-5.125 two puffs of breath, a laugh in the window | 5.125-5.5 the wheel creaks backwards | 5.5 a yelp, then feet and wheel twice as fast, and everything starts to hurry (until 6.8) | *6.3-8.8 many feet, NOT in step any more, a stick beating time against them; *7.0 one long "oh" (the man who sees the gold) | *8.1 a soft bump | 9.0 trumpets, wings | 9.75 small creak (moon) | 10.6-11.9 soft rush of cloud, choir opens | 12.0-13.0 halo ratchet, eight clicks a second | 12.875 three cap bells (his head turns) | 13.00 ratchet stops, silence | *13.875 tiny bell (Marotte held) | *14.25-14.875 one warm held note | *14.875-15.375 the Marotte's little laugh, alone from 15.125 on | *15.125 clunk, steel snap: the Compass springs open, ratchet starts again | *15.5 and 15.875 one questioning bell each (puzzled) | *16.125 silence but for the ratchet, 16.25-16.625 a fast shiver of bells (horror) | *16.375 hand opens, no sound | *16.625 bell, thin scream falling away | *16.70-18.4 wind rising, all the storeys backwards and too fast: cloud 17.5, trumpets 17.9, feet 18.3, wheel 18.5 | 18.36-19.0 only the roar, no slap | 19.0 no cut in the sound: s08 falls on

MOVED: 18.3 -> 18.2, the feet of the carriers in the fall (floors now come one by one: cloud 17.4, trumpets 17.8, feet 18.2, wheel 18.55; a short whoosh between two floors)
MOVED: 18.36 -> 18.60, the red-brown streaks begin (as torn paper: a rip fits)

06:14, THE LETTING GO (backup: out/versions/s07_peak; new code: bake_peak.py, letgo() and the first part of tumble() in scene.py; new pictures: king2/let_a..d.png, king2/eyes_onegold.png). His eyes: 15.25 he glances at the Compass, still smiling; 15.375 one eye gold, the other his own, the mouth trembles; 15.5 both gold; 15.625 wide and empty.
The hand, in the pen and size of his fist: 16.25 the forefinger lifts, 16.375 (hand opens, as before) two fingers and the thumb, 16.5 all open, 16.625 wide. It stays in front of the staff; the Marotte slides down behind it, its face slips off his fingertips at 16.75 to 16.9 and it falls clear of his arm and robe before it turns over. The empty hand stays in the air.
No event, no length moved; the last five poses of the fall, first and last frame are as they were (no new MOVED line). Weak: the falling head covers one of the two small people on the right for two poses (16.9 to 17.05); at 17.25 to 17.3 it still crosses the ermine edge of the train.

# Temporary sound, round 1 (24 December, for the 22.0 s version)
audio/cues/s07.json, 41 lines, about 26 events. The table before: out/versions/cues_before/s07.json. Measured, not heard by a person.
**What plays.** Place: wind of the height, 0.75 to 0.45 s past the end. Feeling: the four-part organum carries us up, opens on the throne (9.25 to 10.75, the loudest music) and is gone at 11.5. From there he has no music, only the slow ratchet of his halo (9.0 to 19), which stops for nobody. Hits: point on the line 0.5, scratch to 2.375, seven stones 1.0 to 3.0, planks 3.25, treadwheel 3.9, two trumpets 6.75, bow 9.75, her bell asks 11.375, fist 13.25, flare 17.125, she drops 18.75, trumpet 20.04, wheel 20.54, through the torn ground 21.46.
**For a composer.** Her tune (Strela do Dia, one gut string) begins when he lifts her, 13.375; its last note, D, would fall on 16.25. There her smile falls instead: music and wind are cut for 0.85 s, only the ratchet. The thin note of the Compass (D, 1176 Hz) is the same as the beam in s08; it stops when the hand opens (18.625). The torn ground is ordinary paper, not `syn:rip`: that sound belongs to 09 and 17. The fall runs over the cut into s08.
