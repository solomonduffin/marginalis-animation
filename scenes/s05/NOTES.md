# s05 MIRACLES, version 3 (29.5 s = 708 frames), 24 December, round 1 of repairs
One feeling after the other: **delight** (his own eyes) -> **wonder** (the crown) -> **power** (gold eyes). Before: out/versions/s05_c1r1/ (19.5 s).
**It is 10 s longer than before.** A stranger could not follow the old one: need, repair, crowning, rain. The new time is in the holds; nothing was added but the rain on the house and the hands of the people.

## Events, film seconds (for the sound)
| s | shot | what happens |
|---|---|---|
| 0 | A | He hangs in the ring of light, gold eyes; the sun asleep behind him. Still |
| 0.5 | | POP: the sun opens its eyes, rays grow, storm clouds fly off to both sides; eight birds |
| 0.625-1.625 | camera goes down and in with him (still from 1.75) | he floats down |
| 1.625-1.875 | | lands, soft; close now: his eyes are GOLD |
| 2.375 | | he shuts them |
| 2.75 | | opens them: his OWN eyes, `delight`; held |
| 3.75 | B | CUT. The Compass, shut, in both fists. 4.5-5.0 he pulls the legs apart (metal click 4.875), glint 5.1, held |
| 5.75 | C near | CUT. One loaf, hungry faces round it. Still |
| 6.375-6.875 | | camera back |
| 7.0-7.4 | | the circle round the loaf |
| 7.5 | | POP: 4, 11, 23, 40 loaves on four poses; held |
| 8.375 | | whoosh up: the heap rises out of the picture (six poses); from 8.4 to 9.0 the camera goes back a little and the cloud bank comes down |
| 9.375 | | the first loaves fall out of the cloud; bread rain until the cut (they land from 10.0) |
| 9.875 | | one loaf hits the green townsman with the white cap on the head and stays |
| 11.0 | D | CUT. Rain (soft patter) from one dark cloud into the broken roof; the man props his leaning house up with both hands, head down. Still |
| 12.25-13.125 | | the Fool walks in from the right, seven poses, about two steps |
| 13.375-13.8 | | the circle, round the cloud over the hole |
| 14.0 | | POP: cloud and rain are gone, in their place a whole roof hangs in the air. The man starts back, mouth open. Held (silence) |
| 14.75 / 14.875 | | the roof drops / sits, squash, short dust (wooden thud 14.875). The house stands straight |
| 15.375-15.875 | camera in | the man's gaping face, the Fool behind him; held to 17.0 |
| 17.0 | E wide | CUT. He stands on the barrel before the SAME golden sun |
| 17.5-17.875 | | the sun turns red, from the middle outwards (four poses) |
| 18.0-18.8 | | one wave of kneeling, left to right (cloth, knees) |
| 19.0-19.375 | | over the kneeling people, right of the barrel, hands lift a crown; glint 19.4 |
| 19.75 | M middle | CUT. He alone, hand on his breast |
| 19.875-20.25 | | four hands bring the crown up beside him |
| 20.375 | | he turns to it: `wonder`; held one second |
| 21.375 / 21.5 | | reaches / his hand closes on the crown; held half a second |
| 22.0 / 22.25 / 22.5 | | lifts it / over his head / ON (the crown sound). The empty hands sink 22.0-22.4 |
| 22.875 | | his hand goes to his breast. He stands, crowned |
| 23.25 | X close | CUT, the same pose, near |
| 23.75 / 23.875 / 24.0 | | it tips (creak) / slides / drops over his eyes (soft thud). He does not move |
| 24.5 / 24.625 | | the hand finds the rim / hooks under it |
| 24.75 | | PUSHED UP: gold eyes, `power` (the big chord). Held 1.5 s |
| 26.25 | F | CUT. The Marotte large at the left beams up at him; he, crowned, in shade, looks the other way |
| 27.125-27.5 | | her smile falls in four poses (tiny bell). Held 1 s |
| 28.5 | L wide | CUT. The last picture, 1 s |

