# s25 The demons' hour. 23.0 s, 552 frames

Hell comes to the land he ordered in s06 and carries it off, thing by thing. In the end it eats his golden statue and spits out the crown. He sees all of it and puts his hand on his own crown.

## What happens (scene seconds)
- 0 to 0.95 the snail shell of s10 slides off to the left.
- 0.95 to 2.25 the ruled land at violet dusk: canal, chessboard fields, trees in a row, four people in red caps in line. He stands tiny on his broken tower, far left, beside the hole, both hands on his head (`worry`). 1.375 the people look up.
- 2.25 hell's mouth falls across the canal, shut. All jump, steam. 2.5 to 3.375 it opens on red fire.
- 3.875 to 6.375 nearer. A devil with a tub on his back goes behind the line and picks the caps: fist on the cap 4.25, 4.875, 5.5; lifted 4.5, 5.125, 5.75; into the tub 1/8 s later. The people stand with their hands at their hair. 5.875 all four run off left. 6.25 he walks into the mouth.
- 6.375 the tub of caps chars in the fire. A green devil tugs a tree at 6.625, pulls it out like a carrot at 6.875, holds it up to 7.625, throws it at 7.875; it falls into the fire at 8.0.
- 8.125 to 8.25 the jaws shut, the red light is gone.
- 8.875 to 11.875 quiet. One small house, one lit window, someone at it. The first claw of a shadow at 10.0, the person gone at 10.5, the window dark at 11.125, a black shape against the sky.
- 11.875 a many-headed devil, three jumps nearer (12.125, 12.25, 12.375). The burning hole hangs beside his head. 13.125 he looks at it, 13.25 round cheeks, 13.625 he blows. It flickers and is out at 14.0. Dark at 14.4.
- 14.625 only red light. Six devils carry the golden statue of him (s08) on a litter, three steps. 15.125 the front end goes down on the lip, 15.5 the statue falls on its back and slides in, face last (16.375).
- 16.625 snap. 16.875 and 17.125 it chews. 17.375 it spits out the crown: bounces 17.75, lands 18.0, falls on its side 18.375.
- 18.75 to 23 he, near, same night, the hole black, the crown at the lower right. `shock`. His hand starts at 19.625 and lies on his own crown from 20.625. 21.8 the shell comes in, over his face at about 22.15.

## First and last frame
Both show only the spiral shell, sliding left at 1400 px/s, spiral centre at (0,0) at the cut. First = last frame of s10, last = first frame of s11. The slide runs through both cuts without a jump. Speed at the cuts is `VSH`; `VAC` only hurries it in the middle.

## Sound events
- 0.0 to 0.95 shell slides off; 0.95 to 2.1 evening silence; 2.1 whistle of the fall
- 2.25 it lands: heavy, water hisses, steam to 3.9; 2.5 to 3.375 jaws creak, fire roars up and stays to 8.125
- 3.875 to 4.125 hoofs; fist on cap 4.25, 4.875, 5.5; cap plucked 4.5, 5.125, 5.75; in the tub 4.625, 5.25, 5.875
- 5.875 to 6.6 many feet run; 6.0 to 6.25 three hoof steps into the fire; 6.375 tub set down, crackle
- 6.625 tug, wood creaks; 6.875 the tree pops out; 7.625 to 7.75 swing; 7.875 flies; 8.0 falls into the fire
- 8.125 to 8.25 jaws shut, fire muffled at once; to 8.875 smoke, low hiss
- 8.875 a cricket, stops at 10.0; 10.0 to 11.125 one long low breath; 11.125 window out (tiny click); 11.125 to 11.875 nothing
- 11.875 fire is back; steps 12.125, 12.25, 12.375; 13.25 he draws breath; 13.625 blows; 14.0 the hole is out; to 14.4 hiss
- 14.625 to 15.0 three steps, slow drum; 15.125 to 15.375 litter creaks down; 15.5 gold slips; 15.875 to 16.25 it slides
- 16.625 snap, fire muffled; silence; 16.875, 17.125 chewing; 17.375 spits; 17.75 crown bounces, 18.0 lands, 18.125 to 18.375 tips over
- 18.75 his breath stops; 20.625 hand on metal, very small; 21.8 the shell comes in

## Sound now
`audio/cues/s25.json`. The hum of the hole (B flat) and a draught run until the hole is blown out, then dead air. A furnace roars whenever the mouth is open. A devils' shawm holds one note twice and is bitten off twice (8.125, 16.625). A low drum plays the beat of s06 under the caps, later four slow strokes; the snap is the fifth.
Leave 11.2 to 11.8 empty: it is the point of the scene. Keep the silence before and after the crown. Loudest: 2.25. The shell's slide starts in s10 and must not be struck again at the cut; the one at the end lies over the cut into s11.

## How it is built
- `scene.py`: who does what when, all clocks at the top. `base.py`: helpers, bent devils' legs, shell. `beast.py`: mouth, jaws, fire, smoke, light; its `CLOCK` is filled by scene.py before setup. `land.py`: the ruled land of s06, copied numbers, 100 px lower.
- `cpu.py`: layout look without the graphics card: `python scenes/s25/cpu.py 4.5 12.0` or `strip T0 N`, pictures out/frames/s25_cpu_*.jpg. No light, no hole in it.
- Loads scenes/t_drolleries/moves.py and scenes/t_villagers/moves.py.
- Cut-outs `assets/cut/s25/`: `tools/cut.py` with `cuts.json` (devils d*, giant luc), then `bake.py`, then `bake_r2.py` (always after it, else the giant's cheeks are the bad ones). Scans: Livre de la Vigne, Bodleian MS Douce 134, in research/raw.
- `hell_back2.png` is made by no script. Do not lose it.
- Borrows from s10 (shell, snail, hell_up, hell_low, hell_paths.npy, tower, smoke), s06 (plates and houses), s08/bk/col_1.png (statue), s02/beam.png, cast (villagers, stocking, giant, tub), fool/motley. Nobody borrows from here.

## Learned the hard way
- The jaws shut by bending the drawing (`J`). Two stiff pieces cannot close.
- What goes into the mouth is cut off at the corner of the jaws (`gullet`), else it comes out through the cheek. The statue is painted twice: left of `XL` in front of everything, right of it behind the teeth.
- A devil who rolls up the field was tried and thrown out: hands did not touch it, it changed shape.
- Too many jokes in a row made it harmless. The swallowed house was gone in one second; it needs its three seconds.
- The people laughed when the caps went; nobody understood it. They are shocked now.
- The giant's head must not cover the hole, and he must be seen to blow at it. In his shot the hole hangs lower and larger than elsewhere on purpose.
- Fists stay on the trunk for the whole tree. Fur is never mirrored.
- The near shot of him must be the same night: hole out, crown there, no new stars.
- Give figures more light, not the sky.
- `tools/acting.py` reports `effort` at 6.39 to 7.01. That is the green devil, not him.

## Weak points
- 4.5: the lifted cap hangs at the devil's forearm, beside his fist.
- 14.625: the arms of the bearers hang down; nobody grips the poles.
- 12.1 and 13.25: the giant comes in three jumps, and his round cheeks appear in one swap.
- At both ends the shell reads as a brown curtain; no snail is seen with it.
- Only one tree is pulled. After the giant all three are holes.
- It is still a lot for 23 seconds.
