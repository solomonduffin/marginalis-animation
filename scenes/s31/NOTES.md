# s31 The Paper Devils (21.0 s)

## What happens
| from | what |
|---|---|
| 0.0 | black; from 0.125 the hole flickers, three times out and on again, a point in the middle |
| 0.75 | it cracks open; he stands beside it. 1.0 he sets foot and hands against its two edges and presses; it gives in jerks (1.0, 1.375, 1.875, 2.375). Far right in the black one on a ladder has hung up a single star (he moves it a little at 3.75) |
| 2.5 | with one toe he draws the Compass near |
| 3.0 | he draws his circle in gold, clockwise from the top; whole at 3.625 |
| 4.0 | SHUT. Thin brown skin inside the gold line. Only his own light |
| 5.0 | near: he believes it. The knitter has the loose end of his sleeve and knits on. From 5.25 flat hands behind the skin, one after the other, nine in the end, quite still |
| 6.25 | the gold line is gone, HIT, scraps fly, the hole is open and twice as wide by 6.75; he: shock |
| 7.0 | the enormous hole, and out of it one devil, not very big, busy with his list. The dark land behind is full and quiet |
| 7.625 | he has the Compass, 8.25 open over the devil like shears |
| 8.75 | SNIP. Nothing moves for a quarter of a second, only every head in hell turns round. 9.0 the halves come apart, 9.25 they lie there, bare paper. Snippets lie about. Nearly proud (9.375) |
| 10.375 | he has seen it: they twitch. The snippets creep back to them. The one with the broom has swept up to the second half and waits until it lifts its foot |
| 11.25 | the halves stand up, 11.75 unfold: two. 12.25 to 12.875: eight, hand in hand |
| 13.0 | 13.0, 13.625, 14.25: three snips, each another chain; the third is a row in front of our noses, one link in it was cut wrong (smile hanging down, half a step late). The other demons fly past, no longer the main thing |
| 15.0 | the tower from outside. STOP with both palms. They wind up round it; big ones fly into our face; umbrella, door and green cloth at the foot of the page |
| 16.75 | they lift him, 17.0 to 17.6 they wind round him |
| 17.6 | THE PICTURE: wrapped, carried on their heads, the open shears in his fist, two more garlands round it all like the rings of a globe |
| 18.625 | back to the whole page; along the frame (18.5 to 19.6) and the border (19.0 to 20.3) they unfold, the last gives his hand to the first |
| 20.875 | all stand still in one pose |

First picture: black. Last picture: `LP.last(S,t)` in `lastpage.py` = first picture of s32 (`out/handover/s31_last.png`).

## Sound
0.125, 0.375, 0.625 the hole flickers, 0.75 it tears open; 1.0, 1.375, 1.875, 2.375 the edges give (groaning vellum, his breath); 2.625, 2.75, 2.875 the Compass scrapes nearer; 3.0 to 3.625 the gold line is drawn, one rising tone; 4.0 SHUT, silence; 5.0 to 6.2 needles click; 5.25 to 5.875 nine very soft dabs, one an eighth of a second; 6.25 snap and HIT; 7.0 to 8.1 small paper steps; broom; 8.25 the shears open; **silence 8.5; 8.75 SNIP; silence to 9.0**; 9.25 the halves land (paper); silence to 10.25; 10.375 to 11.0 rustling, small; 11.25 they stand up; 11.75 and 12.25, 12.5, 12.75 paper unfolds, like a fan; 13.0, 13.625, 14.25 snip and a long fan each time, from here march in step, four steps a second, louder with each chain; 15.0 to 16.7 wings past the ear; 16.25 umbrella opens; 16.75 they heave him up, HIT (small); 18.625 to 20.3 garlands run round the page, loudest place; 20.875 stamp, all at once still.

## How it is built
`scene.py` 0 to 15 (top of the tower: H 650, ground 330, hole (0,-70) r 300, the great wheel of s09 as a floor in perspective). `lastpage.py` 15 to 21 (whole page in the units of s26: 3300 x 2320, hole (0,80) r 370, tower of s10). `tune31.py` = tune.py of s26 (looks of the crowd). Light of the hole on him: CF.lit_by / TR.lit.
- The closed skin: painted as a FULL ROUND before the tear; kit/tear.py takes the picture from where it was before it was pulled together, so anything painted narrow stays black.
- The border and frame garlands are fitted (`fit`) so that number times width closes the ring; the shift runs in steps of one devil.
- 119 different figures in seven separate crews, so that nearly nobody is there twice (7 % close copies).

## Tried and thrown out
PD.ring for a row close to us (flew out of the picture, now a chain along a line); both arms straight up with the shears held in front (hid his face); his arms straight out (a cross); garland once round his hem only (read as a skirt, not as wrapped); battlements behind him (black teeth at the horizon); camera down to the halves without him (his face is half of the joke); shards in his face.

## Weak points
- 17.5 to 21 is very full; whoever has not seen 11 to 14 will not count them. That was the order.
- The wrong one is clear only in the front row at 14.5 to 15.0; in the whole page he is small.
- The jokes at the foot of the page (umbrella, door, cloth) are for the second look, the garlands and runners cover parts of them.
- Left out: P4 his shadow, P9 washerman, P14 the look along the chain, P15 the flower: no bare skin is left between the two garlands.
