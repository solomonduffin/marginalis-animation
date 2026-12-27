# s15 THE FOLDED LAND: 18 s, 432 frames (version 3, repair round 2)

All times are scene seconds. One want through the whole scene: HOME, and hiding the hole in it. The one he wants most is the Marotte.

## What happens
- **P, 0 to 3.75: the scraped page.** Close: he kneels, `sad`, on the ruled vellum, the Marotte beside him, sad too. The page still carries the pale ghost of his valley. 1.0 he bends down, 1.125 the Compass stands, 1.25 to 1.875 one white arc. While the camera draws back (1.25 to 2.625) the valley runs out of the arc in rings (1.875 to 3.5) and fills its ghost with colour; people, trees, castle and house stand up. 2.5 he looks up: `happy`.
- **H, 3.75 to 6.0: his face, and hers.** The Marotte is as large as he is and alone against river and trees. He looks at HER, she at him. 4.625 both laugh, he lifts his hand; 4.875 the people lift their arms.
- **N1, 6.0 to 7.625: the hole.** He stands with his hand down (nobody can think his gesture made it). 6.25 a violet hole tears open at the edge of the land, its light lies on the ground and on him. 6.5 the people and the Marotte start. 6.625 hand to his mouth: `worry`. The camera goes a little nearer (6.75 to 7.4).
- **B, 7.625 to 13.0: the blanket.** A real camera move in Blender: nearer 7.8 to 8.75, still until 12.3, back until 13.0. 7.875 to 8.25 he lays the Compass on the ground (three poses). 8.5 to 8.625 his hands go to the edge of the land, four fingers come over it. 8.875 to 9.375 he lifts it in five poses, holds it upright until 9.625, 9.625 to 10.0 he draws it over the hole, drawing back on his knees. It hangs in folds from his hands; the light of the hole shines through the skin, soft at first, with a sharp torn outline when it lies. **10.5 first pat: it gives way and the light sinks; 10.875 second pat: it is out.** `happy`. **11.25 one pleat springs up by itself under his hand, light under it; he still smiles (0.6 s).** 11.875 `shock`; from 12.0 pleats run out to both sides, a pair every eighth of a second. The first ones lift and shake him, then (12.375 to 13.0) the land runs away from under his knees like a tablecloth and leaves him and the Compass on the bare page.
- **F, 13.0 to 15.0: the people fold too.** He kneels large on the bare page at the right, `shock`, one arm out. On the folding land: green man, white hood, yellow man, Marotte. One after the other they crease like cards and wave on: 13.25, 13.625, 14.0. The valley rises behind them.
- **R, 15.0 to 18: left behind.** The Marotte leans out of the folds with a large sad face, a hand's breadth from his fingers. The land gathers and rolls away and takes her with it; his arm always points along the line from his shoulder to her face. The ball is round at 16.4. 16.125 to 17.0 she is drawn in, eight small jerks, while it is still light. 17.0 to 17.4 the light goes: he turns dark (never transparent). The ball leaves the ground and is alone.

## First and last frame
- **First:** close view of him kneeling on the page with the ghost of the valley, the Marotte left of him with her whole head in the picture (her place changed in this round). It follows the Loom (s35) by a cut.
- **Last:** the picture of version 2: the folded ball, centre (0,0), radius about 200, on near-black. s36 begins with it. The last frames go over into the old picture (LASTP in scene.py).

## Sound events
0 air over an empty page | 1.125 Compass set down | 1.25 to 1.875 scratch of the arc | 1.875 to 3.5 card riffles outward; castle and house last | **2.5 HOME** | 4.625 both laugh, a bell | 4.875 arms up | **6.25 the hole tears, the tune breaks off; it hums until 10.0, muffled until 10.875** | 6.5 people start back | 6.625 bells | 7.875 to 8.25 the Compass is laid on the ground | 8.625 fingers on card | 8.875 to 9.375 card lifted, creaks | 9.625 to 10.0 it goes over; **10.0 soft flat clap, the hum goes under a blanket** | **10.5 pat, the hum sinks; 10.875 pat, the hum is out** | silence, relief | **11.25 one card crack, by itself; the hum flickers** | 11.875 bells (shock) | **12.0 card cracks, eight a second to 13.0** | 12.4 to 12.9 the land is dragged over the page | 12.5 he drops on his knees | 13.25, 13.625, 14.0 one dry crease for each person | 13.0 to 16.4 the great gathering, swelling, stops at 16.4 | 15.25 his bells | **16.125 to 17.0 eight small dry clicks in silence, one small bell under the last** | 17.0 to 18 almost nothing.

