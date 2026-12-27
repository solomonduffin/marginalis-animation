# s36 THE STAVE: 15 s, 360 frames (version 3, new scene, a vision; the Fool is not in it)

All times are scene seconds.

## What happens
- **0 to 0.4:** the folded ball of s15 alone in the dark.
- **0.4 to 2.0:** its pleats open one after the other, from the right to the left, along a sharp zigzag edge: under them lies a small painted world. It turns and brings its red castle to the front. **0.9 to 1.9** a thin red line runs behind it, much too straight.
- **1.9 to 4.2:** we draw back. The light comes OUT OF the red line: first its own beam, then the other three and the slabs, then the ruled sky and a pale disc as large as a sun.
- **4.4 to 7.3:** a slab comes from behind us: gilt edge, then a quiet black plane with small points. Nothing is drawn on it yet. It covers half the picture; the world hangs beside it, 60 pixels wide, with a rim of air.
- **7.3:** it locks. One lurch, the small world bobs. **7.35 to 8.0:** a light starts at the edge beside the small world and runs over the slab to the left, and where it passes, holes open: the castle that stands on our world. The same light runs away from us along the beams until 8.6 and opens the tree (7.65), the house (7.8) and the rest.
- **8.1 to 9.0 nothing moves but the world: the one picture.**
- **9.0 to 12.6:** the view swings to the side, the beams straighten. The holes go shut from left to right, slab after slab: castle 9.05 to 10.3, tree 9.85 to 10.85, house 10.2 to 11.2.
- **11.2 to 12.4:** the night draws back like wet ink, from right to left, with a sharp ragged edge; skin is left, damp and then dry. Beams are red lines, slabs are black squares.
- **11.95 to 13.0:** the ink dries from right to left; the clef is written from top to bottom (12.45 to 12.95), ivy grows out of the corner (12.3 to 13.0).
- **13.0 to 14.0:** one line of chant, held. Two other notes have a black dot: the world is the coloured dot of the lowest note. It is worn body colour now, no longer shiny.
- **14.0 to 14.7:** everything written slides into the bar line and is gone, as into a slit, the world too. **14.7 to 15:** bare vellum and the bar line.

## First and last frame
- **First** = `out/handover/s15_last.png` (read from there when the frames are made: if that picture changes, delete `out/frames3d/s36_r1/0000` to `0050.png` and make them again).
- Both handover pictures are the uncompressed frames, not taken from the video.
- **Last** = bare vellum, bar line at x 1577 to 1585, y 250 to 729, the same plate and camera as before; s37 starts from `out/handover/s36_last.png`. The camera does not move after 12.9.

## Sound events
0.4 to 2.0 paper opens, pleat after pleat, dry ticks from right to left; a village bell inside the ball | 0.9 a thin line begins, one very thin high tone; at the frame edge 1.4 | 1.9 to 4.2 one very deep tone comes up with the light | 4.4 slow grinding, like a mill, getting nearer | **7.3 the slab locks: one struck note** | **7.35 to 8.0 holes open, a run of small wooden clacks, from right to left**; tree 7.65, house 7.8; the light runs away along the beams until 8.6 | 7.5 the bell in the world answers | 8.1 to 9.0 stillness | 9.0 the swing begins | notes of the chant, one for each picture that goes shut: **9.05 (castle, long, to 10.3), 9.85 (tree), 10.2 (house), 10.55** | 11.2 to 12.4 the night draws back, a long wet breath | 11.95 to 12.9 ink dries, fine crackle | 12.45 to 12.95 the pen writes the clef | 13.0 the last note, held longer because of the dot | **14.0 to 14.7 everything is sucked into the line, faster and faster; the world goes in at 14.42; 14.7 it snaps shut** | 15.0 silence.

## How it is built
A small renderer of its own, no Blender: exact shapes in a shader, inked like a print.
- `stave.py`: all times and the camera (`state(t)`), makes the frames. `stave.glsl`: the forms, the colours, the page. `common.glsl`, `ink.glsl`, `etch.py`: ruling, pen contour, the renderer. `notes_.py`: the melody. `scene.py` only plays the frames, with the house look switched off.
- `plates.py` makes `assets/plates/s36/`: page, bare page, ivy, the small world (`s15/land.jpg` round a ball, castle of s02), the pictures of holes (36 x 36; castle, tree, house, boat drawn by hand for the punch, the rest from the film's cut-outs). `sky.npy` is a copy from `out/check/colossus/w`. The bar line comes out the same only if nothing before it uses `rng` more or less often.
- **The pleats:** `pleat()` in `stave.glsl` numbers the pleats of the picture of s15; `FRO` is the edge that runs over them. **The light:** `EBR` = how far it has come from the red line. **The holes:** `OP` opens, `SHUT` shuts them. **The page:** `RF` = radius of the skin round the disc, ragged by `pgr()` (in common.glsl and ink.glsl). **The slide:** `SLD`.
- **Frames:** `python -m kit.gpuq run "s36 frames" -- python scenes/s36/stave.py out/frames3d/s36_r1 frames 0-360` (existing ones are kept, so delete what must change). About 0.5 s a frame, 3 min in all. Then `render.py s36 --final`.
- Draft settings: 2560 x 1440 points (1280 x 720 with 2 x 2), taken down straight to 1920 x 1080. In full quality `cap()` gives 3840 x 2160.

## Tried and thrown out
- Folded ball to painted world as a cross-fade: two balls over each other. Now the pleats open.
- The slab arriving with its picture on it: nobody knew why a town was there, and near us it was cropped to rings.
- The night fading to the page: at once (draft) grey brown, as a soft spreading ring a video wipe with a muddy edge. Now a sharp wet edge.
- The ink fading out from left to right: a video effect, and nobody knew why one line stayed.
- Slab to note as a cross-fade (draft): gold holes and ink at once.
- The painted initial: it was a letter. Now a spray of ivy from the borders of the film.
- Rows of signs on the slabs: they looked like letters. The swan went too: her neck is a 2 or an S.
- Pictures of 26 x 26 equal holes: blobs. A world with brown fields: at 50 pixels an orange patchwork.

## Weak points
- 4.6 to 7.3 is one long slow move; it lives on size and sound.
- While the slab passes, the beams run together inside the frame, near the right edge.
- The third red line has a gap right of the bar line: it is so on the leaf.
