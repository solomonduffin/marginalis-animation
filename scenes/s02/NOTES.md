# s02 The good valley: notes. Version 2 (24 December, 12:50, after the first critique)
30.5 s (732 frames). First frame the same picture as before, last frame the same trunk in the same place. Everything below the line "NOTES OF VERSION 1" is history: its times no longer hold.

**Files.** act2.py is new and holds all events of this version in FILM time (the times are constants at its top). scene.py: camera, far planes, field, flock, painter, boat. zonec.py and dog.py keep the old story in their old clock, because scene 18 plays parts of it (zonec.house, zonec.builders, scene.flock, scene.painter, scene.river_acts): do not change them. In zonec.py only house, wood, seam, tufts, digger, carrier, pig, cap_path and fd (draws one pose of the Fool) are still used here.

## Second by second
- 0.0 the wide valley of scene 01. 0.125 the butterfly, 0.625 the dog after it; the camera sinks and runs with it, a third slower. Plough, horse, sower.
- 3.25 the dog stops at the sheep, 3.875 leaps among them, they hop apart. 4.875 the painter steps back to look; the boat with the musicians.
- 5.625 the butterfly sits on the poet's hat. 6.0 the dog stops: a loose page hangs from the poet's hand. 6.75 it leaps and has the page (hand, page and mouth in one picture, two poses), 7.0 down, 7.25 trots off with it. 7.125 to 7.5 the poet lifts the hand and turns his head to it: empty. He stands like that until he is out of the picture (9.6).
- 8.625 the dog between the carrier's legs and, 8.875 to 9.375, out of the picture through the near grass at the bottom. 9.375 the beam against the cap, held four poses, 9.875 the cap flies, 10.625 it sits on the pig, 10.875 a hand to the bald head, 11.25 he sees the pig, held; the camera leaves slowly from 11.6.
- 12.95 the camera stands: an empty path, a snail on it, the dark wood at the right edge. 13.375 the Fool's hand comes in.
- 13.375 to 16.25 he skips along alone (five poses to a side), looking back at the Marotte in his fist and telling her something. `delight`
- 16.25 his toe against the shell, two poses; 16.5 over; 16.75 flat, lies there 0.75 s; the snail lies on its back. 17.5 hands and knees; 17.75 on one knee, turned to what he fell over. `shock`
- 18.125 he smiles and bends down, 18.5 his hand is on the snail, 18.75 turns it, 18.875 it stands, 19.125 its eyes come out and look up at him; held to 19.875. `happy`
- 19.875 he looks up: people! `delight`, brows up, to 24.125. 20.25 gets up, 20.5 stands, 20.875 knees, 21.0 leap over the snail, 21.5 lands, 21.625 THERE HE STANDS, arm out to them, held 2.5 s. 22.0 the man in red turns his head to him, 22.625 back to his spade. 22.875 the poet's book goes up. Nobody else moves. 23.375 to 24.0 the camera goes in while he still beams.
- 24.125 his face falls. `sad`. Dead still 24.5 to 25.875. 25.875 to 26.5 one slow turn of the head to the Marotte; she looks back at him; held to 27.25.
- 27.25 the camera goes back, 27.5 he has turned his back and goes, bent, slow steps, the stick behind him. Only the snail looks after him. 29.3 behind the first tree. 29.6 the trees cross the picture, 30.3 the old trunk fills it.

