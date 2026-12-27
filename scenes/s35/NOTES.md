# s35 The Loom. 12.0 s, 288 frames

A vision. The leaves of the Reader close to a ring over a quiet valley, draw the land out of the ground as threads and weave it again in the sky: a small round world with a sun in its middle. Below only bare vellum is left, and the Fool on his knees, tiny. We go to the new world until it fills the picture.

## What happens (scene seconds)
- 0 to 0.15 the valley: river, boat, fields, castle, blue mountains. He stands on the left bank, 150 px high (`calm`; 1.0 `wonder`).
- 0.15 to 1.82 sixteen black and gold leaves, eight from the right, eight from the left, come in near and large and fly to their places; their shadows run over the land. The light of the day gathers in strokes inside the ring.
- **1.8 to 3.0 the threads:** blue out of the river, then orange out of the field, green out of the meadow, each through the round opening of a leaf. No thread rises between us and the emptied ground (the curtain is open in front), so we see the bare ground grow and the boat fall dry (2.375). 2.625 he: `shock`, starts back.
- 3.0 to 4.65 the crown tips up until it faces us and opens like a flower. 3.75 to 4.35 the gold warp (128 rays), 3.75 to 4.4 the threads run to the middle. From about 4.2 houses, trees and animals are unravelled from the top down, each in 0.75 s, and their own colours fly off to the leaves; the last, far ones at about 6.4.
- **4.7 to 5.9 night bursts out from behind the wheel**; from now on the wheel is the only light. 5.0 to 5.4 he goes down on his knees (`wonder`) and stays there.
- 4.35 to 5.6 the small land is woven from its middle to its castle and trees. **5.6 to 6.7 the one picture:** the small finished land inside the gold rays and sixteen sheaves of thread. 5.7 to 7.9 it grows to its full size.
- 6.55 to 8.45 one wave goes round the ring, clockwise from the top: each leaf turns over and carries a small painting of something that was taken. 7.0 to 8.15 the sky is woven round the land, out to the cord. 7.7 to 8.5 the last ends leave the ground and run in.
- 8.5 to 9.6 HOLD: finished world (turns 8 degrees a second), leaves with pictures, bare land, he on his knees.
- 9.45 to 11.7 we go in (slow to start, fastest at 10.6); the leaves turn edge-on; the light becomes even; one sees that it is cloth. The castle comes to the top. 11.7 to 12 the view only creeps.

## First and last frame
- First: the quiet valley, horizon at 720 of 1080 (as before). It follows the flat page of s34 by a hard cut.
- Last (changed): the woven world fills the picture, castle on top, the river in a spiral, the gold cord in both upper corners. No Fool. Cut to s15: he kneels on the bare page, as he knelt here from 5.4 on.

## Sound events
0 quiet air, water | leaves fly over, 16 dry ticks: right .15 to .68 every .076, left .27 to .80 every .076; **1.82 the ring closes** | **1.85 to 2.6 the first threads rise, a high chord that fans out**; goes on to 4.4 | 2.375 the boat falls dry, small knock at 2.625 | 3.0 to 4.65 the ring tips up and opens, low; 3.75 to 4.35 the warp is strung | 4.2 to 6.4 houses and trees run off as threads, light ripping | **4.4 the first knot** | **4.7 to 5.9 night bursts out, strongest about 5.2 (the largest event)** | 4.4 to 8.15 the loom: steady, getting wider | 6.86 to 8.14 the wave of leaves, a soft click every .085 s | 7.7 to 8.5 the last ends run in, **8.15 the last ring, the cord closes** | **8.5 to 9.6 silence, or one held note** | 9.6 to 11.7 we go in, swelling, fastest at 10.6 | 12.0 cut.

## How it is built
- No Blender. `loom.py` every time and place: camera (eye 9.6 over the land, 1400 px focal length), ring, leaves (`flight`, `turned`, `leaf`), threads, `rho` (how far the ground is bare), `land`, `size`, `sky` (how far the round is woven). Units: x right, y away, z up. `python scenes/s35/loom.py` prints cameras.
- `scene.py`: sky and ground are ray-cast (WORLD); the round is ray-cast (ROUND) in two parts while there are threads: warp and cord (part 1), then leaves and upper threads, then the land over the ends of the threads (part 2). The weave: every ring is one thread that runs on over one ray and under the next, about 6 px thick at every size (a finer one comes in at each doubling). `round_a.png` is the outline of land and things. While the land is small, what stands on its rim is drawn up to 1.7 times taller (`un`).
- `things` and `unravel`: a house or tree is drawn as 24 strips whose upper edge sinks; `prepare` makes its threads in the colours of its own columns.
- Threads are lit lines (class Threads): 864 below, 864 above, about 900 from the things. After `T_FAR` each leaf takes one colour (field, river, meadow, ploughland, roofs): `PL`.
- Leaves are true flat boxes (class Cards), textures from `cards.npy`. By day they are lit from the middle of the ring and get paler with distance (`dg`).
- **Light:** `daylight(t)` the light inside the ring by day; `light(t)` 0 = day, 1 = only the wheel. `lamp()` in scene.py and in WORLD give the colour of the light at a place; change both. In the dive the round goes back to even light (`go`).
- `bake.py land far sky round things cards` (processor, 2 minutes) writes assets/plates/s35. Fields: `assets/plates/s15/land2.jpg`, its flat trees near us covered, the soft band of the river bank broken into strokes; castle on the rim `assets/cut/s15/p_castle.png`; distance and day sky: Herri met de Bles, Landscape with Saint John the Baptist (Cleveland, CC0); night: painted here with the brushes of `scenes/s13/sky.py`. Line work of the leaves: s33.
- A thing on the land has two pictures, `t/NAME.png` and `t/NAME_bare.png`.

## Tried and thrown out
- Everything in Blender: 9 s a frame, soft.
- The woven Fool who waves at the end (`out/versions/s35_v3r2`): nobody knew whether he was a copy, or whom he waved to; and the order wants him once.
- His raised arm on the ground: not readable at 150 px. Now one large change of outline: he goes down on his knees.
- Threads all round the emptied ground: they hid it. Land that is woven in its full size from the middle: half way it was only a swirl. Blue threads only after 5 s. Leaves turning one by one over 3 s.
- Weave made of cells of one colour: looked like a brick wall.

## Weak points
- His face on the ground is small; posture reads, the face hardly.
- Between 4.4 and 5.9 three things overlap: the houses come undone, the night bursts, the small land appears.
- What stands on the rim of the small land (5.6 to 6.7) is small, 30 to 60 px.
- In the final view the weave is 6 px: with draft settings it may shimmer a little while we go in.

`tools/acting.py` says PASS (4 faces: calm, wonder, shock, wonder). `bl_leaves.py` and `out/frames3d/s35/leaves` are no longer used.
