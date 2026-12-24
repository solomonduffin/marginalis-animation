# s04 THE RELIC, 20 s

## After blind critic round 1, 24 December, 05:29 (holds over everything below)
- **The last shot is new (17.5-20), cause and effect in one view, near.** 17.5 the ring he has worn since it was drawn (full size), the painted child on the wall just outside it, the violet star low at the right edge, still there from the face shot. 18.0-18.375 four squeezes, the ring is at 78 percent, the star goes out at 18.25. 18.5 he curls up; 18.5-18.875 he pushes and the line crawls to the child, which holds it back with its hands (18.5-18.75); the hand that is through the line is grey first; 18.875 he breaks out like a star, the ring springs over the child. Inside the line the child has no colour: `INSIDE` masks a bone-grey copy of it over the dark. 19.0-19.125 flower and cat reach after it, too late; 19.375 its arms fall, it looks up at him, he looks away. 18.95-19.83 the camera goes back to the frame that scene 05 starts with (ring centre (0,-40), radius 330, plain FLOAT).
- `ending(p)` holds his poses, `tight(t)` the ring, `game(t)` the painted ones, `FEND` their places in this shot (the child is a third larger), `visitor()` the star in the room.
- **The face (13.875-17.5):** three bodies instead of one: wonder upright; 15.625 he hunches forward over it, open hand bent in; 16.5 he shrinks back from the violet star, open hand before him. The fist is further from his head, so cock, hinge and fist are three things.
- **The star comes first:** 16.375 it unfolds and wipes off the grin, 16.65 its light reaches his cheek, both stay until the cut at 17.5; the eye stays on it.
- 5.4-6.5: the camera rises later, so he is in the picture down to his shoes while he climbs.
- Chips of stone are seen only from the moment they break off (no more rubble in the air at 1.5-6.4). No glints of water after the touch. The floor shot fades into the dark at the left edge.
- Old version: out/versions/s04_r1_0529.

## Last round, 24 December, 04:35 to 05:10 (holds over older lines below)
- **One pair of arms in the whole scene.** Close shots (motley2, motley2s, motley2g): bake_arm.py, the fist of the card painter with a wrist, growing out of the forearm sleeve with the rope cuff. Wide shots (motley_w): the same drawings, bake_wide.py, with the dark ink edge the small figure has. Lengths and angles are those of the shared rig of 01:24, so FLOAT in the last frame is FLOAT in s05 (fist 3 to 4 px further out). The gold cuff that read as letters is gone everywhere.
- Order of the bakes: bake_touch, bake_clutch, bake_eyes, bake_arm, bake_wide, bake_wear. bake_fist.py is no longer used.
- Groups of motley_w: `openL` long reaching arm with open hand (climb and lift-off), `openS` short arm with open hand (from the ring to 18.125), without a group the hand is a fist: it closes at 18.125, when the compass pulls.
- 2.625-3.875: he holds the stick upright beside him, so that her face and his fist are in the picture.
- 5.875-6.375, the climb: his hand lies on the top of the first finger in all three poses (solve_climb.py), a foot pushes against the stone.
- 6.5-9.5: masonry behind his hand instead of a black hole.
- 9.5 he stands on the knuckle, 9.625 his knees give, 9.75 he is off it.
- 9.5-12.75: the camera goes left, so ring and painted ones fill the picture. After the ring is lit the stone hand and the right wall sink into the dark; in the last wide roots hang across the finger. In the floor shot the hand is still seen.
- 11.5-11.9: he looks after the falling stick, his empty hand still open to that side.
- The ragged shadow between the back wall and the pier (bake_wear.py) replaces the ruled edge.
- 15.5-16.5: the orange comes as firelight from below left, over the wall first; no more switch.
- 16.4: the violet light falls on his cheek and wipes off the grin; 16.625 the crystal unfolds (now flat washes with pen lines, `folded()`), then only the one eye moves.
- 18.875: the ring springs outward and takes the child in; it throws up its arms, then hides its eyes, then looks.
- The ring line has breaks, swells and sparks of gold leaf. In the face shot it is off centre, no halo.

