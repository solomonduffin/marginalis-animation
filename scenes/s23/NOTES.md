# s23, November, the yard (8.5 s). Round 1 of repairs, 24 December

The Spinola Hours miniature (research/raw/landscapes/spinola_nov_threshing.jpg, Getty, CC0) in 16:9. The rule of this version: the picture is the painting and holds still; only the two threshers, the straw and the pigeons move. One event.

## What happens
Poses 8 a second. The camera only leans in (about 2 per cent, 0.4 to 8.1).

| time | on screen |
|---|---|
| 0–0.5 | rest: the painting. Red has his beater on the straw, blue holds his high |
| 0.75, 2.25 | blue strikes; 1.5, 3.0 red strikes. In turn: one is down while the other is up. Down is held four poses, up five or six; straw jumps at every blow |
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
bake1, bake2, bake3 (left, sky, right, join), bake4, bake6, `bake7.py fresh`, birds.py, men.py, `bake8.py fresh`. The cut server (tools/cutserver.py) must run for 1, 2, 3 and 6. men.py, birds.py and bake8.py need nothing else.

## Weak
- The painter's threshing tools look like a spade and a rake; only the blows say what they are.
- Red's lifted right arm is folded from one painted sleeve; at 0.625 and 1.375 it lies across his chest for one pose.
- The faces are painted looking down; tilted by a few degrees they look up only a little.
- Between 5.6 and 6.1 the birds are close together at the right turn.