**First frame:** as before. **Last frame:** the same picture as version 1 and 2 (pose `LAST`, place, camera, sun, people, birds): it runs on the old clock, old = t-13.5. For s06: the scene ends at 29.5 now, so `--at 29.458` wherever an older time (15.958, 19.458) is written.

## How it is built now
- `seg(t)` = the shot (A B C D E M X F L); `old(t)` turns film time into the clock of version 1; `BREAD`, `ROOF`, `GRIPS`, `BL`, `UPP`, `FALLS` are the event times.
- `bake_people.py`: the raised arms of the people (bake_bust.arm in other cloth), his head with a brown instead of a white cut edge (fool_big/head_aged.png), the broken house without scaffold (h2_leak.png).
- `crown_at`: the crown in shot M is always the one of his rig, one size all the way; its place in the hands is given in the world. After changing a crown pose of hold, lift, over, set, hook, push run `bake_bust.py NAME`.
- The old man with the crown, the ladder, the beam, the falling scaffold, the walking bender and women, the two kneelers rising from below, the dimming sun: gone. The two bearers and the two big kneelers are only in the last picture (s06 has them so).
- The Compass has its quarter-circle bar only before 0.5 (as in s04) and from 28.5 on (as in s06).
- `cpu.py SECONDS SCALE NAME COLUMNS` -> out/tmp_s05/NAME.jpg: pictures without the GPU queue.

## Weak spots
- The blue man is a small old painting: his body is softer than the Fool beside him in the near view.
- The last wide has two bearers and two big kneelers that the wide at 17 to 19.75 does not have; the green man at the right stands there with folded hands. Both belong to s06's baked sheets.
- The Marotte lay on the temple floor in s04; here she simply stands there from 17.0.
- In shot B his blue upper arm shows its round pinned end before the tan half of the jacket.

---
# Older notes (version 1, 16 s). Times below are history.
# s05 MIRACLES (16.0 s)