## Sources (all cleared for film in research/sources/architecture.jsonl)
- `ruin_piranesi_maecenas_vault` (CC0, Art Institute of Chicago): the whole room, cut into far wall, right wall, left wall and floor. Piranesi's little people and lettering were removed.
- `ruin_piranesi_apollo` (CC0): the big column. `column_piranesi_severus` (CC0): drum and block.
- `hand_constantine_thumb` (public domain, Musei Capitolini): the stone hand. It is relit and redrawn as an engraving (bake_hand.py), so it belongs to the same print as the walls.
- Marotte, compasses: shared cast, unchanged. Fool: the shared rig with redrawn joints (bake_fool.py writes assets/cut/s04/motley): whole blue sleeve with a round shoulder cap, stitched seam and gold button; soft elbow; a slit in the hanging sleeve for the hand; feathers of cap and hood run into each other; a second pair of shoes that stand flat (`show='flat'`).
- Painted figures and hand stencils: my own drawing (bake_figs.py). Rock art scans were looked at only. No Wandjina, no copied figure.
- Close and wide shots: open hand and forearms from the card painter (`cloisters_king_nooses`, `cloisters_knave_tethers`, CC0, cut for s13); the fist is the one on the Fool's own card, lines traced once more (bake_arm.py); the clutching painted hand and the eye are my own drawing (bake_clutch.py).
- Roots, pebbles, light, ring: drawn by code.

## Decisions
- Every set piece exists twice, in cold daylight and in grey, so the gold ring really relights the room.
- Painted ones (round 2): a leaf, a fish-owl, a flower with a vine, an acorn. Invented, close to no real people. Their one mood is worry: they warn.
- Game: they look 1.25-2.0; 2.875-3.5 in a closer shot (2.625-3.875), eyes open one by one behind his head, the third one shuts a pose late; 4.0-4.5.
- 6.5-9.5, the turning point in one close shot, `touch()`. 6.5 his open hand rises; 6.75 a painted arm comes off the wall; 6.875 it pulls his sleeve; 7.125-7.625 the child and the Marotte shake their heads, he looks at the child; 7.625 only his eyes go back to the light; 7.75-8.0 he goes on against the pull; 8.125-8.625 his bare finger is on the point, nothing moves; 8.625 the light runs down the leg and the eye in the hole of the leg opens (slit; 8.875 half; 9.0 wide); 8.95 a first ring of light runs out over the wall, the child lets go and shuts its eyes; 9.25 he stares at the open eye. `told()` turns the real time into the old pose numbers.
- The hole in the leg of the compass is in the original object. In this shot only it carries a closed lid (assets/cut/s04/eye0-3.png, my drawing in the line of the engraving).
- Clock: from 9.5 to 13.875 the functions run on t - 0.875 (`SH`). The face (13.875-17.75) has its own clock `cclock()`; its poses are in `cpose()`. The last wide (17.75-20) runs on real time. The climb leaves out two resting poses (`climb()`).
- The compasses draw the circle: 9.5-9.75 they swing out of the stone fist round their glowing point, plant the other leg in the middle, walk round 9.75-11.175, now CLOCKWISE (the other way they stood upright like a letter A). Smooth 24 fps, because the power moves them. Then the stick falls (11.5), two poses later they come to his hand (11.75-12.375).
- 11.125 he curls up, 11.25 opens into FLOAT on the snap.
- The face, 13.875-17.75: both arms go up beside the head, one open hand, one fist with the compasses. 'mad' for 15.625-16.375 only (6 poses).
- The crystal, 16.625-17.425 (0.8 s, one size). His face is still from 16.5 on (sad brows, wobbling mouth). Only the ringed eye at screen right moves: half way at 16.75, down to the crystal 16.875-17.375, back at 17.5 (bake_eyes.py). The cheek on that side, the sleeve and the coat turn violet as long as it is there.
- 17.75-20, the last wide, 2.25 s: 18.0-18.5 the compass jerks his arm, the ring tightens, he looks at his own hand; 18.375-18.75 the painted ones hide their faces one by one; 18.875 the ring springs out over the child; 19.0-19.375 they peep. Sway is 0 from 19.625: the last frame is plain FLOAT.
- Daylight on the small Fool (0-6.5 s) and in the closer shot: `daylight()` paints the whole puppet as one sheet, dark on the side away from the hole in the roof, and lays his real outline as a shadow on the floor, down to the left. A pool of daylight lies on the floor so that the shadow is seen.
- Sharpness: the engravings are read softer (`SOFT`), post sharpen is off. Measured: fine detail .061-.073 of the local tone, was .10-.126; the neighbours have .04-.05.
- Gold light on puppets goes through `solid()`: one sheet, so no joint shines through another.
- The small Fool of the wide shots is motley_w (dark ink edge), tinted by the room; the close ones use motley2s (stick) and motley2g (compass). solve_touch.py finds the angles of the reaching arm.
- Steps are measured with the puppet (path()), so the standing foot does not slide. `posecheck.py` draws poses on the CPU. `reach.py` solves the touch.

