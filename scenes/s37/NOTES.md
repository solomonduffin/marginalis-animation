# s37 THE FOOL HAS A BACK: 17 s, 408 frames

One take, no cut. He forgets that he is a picture: line, paper, wood. From here to the Geometer (s38, s39, s16) he stays wood.

## What happens
- **0 to 3.875, paper.** The bare page with the black bar line of s36. 0.5 the line turns: it is he, paper seen from the edge. 0.75 he faces us, hand up, looks to the left: `curious`. The camera comes nearer until 2.1. 1.75 he turns round and is a line again (2.0). 2.375 he comes out on the other side, looks to the right: `worry`. 3.375 a line once more (3.5). While he is a line, the light in the page changes: the page gets a wall and a floor.
- **3.875 to 7.25, he swells.** He comes out of the line and throws a real shadow. The camera goes to him. 4.875 he lays a flat hand on his flat belly: `look`. 5.5 his belly blows up like bread, too big at first (5.875), then arms and legs (5.75), then the head (6.125 to 6.5), last his nose (6.75): `shock`.
- **7.375 to 9.75, he sounds.** He looks at himself, 7.75 and 8.0 he knocks on his chest, listens, 8.5 `delight` (the only laugh of this part), held.
- **9.875 to 12.25, the back.** He looks over his shoulder, 10.375 runs round himself one and a half times like a dog after its tail, 11.5 he stands with his back to us: bare wood, hollowed, marks of the gouge. His hand feels it: `wonder`.
- **12.25 to 15.1, the hole.** He turns his head to the right: `shock`. 12.5 the camera draws back and shows the hole in the page, his own shape. 13.25 he walks to it, `happy`; 13.875 he stands before it with his arm up as in the outline and 14.125 steps back into it. 14.25 bump, `worry`: his belly stays outside. 14.5 to 15.1 he pushes at it with both hands. No.
- **15.125 to 17, beside it.** He steps aside, 15.5 `sad`, and lays his hand into the empty breast of the outline. Hold.

## First and last frame
- **First:** `out/handover/s36_last.png`, exactly (bare vellum, bar line at x 1577 to 1585, y 250 to 729). If s36 changes its last picture: `python scenes/s37/page37.py` again, then the final.
- **Last:** he, solid, `sad`, at the left of the middle; his right hand (ochre arm) lies in the breast of the black outline at the right; pale page, warm light from the upper left. A slow push that has nearly stopped.

## Sound events
0.5 paper turns | 1.75 paper turns | 2.375 turns | 3.375 turns | 3.5 to 3.875 the light changes, a room opens | 3.875 turns | 4.875 flat hand on paper, a dry rustle | **5.5 creak, the belly fills (biggest 5.875)** | 5.75 small knocks in the joints | **6.125 the head fills (biggest 6.375)** | **6.75 the nose: pop** | **7.75 and 8.0 two knocks on hollow wood** | 8.5 he laughs, bells | 10.375 to 11.375 small wooden steps, one every eighth | 11.5 his hand on raw wood | 12.25 bells, a start | 12.5 to 13.1 the hole comes into view: low | 13.25 to 13.75 steps 13.25, 13.5, 13.75 | 14.125 he leans in | **14.25 bump, hollow** | 14.75, 15.0 he pushes, wood creaks | 15.125 to 15.4 steps aside | 15.5 to 15.75 the hand goes into the outline; then nothing.

## How it is built
- `scene.py`: 0 to 3.875 the paper puppet of the kit, turned about its own axis; then it plays the pictures `out/frames3d/s37/00093.png` to `00407.png` (number = film frame). A missing number means: same as the one before. `00087.png` is the empty room. The grade of the film squeezes everything above .8, so the page is drawn at .8 and brought back (`expo=.8, gain=1.25`).
- `act37.py`: ONE clock: poses, faces, hands, places, swelling, camera. Plain Python. Change a pose here, delete the pictures of that time, render again.
- `r37.py`: Blender. `python tools/blend.py "s37 solid" scenes/s37/r37.py out/frames3d/s37 render` (list in `plan.json`, made by `plan.py`). About SPF s a picture at draft settings (1280 x 720, 64 samples).
- **Look without the graphics card:** `CPU=1 TEST=1 python -m kit.gpuq cpu "s37 poses" -- tools/bin/blender-4.5.18-windows-x64/blender.exe -b --factory-startup -P scenes/s37/r37.py -- OUT_FOLDER 129,392`: 2 to 3 s a picture; `CPUW=1120` makes it larger. This saved the scene, because the line was long.
- `page37.py`: page and hole, from the plate of s36. `page37c.py`: light and page tone.
- The hole is switched on at 11.75, when its place is outside the frame (HOLE_ON).

## For s38, s39 and s16: his rig
- Code `scenes/s37/rig/` (solidfool.py, common3d.py), parts `assets/plates/s37/rig/` (parts, tex; not in git). `import sys; sys.path[:0]=['scenes/s37/rig','kit']; from solidfool import *` gives everything that out/check/solid/README.md describes (`Fool, start, area, camera, shoot, loop, lerp, walk`) and `cap` for the size.
- **The Compass** hangs at his right hip (screen left when he faces us), closed, on a red cord: `Fool(..., compass=True)` is the default. It should hang straight down: give the joint `compass=(-lean of the hips,...)` as at the end of `act37.act`.
- `F.swell({'torso':.03, 'head':(1.75,1.22), 'nose':0})`: thickness, or (thickness, width), of single parts. {} = carved.
- Hand to the belly: forearm forward and the upper arm twisted inwards, for example `armL=(10,8,74), foreL=(0,102,0)`; the right arm with minus.
- The light: one warm sun from the upper left in front, `sun` in r37.py; page tone GAIN in page37c.py.

## Tried and thrown out
- His old hole (as high as he is): he looked too small for it. It is now .875 of his height.
- Swelling seen from the front: nobody would see it. He stands turned by 45 degrees and overshoots.
- Forearm bent in the plane of the drawing: the hand went behind him.
- The page with strong relief looked like plaster.

## Weak points
