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
- NEW 6.5-9.0, the turning point in one close shot, `touch()`. 6.5 his open hand rises; 6.75 a painted arm comes off the wall; 6.875 it pulls his sleeve; 7.125-7.625 the child and the Marotte shake their heads, he looks at the child; 7.625 only his eyes go back to the light; 7.75-8.0 he goes on against the pull; 8.125 his bare finger is on the point, nothing moves; 8.5 the light runs down the leg and the eye in the hole of the leg opens (slit, half, wide at 8.75); a first ring of light runs out over the wall, the child lets go and shuts its eyes.
- The hole in the leg of the compass is in the original object. In this shot only it carries a closed lid (assets/cut/s04/eye0-3.png, my drawing in the line of the engraving).
- Clock: from 9.0 to 13.375 the functions run on t - 0.375 (`SH`). The face (13.375-17.125) has its own clock inside `close()`. The climb leaves out two resting poses (`climb()`).
- The compasses draw the circle: 9.0-9.25 they swing out of the stone fist round their glowing point, plant the other leg in the middle, walk round 9.25-10.675, now CLOCKWISE (the other way they stood upright like a letter A). Smooth 24 fps, because the power moves them. Then the stick falls (11.0), two poses later they come to his hand (11.25-11.875).
- 10.625 he curls up, 10.75 opens into FLOAT on the snap.
- 17.5-18.375: the compass jerks his arm, the ring tightens, he looks at his own hand; the painted ones hide their faces and then peep. 18.75 he smiles again. Sway is 0 from 19.75: the last frame is plain FLOAT.
- The face 'mad' is on screen for 15.125-15.875 only (6 poses).
- Sharpness: the engravings are read softer (`SOFT`), post sharpen is off. Measured: fine detail .061-.073 of the local tone, was .10-.126; the neighbours have .04-.05.
- Gold light on puppets goes through `solid()`: one sheet, so no joint shines through another.
- The small Fool of the wide shots is motley_w (dark ink edge), tinted by the room; the close ones use motley2 (whole shoulder, open hand, sleeve that can be pulled). bake_touch.py first, then `bake_clutch.py 165,215 320,-235 check.jpg`, then `bake_fist.py`. In the wide shots he has the same bare left hand (`openL`) from 5.625 to 10.6; from the snap into FLOAT on he has the tasselled sleeve that s05 starts with. solve_touch.py finds the angles of the reaching arm.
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
| 8.125-8.5 | THE TOUCH: TOTAL SILENCE, cut every sound including air and water |
| 8.5 | the light runs down the leg (0.2 s, rising); an eyelid of metal scrapes open, 8.5, 8.625, 8.75 |
| 8.7 | first ring of light runs out over the wall: one deep soft breath |
| 8.75 | he is thrown back, bells; the painted hand lets go |
| 9.0 | CUT WIDE. 9.0-9.25 metal scrapes out of stone; 9.25 one hard tick as the leg lands |
| 9.25-10.675 | the compasses draw the ring: one pure rising tone |
| 9.0-10.0 | pebbles lift, dry rattle |
| 10.8 | ring closes: the big gold chord, light flash |
| 11.0 | the Marotte slips |
| 11.375, 11.625, 12.0 | wood on stone, three knocks on the fingers |
| 11.875 | the compasses land in his hand: metal ring |
| 12.25 | cut to the floor |
| 12.375, 12.625, 12.875 | hits the floor: loud, less, last |
| 13.375 | cut to the face, chord muffled |
| 13.625 / 13.75 | blink / eyes snap to gold: small bright click |
| 14.25 | cock's head rears up: one crow, not loud |
| 14.625 | laugh, shoulders jump at 14.625, 14.875 |
| 15.125-15.875 | mad: chord goes sour for exactly 0.75 s, then clean again |
| 16.125-16.875 | the outsider: a smooth, wrong, reversed sound, very small, cut hard |
| 17.125 | wide |
| 17.5, 17.625, 17.75, 17.875 | the compass jerks his arm: four short metal wrenches, ring groans; 17.875-18.25 four scrapes as they hide |
| 18.75-19.125 | four tiny scrapes: they peep out |
| 19.7-20.0 | hold on the ring |

## Weak spots
- 0-2.6 s: he is still small in the wide shot.
- 9.0-10.0: compass, stick and Fool are small and cross the painted ones.
- At 10.6 and 11.5 the compass stands upright for one pose.
- Old versions: out/versions/s04_r1, out/versions/s04_dir2 (21 s, video and code).

## State at the pause (00:15, 24 December)
- Done: out/scenes/s04.mp4 (00:10) is the version with the close touch shot; scene.py is unchanged since then and runs.
- Half done: nothing.
- Next: close-up arms up with both hands by the head; shadow side and cast shadow in the wide shots; eye alone goes down to the crystal; last wide 2.3 s; violet on the cheek.
