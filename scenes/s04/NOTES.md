# s04 THE RELIC, 21 s

## Sources (all cleared for film in research/sources/architecture.jsonl)
- `ruin_piranesi_maecenas_vault` (CC0, Art Institute of Chicago): the whole room, cut into far wall, right wall, left wall and floor. Piranesi's little people and lettering were removed.
- `ruin_piranesi_apollo` (CC0): the big column. `column_piranesi_severus` (CC0): drum and block.
- `hand_constantine_thumb` (public domain, Musei Capitolini): the stone hand. It is relit and redrawn as an engraving (bake_hand.py), so it belongs to the same print as the walls.
- Marotte, compasses: shared cast, unchanged. Fool: the shared rig with redrawn joints (bake_fool.py writes assets/cut/s04/motley): whole blue sleeve with a round shoulder cap, stitched seam and gold button; soft elbow; a slit in the hanging sleeve for the hand; feathers of cap and hood run into each other; a second pair of shoes that stand flat (`show='flat'`).
- Painted figures and hand stencils: my own drawing (bake_figs.py). Rock art scans were looked at only. No Wandjina, no copied figure.
- Roots, pebbles, light, ring: drawn by code.

## Decisions
- Every set piece exists twice, in cold daylight and in grey, so the gold ring really relights the room.
- Painted ones (round 2): a leaf, a fish-owl, a flower with a vine, an acorn. Invented, close to no real people. Their one mood is worry: they warn.
- Game: they look 1.25-2.0; 2.875-3.5 in a closer shot (2.625-3.875), eyes open one by one behind his head, the third one shuts a pose late; 4.0-4.5.
- Touch (8.0-8.5): he stands on the toe of one shoe on the knuckle, stretched, and the world stops.
- The compasses draw the circle: 8.5-8.875 they swing out of the stone fist round their glowing point, plant the other leg in the middle, walk round 8.875-10.3. Smooth 24 fps, because the power moves them. Then the stick falls (10.625), two poses later they come to his hand (10.875-11.5).
- 10.25 he curls up, 10.375 opens into FLOAT on the snap.
- 18.25-19.125: the compass jerks his arm, the ring tightens, he looks at his own hand; the painted ones hide their faces and then peep. 19.5 he smiles again. Sway is 0 from 20.75: the last frame is plain FLOAT.
- The face 'mad' is on screen for 15.0-15.75 only (6 poses).
- Steps are measured with the puppet (path()), so the standing foot does not slide. `posecheck.py` draws poses on the CPU. `reach.py` solves the touch.

## Sound cues
| time | cue |
|---|---|
| 0.0 | near silence, one small high tone for the glint |
| 0.1-1.5 | room breathes in; low air, far water |
| 0.25-1.9 | tiptoe steps, one every half second; tiny dry scrape at 1.25 as painted eyes open |
| 2.0 | he turns: scrape stops dead |
| 2.75, 5.4, 7.4 | a water drop lands (it leaves the root 1.05 s earlier); the drop that falls at 7.5 never lands, it hangs |
| 2.625 | cut closer |
| 2.875, 3.0, 3.125 | three small scrapes, eyes opening one after another; 3.125 Marotte gasps |
| 3.5 | he whips round: stops. 3.625 one late scrape |
| 3.875 | cut wide, tiptoe again |
| 4.0-4.5 | scrape and many fingers stretching |
| 4.5 | he spins round: silence, held to 5.0 |
| 5.0-5.5 | running steps |
| 5.5 / 5.75 | crouch / lands on the block |
| 6.0-6.25 | hangs from the little finger, kicks |
| 6.375, 6.625 | lands on knuckle, lands on next knuckle |
| 7.375-7.75 | Marotte's bells: no, no, no |
| 7.8 | crouch |
| 8.0-8.5 | the touch: TOTAL SILENCE, cut every sound including air and water |
| 8.5-8.875 | metal scrapes out of stone; 8.875 one hard tick as the leg lands |
| 8.875-10.3 | the compasses draw the ring: one pure rising tone |
| 8.5-9.6 | pebbles lift, dry rattle |
| 10.45 | ring closes: the big gold chord, light flash |
| 10.625 | the Marotte slips |
| 11.0, 11.25, 11.625 | wood on stone, three knocks on the fingers |
| 11.5 | the compasses land in his hand: metal ring |
| 11.875 | cut to the floor |
| 12.0, 12.25, 12.5 | hits the floor: loud, less, last |
| 13.0 | cut to the face, chord muffled |
| 13.375 / 13.5 | blink / eyes snap to gold: small bright click |
| 14.0 | cock's head rears up: one crow, not loud |
| 14.375 | laugh, shoulders jump at 14.375, 14.625, 14.875 |
| 15.0-15.75 | mad: chord goes sour for exactly 0.75 s, then clean again |
| 16.125-16.71 | the outsider: a smooth, wrong, reversed sound, cut hard |
| 17.0 | wide |
| 18.25, 18.375, 18.5, 18.625 | the compass jerks his arm: four short metal wrenches, ring groans; 18.5 on, four scrapes as they hide |
| 19.375-20.125 | four tiny scrapes: they peep out |
| 20.6-21.0 | hold on the ring |

## State after round 1 of the gauntlet
- out/preview/s04.mp4 is the new version (960x540, all 504 frames). out/scenes/s04.mp4 is still the OLD one: run `python render.py s04 --final` (about 20 s of GPU).
- One change made after the preview: a smaller violet glow round the outsider, so that it does not light the edge of the pier.
- bake_fool.py reads the forearm from out/versions/fool_v1 (the sleeve before the shared slit was cut); the gold pins come from the shared puppet.
- Old plates and painted figures: out/versions/s04_r1/plates and /cut.

## Weak spots
- 0-2.6 s: he is still small in the wide shot.
- The raised right arm of the Marotte hand is a hanging sleeve with a slit; close up the fist is still an oval cut-out.
- 17-18.2 s: a quiet second before the compass jerks.
- The third painted figure is crossed by the ring in the last shot.
