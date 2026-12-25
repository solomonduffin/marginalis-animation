# s22 July, the hay

8.5 s (204 frames). The lower picture of the July page of the Spinola Hours comes alive. No letter, no frame, no calendar.
Round c1r2 (24 December, evening), after the second stranger and the director's order of 15:39: LESS, a painting that breathes. The film before it: out/versions/s22_c1r2/ (code, video). A richer version of the same evening, code only, never rendered: out/versions/s22_c1r2_rich/ (hat pushed back by hand, his eyes, bread, the second mower turning round, the man sitting down). It was dropped for that order; its pictures are still in assets/cut/s22 (red/face, red/faceS, right/back, right/headq, right/head3, woman/bread, man/sitlegs, man/body2) and nothing uses them.

`scene.py` (timing, poses), `warp22.py` (limbs in one piece, bent smoothly), `grass22.py` (swaying grass, wind), `parts.py`, `parts2.py`, `parts3.py` (the cuts, run in this order; parts3 also writes land2.png), `plate.py` + `land.py` (the empty picture), `tools_mask.py` (scythes, rake), `cpu.py` (quick stills without the GPU queue: `python scenes/s22/cpu.py out.jpg 0,1.25 --w 1920 --cols 2`; no paper, no grade), `lay.py` (parts laid over each other).
All positions are pixels of `assets/plates/s22/P.png` (P = the scan cropped at 1202,3918, 3144 x 1633).

## What happens when
| s | on screen |
|---|---|
| 0-0.375 | rest: the painting, without the woman (she is still behind the hay) |
| .375-1.375 | far left: the boy lifts the forkful, the man on the cart pulls it in, the fork comes free. After that both stand |
| .5-1.25 and 1.75-2.5 | two swings of the two mowers in step: scythe back, held, sweep in three poses, held. The tall grass bows where the blades pass and stands up again |
| 1.375-2.625 | the woman with the basket walks out from behind the hay and stops at the fence |
| 2.75-3.125 | the mowers bring their scythes back to the first pose, the painted one |
| 3.0-3.625 | she lifts the flask into the sky, slowly, five poses; so she stands to the end |
| 4.125-4.75 | the red mower stops, stands up, sets the scythe upright and leans on it; his head tilts towards her |
| 5.0-5.5 | the second mower straightens up, leans on his scythe, lifts his chin |
| 5.4 and 7.0 | a breath of wind runs over the meadow from left to right |
| 5.875-7.125 | two butterflies come up out of the grass, turn round each other once, sit down on the tips of the grass |
| 7.125-8.5 | rest: grass, and their wings open and close |

Camera: 9 px sideways and a push of 36 units over the whole scene, eased. The meadow grows a little lighter (4.2-7.2).

## Sound events
- .5, 1.75 cloth and wood, a breath in (scythes go back)
- 1.0, 2.25 long hiss of two scythes through grass, .25 s
- .375-.625 hay rustles up on the fork; .875-1.125 hay pulled over hay; 1.125 the fork slides out
- the grey crops grass: .25, .875, 2.0, 2.625, 4.0, 5.0
- 1.375-2.625 her steps in grass, one every .25 s, soft, from the left
- 3.0-3.625 she lifts the flask: a little water in leather at 3.5 (a call from far away is possible, no words)
- 4.125-4.625 the first scythe is set upright: wood on cloth, iron on the ground at 4.5
- 5.0-5.375 the second scythe: wood creaks under his weight
- 5.4 and 7.0 wind in the grass; nothing for the butterflies: here the quiet is
- All through: larks high up, grasshoppers, a light wind; from 5.5 only these

## What round c1r2 changed
- The red mower keeps his own painted head and flat hat in every frame, one piece, it only tilts (up to 10 degrees). The August reaper's head is gone.
- The second mower keeps his painted profile; the mirrored and squeezed head is gone. Collar and neck painted whole, so nothing orange or pink stands beside him. His far hand stays at its painted place on the pole: the grey stump cannot be seen any more, the scythe turns about that hand.
- Cause before effect: flask up at 3.0-3.625, first reaction at 4.125.
- The flask is the painter's own, paler; the raised arm is her own other arm in the mirror (sleeve, linen, hand); the hanging arm is cut again along its painted edge. No tube, no violet edge.
- Out: bread, the falling rows of grass, the man sitting down, the turning boy, the turning raker, the horse's tail (the bay stands before it in the painting; every flick looked like a scratch).
- The added upper sky is as light and warm as the painted one (land2.png); the grade is a little warmer.
- The rake is .62 of its length, so that its head is clear of the scythe.
- The butterflies come out from between blades with closed wings.

## Made new, not painted by the master of this page
The rake's head, the fork, the butterflies, the swaying blades, the cloth under the first mower's left arm, collar and neck of the second mower under his hair, the ground behind the figures (clones of his own strokes), sky above and field at the right edge.

## Decisions
- The boy's turn of the head was praised by the stranger, but the director wants nobody to move after the second mower; it was also a mirrored head. Out.
- 8.5 s kept: 5.5 to 8.5 is the rest.
- Between 3.125 and 4.125 the mowers stand in the painter's own pose while she lifts the flask.

## Weak spots
- The red mower's eyes are under his hat, as painted: his look is a tilt of the hat, nothing more. He still stands with one leg forward.
- The second mower looks to the right, away from her: he stops because the other one does.
- The woman walks frontally, as she is painted; her steps are two small shoes and a swinging skirt. In her first pose (1.375) hay, fork and boy still cover half of her.
- The second blade runs out of the frame at the right.
- tools/acting.py measures nothing here: the figures are the painting's own, not kit puppets.

MOVED (from round c1r1): swings .375, 1.625 -> .5, 1.75; woman walks 1.875-3.5 -> 1.375-2.625; flask 3.625 -> 3.0; first mower 4.625 -> 4.125; second mower 5.75 -> 5.0; butterflies 6.75 -> 5.875; gone: horse's tail, pats on the hay, boy 5.5, raker 6.0, man sits 6.5

## Temporary sound, round 1 (24 December, evening; audio/cues/s22.json, 31 cues; checked with meters and pictures, not heard)
- **Place:** a light warm wind (0 to 9.5, takes over from the river of s21, 1 s into s23), one lark (a phrase at .2-1.0, three notes at 4.4, a long phrase at 6.4-8.45), grasshoppers. Lark and grasshoppers end at the cut: none in November.
- **Music:** the lute of s21 goes straight on at .5, same strings, same place, one chord a second: tune B A B D B G over basses G D G D G D (.5 to 5.5); the high D is with the flask in the sky (3.5). Single strings between only at 3.0 and 4.0. Then no lute while the butterflies fly, one last low G at 7.5 that rings about 1.5 s into s23.
- **Hits:** hay on the fork .5; both scythes 1.0-1.25 and 2.25-2.5 (hiss strongest on the middle pose, 1.125 and 2.375, the red man nearer, the second right and softer, a little falling grass under both); her six steps 1.375-2.625, almost nothing; water in the flask 3.6; scythe on the ground 4.5 with the chord, he breathes out 4.65; the second man's pole creaks 5.125; wind in the grass 5.4 and 7.0.
- **For a composer:** 60 beats a minute, chords on the half seconds, so the two swings fall between the chords (1.125) and just before one (2.375 to 2.5). The hour of rest begins at 5.5: from there as little as possible. The scythes are filtered noise (`syn:whoosh`) with a real rustle under them; a recorded scythe would be better. The cropping of the grey horse, the fork that slides out (1.25) and the scythes going back have no sound on purpose.
