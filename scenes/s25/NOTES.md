# s25 THE DEMONS' HOUR, Version 3 (23.0 s, 552 frames; the director's longest length since 15:45)
**In one line:** everything he forced into order in s06 is carried off to hell, one thing after another, at last his own golden statue; and his hand goes to his own crown: mine is next.
`scene.py` who does what when; `land.py` the ruled land, the row of trees, the far tower; `beast.py` the hellmouth and the light; `base.py` tools and the shell; `cpu.py` quick layout pictures without the graphics card (22 s for 20 poses: use it when the line is long); `bake.py`, `cuts.json` the pictures in assets/cut/s25/; `try.py` single poses, not in the film. Version 2 is in out/versions/s25_c1r1/.

## What happens
| s | on screen |
|---|---|
| 0 - 1.1 | the shell slides off to the LEFT; at the cut 1400 px/s as in s10, then faster |
| 1.1 - 2.375 | the ruled land alone: canal, chessboard, a row of trees, four people in red caps in line, he on his broken tower (larger, beside THE HOLE), `worry`, both hands on his head. 1.5 they look up |
| 2.375 | the hellmouth falls across the canal, jaws shut; land, trees and people jump, steam |
| 2.625 - 3.5 | the jaws open, red light; hold to 4.0 |
| 4.0 - 6.5 | nearer. One devil with a tub goes along BEHIND the line, bows, fist on the cap (4.375, 5.0, 5.625), lifts it (4.625, 5.25, 5.875), into the tub an eighth later. Each stands `shock`, hand on his own hair. 6.0 all four run away to the left |
| 6.5 - 8.375 | the green devil, both fists round a trunk of the row: pulls (6.75), out it comes (7.0) with a carrot root, held up 7.125 - 7.75, over the shoulder (7.75, 7.875), flies (8.0), in the fire (8.125). The place of the first tree is already empty |
| 8.375 - 10.75 | two devils push the field up into a roll, from thin to thick; two people run on top, 9.0 and 9.125 they jump off and run away to the left. 9.625 the roll goes over the teeth INTO the mouth, 10.125 it shuts, 10.25 it is shut, swallows (10.5, 10.625). Under the field: the bare ruled skin of the page |
| 10.75 - 12.25 | QUIET. One small house, one lit window. 11.25 the shadow of the many heads climbs over it, 11.875 the window goes dark |
| 12.25 - 13.5 | the many-headed one comes at us in three jumps (12.5, 12.625, 12.75), stands still; the blazing hole beside his head |
| 13.375 - 14.5 | cheeks round, he turns to the hole and blows AT IT (13.5): drawn wind; it flickers and is OUT (13.9); the light goes after it, dark at 14.3; a thread of smoke. The hole stays black to the end of the scene |
| 14.5 - 16.5 | red light. The golden statue ON its plinth, on a litter, on six devils' shoulders; three steps; 15.0 the front end is let down on the lower lip; 15.375 its feet slip, it falls on its back, slides down the litter, feet first between the teeth, the face last (16.25) |
| 16.5 - 17.25 | SNAP (16.5, shut 16.625). The devils go. It chews (16.75, 17.0). Silence |
| 17.25 - 18.625 | the crown is spat out, bounces (17.625), comes to the front (18.0), falls on its side (18.25), lies there |
| 18.625 - 23.0 | he, near, same night, hole out, the crown lies in front at the lower right. `shock`, he looks down at it. 19.75 his open hand starts, slowly, 20.5 it lies on his own crown and stays; 20.625 his eyes go wide. The shell enters at 21.62, face covered about 22.0, last frame as before |

## Sound, exact times
0.0-1.1 shell slides off - 1.1-2.2 evening silence - 2.2 whistle of the fall - **2.375 LANDS** (heavy, water hisses, steam to 4.0) - 2.625-3.5 jaws creak open, fire roars up; fire stays to 10.125 - 4.0-4.25 hoofs - caps: fist 4.375, 5.0, 5.625; plucked **4.625, 5.25, 5.875** (small pop), in the tub 4.75, 5.375, 6.0 - 6.0-6.5 many feet run away - 6.75 tug, wood creaks - **7.0 the tree pops out** - 7.75-7.875 swing - 8.125 it burns - 8.375-9.6 carpet rolls, little feet on it - 9.0, 9.125 two jump off, run left to 10.4 - 9.625-10.0 it rumbles over the teeth - **10.125 jaws shut, fire muffled at once** - 10.5, 10.625 swallows - **10.75-12.25 QUIET, almost nothing** (a cricket) - 11.25-11.75 the shadow, a low breath - 11.875 the window goes out (tiny click) - 12.25 fire back; three steps 12.5, 12.625, 12.75 - 12.75-13.25 nothing but the fire - 13.375 he draws breath - **13.5 he blows** - 13.9 the hole is out, 14.0-14.3 dark, a hiss - 14.5-14.875 three procession steps, slow drum - 15.0-15.25 litter creaks down on the lip - 15.375 gold slips, 15.75-16.125 slides - **16.5 SNAP, fire muffled** - silence - 16.75, 17.0 chewing - **17.25 spits**, 17.625 crown bounces, 17.875 lands, 18.0-18.25 tips over - silence - 18.625 his breath stops - 20.5 hand on metal, very small - 21.6 shell comes in

## Decisions
- Both shells pass faster in the middle (VAC in base.py): the first frame, the last frame and the speed at both cuts are unchanged.
- **Out went:** the black devil who pushed the basket devil, the third devil of the file, the many pushers' crowd, two of the eight bearers (six read more clearly), the look of the king's far face in the giant's shot (his tower is outside that picture).
- In the giant's shot the hole hangs lower and larger than in the wide shots, so that it is seen beside his head.
- The jaws close by bending the drawing (`J` in beast.py). What goes into the mouth is cut off at the corner of the jaws (`gullet`).
- The statue is painted twice, left of x=-150 in front of everything, right of it behind the teeth (`XL`): so it never jumps in depth.

## tools/acting.py
FAIL for one line, 6.52-7.14 `effort`, and that is not him: the filter of the tool contains `king`, and the folder of the green devil is called `stocking`. He himself has `worry` (far off, 0-18.6) and `shock` (18.625-23, eyes down for 2 s, then wide).

## Weak spots
- 8.375 - 9.0: the roll begins at the left edge, thin, the people already on it; the first lifting of the edge is not shown.
- The bearers' arms hang; the poles lie across their shoulders, nobody grips them.
- The devils' faces in the red dark are brown on brown; the gold, the eye and the teeth carry 14.5 - 18.6.
- The shell reads as a curtain, not as a living snail (no head, no foot is seen).
- No shadow of a wing over the people at the start, no licking of the lips at the end: no room in 23 s.

## Sources
Devils d1-d10 and the many-headed one: Livre de la Vigne nostre Seigneur, France, about 1450-1470, Bodleian Libraries, University of Oxford, MS. Douce 134, fol. 98r and 99r, CC BY-NC 4.0. New scan: `v98_head` (research/sources/s25.jsonl). Hellmouth, black devil, green devil, shell, tower, land, villagers, statue: as in s10, s06, s08.
Made here by code: field from above, end of the roll, carrot root, fur of the back, blowing mouth.
