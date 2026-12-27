# s37 THE FOOL HAS A BACK: 17 s, 408 frames

One take, no cut. He forgets that he is a picture: line, paper, wood. From here to the Geometer (s38, s39, s16) he stays wood.

## What happens
- **0 to 3.375, paper.** The bare page with the black bar line of s36. 0.25 the line turns: it is he, paper seen from the edge. 0.5 he faces us, both hands up: where am I? The camera goes near (0.6 to 1.35). 1.5 he turns and is a line again (1.75). 1.875 he comes out on the other side and scratches his head. 2.75 a line once more (2.875). While he is a line the camera goes back and the foot of the page bends towards us: a floor.
- **3.375 to 4.75, out of the page.** The line turns for the third time; 3.625 he stands flat in the page. **3.875 the page tears round him**, bits of parchment fly, and he WALKS out of it (4.0 to 4.5, one step a pose), towards us and to the left, one arm still up as in his picture. Behind him stays the hole in his shape, with a thick torn lip. He does not see it. 4.625 he stands. 4.875 he lays a hand on his flat belly and strokes it: `look`. The camera goes to him, the hole leaves the frame.
- **5.5 to 6.875, he swells.** The belly like bread, too big at first (5.875), arms and legs, the head (6.25), last the nose (6.5): `shock`.
- **6.875 to 7.875, he sounds.** The fist goes far out, knocks at 7.125 and 7.5, the belly gives way and jumps back, he listens. **7.875 `delight`**, both hands up, he bounces.
- **8.875 to 11.5, the back.** He looks over his shoulder; 9.375 to 10.0 he goes after his own back in five steps, his head ahead of the body. 10.0 he stands three quarters from behind, his face over the shoulder to us: bare wood, a deep hollow with the marks of the gouge. **10.25 `shock`**, arms flung out so that the hollow stays free, held until 11.5.
- **11.625 to 13.25, the idea.** The camera draws back: there is the hole. He POINTS at it, `happy`, held until 12.25. 12.375 to 13.0 he walks there and turns his back to it, the camera goes with him to the side, so that one looks along the page: thin sheet, thick Fool. 13.125 he takes the pose of his picture.
- **13.375 to 15, too thick.** 13.375 first shove backwards: bump, `worry`. 13.625 he looks at his round belly, one hand on it. 14.125 he takes a run. **14.375 second shove: he is stuck with his seat in the hole, legs in the air**, kicks three times. 15.0 he falls out.
- **15 to 17, beside it.** Two steps to the right, 15.375 `sad`, his blue hand goes into the breast of his empty shape. The camera is back in front; at 15.7 both are whole, then it goes slowly nearer, to the knees.

## First and last frame
- **First:** `out/handover/s36_last.png`, exactly (bare vellum, bar line at x 1577 to 1585, y 250 to 729). If s36 changes its last picture: `python scenes/s37/page37.py` again, then the final.
- **Last (nearer than in round 1):** the black outline stands left of the middle, arm raised; he, solid, `sad`, stands at its RIGHT, his blue arm goes to the left into its breast; both from cap to knee; his shadow falls to the right on the pale page.

## Sound events
0.25 paper turns | 1.5 paper turns | 1.875 turns | 2.375, 2.625 scratches his head | 2.75 turns | 2.8 to 3.3 a room opens from below, the light changes | 3.375 turns | **3.875 parchment tears, he breaks out**; steps 4.0, 4.125, 4.25, 4.375, 4.5, stands 4.625 | 4.875 flat hand on paper, dry rustle, again 5.25 | **5.5 creak, the belly fills (biggest 5.875)** | 5.625 small knocks in the joints | **6.0 the head fills (biggest 6.25)** | **6.5 the nose: pop** (longest 6.625) | **7.125 and 7.5 two knocks on hollow wood** | 7.875 he laughs, bells; bounces 8.25, 8.5, 8.75 | 8.875 bells, looks round | 9.375 to 9.875 small wooden steps, one every eighth | 10.0 stands | **10.25 a start, his arms fly out** | 11.625 the head creaks round, the hole comes into view: low | 11.875 he points | 12.375 to 13.0 six steps, one every eighth | 13.125 he stands with his back to it | **13.375 bump, hollow** | 13.625 a hand on wood | 14.125 he crouches | **14.375 a hard bump and a squeeze: stuck**; kicks 14.625, 14.75, 14.875 | **15.0 plop, he is out, lands** | 15.125, 15.25 two steps | 15.5 to 15.625 the hand goes into the outline; then nothing.

