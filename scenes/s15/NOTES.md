# s15 THE FOLDED LAND: 18 s, 432 frames (version 3)

All times are scene seconds. One want through the whole scene: HOME, and hiding the hole in it.

## What happens
- **P, 0 to 3.875: the bare page.** He kneels on endless ruled vellum under a painted grey-blue sky: `sad`. 1.25 he sets the Compass down, 1.5 to 2.125 one white arc. 2.125 to 3.5 his valley runs out of it in rings, people, trees, castle and crooked house stand up like a pop-up book. 2.75 he looks up: `happy`.
- **H, 3.875 to 6.375: his face, home.** 4.125 the people lift their arms, 4.75 he laughs and lifts his hand.
- **N1, 6.375 to 8.375: the whole valley.** 6.625 a violet hole tears open at its edge. 7.0 the people start back. 7.125 hand to his mouth: `worry`.
- **B, 8.375 to 13.125: from the front, the blanket.** He kneels on the page behind the edge of his land, the hole before him. 8.75 to 9.0 he lays the Compass down beside him. 9.25 both hands have the edge, a little raised, held. 9.625 to 10.125 he lifts it, holds it upright; 10.25 to 10.5 he lets go and it falls over the hole, flat at 11.0 (the painting shows through its back, as in real books). He pats it at **11.0** and **11.375**: `happy`. 12.25 a pleat springs up where he patted, then pleats run out to both sides, two more every eighth of a second, and the hem draws away from him; 12.375 hands up: `shock`.
- **F, 13.125 to 15.375: the people fold too.** Four of them wave; one after the other they crease like cards and wave on: green 13.5, yellow 13.875, the lady in red 14.25, the red hood 14.625. Behind them the valley goes into pleats and rises.
- **R, 15.375 to 18: left behind.** The land gathers into a ball, away from him (to about 16.2). 15.5 he reaches for the Marotte, who looks out of the folds at him; held until 16.9. 16.9 to 17.3 four small jerks, she is drawn in part of the way and goes out with the light (17.35). 17.0 on the ball leaves the ground, the light goes, he sinks out of the picture. The ball alone in the dark.

## First and last frame
- **First:** he alone at the right on the bare ruled page. It follows the Loom (s35) by a cut.
- **Last:** the picture of version 2: the folded ball, centre (0,0), radius about 200, on near-black. s36 begins with it. Blender makes the same ball on the same clock; the last frames go over into the old picture (LASTP in scene.py).

## Sound events
0 air over an empty page | 1.25 to 1.375 Compass set down | 1.5 to 2.125 scratch of the arc | 2.125 to 3.5 card riffles outward; the castle and the house last | **2.75 HOME** | 4.125 arms up | 4.75 he laughs, a bell | **6.625 the hole tears, the tune breaks off; it hums until 10.5** | 7.0 people start back | 7.125 bells | 8.75 to 9.0 the Compass is laid on the skin | 9.25 hands on card | 9.625 to 10.0 card lifted, creaks | 10.25 to 10.5 it goes over; **10.5 flat clap, the hum is cut** | **11.0 pat, 11.375 pat** | silence, relief | **12.25 it folds by itself: card cracks at 12.25, 12.375, then eight a second to 13.1**; bells 12.375 | 13.5, 13.875, 14.25, 14.625 one dry crease for each person | 13.1 to 16.2 the great gathering, swelling, stops at 16.2 | 15.5 his bells | **15.9 to 16.9 silence, he reaches** | 16.9, 17.025, 17.15, 17.275 four dry clicks, one small bell under the last | 17.3 to 18 almost nothing.

## How it is built
Blender draws the land, `ink3.py` finishes it, the figures are puppets.
- `scene.py`: one function a shot (`P H N1 B F R`). `act3.py`: times and poses (it imports the poses of version 2 from `act2.py`). `geo3.py`: which 3D picture is what (see its head), cameras, the blanket (`sheetB`, `ROLL`, `PULL`), the clocks of the folding. `geo.py`, `people.py`, `fold12.npz`: the land and the solved paper of version 2, unchanged.
- `world3.py` runs the material and light part of `world.py` with a ruled page instead of the plain, without moon, stones and rocks. `python tools/blend.py "s15" scenes/s15/world3.py out/frames3d/s15_v3 all`: about 150 pictures, 1 s each at draft. Existing ones are kept, so delete what must change. Then `python -m kit.gpuq cpu "s15 ink" -- python scenes/s15/ink3.py` writes `out/frames3d/s15_v3k`.
- `ink3.py` keeps the sharp land of version 2 (`s15_rk`, `s15_r1`) where the view is the same (P, N1, the close view) and takes only page and sky from the new pictures. Do not delete those old folders.
- `fake3.py`: rough pictures without the graphics card; scene.py uses them for any picture that is missing. **If a frame shows flat triangles, a 3D picture is missing.** `cpu.py` shows the scene without the graphics card (its hole is a dummy, its groups are soft).
- The creased people: `card()`, creases in `CR`, angles in `angle()`.
- Version 2 (25 s) lies in `out/versions/s15_v3_before/`.
- Borrowed from here by others: s16 (`fold12.npz`, `last.json`, `land.jpg`), s36 and s26 (`land.jpg`), s10 (`etched.jpg`).

## Weak points
- 10.25 to 10.5 his hands leave the edge while it falls: he throws the blanket more than he lays it.
- The lifted land is dark, and the top of the hole is cut by a straight line, the crease the land turns on.
- The Compass lying on the page (9.0 to 13.1) has no shadow and its arc stands up: it seems to hang on a wall.
- 11.5 to 12.25 nothing moves but small things: meant as relief, the emptiest picture of the scene.
- The Marotte is not fully folded in before it is dark.
- `out/handover/s15_last.png` is still the file of version 2 (s36 cuts its ball out of it); the new last frame is the same picture, mean difference 1.3 of 255.

## Thrown out
- The hanging stones, the moon, the far rocks, the descent, the cap with the castle (order of version 3).
- From version 2: zip, gold seam, a long crack, a strip lifted from the side (nobody saw it).
- A page with strong mottling: it read as sand.