## How it is built
Blender draws the land, `ink3.py` finishes it, the figures are puppets.
- `scene.py`: one function a shot (`P H N1 B F R`). `act3.py`: times and poses. `geo3.py`: which 3D picture is what (see its head), cameras, the folding clocks, and the whole clock of shot B (Blender needs it too): `CAMB` camera, `STB` what the land does when, `ROLL` the states of the blanket, `drape` its folds, `GLOW`/`LEAK` the light, `BACK` how he draws back, `PULL` how the land leaves him. `geo.py`, `people.py`, `fold12.npz`: the land and the solved paper of version 2, unchanged.
- `bake15.py` (no graphics card): the light in the skin (`glow_a`, `glow_b`), trees, house, castle and sheep without their pale rim (`r_*.png`), the four fingers over the edge (`grip_L`, `grip_R`).
- `world3.py` runs the material and light part of `world.py` with a ruled page. The light through the skin is an emission in the material of the back; a lamp in the hole colours the ground and the undersides. `python tools/blend.py "s15" scenes/s15/world3.py out/frames3d/s15_v3 all`: about 190 pictures, 1.5 s each at draft. Existing ones are kept, so move away what must change. Then `python -m kit.gpuq cpu "s15 ink" -- python scenes/s15/ink3.py` writes `out/frames3d/s15_v3k`.
- `ink3.py` keeps the sharp land of version 2 (`s15_rk`, `s15_r1`) where the view is the same (P, N1, the close view). Do not delete those folders. `s15_v3_r1`, `s15_v3k_r1`: pictures of round 1.
- `fake3.py`: rough pictures without the graphics card; scene.py uses them for any picture that is missing. **If a frame shows flat triangles, a 3D picture is missing.** `cpu.py OUT.jpg t,t [scale] [cols]` shows the scene without the graphics card (its hole is a dummy, its groups are soft): very good for staging while the queue is long.
- `wash()`: soft gradients. A half-transparent colour drawn with draw2d comes out as added light (Skia writes straight alpha, the engine expects premultiplied); so colour and shape are drawn apart.
- The creased people: `card()`, creases in `CR`, angles in `angle()`; each is drawn large in its own layer first, so it stays sharp.
- Earlier versions: `out/versions/s15_v3_before/` (25 s), `s15_v3r1/`, `s15_v3r2/` (before this round).
- Borrowed from here by others: s16 (`fold12.npz`, `last.json`, `land.jpg`), s36 and s26 (`land.jpg`), s10 (`etched.jpg`).

## Weak points
- 8.625 to 8.875 his hands lie at the edge of the land rather than round it (the arms are just long enough); from 8.875 on the fingers are over it.
- 14.2 to 15.0 the yellow man stands close behind the woman in the white hood and overlaps her when both are creased.
- 11.25 to 11.875 small teeth in the edge of the strip left of the first pleat (triangles of the mesh, flat shading).
- 17.2 to 17.45 the thin shadow of the ball ends at his dark hand and can look like something he holds.
- B: his face is about a fifth of the frame high; while he works it looks down.
- P: people, trees and castle still rise small and quickly (2.6 to 3.5); the close view after it shows who matters.
- The castle stands on four strips; their dark sides are filled in by `joints()` in ink3.py (B and F). A thin dark line can remain.
- `out/handover/s15_last.png` is still the file of version 2 on purpose: s36 (`stave.py`) cuts its ball out of it. The new last frame is the same picture.

## Thrown out
- The blanket seen from the land towards the empty page: the castle was behind the camera, the page read as a wall.
- The lifted land as a few flat facets with a blurred violet stain painted over it (round 1); fists that lay on it; him kneeling in the pleats while they grew through his legs; him fading out transparent.
- The hanging stones, the moon, the far rocks, the descent, the cap with the castle (order of version 3).
- From version 2: zip, gold seam, a long crack, a strip lifted from the side (nobody saw it).
- A page with strong mottling: it read as sand. Turning the edge by an angle that dies out sideways: the ends stood up like walls; now the crease runs out obliquely.
