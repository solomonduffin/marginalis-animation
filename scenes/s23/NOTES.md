# s23, November, the yard (8.5 s)

The Spinola Hours miniature (research/raw/landscapes/spinola_nov_threshing.jpg, Getty, CC0) in 16:9 and breathing. The still at 0 is the painting: only the sky above its top edge and strips at the far left and right are new, made from its own paint.

## What happens
Poses 8 a second. The camera only leans in (about 2 per cent, 0.4 to 8.1).

| time | on screen |
|---|---|
| 0–0.4 | rest. Blue holds his flail high, red has his on the straw, as painted |
| 0.75 | blue strikes. Then in turn: red 1.5, blue 2.25, red 3.0. Each blow rests three poses, straw jumps, the gold in the straw brightens for a moment |
| 1.125, 2.625 | the woman at the left strikes the flax with her swingle, then lifts it again and waits |
| 1.0–2.1, 3.0–4.0 | the woman at the right tips her basket, slops run into the trough; the two hogs behind the bars nod |
| 0–8.5 | pigs shift, three quick wags of a tail now and then; the man in the barn swings until the birds go up; pigeons turn their heads |
| 3.75 | blue strikes harder: more straw, higher |
| 3.875 | all pigeons go up within two poses, swing out to the left, pass in front of the dovecote (4.6–5.6), go round its right side and come back behind it |
| 4.375–4.5 | red turns; from 4.5 both men stand, flails on their shoulders, eyes open and up, heads following the birds |
| 6.25–6.875 | the birds sit down one after another in their old places |
| 7.375 | the last white one pushes in between two others, who shuffle aside |
| 7.9–8.5 | rest |

## Sound events
Ground: still, cold yard air; a few pigeons cooing; pigs, low, at the right. Cooing stops at 3.875 and comes back from about 6.9.
- flail on straw: 0.75, 1.5, 2.25, 3.0 (dull thump and rustle), **3.75 hard**
- swingle on flax, light and dry, left: 1.125, 2.625
- slops into the trough, right: 1.0–2.1, 3.0–4.0
- the man in the barn, far and small: about 1.9, 3.4
- all wings at once 3.875, thick until 4.4; loudest passing in front 4.7–5.4; to the right 5.6; thinner behind until 6.2
- landings, single small flaps: 6.25, 6.375, 6.5, 6.625, 6.75, 6.875
- the last one: flap 7.2–7.375, a short shuffle and one coo to 7.75
- then only the air until 8.5

## Decisions
- 8.5 s instead of 7: the wheel of the birds needs 2.4 s and the row needs its rest.
- Only things added to faces: the open eyes of the two men while they look up (red_head_look, blue_head_look). All else in faces and hands is the painter's.
- The pigeons are drawn new (birds.py) after the few he put on the ridge; his own were a few pixels each. The dark ones on the ledge of the dovecote are his and stay.
- The slops are strokes like the few pale ones he set under the basket.
- The curled tails of the two near pigs are drawn new over the painter's place and line, a little larger, so that their wag can be seen.
- cpu.py shows a thin pale rim round drawn lines; the real render has none.
- gold.png: the painter's own gold strokes in the straw, taken out by colour, added as light (scene.py, shine).

## Build again
bake1, bake2, bake3 (left, sky, right, join), bake4, bake6, `bake7.py fresh`, birds.py; the cut server (tools/cutserver.py) must run for 1, 2, 3 and 6. **After any run of bake6, run `bake7.py fresh`**: it closes the line in the sky, cleans the roofs, the yard, and two cut edges (flax woman's shoulder, skirt at the right). cpu.py looks at frames without the graphics card.

## Weak
- Red's raised arm: elbow and sleeve are folded from one painted sleeve; his fist is the one painted for holding the stick low.
- Around 4.25 the birds are close together at the left turn; single wings are hard to read there. Three or four stragglers come round late (to 6.3).
- Birds in the air are drawn cleaner than the painting is.
- The man in the barn only rocks from the hips.
- The far right strip of wall is mirrored paint.
