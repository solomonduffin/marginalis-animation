# s32 The brake (version 3, new, 18.0 s)

## What happens
| time | what |
|---|---|
| 0 to 1.625 | everything has stopped in the last pose of s31 (the whole page, wrapped in devils); only the flames of the hole go on, and five small ones: a gold star falls on the dark table at the right (0.125 to 0.75), the broom devil comes in, looks at it, sweeps left, right, and pushes it under the page (0.75 to 1.625); a goose walks along the lower edge to the left; at the left an egg rolls in, cracks, a chick looks out (0.05 to 1.225); a card falls and lies (1.25). The camera drifts in very slowly |
| 1.625 | cut, near: he among three rows of devils, all grin (one, the wrong one, does not) |
| 2.0 | all faces change to fear in one pose and look past him; a small jerk, then nothing moves. 2.25 he looks up too |
| 2.625 to 3.875 | the chain folds itself up: clap 2.875 (sixty to twenty-four), clap 3.375 (eight), clap 3.875 (one). He comes down on his feet, hands from his head, legs apart. The porter carries his door off, the crowd flows outward past the edges |
| 3.875 to 5.0 | he stands alone on the tower. The last devil, the one with the wrong smile, sees it too (4.125), steals across and hides behind his gown (4.375 to 4.625). He does not notice; 4.375 he turns and stands with his back to us before the white |
| 4.875 to 5.25 | dissolve: the same back, now small, far away, on the tower between three hills of sitting creatures |
| 5.25 to 10 | wide, smooth, slow. Gold behind the land, he black before it. The thousands sit down row after row, their candle flames stand still. 5.9 a blue wheel with gold rays rises, in it the many-headed one, dark at first; from 6.6 he has colour, 7.3 he stands whole; 7.7 to 9.2 all arms open, three rings deep, the last ring runs out of the picture. The hole hangs at the upper right. The green cloth sinks and lies flat at the lower left (7.0 to 9.0; hard to see) |
| 10 to 13.5 | near him, `wonder`, the Compass held to his chest; 10.625 his hands sink. 11.5 the red gown slips from one shoulder, 11.75 from the other, hangs on his elbows, 12.25 goes down; the motley is under it. The grey child on the battlement looks at him; when the gown has gone past it is no longer there (12.375) |
| 13.5 to 18 | the floor breaks (13.9 to 14.7), he tips and falls into the starry breast, the giant hands stay behind; from 14.75 a red thread runs from his sleeve to the hole and grows longer; speck 17.0; a star flashes where he was 17.35 to 17.65, the thread breaks and runs back into the hole; blue, stars, the hole |

**First frame** = `LP.last` of scenes/s31/lastpage.py, loaded live, the clock of the flames AND the clock of the stage (S.T, from which the flames take their colours) set to the end of s31 (its DUR is read from its scene.py; `early` in scene.py). Without S.T the flames change colour at the cut. None of the five small ones is in the picture at 0.0. Compared with the last frame of the final of s31 (27 December 05:24). If s31 changes its last page, render s32 again. **Last frame** = out/handover/s12_last.png (mean difference 1.2 of 255, no shift in brightness).

## Sound events
0.0 everything breaks off (a hum of the hole stays). 0.125 to 0.75 a star falls, thin; **0.75** it lands, ting. 0.875, 1.125 broom; 1.375 to 1.625 sweeps it under. Goose feet 0 to 1.6. Egg 0.4, 0.8 cracks, chick 1.0. 1.25 card lands. **2.0 sixty gasp at once.** **2.875, 3.375, 3.875 clap, clap, clap** (each smaller; on the third he lands on his feet). 4.375 to 4.625 paper feet; 4.375 his gown turns. 5.0 the crowd outside dies away. 5.25 to 7 a rustle, thousands sit down; 5.9 the great one begins to rise, low, no blow; 7.3 he stands; 7.7 to 9.2 the arms open like a fan. 10.625 the Compass sinks. 11.5, 11.75 cloth slips; 12.25 it falls, 12.5 lies. 13.9 crack in the stone, 14.25 crack, 14.6 the floor breaks; 15 to 17 fall, wind; **17.35** the star; 17.45 the thread snaps, a small high tone; then silence.

## How it is built
`scene.py` only divides the time. `stop.py`: `small7a`, `still`, `faces` (near, own rows of devils before a tear), `folds` (LP.scene with fewer devils each clap), `flee` (the crowd goes on outward). `deep.py`: `rise` (the Form of s12 with its clock through `rot(t)`, a third ring of hands `crown_of_hands`, `land` with three hills, `tower`), `awe` (near; `gown` is one sheet of cloth moved by the table GL, `sleeves` come off the arms one after the other), `fall_` (the fall of s12 through `old(t)`, `heap`, `thread`). `bake.py` makes assets/cut/s32/parapet.png.

## Tried and thrown out
- The change of faces in the wide view: nobody sees it. Now it has a shot of its own.
- Fewer devils in the garland that winds round him (`wrap`, from 6 down): they become a stack of giants before his face. In `folds` the garland goes by the same share as the others and he has the pose HEAD.
- Star, broom and goose on the page: lost in the crowd. They play on the empty table now.
- A pure white-yellow glow behind the land: he was red and pale before it. A weaker orange one makes him black.
- A gown that slides as a whole with its sleeves on the arms: looked like a dress being pulled down. One shoulder, then the other.

## Weak
- 0 to 1.6 s: the five small ones are small, at the edges, all at once; most people will see one of them.
- 4.4 to 5.0 s: the light before him is still more white than gold, so "something is coming" is said by the faces more than by the light.
- 5.3 to 9.9 s: the crowd on the hills is dark; one reads flames and backs, creatures only in the first row. The green cloth is hardly seen.
- The many-headed one is the figure of s12 (version 2), only with new light, sky, a third ring of hands and a slower rise. He does not breathe in the held part (9.2 to 13.5).
- 15.4 to 15.9 s his shoes cross the giant fingers without touching them (as in s12).
