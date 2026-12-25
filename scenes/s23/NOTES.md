# s23, November, the yard (8.5 s). Round 2 of repairs, 24 December

**Round 2 (after the second stranger).** Length, all event times and the shape of the scene are unchanged; only what was broken is repaired. Before it: out/versions/s23_c1r2/ (code, video, men, plates).
- **Red's lift:** he no longer swings over his head. Both fists stay on the shaft, the painted arms bend at the elbows, the beater comes up to about his knee. The caps of his shoulders stay on the body (men.py, `hole`).
- **Blue's hands:** the far fist sits further down the shaft with its own sleeve behind it (`gap` in men.py).
- **The ring of straw** is laid again (bake9.py): unrolled, the covered places filled with the painter's own radial strokes from beside them, rolled up. The square patch, the flat band and the smeared floor inside are gone. The gold that catches the light is taken from the new ring.
- **Flying straw:** thin, dull, along its own flight, in a fan; no upright strokes and crosses that look like writing. The hard blow throws nearly three times as much as the others.
- **White pigeons in the air** are toned down towards the painted ones; only the last one stays white and comes a third larger (from 6.75), so that it is seen.
- **Tree:** the branch that hung on nothing, the scrawl of a nest and a ring in the sky are out. The old shadow of the pig (right of the ring) is out.
- Not done, on purpose (director, 15:42 and 20:10): the women, the hogs and the man in the barn stay still; no other heads for the men; the way of the flock is as it was.

The Spinola Hours miniature (research/raw/landscapes/spinola_nov_threshing.jpg, Getty, CC0) in 16:9. The rule of this version: the picture is the painting and holds still; only the two threshers, the straw and the pigeons move. One event.

## What happens
Poses 8 a second. The camera only leans in (about 2 per cent, 0.4 to 8.1).

| time | on screen |
|---|---|
| 0–0.5 | rest: the painting. Red has his beater on the straw, blue holds his high |
| 0.75, 2.25 | blue strikes; 1.5, 3.0 red strikes. In turn: one is down while the other is up. Down is held four poses, up five; red lifts to the knee, blue over his head; straw jumps at every blow |
| 3.0–3.5 | red stays down, blue takes a longer breath and stretches up |
| 3.75 | the hard blow: more straw, higher; blue stays bent for four poses |
| 3.875 | three pigeons on the ridge go up; the others follow, 4.0 to 4.75 (all are in the air at 4.75) |
| 4.25–4.875 | both men straighten in four steps and lift their faces a little; then they stand, tools on the straw |
| 4.1–6.2 | the flock goes left past the bare tree, comes round over the yard in front of barns and dovecote (5.0–5.9), round the right side and back behind it |
| 6.25–7.125 | they sit down one after another where they sat; heads of the men sink a little (6.625, 6.875) |
| 7.5 | the last one, white, alone in the sky from about 7.125, sits down on the ridge |
| 7.5–8.5 | rest |

## Sound events
Ground: still, cold yard air; a few pigeons cooing; pigs, low, at the right. Cooing stops at 3.875 and comes back from about 7.5.
- beater on straw, dull thump and rustle: 0.75 (right of the middle), 1.5 (left of the middle), 2.25, 3.0, **3.75 hard**; straw falling for half a second after each
- wings: 3.875 three birds, thicker to 4.75, passing in front 5.0–5.9, thinner to 6.3
- landings, single small flaps: 6.25 to 7.125, two or three on every eighth of a second
- the last one: 7.375–7.5
- then only the air and one coo until 8.5
MOVED: gone are swingle on flax (1.125, 2.625), slops in the trough, the man in the barn, and the shuffle on the ridge (7.4 to 7.75). Landings 6.25 to 7.125 instead of 6.25 to 6.875, the last one 7.5 instead of 7.375.

## How it is made
- men.py: every pose of the two men is one whole drawing out of the scan (assets/cut/s23/men). Body and head bend softly as one piece, each arm is one whole sleeve with its fist, the tools are the painter's own, closed only where a hand lay over them. The first drawing of both is the untouched scan. No other heads, only a tilt of up to 13 degrees.
- bake8.py: the flax woman, her stool, the board, the man in the barn, the hogs, the basket and the woman at the right are the scan again (no cut-out, no rim). His 23 pigeons are cut one by one (assets/cut/s23/pig8) and sit where he set them.
- birds.py: only the flying birds are drawn, smaller and softer than before, in the dark colours of his pigeons.
- scene.py puts it together; cpu.py shows it without the graphics card (about 1 s a small frame).

## Decisions
- The men stand a little further apart than on the page (red 46 px left, blue 69 px right on screen) and the upper pig 98 px to the right, so that the tools have room to swing and touch nobody.
- The two women, the hogs and the man in the barn do not move any more: five actions at once was the main reason why nobody could follow.
- November: a bare tree behind the gate, by Simon Bening, from the same circle (bening_gathering_twigs, Getty, CC0, logged), mirrored; and the painter's own cool silver light instead of the yellow grade.
- The pigeon he painted in the air is left out (it would hang still).

## Build again
bake1, bake2, bake3 (left, sky, right, join), bake4, bake6, `bake7.py fresh`, birds.py, men.py, `bake8.py fresh`, `bake9.py fresh`. The cut server (tools/cutserver.py) must run for 1, 2, 3 and 6. men.py, birds.py, bake8.py and bake9.py need nothing else.

## Weak
- The painter's threshing tools look like a spade and a rake; only the blows say what they are.
- Red's lift is small now: blue has the big swing, red pounds.
- Two women, the hogs and the man in the barn are quite still; after 7.5 nothing moves but the camera, until 8.1.
- The flock passes in front of roofs and walls from 5.0 to 5.9 and is less clear there than against the sky.
- The faces are painted looking down; tilted by a few degrees they look up only a little.
- Between 5.6 and 6.1 the birds are close together at the right turn.

## Temporary sound, round 1 (24 December, evening; audio/cues/s23.json, 29 cues, the old list was empty; checked with meters and against frames, nobody has listened to it)
- **Place:** still, cold air (0 to 9.0): the same wind recording as s24, thinner. It takes over from the warm wind of s22 and hands over to s24. One pigeon coos at 0.1 and again at 7.95; two pig grunts at 1.15 and three clucks of a hen at 1.85, far away, very soft.
- **The threshing is the music:** blue 0.75 and 2.25, red 1.5 and 3.0 (a little lower), a dull thump and jumping straw; under each blow one very soft low lute string, G for blue, D for red. No tune. From 3.1 to 3.75 only air. The hard blow 3.75 is the loudest moment: more straw, wood, and the yard answers.
- **The wings are the event:** 3.875 single claps of the first three, then the flock, thicker to 4.75, fullest 5.0 to 5.75 in front of the barns, round the right side and thinner to 6.4; left and right follow the birds. No music while they fly. Landings 6.375, 6.75, 7.0; the last one 7.375.
- **The end:** 7.5, the last pigeon sits, and the lute comes back with G and D together, where it also rings at the end of s21 and s22. It is gone 1.8 s into s24, before the snowflake (2.25 there).
- **For a composer:** a blow every 0.75 s (80 a minute; the lute of s22 goes at 60). Leave 3.875 to 7.5 free of music. The thumps, the claps of the first birds and all the animals are synthetic; real flails and real pigeons would be better. The men lifting their faces (4.25 to 4.875) has no sound on purpose.