## Sound cues
| time | cue |
|---|---|
| 0.0 | near silence, one small high tone for the glint |
| 0.1-1.5 | room breathes in; low air, far water |
| 0.25-1.9 | tiptoe steps, one every half second; tiny dry scrape at 1.25 as painted eyes open |
| 2.0 | he turns: scrape stops dead |
| 2.75, 5.4 | a water drop lands (it leaves the root 1.05 s earlier) |
| 2.625 | cut closer |
| 2.875, 3.0, 3.125 | three small scrapes, eyes opening one after another; 3.125 Marotte gasps |
| 3.5 | he whips round: stops. 3.625 one late scrape |
| 3.875 | cut wide, tiptoe again |
| 4.0-4.5 | scrape and many fingers stretching |
| 4.5 | he spins round: silence, held to 5.0 |
| 5.0-5.5 | running steps |
| 5.625 / 5.75 | leaps / lands on the block |
| 6.0-6.25 | hangs from the little finger, kicks |
| 6.375 | lands on the first knuckle |
| 6.5 | CUT CLOSE: near silence, the small high tone of the glint, closer |
| 6.75 | a painted arm peels off the wall: dry scrape |
| 6.875 | it grabs his sleeve: cloth pulled tight, all his bells jangle once |
| 7.125, 7.25, 7.375, 7.5 | the child shakes its head: four small scrapes, the Marotte's bells with them: no, no, no, no |
| 7.75-8.0 | he goes on: cloth stretches, creaks |
| 8.125-8.625 | THE TOUCH: TOTAL SILENCE, cut every sound including air and water |
| 8.625 | the light runs down the leg (0.25 s, rising); an eyelid of metal scrapes open, 8.625, 8.875, 9.0 |
| 8.95 | first ring of light runs out over the wall (gone at 9.4): one deep soft breath |
| 9.0 | he is thrown back, bells; the painted hand lets go. 9.25 he stares: hold |
| 9.5 | CUT WIDE. 9.5-9.75 metal scrapes out of stone; 9.75 one hard tick as the leg lands |
| 9.75-11.175 | the compasses draw the ring: one pure rising tone |
| 9.5-10.5 | pebbles lift, dry rattle |
| 11.3 | ring closes: the big gold chord, light flash |
| 11.5 | the Marotte slips |
| 11.875, 12.125, 12.5 | wood on stone, three knocks on the fingers |
| 12.375 | the compasses land in his hand: metal ring |
| 12.75 | cut to the floor |
| 12.875, 13.125, 13.375 | hits the floor: loud, less, last |
| 13.875 | cut to the face, chord muffled |
| 14.125 / 14.25 | blink / eyes snap to gold: small bright click |
| 14.75 | cock's head rears up: one crow, not loud |
| 15.125 | laugh, shoulders jump at 15.125, 15.375 |
| 15.625-16.375 | mad: chord goes sour for exactly 0.75 s, then clean again |
| 16.625-17.425 | the outsider: a smooth, wrong, reversed sound, very small, cut hard |
| 16.875 / 17.5 | one eye rolls down to it / back: two tiny dry clicks |
| 17.75 | wide |
| 18.0, 18.125, 18.25, 18.375 | the compass jerks his arm: four short metal wrenches, ring groans; 18.375-18.75 four scrapes as they hide |
| 19.0-19.375 | four tiny scrapes: they peep out |
| 19.7-20.0 | hold on the ring |

## Weak spots
- 0-2.6 s: he is still small in the wide shot.
- 1-5.5 s: his shadow on the floor is clear at 2.25 and 5.25; in between the dark plants printed in the Piranesi floor break it up. At 4.5-5.0 his chest is only a little darker on the far side; the arm and leg are clearly dark.
- 18.125: his open left hand becomes a fist in one pose (s05 starts with the fist).
- 9.75-11.0: compass, stick and Fool still cross each other for some poses.
- 6.0-6.4: he is small and his feet leave the picture at the bottom.
- 12.625 to 12.75: the stick is small in one shot and huge in the next.
- At 11.1 and 12.0 the compass stands upright for one pose.
- Old versions: out/versions/s04_last0 (04:36, video of 01:04 and the code as found), out/versions/s04_r3 (00:10, before the shadows and the raised blue arm), out/versions/s04_r1, out/versions/s04_dir2 (21 s, video and code).
- The rows of the table from 16.625 on are changed by the lines below.

