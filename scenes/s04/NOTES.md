# s04 THE RELIC, 20 s

## Sources (all cleared for film in research/sources/architecture.jsonl)
- `ruin_piranesi_maecenas_vault` (CC0, Art Institute of Chicago): the whole room, cut into far wall, right wall, left wall and floor. Piranesi's little people and lettering were removed.
- `ruin_piranesi_apollo` (CC0): the big column. `column_piranesi_severus` (CC0): drum and block.
- `hand_constantine_thumb` (public domain, Musei Capitolini): the stone hand. It is relit and redrawn as an engraving (bake_hand.py), so it belongs to the same print as the walls.
- Marotte, compasses: shared cast, unchanged. Fool: the shared rig with redrawn joints (bake_fool.py writes assets/cut/s04/motley): whole blue sleeve with a round shoulder cap, stitched seam and gold button; soft elbow; a slit in the hanging sleeve for the hand; feathers of cap and hood run into each other; a second pair of shoes that stand flat (`show='flat'`).
- Painted figures and hand stencils: my own drawing (bake_figs.py). Rock art scans were looked at only. No Wandjina, no copied figure.
- Close shots: open hand and forearm from the card painter (`cloisters_king_nooses`, `cloisters_knave_tethers`, CC0, cut for s13); the right fist, the clutching painted hand and the eye are my own drawing (bake_fist.py, bake_clutch.py).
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
- The face, 13.875-17.75: both arms go up beside the head. The left one is the open hand of the shared rig (`openL`), the right one holds the compasses. 'mad' for 15.625-16.375 only (6 poses).
- The crystal, 16.625-17.425 (0.8 s, one size). His face is still from 16.5 on (sad brows, wobbling mouth). Only the ringed eye at screen right moves: half way at 16.75, down to the crystal 16.875-17.375, back at 17.5 (bake_eyes.py). The cheek on that side, the sleeve and the coat turn violet as long as it is there.
- 17.75-20, the last wide, 2.25 s: 18.0-18.5 the compass jerks his arm, the ring tightens, he looks at his own hand; the painted ones hide their faces and then peep. 19.0 he smiles again. Sway is 0 from 19.625: the last frame is plain FLOAT.
- Daylight on the small Fool (0-6.5 s) and in the closer shot: `daylight()` paints the whole puppet as one sheet, dark on the side away from the hole in the roof, and lays his real outline as a shadow on the floor, down to the left. A pool of daylight lies on the floor so that the shadow is seen.
- Sharpness: the engravings are read softer (`SOFT`), post sharpen is off. Measured: fine detail .061-.073 of the local tone, was .10-.126; the neighbours have .04-.05.
- Gold light on puppets goes through `solid()`: one sheet, so no joint shines through another.
- The small Fool of the wide shots is motley_w (dark ink edge), tinted by the room; the close ones use motley2 (whole shoulder, open hand, sleeve that can be pulled). bake_touch.py first, then `bake_clutch.py 165,215 320,-235 check.jpg`, then `bake_fist.py`. In the wide shots he has the same bare left hand (`openL`) from 5.625 up to the cut to the last wide (17.75); there he has the tasselled sleeve that s05 starts with. solve_touch.py finds the angles of the reaching arm.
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
- 17.75: at the cut his left arm changes from the open hand (face shot) to the tasselled sleeve, because s05 starts with the sleeve.
- 9.5-10.5: compass, stick and Fool are small and cross the painted ones.
- At 11.1 and 12.0 the compass stands upright for one pose.
- Old versions: out/versions/s04_r3 (00:10, before the shadows and the raised blue arm), out/versions/s04_r1, out/versions/s04_dir2 (21 s, video and code).