**GAUNTLET ROUND 1, 05:25 to 05:50, 24 December.** Old version: out/versions/s05_r1 (its older contents of 01:12 are kept in out/versions/s05_r1_0112). Length and sound events as before, except the lines MOVED at the very end.
- **The bust (11.125 to 15.7), `bake_bust.py`.** His free arm is one painting per pose (assets/cut/s05/fool_big/a_*.png), all by one function: sleeve set into the armhole, upper arm, a real elbow, fore-arm with folds and pen hatching, his gold cuff, hand. Cloth = the worn blue of his own jacket. The closed hand is the shared new fist (`kit.hands`), the same that holds the Compass; the open and the flat hand are drawn over its skin with its line. Where the fist takes the crown is worked out from the pose (`RIM`), so after changing a pose of `take set set2 hook push find` run `bake_bust.py NAME` again. The tan half of the jacket has folds, hatching and no smudge (fool_big/torso.png). `bake_arm.py` (sleeves of the Knave) is no longer used.
- **Cap and crown are one shape:** the crown sits lower, and the cock's-head cap rises through it and curls out of its top (`UPC`).
- **His own colours from the first frame** (shared puppet, thin ink edge, middle tones 4 percent darker); `fool_sun` is retired. The sleeping face behind him is darker instead.
- **10.0 to 10.6: he turns himself to gold** inside his ring (two poses before the cut, then it ebbs away while they kneel). Before: an unexplained change of costume in one frame.
- 2.5: his toes touch the lid of the barrel, squash, 2.875 a hop back, 3.125 he stands behind it. 5.5 to 6.2: the bender and the two women walk in from the sides. 13.25: the crown flies in an arc (three frames). 11.875: the bearers rise in four poses.
- House: a footing of stones and grass along the lower edge (`footing`); a shadow under each of his shoes. Gold-leaf rays (`burst`) instead of a soft lamp at the pops. Clouds at both sides of the close-up (they part at 15.4). No tree without a trunk before 10.25; the bunting is tied to the chapel.
- The bearded man with the open book is out of the scene until 15.4 (nobody's belief is to be laughed at); in the last wide he kneels hidden behind the bearers, as scene 06 has him.
- For s06: the last frame is the same picture, pose, camera, sun, people; only his two closed hands are the new shared ones (`fists`).
- Not touched: the barrel (its base is cut on a slant; it is in the last picture), frozen balcony faces, the same villagers on both sides, the last wide is short (length is locked; s06 continues it).

**LAST ROUND, 04:35 to 05:10, 24 December. No event has moved: the table below holds.** What is new in the picture, same times:
- **0.35-0.85** the Fool himself draws the first ring: his arm goes round with the Compass, a thin gold thread runs from its point to the head of the light. The same thread at 4.08, 7.31 and 9.58.
- **1.375-3.0** he comes down with his knees drawn up, stretches his feet to the ground at 2.875, lands 3.125 as before.
- **6.375** the loaf lands on the green townsman LEFT of the barrel (before: the bearded scholar on the right; nobody's belief is to be laughed at). For the sound: the same second, but it is heard a little to the left now.
- **6.97-7.5** the flight to the house has four poses (shoots off, tucks, legs forward, knees bent) instead of one.
- **13.375-13.625** one hand: it takes the crown at the rim, sets it on (13.5, crown sound), lets go. **13.75** the hand goes to his breast, he grins. (Before: fist on the hip at 13.625.)
- **14.625 / 14.75** he gropes low / high; **14.875** the fingers touch the rim; **15.0** they hook under it, he grits his teeth, the crown moves a little; **15.125** up.

**Changed for s06, 24 December, 05:00:** only his forearms (the shared rig of 01:24). Pose, place, camera, sun, people, ground: as before. The first frame: his forearms, and two different storm clouds over the middle of the top edge (the bank met its own mirror image there).
**Hand-over to s06 (last frame):** camera (0,0) zoom 1.0. Fool feet (0,180), 520 tall, flip=True, seed 4, pose `LAST` in scene.py = `dict(armL=30,foreL=-88,armR=-112,foreR=-4,h_compass=44,head=5,torso=-6,crest=8,legL=31,shinL=-30,legR=-13,shinR=4)` + dangle(p,.7), face 'power' with mouth 'smirk', eyes emit .3, show=('compass','crown'). NEW since 00:30: compass high, fist on the hip, legs apart, one knee bent; the old pose (both arms sloping down) read as a saint's statue. Scene 06 still has the old one in `fool_wide` (i<2). The compass is in the hand at screen left from the cut at 10.25 to the last frame. He holds this pose from 15.625. Halo centre (0,-236), radius 231. Horizon of the ground y 262.
**Changed for s06, 00:30:** the pose (above) and the sky: no pale flakes and no scraps of cloud along the top edge. The cloth of s06 must be baked again (out/frames/s05_empty_15.96.png is new).
**Changed for s06, 23:50:** pose, camera, people, sun: all as before. New: the ground (sharper, drawn) and brown instead of white paper edges. out/handover/s05_last.png is the true last frame; out/handover/s05_last_nofool.png is the same picture without the Fool (made with scenes/s05/last_nofool.py), to be lifted away behind him.
**Changed for s06, 22:06:** new sun; calmer sky; the Marotte stands beside the barrel at (-262,506), 375 tall, sad; chapel at x -545 and tree at -476; the kneeling people left of the barrel moved left (x' = -985+(x+985)*.62), the blue kneeler to x -600. `scenes/s06/bake_flat.py` must run again.

**IN (from s04):** ring centre (0,-40) r 330 at camera (0,-290): the engraved sun, asleep, fills it. The Fool floats in it in the shared pose `FLOAT`, feet at y 239 in frame terms, no sway at 0.0; the sway fades in over 0.5 s.

## What happens, with exact times. Sound: up to 11.1 s as cut at 22:17; from 12.0 on see the table
| t | picture | old time |
|---|---|---|
| 0.0 | Ring from s04 is the gold rim of a sleeping sun. Grey clouds, cold square, sad heads | same |
| 0.35-0.85 | a point of light runs round the ring; pause | same |
| 1.125 | POP: the sun opens its eyes, rays grow, clouds thrown off to both sides (gone by 2.3) | same |
| 1.25-3.5 | 18 birds out of the sun; crowd: shock, then joy. The Fool floats down behind the tub, lands 3.125 | same |
| 4.08-4.58 | circle round the loaf; pause | same |
| 4.875 | POP: 4, 11, 23, 40 loaves on four poses | same |
| 5.375 | the heap goes up like a fountain, it rains bread until the camera leaves | same |
| 6.375 | one loaf hits the green townsman (left of the barrel) on the head and stays | same |
| **6.85-7.37** | whip pan right; the Fool flies over the roof, lands **7.5** | 7.62, 8.25 |
| **7.31-7.80** | circle over the crooked house; pause | 8.06 |
| **8.125** | POP: a whole roof hangs in the air. Both builders jump, eyes and mouths wide open; the red one's cap flies off (small whistle) | 8.125 |
| **8.375 / 8.5** | the house hops up into it / sits with a squash, short dust (gone 8.8); the scaffold clatters down 8.45 to 8.6; the cap lands 8.625 | same |
| **8.75** | the blue builder's beam hits the ground (it leaves his shoulder at 8.625) | 8.625 |
| **8.7-9.5** | REST, 0.8 s. The camera stands, the house stands, nothing flies: no hats, no birds, no smoke. Only the man in red: 8.75 he leans in (is it true?), 8.875 head up, 9.0 a small start backwards, 9.125 leaning back, speechless, held. 9.375 the man in blue takes one step back (one soft step). It could be almost silent here | new; the hats in the air (8.75) are GONE, so no applause with whoosh there |
| **9.5** | the Fool crouches (step); the camera leaves for him 9.5-9.98 | 9.25 |
| **9.58-9.98** | the compass draws a circle of light round HIMSELF (syn:circle, 0.4 s) | 9.37-9.87 |
| **9.625-9.875** | a paper turn on his toes (flutter, cap bells); 9.875 there he stands, compass high, fist on the hip | 9.375-9.68 |
| **10.08-10.25** | the ring swells to a flash | same |
| **10.25** | CUT on the flash: same place, same size, he stands on the barrel and the ring is his halo. MUSIC STOPS here | 11.2 |
| **10.25-11.1** | the wave of kneeling, left to right (quicker than before) | 10.25-12.0 |
| **10.5-11.1** | the Marotte hops in from the left, small in the wide: wooden taps at 10.625, 10.875 | 10.5-11.25 |
| **11.125** | CUT, low and close: him on the barrel, clear sky at the left. Everything is still in this shot but the Marotte, the Fool and the two bearers | 11.125 |
| **11.25 / 11.375** | the Marotte springs up large in front of us / lands, leaning to him (tap, tiny bell) | same |
| **11.625 / 11.75** | it jumps: here I am! (bell) / lands, laughs up at him. He looks down at it, one eyebrow, 11.75 to 12.125 | same |
| **12.0** | the crown comes up at the right, two bearers under it (one glint 12.15) | 11.875 |
| **12.125** | he swings away from the Marotte to the crown, arm out, mouth open. He never looks back | 12.0 |
| **12.25** | the Marotte's smile goes | 12.0 |
| **12.375 / 12.5** | it hops once more, mouth open (wooden tap, small bell: nobody hears) / lands closer; from 12.625 worried, quite still | new |
| **12.5** | he looks at us; blinks **12.75** | 12.75, 13.0 |
| **12.875** | looks at the crown again; only the ears of his cap twitch (tiny bell) | 13.125 |
| **13.125** | leans, hand out, bearers wind up. The Marotte's head sinks, its ears fall: sad until the cut | 13.375 |
| **13.25 / 13.375** | the crown flies / is in his hand, beside his face | 13.5 / 13.625 |
| **13.5** | CUT on the movement, very close; the frame stands still until 15.4. His head is the middle of the sun. THE CROWN IS ON, on top of the cap (crown sound, small proud chord), his hand still at the rim; 13.75 the hand goes to his breast | 13.75 |
| 13.625-14.0 | the beat: he is pleased, nothing moves | 13.875 |
| **14.0** | it tips (a tiny creak) | 14.25 |
| **14.125** | it slides to his brow; his eyes go up, mouth open (short slide down) | 14.375 |
| **14.25** | it drops over his eyes to the nose (soft felt thud). The gold and the red of his sun go dull (14.25, 14.375) | 14.5 |
| 14.375-14.625 | he does not move. Silence | 14.625 |
| **14.625 / 14.75 / 14.875** | blind, he feels for the world with his open, empty hand: there, higher, further (three small cloth sounds) | new |
| **15.0** | the hand finds the crown | new |
| **15.125** | PUSHES IT UP: gold eyes, grin, the sun lights up again and its ring glints (the big crown chord or ring tone belongs here) | 15.375 |
| 15.125-15.4 | hold: crowned, the sun is his halo for the first time | new |
| **15.4-15.95** | out to the wide; 15.625 the last pose; the Marotte alone beside the barrel, sad | 15.05-15.92 |
| 16.0 | the last picture | |

**For the sound editor:** NEW at 00:30: only 8.5 to 10.08 has moved (table above): no hats, a quiet rest 8.7-9.5, crouch 9.5, circle 9.58, turn 9.625. The flash and the stop of the music stay at 10.25. Everything from 12.0 to 15.95 is as in the version of 00:14, moved against 22:35 (third column).

## Sources (all "use":"film")
Weltchronik, Regensburg about 1400-10 (Getty Ms. 33): weltchronik_manna (bread, cloud bank, lace, ground, bender, pair, sad man), _log_hut (hut), _temple (chapel), _samson_gate (gate, tree), _golden_calf, _miller (tub), _fire_worship. palace_getty_samson (loggia with spectators). Codex Manesse, manesse_poet_among_birds_flowers (birds). Augsburg Book of Miracles: fludd_sun_face (the engraved sun, since 22:00; before: miracles_sun_rings, miracles_gold_ring), gold_worn_luke (its gold leaf). House, hills, beams, ladder: s02 plates (Spinola Hours). Puppets: docs/cast.

## Decisions
- Director's notes of 21:08 and 21:13: no pose with both arms straight out. Every pose of the Fool is an X or a lean, one arm always higher, legs apart (X1, X2, FLOAT). A cream paper edge, like the villagers', separates him from sky, sun and crowd from 1.1 to 15.8; the sun moves beside him for the bread; a pale cloud stands behind him at the house; the joke with the crown is seen from closer.
- Deep manna-page blue down to a low horizon; hills only a haze. The first pale version killed every silhouette.
- Loaves: painted ones from the page, rounded, re-inked with crust and three cuts so that they read as bread, not stones.
- The sun (`bake_sun.py`): Fludd's engraved face re-inked at three times its size on gold leaf, in a tooled gold ring with a red band like the halo of s07; straight gold rays and wavy red ones by turns. Lids and smile are drawn with the same kind of line. As his halo it has no face and a dark red ground, so that face, cap and crown stand clear.
- `cpu.py SECONDS SCALE NAME COLUMNS`: layout check without the GPU, about 1 s a frame.
- `bake.py STAGE.. FOLDER` makes all plates; cut1-4.json are the cuts.

- 21:51 notes: (4) crown: on top of the cap 13.75 to 14.25, tips, slides, over the eyes 14.5 to 15.375 (see the next point); the time comes from the bread (0.75 s) and from the slack after the house sat down. (5) one hand from the cut to the end; before the cut he faces the other way, and the change of side happens in the paper turn at 9.5, in plain sight. (6) the crowd, the chapel and the tree make room for the Marotte. (7) new sun, median-filtered sky. (8) match cut on his own circle: his fault in one picture, he puts the circle round himself.
- No pose with two arms out in front of the halo: compass high and fist on the hip, or one arm up and one down.

- 23:50, after the director's note of 23:38. Found unfinished work (code of 22:32 was newer than the video of 22:15): a close-up for the crown and a shot of its own for the Marotte. Both kept and taken further.
  (4b) The push-back is now in the close-up too, not in the camera move. The crown is 1.38 times the one of the last frame, that is why it slips; 1.25 at 15.125, 1.0 at 15.625, hidden in the hand and the move. While he is blind his sun is dull; he gropes with the shared open hand (`openL`).
  (6b) The push-in to the crown (12.46-13.7) is gone: the whole business with the crown happens in the two-shot, so that we see the Marotte look at him for 2.25 s and be ignored for 1.375 s of it, with a second try nobody sees.
  Halo: from 13.5 `sunpos` locks the sun to his head in the picture, radius 462 px in the close-up; during the move out it goes to the agreed place (0,-236), radius 231.
  Pale edges: `age()` in scene.py browns the paper edge in the picture itself (crowd, kneelers, barrel, banners, eaters), so scene 06's sheets have it too; hats and beams use edge=.85.
  Ground and house: `bake_ground.py`. New ground, 6300 px wide, one picture point for one screen point: ochre wash of the same page, brushed waves as under weltchronik_cart, stones, grass, pen ticks. House: ink over its own lines, long side in the shade, shadow under the eaves (assets/cut/s05/h2_*.png), and a real cast shadow on the ground (`hshadow`), the sun being behind it on the left. The old ground is assets/plates/s05/_ground_old.png.
- `bake_marotte.py` trims the broad paper edge of the shared rig for the two-shot (assets/cut/s05/marotte_big; same drawing, same joints). `flip` mirrors the angles.

- 00:30, after the checker's list. `bake_solid.py` makes the new parts.
  First 2.4 s: the Fool is a re-inked copy of the shared rig (assets/cut/s05/fool_sun: tan is russet, worn blue is whole blue, the pale paper edge is ink; same drawing, joints, faces), with an ink contour and a real cast shadow on the gold; behind him the engraved face has its ink half drowned (sun2q_asleep, sun2q_awake). From 2.35 to 3.0, when he leaves the disc for the blue sky, his own colours and the paper edge come back, and the face gets its full ink. The warm glow over the picture is weaker until 3.2 so that he does not bleach.
  Sky: the lace strip of the manna page is gone for good (it read as damage); the cloud bank leaves the picture completely after the storm and after the bread.
  Compass: never any paper band round it.
  House: the rest is paid for with the hats (gone: from a distance they were floppy things in the way of the house) and with a quicker crouch and turn. The heads b1_wow, b2_wow are painted over the builders' own heads.
  Last pose: see the hand-over.

- **04:35, the last round.** Found unfinished work of 01:24: the crown shot with a new arm, a new clock that took 1 s out of the bread and the house, a drawn thread at the rings, new flight poses. The clock is undone (times are locked); the rest is kept and finished.
  THE ARM of the two-shot and the close-up (11.125 to 15.7), `bake_arm.py`, rig assets/cut/s05/fool_big: one sleeve, by the painter of the Fool himself (Knave of Tethers, same pack, Met, CC0): gold band at the shoulder, puffed blue sleeve, gathers, plain gold cuff. It bends (the Knave's one arm) or stretches (his other arm, made as wide and as blue, with the same gold band). New: `cap.png`, a rounded tan shoulder that grows out of his jacket, so that the sleeve comes from a shoulder and is not pinned to the chest. One hand, drawn in the pack's pen on its bare card: open, or hooked over the rim; on the breast it is the hand of the King of Horns. `hold()` works out shoulder and wrist so that the fingers stay on the rim wherever the crown goes.
  I kept this private arm because it is plainly better drawn at 2100 px than the shared tubes; everywhere else (0 to 11.125 and from 15.75) his arms are the shared ones with the real forearms, also in the russet copy (`bake_solid.py fool`) and at his right arm in the close-up.
  In the close-up he has no extra paper band any more, only the thin edge of his own parts; the Compass hangs so that no loose end of its arc shows in the corner.
  `bake_bearer.py`: the two bearers' raised sleeves run softly into the shoulder in the two-shot (before: a hard brown polygon on the chest); they wear their own painted faces there, without the drawn smile over the eyes.
  0 to 2.7: he stays dark with an ink contour until he is behind the barrel; the change to the cream edge is one snap there, no fade.

## Weak spots
- 15.625 to 15.75: in the middle of the move out his sleeve changes from the painter's one to the shared one (the last frame must be the shared rig, for s06).
- The kneeling people at the right are the shared villagers: the green man kneels badly (upright body, short legs). Not touched, they stand in the last frame.
- The rings are still smooth light, the thread is gold leaf: two materials.
- 9.5 to 10.25 is dense now: pan, crouch, turn, circle, flash in 0.75 s. It is the fourth circle, so we know the trick, but there is no pause in it.
- The man in red stands near the left edge in the rest; his face is about 80 px wide.
- The kneeling man in red hides part of the barrel, so the Marotte stands beside his back as much as beside the barrel.
- The crowd are the shared villagers; the same green man and blue lady stand twice in the wide shots.
- 0.0 to 1.0: the Fool hangs in front of the sleeping face and hides its nose; the ring contract with s04 asks for it.
- At the cut from s04 his tan parts turn from sand to russet: he comes from the dark into the light.

- The dust when the house lands (8.5 to 8.8) is soft round puffs, softer than the drawing around it.
- The house's ink is made from its own scan lines; seen close (9.5 to 10.2) the roof looks a little rough.
- In the close-up there is only blue sky beside the sun: a clear emblem, but no life at the edges for 1.9 s.

## Joins, 24 December, third round
- s04 (final of 00:10) -> s05 (final of 00:59): same pose, same ring, same place. Checked side by side.
- s05 -> s06, 01:00: place, size, camera, sun, crown, Marotte and people are the same; the pose of the Fool and the top of the sky are new. The code of s06 has the new pose already; the s06 video on disk (00:17) still shows the old pose and the old flaky sky, so it does not fit until its next final (out/handover/s05_last_NOTE.txt).
- audio/cues/s05.json: 8.5 to 10.08 needs the new times (table).

Older versions: out/versions/s05_last0 (04:36: the video of 00:59 with the unfinished code of 01:24), out/versions/s05_r1, out/versions/s05_r0014.mp4, out/versions/s05_dir2 (before 23:38), out/versions/s05_dir, out/versions/s05_r2215.mp4.

MOVED: 3.125 -> 2.5, first touch of his toes on the lid of the barrel (soft wooden tap; the landing behind it stays at 3.125)
MOVED: 5.75 and 6.0 -> 5.5 and 5.625, the bender and the two women now walk in (no sound needed)
MOVED: 12.0 -> 11.875, the crown shows at the lower edge one pose earlier (its glint stays at 12.15)

## 06:17, the figure in the close-up (13.5 to 15.6), after the blind critic of 05:55
- `bake_bust.py`: his free arm comes out from UNDER the edge of the jacket (new armhole, slimmer side, no empty bag beside it), in the worn blue and the soft brown broken line of face and hood; the hand at the crown is new (`GRIP`: four fingers over the rim, thumb under it, the rim's corner in the fork, worked out from the crown's own place in each pose); the fist at the Compass has no finger-nails (`handR_calm.png`); plain gold cuff (its zigzag read as W A V), whole buttons (they read as C and U).
- `scene.py`: the crown pushes the cock's head of the cap over (`FLP`), it hangs down behind him, so the crown stands clean before the red and we read "too big, slipped over his eyes"; a shadow of the crown falls on hair and face. No event, length, first or last frame changed. The same arm is in the two-shot (11.125 to 13.5).
- Before this: out/versions/s05_peak (video, code, and the old parts in fool_big/). To go back, copy fool_big/ to assets/cut/s05/ too. Still open: the kneelers at 15.6 to 16, the hard paper edges on the crowd, 15.58 to 15.62 the arms still jump inside the camera move.