MOVED: 16.625 -> 16.375, the violet star unfolds (its smooth reversed sound starts)
MOVED: 17.425 -> 18.25, the star goes out (seen in the wide shot too; if its sound must stay short, let it fade after 17.5)
MOVED: 17.5 (eye rolls back) -> no longer happens, take that click out
MOVED: 17.75 -> 17.5, cut to the last shot
MOVED: 18.375-18.75 four scrapes as they hide -> 18.625 one scrape (the leaf hides)
NEW: 18.5-18.875 he strains, the ring crawls outward: low metal groan rising; two small painted hands scrape on it
SAME: 18.0, 18.125, 18.25, 18.375 four wrenches; 18.875 the ring springs out (now the strongest hit of the shot: give it a thud and let one voice of the chord go out with the child's colour at 18.95)
MOVED: 19.0-19.375 four scrapes as they peep -> 19.0 and 19.125 two dry scrapes, flower and cat reach after the child

THE PEAK (24 December, 06:20), three lines:
- 18.5-19.625 is now a close shot of the child, `peak()` in scene.py (art: bake_peak.py -> assets/cut/s04/pk_*.png, assets/plates/s04/pkwall.png; own drawing in the manner of bake_figs.py, plaster from the hatching of the same Piranesi print). The line stops at its fingers 18.86, breaks through 18.875, takes hand and arm by 19.0, the face 19.0-19.21, eyes wide open; grey until 19.625; the flower reaches after it (19.0), its hand goes grey 19.25, it looks at it 19.375, snatches it back 19.5; he laughs in the dark at the right edge and does not look. 19.625 cut to the wide. Frame 0 and frame 479 are pixel for pixel the old ones.
- SOUND: all hits stay (18.0-18.375 wrenches, 18.5 groan, 18.875 thud, 18.95 one voice goes out, 19.0 and 19.125 scrapes). Only different: at 18.625 the leaf is no longer in the picture (that scrape may stay, quiet, or go), and the two scrapes 19.0 and 19.125 are both the flower now. New picture cuts: 18.5 and 19.625.
- Weak: from 19.75 the flower's hand is red inside the ring (the locked last frame has it so); the last wide is only 0.375 s; near shot 17.5-18.5 untouched except that the child keeps its arms down from 18.0 and he is curled up one pose earlier (18.375). Old version: out/versions/s04_peak.

THE GREY CHILD (24 December, 10:07), holds over the lines above:
- The close shot is now 18.0-19.625 (was 18.5-19.625), everything in it 0.5 s earlier; `PKS` in scene.py: the numbers in pline, pchild, pflower, pflakes are 0.5 more than the film time. The half second goes to the grey child: fully grey in the picture from 18.75 to 19.625 (0.875 s, was 0.375). It is taken from the wide 17.5-18.0 (was 1.0 s): three squeezes instead of four.
- Flower and child hold hands from 17.625 and in the close shot from its first frame. The line runs right through the joined hands (18.79-18.87); at 18.875 they are apart, the flower's red hand open outside the line, the child's grey one inside. 18.75 the child looks at its grey hand, 18.875 it holds it before its face, 19.125 it lowers it and looks up at him, still until the cut. He laughs and does not look.
- Art: bake_grey.py -> assets/cut/s04/pg_*.png and pk_hD_hand, pk_hD_up, pk_hD_us (not used) .png; own drawing with the brush of bake_peak.py; no new source. The older pk_D_*, pk_C_* bodies are loaded but no longer used.
- Not changed: 0-17.5 and 19.625-20. Old version: out/versions/s04_heart.

MOVED: 18.0, 18.125, 18.25, 18.375 four wrenches -> 17.625, 17.75, 17.875 three wrenches
MOVED: 18.25 -> 17.84, the star goes out (fades 17.76-17.92)
MOVED: 18.5 -> 18.0, cut to the close shot; he strains, the ring crawls, metal groan (18.0-18.36)
MOVED: 18.68, 18.78 -> 18.18, 18.28, small painted hand scrapes on the line
MOVED: 18.875 -> 18.375, the ring springs out: thud
MOVED: 18.95 -> 18.45, one voice of the chord goes out
MOVED: 19.0, 19.125 -> 18.5, 18.625, the line runs over arm and face
MOVED: 19.21 -> 18.71, the child is fully grey: nearly silent from here until the cut at 19.625
MOVED: 19.5 (flower snatches back its hand) -> 18.875, the two hands are parted; very small. After it nothing sounds until 19.625
SAME: 17.5 cut to the last wide shot, 19.625 cut to the wide, 20.0 end