## How it is built
- `scene.py`: 0 to 3.375 the paper puppet of the kit, turned about its own axis; then it plays `out/frames3d/s37/00081.png` to `00407.png` (number = film frame). A missing number means: the last pose, enlarged and shifted by the drift of the camera (`near()` in plan.py). Only where the camera travels has every film frame its own picture. `BURST`: chips of paint, bits of parchment. `empty.png` is the room without him (a copy of frame 78, which is always empty); `room()` lets it come up from the foot of the page. The page is drawn at .8 and brought back, because the grade squeezes everything above .8.
- `act37.py`: ONE clock: poses, faces, hands, places, swelling, camera. Change a pose, move the pictures of that time away, `python scenes/s37/plan.py`, render again. Signs: legs apart = legL minus, legR plus. Where the head looks = turn minus (hips + torso + head twist), plus is screen left.
- `reach37.py` finds the arm angles that bring a hand to a point of the body.
- `r37.py`: Blender. `python tools/blend.py "s37 solid" scenes/s37/r37.py out/frames3d/s37 render` (list in `plan.json`). Look without the graphics card: `CPU=1 TEST=1 CPUW=640 python -m kit.gpuq cpu "s37 poses" -- tools/bin/blender-4.5.18-windows-x64/blender.exe -b --factory-startup -P scenes/s37/r37.py -- OUT_FOLDER 129,392`, 5 s a picture. It saved the scene twice, the line for the card is long.
- `hole37.py`: the hole is the outline of the wooden rig itself in the pose OUTL, with five rips (TEARS); it also makes `edge.npz`, the lip of the hole: a real mesh, curled a little, with the thickness of the sheet. If OUTL changes, run it again (two commands in its head). `page37.py`: the page. `page37c.py`: light and page tone. Frames whose shifted neighbour would leave the edge bare get their own picture (`gap()` in plan.py). HOLE_ON=3.875: the hole opens while he stands exactly in front of it. `page_flat.jpg` is page.jpg without its dark edges, for the parts of the wall that only the side camera sees. While he is stuck `HIPZ` keeps his hips at the height of the hole, and `toe=1` lets his shoes follow the legs.

## For s38, s39 and s16: his rig
- Code `scenes/s37/rig/` (solidfool.py, common3d.py), parts `assets/plates/s37/rig/` (not in git). `import sys; sys.path[:0]=['scenes/s37/rig','kit']; from solidfool import *` gives everything that out/check/solid/README.md describes and `cap` for the size.
- **Changed in round 1 (solidfool.py):** pleated painted sleeve heads close the shoulders, the shoulders sit nearer the chest, the forearms are closed sleeves with a gold cuff (they replace foreL/foreR), hands 1.14 larger with stronger cracks, crown lower and over the middle of the head with a cap under it, both shoes red all round. No parts file was changed. s16 has an older copy in scenes/s16/rig: copy solidfool.py there (first import line differs) or he changes his sleeves between s39 and s16.
- **The Compass** hangs at his right hip (screen left when he faces us), closed, on a red cord: `Fool(..., compass=True)` is the default. It should hang straight down: see the end of `act37.act`.
- **Changed in round 2 (solidfool.py):** real folds are carved into chest, thighs, shins and upper arms (`folds()`, when the parts are loaded; no parts file was changed), the shoulders are gathered sleeves down to a band, a pleated skirt of the doublet with a gold hem (`basque`) covers waist and hip joint, the Compass hangs in front of it. In s37 his belly stays rounder than the carving: `FAT` in act37.py (torso 1.38, hips 1.24). For the same Fool in s38, s39 give `F.swell` these numbers.
- `F.swell({'torso':.03, 'head':(1.75,1.22), 'nose':0})`: thickness, or (thickness, width), of single parts. {} = carved.

## Tried and thrown out
- Hole absent until 11.75, he comes back to it from the left: strangers asked where it came from. Now he leaves it when he walks out.
- Sliding out sideways in a frozen pose: a cut-out being pulled.
- Two looks over the shoulder and a full back view: half a second for the turn, and the hollow was taken for his open front. Now one look, five steps, and the three-quarter view held for 1.5 s with free hands.
- The failed attempt seen from the front, two small nods: nobody saw why he does not fit. From the side it is a joke that needs no words.
- The hole from the paper cut-out, smoothed: a melted lump. A painted pale rim with a soft shade: a sticker with a halo. Long curved rips: tails.
- Hands pointing at the camera in the laugh: stumps. Nose at twice its length in profile: a glitch.
- Shoulders as balls, trunk as a smooth egg: a toy put together from parts.

## Weak points
- 2.8 to 3.35: page turns into room while he is a line. The floor comes up from below in half a second; it is a wipe, the sheet does not really bend. `TONE` in scene.py brings the room to the colour of the page.
- 3.875: he bursts out in one pose; the ripping itself is told by the bits of parchment and the sound.
- 5.0 to 5.4: the camera is still arriving while he strokes his belly.
- 9.0 to 9.75 and 12.4 to 13.0: in profile the painted eye is flat.
- 12.75 to 13.25: the camera swings to the side while he walks and turns: the busiest second of the scene.
- 13.6 to 14.1: his legs are cut by the lower edge; the eye goes to face, belly and hole.
- The hole is flat black inside; only its lip has depth.
- `python tools/acting.py s37` measures the paper stand-in with the same clock.
- The bits of parchment (3.875, 13.375, 14.375) are small and pale: where they fly in front of him they look like specks. Fewer and larger ones would be better (`chips()`).
- Kept: the pictures of round 1 in `out/frames3d/s37_r1/`, code and film in `out/versions/s37_v3r2/`.
