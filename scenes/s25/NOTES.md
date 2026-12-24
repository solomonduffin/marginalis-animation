# s25 THE DEMONS' HOUR, Version 2 (19.0 s, 456 frames; the director's longest length)
**In one line:** everything he forced into order in s06 is carried off to hell, one thing after another, at last his own golden statue; and his hand goes to his own crown.
New scene, there is no version 1. `scene.py` who does what when; `land.py` the ruled land (plates and numbers of s06, copied, 100 px lower); `beast.py` the hellmouth and the light; `base.py` tools (copies of what s10 uses); `cpu.py` quick layout pictures without the graphics card; `bake.py` and `cuts.json` make the pictures in assets/cut/s25/.

## What happens
| s | on screen |
|---|---|
| 0 - 1.95 | the shell slides off to the LEFT (it goes on exactly as s10 ends). Dusk. The ruled land: canal, chessboard, trees and houses in rows, five people in red hats in line, the small tear, far left he on his broken tower, `worry`, both hands on his head |
| 1.75 | the people look up |
| 2.125 - 2.375 | the hellmouth falls out of the sky and lands across the canal, jaws shut. Land and people jump once, steam |
| 2.75 - 3.625 | the jaws open slowly, red light on everything; its eye looks at us; hold to 4.25 |
| 4.25 - 7.625 | nearer. The devils come out in single file, in step. The first has a tub on his back: **at every step one red hat**, over his shoulder into the tub (4.5, 4.75, 5.0, 5.75, 6.0). The people have their own heads again, lift their arms, are glad. The black one with the hook goes along. The last, the green one, stops at the tree: grips (6.375), tugs, **out it comes with a carrot root** (6.625), holds it up (6.75-7.125), over the shoulder, into the jaws (7.5) |
| 7.625 - 9.5 | two devils roll up the chessboard field like a carpet, three people run on top as on a ball; under it is the bare skin of the page. It stops at 9.0 at the jaws, hold |
| 9.5 - 11.875 | the many-headed one looks at us, sniffs, 9.875 and 10.0 nearer, **10.125 his face fills half the picture, eyes glowing; quite still until 11.0**. 11.125 he blows: the daylight flickers twice and is out (11.55). Only the jaws and his eyes are left |
| 11.875 - 13.75 | red light. Eight devils carry the golden statue in step (four in front, four behind), stop, tip the litter (12.5-12.875), its feet slip, it slides in on its back, feet first, the gold face last. It lies between the teeth 13.5-13.75 |
| 13.75 - 14.5 | SNAP. The devils go. Silence. It chews twice (14.0, 14.25) |
| 14.5 - 15.75 | a small gold crown is spat out, bounces (14.875), rolls to the front, spins (15.25), falls over (15.5), lies there |
| 15.75 - 19.0 | he, near: `shock`, own eyes wide, looks down to the right. From 16.75 his open hand goes up, 17.0 it lies on his own crown. The shell comes in from the right (17.03), covers his face at about 17.7 and fills the frame: last frame, spiral centre at x=0, moving LEFT, as at the end of s10 |

## Sound, exact times
0.0-1.95 shell slides off - 1.75 silence - 2.125 whistle of the fall - **2.375 LANDS** (heavy, water hisses, steam to 4.0) - 2.75-3.625 jaws creak open, fire roars up, fire stays to 13.75 - steps in file every .25 from 4.25 to 6.375 - hats plucked 4.5, 4.75, 5.0, 5.75, 6.0 (each lands in the tub .25 later) - 6.5 tug - **6.625 the tree pops out** - 7.125 throw - 7.5 it burns - 7.625-9.0 carpet rolls, little feet running on it - 9.0 it stops - 9.625, 9.875 two sniffs - 10.125-11.0 nothing but the fire - **11.125 he blows**, flicker 11.22, 11.40, dark 11.55 - procession steps every .25 from 11.875 to 12.375, slow drum - 12.5-12.875 wood tips and creaks - 12.875 gold slips, 13.5 lies on the teeth - **13.75 SNAP, fire muffled** - silence - 14.0, 14.25 chewing - **14.5 spits**, 14.875 crown bounces, 15.125 rolls, 15.25-15.5 spins, 15.5 falls over - 15.75 his breath stops - 17.03 shell comes in

## Decisions
- 19 s is the longest length (ACTING.md rule 11), and the brief had about 27 s of clear acting in it. **Out went:** the shadow of the wing (instead the shadow of the mouth itself grows on the canal), the licking of the lips and the look round at the end. The hats moved into the march of the file, one step one hat, so three deeds need two shots.
- The shell goes to the LEFT at both ends. The brief says "to the right", but s10 hands it over going left and s11 takes it going left; to the right it would jump.
- The jaws close by bending the drawing (`J` in beast.py): turned like stiff pieces the lips do not meet and leave a hole. That is why it lands shut and can chew.
- The close devil is another one than in s10 (black, at 19 s): here the many-headed Lucifer, and he does almost nothing. His blowing mouth and round cheeks are painted for this scene (`luc_blow.png`).
- After the field is rolled up the ground stays bare skin until the end.

## tools/acting.py
Says FAIL for one line, 6.39-6.77 `effort`. That is not him: the default filter of the tool contains `king`, and the folder of the green devil is called `stocking`; `happy` and `effort` between 4.27 and 7.64 are the devil's. He himself has two faces, `worry` (far off, 0-15.75) and `shock` (15.75-19). For him alone use `--who motley` (not run).

## Weak spots
- Between 4.25 and 7.6 much is seen in a short time; the hats carry it because everything else walks past.
- The statue lies on its back in the flames, face to us; it is not "upside down" as the brief wants.
- The people's lifted arms read as "glad", not clearly as "feeling their own hair". They do not run away in that shot; they run on the carpet in the next.
- From 13.875 to 15.75 the picture is dark (mean grey about 23 of 255); eye, teeth and crown carry it. On a bad screen the leaving devils are lost.
- He is near for only 1.95 s before the shell covers his face, his hand on the crown for about .6 s of it. (The final takes about 300 s to render.)
- The devils walk by bent drawings, not by legs with joints.

## Sources
Devils d1-d10 and the many-headed one: Livre de la Vigne nostre Seigneur, France, about 1450-1470, Bodleian Libraries, University of Oxford, MS. Douce 134, fol. 98r and 99r, CC BY-NC 4.0. New scan: `v98_head` (research/sources/s25.jsonl). Hellmouth, black devil, green devil, shell, tower, land, villagers, statue: as in s10, s06, s08.
Made here by code: field from above, end of the roll, carrot root, fur of the back, blowing mouth.
