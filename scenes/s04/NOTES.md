# s04 THE RELIC, 21 s

## Sources (all cleared for film in research/sources/architecture.jsonl)
- `ruin_piranesi_maecenas_vault` (CC0, Art Institute of Chicago): the whole room, cut into far wall, right wall, left wall and floor. Piranesi's little people and lettering were removed.
- `ruin_piranesi_apollo` (CC0): the big column. `column_piranesi_severus` (CC0): drum and block.
- `hand_constantine_thumb` (public domain, Musei Capitolini): the stone hand. It is relit and redrawn as an engraving (bake_hand.py), so it belongs to the same print as the walls.
- Fool, Marotte, compasses: shared cast, unchanged.
- Painted figures and hand stencils: my own drawing (bake_figs.py). Rock art scans were looked at only. No Wandjina, no copied figure.
- Roots, pebbles, light, ring: drawn by code.

## Decisions
- Every set piece exists twice, in cold daylight and in grey, so the gold ring really relights the room.
- Game: they look 1.25-2.0, 2.875-3.375 (the third one is a pose late, 3.5), 4.0-4.5. A fourth round at 18.5: he looks, they freeze with eyes shut, then give in one by one from 19.375 and cheer.
- Touch: he hops, meets the tip in mid air, and the world stops with him hanging there. He never comes down. Water drops hang on the right and later fall upwards.
- Inside the ring the room goes dark, so the Fool stays readable on a gold wall.
- The face 'mad' is on screen for 15.0-15.75 only (6 poses). The painted ones hide.
- `reach.py` solves where he must hang for his hand to meet the tip. If the arm in TOUCH changes, run it and copy the result into HOP.

## Sound cues
| time | cue |
|---|---|
| 0.0 | near silence, one small high tone for the glint |
| 0.1-1.5 | room breathes in; low air, far water |
| 1.25-2.0 | tiptoe steps on every pose, 8 a second; tiny dry scrape at 1.25 as painted eyes open |
| 2.0 | he turns: scrape stops dead |
| 2.75, 5.4, 7.4 | a water drop lands (it leaves the root 1.05 s earlier); the drop that falls at 7.5 never lands, it hangs |
| 2.875 | scrape of heads turning; Marotte gasps |
| 3.375 | he turns: stops. 3.5 one late scrape (the third figure) |
| 4.0-4.5 | scrape and many fingers stretching |
| 4.5 | he spins round: silence, held to 5.0 |
| 5.0-5.5 | running steps |
| 5.5 | hop on the block, 5.875 grabs the little finger, kicks to 6.25 |
| 6.375, 6.75 | lands on knuckle, lands on next knuckle |
| 7.375-7.75 | Marotte's bells: no, no, no |
| 7.75 | crouch |
| 8.0-8.5 | the touch: TOTAL SILENCE, cut every sound including air and water |
| 8.5-10.3 | the ring draws itself: one pure rising tone |
| 8.5-9.6 | pebbles lift, dry rattle |
| 10.45 | ring closes: the big gold chord, light flash |
| 10.375-11.25 | compasses leave the stone and fly to his hand (metal ring at 11.25) |
| 10.875 | Marotte slips |
| 11.125, 11.375, 11.75 | wood on stone, three knocks on the fingers |
| 11.875 | cut to the floor |
| 12.0, 12.25, 12.5 | hits the floor: loud, less, last |
| 13.0 | cut to the face, chord muffled |
| 13.375 / 13.5 | blink / eyes snap to gold: small bright click |
| 14.0 | cock's head rears up: one crow, not loud |
| 14.375 | laugh |
| 15.0-15.75 | mad: chord goes sour for exactly 0.75 s, then clean again |
| 16.2-16.54 | the outsider: a smooth, wrong, reversed sound, cut hard |
| 17.0 | wide |
| 18.375 | he snaps his head round; 18.5 scrape stops |
| 19.375-19.75 | four scrapes, one after another, and they cheer |
| 20.6-21.0 | hold on the ring |

## Weak spots
- In the first two seconds the Fool enters small and at the dark edge; the room is what one sees.
- The painted ones play the game with their eyes and heads; on a small screen the first round (1.25-2.0) is easy to miss, the second and third are clear.
- The Marotte's fall past the fingers is quick (less than a second); the floor shot carries it.
- The gold ring crosses the third painted figure in the last wide, so its face is half hidden.

## Checked in the final file
- 504 frames, 21.000 s. First frame: glint centred on (0,-40), about 65 units wide. Last frame: ring centre (-0.7,-40.3), radius 330.2.
- 8.0-8.5: nothing moves except film grain. 'mad' is exactly 6 poses.