## Sound events (film time, version 2)
0.0 plough and harness | 0.125 flutter | 0.625 dog running (steady to 3.25) | 3.25 dog stops | 3.875 leap, sheep scatter | 4.875 the painter steps back | 5.625 the butterfly settles | 6.0 dog stops | 6.75 snap, paper pulled, 7.0 paws land | 7.25 trots off | 7.5 to 8.5 quiet (the empty hand) | 8.625 dog through the legs | 8.875 grunt | 9.125 dog into the grass, gone | 9.375 beam on cap | 9.875 cap flies | 10.625 cap on pig | 11.125 pat on the bald head | 11.25 to 12.0 near silence | 12.95 to 13.375 STILLNESS (nothing to be heard but wind from 12.0 on), wind | 13.375 bells of his cap, getting nearer; hops land at 13.75, 14.375, 15.0, 15.625 (bells with each), he hums or chatters | 16.25 toe on shell | 16.5 whoop | 16.75 thud | 16.875 to 17.5 silence | 17.5 hands and knees | 17.75 stick on the ground | 18.5 hand on the shell | 18.875 the snail set down, soft | 19.125 tiny (its eyes come out) | 19.875 small bright bell ("people!") | 20.25 gets up, stick on ground | 20.875 breath in | 21.0 leap, bells | 21.5 landing | 21.625 one proud jingle, then NOTHING | 22.0 cloth: the man in red turns his head; 22.625 back | 22.875 the book goes up | 23.0 to 24.125 silence | 24.125 the last bell as the arm sinks | 24.5 to 25.875 only wind | 26.375 very small bell of the Marotte | 27.25 a low breath from the wood | 27.625 slow steps on grass, one about every half second, the stick dragging | 28.0 far away the spade goes on | 29.3 he is behind the tree: a rustle | 29.6 to 30.5 dark whoosh of the trees

## Decisions in version 2
- He looks back at the Marotte while he skips: that is why he falls, and why we can look at his face.
- The snail is knocked on its back and he puts it on its feet again: his kindness is an action, not a nod.
- Gone: the Fool behind the corner of the house, the rafters, the look back at the wood, the carrier in the second half, the falling leaves, the poet and the tree, the turning Marotte in the leap.
- The page is taken out of the poet's hand; it no longer falls from the book.
- The wood stands at x 4210 up to 25 s and at 3898 after it. It changes place while he fills the picture and nobody can see it; so his way into it is short enough to walk slowly.
- Close view: he is drawn at depth -800 and the camera goes in (DOLLY); near() in act2.fool keeps his place on the screen the same when this begins and ends.

## Weak spots of version 2
- His turn from the close view to his back is one pose, while the camera is going back.
- In his slow turn of the head two poses are narrow (a paper head turning): seen alone they look squeezed.
- The poet's painted face looks down past his empty hand rather than straight at it.
- The camera goes quickly from the poet to the builders (8.1 to 9.7) and from the pig to the path (11.9 to 12.9).
- When he enters, the corner post of the house is behind him for the first second.

---
# NOTES OF VERSION 1 (history)
# s02 The good valley: notes (round 8)

19 s, one travelling shot to the right with four rests: the page, the hat, the snail, the trick; then in to his face, and out again to a wide view in which he goes. Files: scene.py (zones A and B, camera, far planes), dog.py (dog and butterfly), zonec.py (builders, pig, Fool, snail, the trick, the close look at his face, the way out, the wood), valley.py (the painted set, shared, unchanged), cpu.py (quick look without the graphics card), bake_r8.py (round 8: the Fool from behind, the first trunk as a layer, the digger's head turned away), bake_r7.py and older (earlier drawings).
Older versions are whole in out/versions: s02_r1 (round 7, the version before this one), s02_r1_0122 (24 Dec, 01:22; the older notes call it s02_r1), s02_r1_2057, s02_r2, s02_r5, s02_last0 (round 6), s02_dir, s02_dir2.

## Last touch (24 Dec, 09:40)
The poet now wears the blue coat of scenes 08 and 18 in this whole scene: assets/cut/s02/cast5/poet, made by bake_touch.py from the undyed parts of the shared rig (assets/cut/cast/poet_rig, read only) with this scene's thin cut edge. The raised sleeve that holds the book before his face is sewn again from the blue cloth: as deep as the coat, a softer uneven outline, the brush lines of his other sleeve. The red hat, the white collar and the grass keep him apart from the painter, who also wears blue. Older lines below that call him old rose, or the painter the one blue figure, no longer hold. No event has moved; length, first and last frame are the same. Version before: out/versions/s02_touch.

## Second by second (film time, round 8)
- 0.0 the wide valley, exactly the picture scene 01 ends on. 0.125 a white butterfly, 0.5 the dog bursts out after it; the camera sinks and runs with it.
- 2.875 the dog stops at the sheep, 3.25 leaps, the flock hops apart. 4.0 the painter steps back to look.
- 4.875 the poet walks into the tree. 5.25 the butterfly settles on his hat, a page lifts in his book, 5.375 the dog stops, 5.75 the page lies in the grass, 5.875 leap, 6.0 grab, 6.25 off. 6.125 the poet bends after it.
- 7.125 the dog is between the carrier's legs, 7.375 he pitches forward, 7.625 back. 7.875 to 8.125 the beam against the cap, 8.25 the cap flies, 8.75 the digger feels his bald head, 8.875 the cap lands on the pig, 9.125 he sees it (held, on under the next beat).
- 9.5 the Fool looks round the corner, 9.75 the dog bolts, 10.0 hop, 10.25 landing. From about 10.6 the dark wood stands at the right edge of the meadow and is seen behind the whole fall. 10.75 toe on the shell, 11.0 air, 11.125 flat, 11.5 hands and knees, 11.625 down on his seat (the pose standing on his knees is gone: it read as out of order), 11.75 eye to eye with the snail, 12.0 nod, 12.125 the Marotte's dry look, 12.25 gets up.
- THE TRICK 12.625 "look!", 12.875 crouch, 13.0 leap, 13.375 lands, 13.5 there he stands; until 14.0 nobody moves.
- THREE REFUSALS. Digger: 14.0 turns his head, 14.125 turns round, 14.375 his shoes, 14.5 turns his back, 14.625 only the back of his head is left. Poet: 14.125 looks up, 14.5 lifts the book, 14.625 in front of his face. Carrier: 14.25 looks, 14.625 walks out. 14.625 to 14.875 nothing.
- 14.875 the arm sinks, 15.0 the smile goes, the camera goes in. 15.0 to 16.0 HIS HURT FACE (blink 15.5, hoping 15.625, down 15.875). Behind him the digger digs on with his head turned away and the poet reads on.
- 16.125 and 16.25 he looks up at the open rafters. 16.375 to 16.75 the Marotte beside his face, both sad.
- THE WAY OUT. 16.875 he lets her sink and looks towards the wood; 17.0 his shoulders drop, the camera draws back; 17.125 he has turned his back to us and goes, small, head down, the stick dragging behind him, past the snail, over the empty grass (seven poses, the wide view stands from 17.45). 18.0 he stops at the first tree and looks back over his shoulder (three poses): they are at work; only the snail looks after him. 18.375 behind the first trunk, the stick last. 18.5 and 18.625 a dim figure in the dark between the trees. The camera follows from 18.3 and passes the trees; from 18.78 the trunk that scene 03 opens on, in its old place.

## Sound cues (film time, round 8)
0.0 plough and harness | 0.125 flutter | 0.5 dog running (steady to 2.875) | 2.875 dog stops | 3.25 leap, sheep scatter | 4.0 the painter steps back | 4.875 bump, leaves | 5.25 paper lifts, flutter to 5.75 | 5.75 paper lands | 5.875 leap | 6.0 to 6.25 growl and tug | 6.25 runs off | 7.125 dog through legs | 7.375 grunt | 7.625 step back | 7.875 beam on cap | 8.25 cap flies | 8.75 pat, 8.875 cap on pig, 9.0 pat | 9.125 to 9.5 near SILENCE | 9.5 bell of the cap | 9.75 dog bolts | 10.0 hop, 10.25 landing | 10.75 toe on shell | 11.125 thud | 11.5 hands and knees | 11.625 sits down with a bump | 11.75 to 12.0 SILENCE, only wind | 12.125 dry small bell of the Marotte | 12.25 stick on the ground | 12.625 bright bell ("look!") | 12.875 breath in, 13.0 leap, whirr, bells to 13.25 | 13.375 landing | 13.5 a proud jingle, then NOTHING to 14.0 | 14.125 boots turn, 14.5 boots turn back | 14.625 the book goes up; steps of the carrier 14.625, 14.75, 14.875 | 15.0 one last bell as the arm sinks | 15.125 the spade goes on, far away (a stroke about every second), to the end of the wide view | 16.125 a creak of timber | 16.375 very small bell of the Marotte | 16.5 to 16.875 silence | 16.875 a low breath from the wood | 17.125 to 17.875 slow steps on grass, about one every three poses (17.125, 17.5, 17.875), the stick dragging with them | 18.0 he stops: wind, the far spade | 18.375 one step, a rustle | 18.45 to 18.95 dark whoosh of the trees

## Scans on screen (all recorded in research/sources as CC0 or Public domain, use "film")
Landscape: lathem_george_castle, lathem_martin_castle, lathem_patmos, lathem_christopher_river, bles_john_baptist_cleveland, bening_baptism, bening_flight_egypt, city_getty_ms51_walled, spinola_apr_milking, spinola_may_music, spinola_jun_sheep, spinola_jul_mowing, spinola_sep_plowing, spinola_nov_threshing.
Figures: weltchronik (the digger's head, through assets/cut/cast/wrk_crank), spinola_plough_sow, spinola_reaping, cleres_zenobia_triumph (horse), cleres_irene_painter, cleres_joanna (poet), cleres_flora_garden, cleres_ceres_fields, cleres_procession_women, shepherds_getty10, bening_villagers_church (dog). New: the white butterfly from border_isabella_8v_blue (CC0).
Paper: vellum_ljs225_endleaf. Shared puppets: Fool and Marotte, the snail (Bodleian Douce 366, CC BY-NC, needs its credit line), and the open hand of the Waver (assets/cut/cast/waver). The leaves of the closing plate are read from assets/cut/s03.

## Rebuild order
Last of all bake_r8.py (reads the back view of scene 12, assets/cut/s12/fool_back, and copies it; run it after bake_r7.py). The notes on rounds 7 and older below keep their own times.
bake1, 2, 3, bake_cast, patch4, bake4, patch5, bake5, bake6, bake_horse, bake_rim, patch6, cut6, cut7, bake7, bake8, bake_dog, rig1 to rig4, bake_strokes, bake9, then bake_fool2, bake_r2, bake_r3, bake_r4 (edges, digger, far, mend, towns, pins, wood; first argument is a scratch folder; mend only right after far), bake_r5 (far, blue, digger, leaf), bake_r6 (eyes, digger). bake_r5 blue and digger start from the round 4 pictures in out/versions/s02_dir2/plates and /builder1: after a new bake_r4, copy its far_ink.png and builder1 there first.
bake9 is the palette pass. It keeps each plate as it was in assets/plates/s02/_before9 and always starts from that copy: after re-running an earlier bake, delete the matching file there. bake6 and bake7 take wood grain from field2.png, so run them before bake9.
bake_r7.py last: it makes fool2/rig.json from fool2/rig_v2.json and the shared rig, the digger's faces head7_*.png and torso7_b.png, and the poet's armUp.png and bookUp.png.

## Decisions in round 8 (24 December, 05:50 to 06:15)
- Critic's worst problem: the exit was half a second, cut at the waist, with a tree slid over him. Now 1.6 s in the open: a wide full-length view, his back, a walk of seven poses, a stop with a look back, and the dark between two trunks.
- The wood is a place now, not a flat in screen coordinates: it stands in the world at zonec.WX, WY (scale WK) from 9.5 s on, and the camera really goes to it. At the end zoom 1/WK brings it to exactly the picture scene 03 opens on. closing4_bark.png is no longer used (two barks showed through each other).
- He has a back (assets/cut/s02/fool_back, scene 12's own back view plus the Marotte, and his face as the group 'lookback').
- The time: eight poses. Left out: one of the dog at the sheep, one of the digger staring, the pose upright on his knees, one on his seat (SKIP in scene.py), one of the hurt face, one of the rafters, two of the standing before the exit. zonec.LATE is 2.375 now.
- The new closed hands (kit.hands fists) on both Fools.
- The digger after his refusal: head8_away.png, a lost profile, instead of the pasted eyes. He digs with bigger strokes. The poet's book covers the dark patch under his chin and he shifts it as he reads.
- The great rock is hidden from 14.9 on (it looked over the roof in the wide view); no faded flowers on the path near the wood.

## Decisions in round 7 (24 December, 05:00 to 05:35)
- Found: nothing was half done. The code of 01:07 was the code of the video of 01:14; only the real forearms (01:24) were missing.
- Two clocks. dog.py and zonec.py are written in STORY time (scene 18 uses them too, so nothing in them has moved up to the landing). scene.py plays the story with warp(t): fifteen poses of waiting are left out one by one (SKIP): eight of the dog that waits for the page, one of the flying cap, one pat, one stare at the pig, four of the seated Fool. Film time = story time - 1.875 (zonec.LATE) from the landing on. Camera and wood are in film time.
- The time won went to the ending: the stillness and the refusals got 0.75 s more, his hurt face 0.75 s more before he looks at the roof, the way into the wood 0.375 s more.
- Real forearms everywhere. The hanging sleeve (read as a second forearm) and the greeting arm are gone from the rig. The pose on hands and knees and the first seat were set again for them.
- The bell on his near ear hangs away from his eye while we are close (TL, TM in zonec.py). The Marotte stands beside his face, not behind the bell.
- The digger's eyes are small and painted now, in all five faces; scene 18 gets them by itself.
- The hole at the digger's belt (where his left arm was taken off) is closed and the belt goes round (torso7_b.png).
- The dog runs in front of the snail when it bolts, not behind it.
- The cover of the poet's book has only lines, studs and a lozenge: no writing.
- cpu.py follows the camera when it goes in now; it still shows the wood wrongly.

## Decisions in round 6
- His face: from 16.5 (DROP) the Fool is drawn at depth z=-800 and the camera moves in (DOLLY in scene.py), so that he grows more than three times (his face is about 260 px high, a quarter of the frame) while the house stays small behind him and sharp. zonec.near() places him so that nothing jumps at the change. The wood is now drawn in screen coordinates, because the camera would otherwise move through it.
- Time for this came from the snail (salute 0.25 s earlier), from getting up (one pose less) and from the pause before the wood.
- New drawings (bake_r6.py): the Fool's eyes up to the side and down to the side (assets/cut/s02/fool2), the digger's glance (assets/cut/s02/cast4/builder1/head_look.png).
- The villagers lose a little light while the camera goes in, so that they do not pull harder than his face.
- The change of light at the start is about half as strong and takes three seconds (slow() in scene.py). From 0.6 to 2.2 the butterfly flies lower, over the dark furrows, under every hoof, and is drawn in front of the near grass there.

## Decisions in round 5
- The far planes keep their ink and get rounder outlines (no straight facets on the great rock) and fine brush strokes that follow the forms; they stand paler (flat .20 to .24). The dark tree like a balloon and a blue smear are gone from far_ink.
- The butterfly's wings meet at its body; its lane is further ahead of the dog and lower, over bare soil. The painted flowers on the grass are half as strong as in frame 0.
- The digger: softer beard, a painted hand (from the Fool's open hand, redder). The carrier waits on both feet and hitches his beam once at 6.0. The rope is tied round the post of the plough.
- Leaves are painted ones and come from the underside of the crown, two first (5.0), then a loose shower.
- The somersault was a knot of limbs: replaced by three clear poses.
- The wood waits almost still at the right while he walks to it, and moves off only when he is behind the tree.
- Aged paper edges (S.edge) are off in the first pose, so that frame 0 stays the picture scene 01 ends on.

## Decisions in round 4
- Frame 0 is the old one (difference from out/handover/s02_first.png: see "Frames" below). Everything new (ink, little cities, thin edges, the cloud) comes in between 0.04 and 1.1 s.
- Far planes: castle, rocks, cliff, hill and far bank are drawn over with fine ink (castle_ink, patmos_ink, cliff_ink, hill_ink, far_ink in assets/plates/s02). The smears of gold in the blue distance are gone; small sharp cities from the same two painters stand there (town0, town1). far_ink also lost three black holes, a tower edge and a half wiped spire that stood in the blue as hard vertical lines (bake_r4 mend). The old plates are untouched, so 06, 15 and 18 look as before; to match, load the *_ink files.
- assets/cut/s02/cast4 holds s02's figures with one thin old-paper edge; dog4 is the dog; house_half4 the house with an edge.
- The digger has a new head: the crank turner of the shared cast (wrk_crank, Weltchronik, already in the film) without his cap: pink bald skull, three faces. Scene 06 still shows the older head.
- The Fool (assets/cut/s02/fool2) has the brass pins on both shoulders and the shared open hand (show 'openL'). The older parts are in fool2/_before4.
- closing4.png: the wood is made of the trees of scene 03 (t_spin, t_left, t_main, leaf walls, crown); closing4_bark.png is engraved bark on the last trunk, gone at 18.84, before the last frame.
- While the camera is close on the snail (from 13.5) the villagers change places, out of frame.
- valley.py is unchanged. scene.py changes valley.ORDER while it draws and puts it back.

## Frames
- First frame: the same picture as out/handover/s02_first.png, pixel for pixel (still at 0.0). Not exported again.
- Last frame: exported again to out/handover/s02_last.png (still at 18.9583; the trunk is in the same place, at most 8 of 255 steps different from the picture before). In the finished video it lies on the first frame of out/scenes/s03.mp4 (24 Dec, 01:02) with a shift under 0.02 px.
- Video of round 8: out/scenes/s02.mp4, 456 frames, 19.000 s, 24 Dec, 06:14, full quality. First frame the same as in round 7 pixel for pixel; last frame within 8 of 255 steps of out/handover/s02_last.png as a still, and as near to the first frame of out/scenes/s03.mp4 (06:12) as round 7 was. Nothing exported again.
- Video of round 7 (now out/versions/s02_r1/s02.mp4), 456 frames, 19.000 s, 24 Dec, 05:31. First frame the same as in round 6 pixel for pixel; last frame the same picture (still at 18.9583 within 1 of 255 steps of out/handover/s02_last.png; in the videos only the noise of the compression differs). Nothing exported again.
- Video of round 6 (now out/versions/s02_last0/s02.mp4), 456 frames, 19.000 s, 24 Dec, 01:14. Its first frame lies on the last frame of out/scenes/s01.mp4 (24 Dec, 00:15) with a shift under 0.01 px.

## Decisions in round 3
- assets/cut/s02/cast3 holds s02's own copies of poet, painter and the two builders: thinner and darker cut edge, poet in old rose, carrier in sage green, so the painter is the one blue figure until the Fool comes. The shared cast is untouched, so scene 06 still shows them in blue. To match, load these folders instead of the cast rigs (same parts, same poses).
- Digger: new faces (calm, feel, see), torso with one free arm, a raised arm (show=('feel',), swap torso 'one'). His arm, eyes and mouth are new drawing. Carrier: face 'fright'.
- The horse team covers 88 units a second and the strides are matched to that. t=0 is the same.
- New files beside the old ones: clump_b3, patmos3 (without the pillar), closing3, tree_flora3 (roots). valley.py still points to the old ones, so 06, 15 and 18 look as before.
- The near branch, the shepherd on the far bank and half of the flowers are gone; no flowers on the path beyond x=1000.
- The Fool's stick is drawn a little longer when he stands and leans on it, so that it reaches the ground.
- Frame 0: same framing and positions; the only change is about 12 x 40 px in the top right corner, where the tip of the removed branch used to show. out/handover/s02_first.png was exported again.

## Weak spots
- The horse is still one drawing with moving legs. The sheep slide a little as they scatter.
- The first ten seconds are still full; the camera runs fast from 6.3 to 7.5 s and in the last half second.
- The camera draws back from his face in about 0.5 s (16.9 to 17.45): quick. In the pose at 17.125 he is a little larger than the ground he stands on.
- The two far castles repeat along the horizon in the wide view.
- The older bald-head faces with drawn eyes remain in the hat gag and in the first poses of his refusal. The poet's raised sleeve is still cleaner than his robe.
- Pale paper shows under the Fool's chin and in the curl of the Marotte's crest: shared drawings.
- The zigzag on his gold cuffs belongs to the shared rig.

## Moved in round 7 (ALREADY in the sound; kept for the record)
Nothing before 5.4 has moved, and nothing after 18.46.
was moved: 5.625 -> 5.5, dog stops
was moved: 6.0 -> gone, the carrier hitches his beam
was moved: 6.625 -> 5.875, page lands
was moved: 6.875 -> 6.0, dog leaps; 7.0 -> 6.125 grabs; 7.375 -> 6.375 runs off
was moved: 8.25 -> 7.25, dog between the legs; 8.5 -> 7.5 grunt; 9.0 -> 8.0 beam on cap; 9.375 -> 8.375 cap flies (this stretch is 1.0 s earlier)
was moved: 10.0 -> 8.875, first pat on the head; 10.125 -> 9.0 cap on pig; 10.5 -> 9.25 he sees it
was moved: 11.125 -> 9.75, bell, the Fool looks round the corner; 11.375 -> 10.0 dog bolts; 11.625 -> 10.25 hop; 11.875 -> 10.5 landing
was moved: 12.375 -> 11.0, toe on shell; 12.75 -> 11.375 thud; 13.125 -> 11.75 hand and knees; 13.375 -> 12.0 sits down
was moved: 14.125 -> gone, small bell of the greeting (no greeting any more; a nod without sound at 12.5)
was moved: 14.625 -> 12.75, stick on the ground, he gets up
was moved: 15.0 -> 13.125, "look!"; 15.375 -> 13.5 leap; 15.75 -> 13.875 landing; 15.875 -> 14.0 there he stands
was moved: 16.0 -> 14.0, the spade stops; 16.375 -> 15.625 the spade goes on
was moved: new at 14.625 and 15.0, the digger turns round and back; new at 15.125, the poet's book goes up; new 15.125 to 15.4, the carrier walks away
was moved: 16.625 -> 15.5, last bell, the arm sinks
was moved: 16.75 -> 15.625, his hurt face (now to 16.875)
was moved: 17.25 -> 16.875, creak of the roof
was moved: 17.625 -> 17.25, small bell of the Marotte
was moved: 18.1 -> 17.75, breath from the wood; 18.125 -> 18.0 first step

## Moved events (round 8; from the times of round 7, which the sound has now, to the times of this version)
Nothing before 3.0 has moved, and nothing after 18.75.
MOVED: 3.375 to 9.375 -> all 0.125 earlier (dog leaps 3.25, painter 4.0, tree 4.875, page lifts 5.25, lands 5.75, dog leaps 5.875, grabs 6.0, off 6.25, legs 7.125, grunt 7.375, beam on cap 7.875, cap flies 8.25, first pat 8.75, cap on pig 8.875, he sees it 9.125)
MOVED: 9.75 to 11.75 -> all 0.25 earlier (bell and the Fool round the corner 9.5, dog bolts 9.75, hop 10.0, landing 10.25, toe on shell 10.75, thud 11.125, hands and knees 11.5)
MOVED: 12.0 -> 11.625, sits down with a bump
MOVED: 12.25 to 15.625 -> all 0.5 earlier (eye to eye 11.75, dry look 12.125, stick 12.25, "look!" 12.625, leap 13.0, landing 13.375, there he stands 13.5, digger 14.125 and 14.5, book and carrier 14.625, last bell 15.0, hurt face and spade from 15.125)
MOVED: 16.125 -> 15.5, blink
MOVED: 16.875 -> 16.125, creak of the rafters
MOVED: 17.25 -> 16.375, small bell of the Marotte
MOVED: 17.75 -> 16.875, breath from the wood
MOVED: 18.0 -> 17.125, first step; steps to 17.875, he stops at 18.0
MOVED: new at 18.0 to 18.25, he stands and looks back: wind only
MOVED: 18.25 -> 18.45, the first trunks cross the lens
