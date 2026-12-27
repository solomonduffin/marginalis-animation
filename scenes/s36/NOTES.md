# s36 THE STAVE: 15 s, 360 frames (version 3, new scene, a vision; the Fool is not in it)

All times are scene seconds.

## What happens
- **0 to 0.1:** the folded ball of s15 alone in the dark.
- **0.1 to 1.5:** its pleats open one after the other, from right to left, along a sharp zigzag edge: under them lies a small painted world with a red castle. **0.6 to 0.9** a thin red line runs behind it, from the far right to the upper left, much too straight.
- **1.4 to 3.4:** we draw back. The light comes OUT OF the red line: first its own beam, then the other three and the slabs, then the ruled sky and a pale disc as large as a sun.
- **3.6 to 6.1:** a slab comes from behind us: gilt edge, then a quiet black plane with small points; the pale sun shines in it. It covers half the picture; the world hangs beside it, 60 pixels wide.
- **6.1:** it locks. One lurch, the small world bobs and **flares (6.1 to 6.35)** like a struck bell. **6.25 to 7.1 a ring of light leaves it** and grows; where it passes, holes open in the great slab: the castle that stands on our world. Tree 7.1, house 7.3, the rest until 7.8.
- **7.3 to 8.05 nothing moves but the world: the one picture.**
- **8.05 to 11.3:** the view swings to the side, the beams straighten. The pictures stay open: **9.7 to 10.0 boat, castle, tree and house stand in a row.** Then they shut one after the other from left to right: boat 9.97, castle 10.1, tree 10.26, house 10.41 (0.38 s each). Empty black squares are left.
- **10.75 to 11.75:** the night is rolled up like a scroll, from right to left (the heaven that "departed as a scroll"). Under it lies a leaf of old music in real ink, with every line and square in the same place.
- **11.75 to 12.95:** one line of chant, held. Two other notes have a black dot: the world is the coloured dot of the lowest note.
- **12.95 to 13.9:** the ink runs into the bar line, drawn out into threads, the nearest first. The world does not go with it: the notes pass behind it.
- **13.9 to 14.2:** the world alone on the bare page with the line. It draws back a little. **14.2 to 14.55** it rolls to the line and goes in; the line trembles like a string until 14.87. **Then stillness.**

## First and last frame
- **First** = `out/handover/s15_last.png` (read from there when the frames are made: if that picture changes, delete `out/frames3d/s36_r2/0000` to `0040.png` and make them again).
- **Last** = bare vellum, bar line at x 1577 to 1585, y 250 to 729. Unchanged to the last bit since round 1; s37 starts from `out/handover/s36_last.png`. The camera does not move after 11.4.

## Sound events
0.1 to 1.5 paper opens, pleat after pleat, dry ticks from right to left; a village bell inside the ball | 0.6 a thin line begins, one very thin high tone; at the frame edge 0.9 | 1.4 to 3.4 one very deep tone comes up with the light | 3.6 slow grinding, like a mill, getting nearer | **6.1 the slab locks: one struck note** | **6.15 the small world answers: its bell, clear and large; the ring leaves it 6.25** | **6.45 to 7.1 holes open, a run of small wooden clacks, from right to left**; tree 7.1, house 7.3, the rest until 7.8 | 7.3 to 8.05 stillness | 8.05 the swing begins | notes of the chant, one for each picture that goes shut: **9.97 (boat), 10.1 (castle), 10.26 (tree), 10.41 (house)** | **10.75 to 11.75 the night is rolled up: stiff parchment, one long roll from right to left** | 11.75 to 12.95 the chant, the last note held longer because of the dot | **12.95 to 13.9 the ink is sucked into the line, faster and faster: a note goes in at 13.22, 13.42, 13.58, 13.7 and 13.8** | 13.9 silence, only the small bell | 14.2 the world rolls | **14.53 it goes into the line: one plucked string, dies until 14.87** | 15.0 silence.

## How it is built
A small renderer of its own, no Blender: exact shapes in a shader, inked like a print.
- `stave.py`: all times and the camera (`state(t)`), makes the frames. `stave.glsl`: the forms, the colours, the page, the roll. `common.glsl`, `ink.glsl`, `etch.py`: ruling, pen contour, the renderer. `notes_.py`: the melody. `scene.py` only plays the frames, with the house look switched off.
- In `state`, `a` is an older, slower clock for everything before the lock; its numbers are not scene seconds.
- `plates.py` makes `assets/plates/s36/`: page, bare page, the small world (`s15/land.jpg` round a ball, castle of s02), the pictures of holes (36 x 36; castle on the great slab 48 x 48; castle, tree, house and boat drawn by hand for the punch). `sky.npy` is a copy from `out/check/colossus/w`. The bar line comes out the same only if nothing before it uses `rng` more or less often.
- **The pleats:** `pleat()`, `FRO`. **The light:** `EBR`; a beam it has not reached is invisible. **The ring:** `WAV` = its radius round the world, `FL` = the flare. **The holes:** opened by `WAV`, shut by `SHUT`. **The sun in the slab:** `SGL`. **The roll:** `RF` = place, `RR` = radius, `pgs()` in common.glsl and ink.glsl. **The ink:** `SLD`; the source of a point at distance d from the bar is sqrt(d^2 + SLD^2). **The bar trembles:** `PLK`.
- The pictures of older versions lie in `out/frames3d/s36/` and `s36_r1/` (code in `out/versions/s36_v3r1/` and `s36_v3r2/`); nothing uses them now.
- **Frames:** `python -m kit.gpuq run "s36 frames" -- python scenes/s36/stave.py out/frames3d/s36_r2 frames 0-360` (existing ones are kept, so delete what must change). About 0.9 s a frame. Then `render.py s36 --final`.
- Draft settings: 2560 x 1440 points, taken down straight to 1920 x 1080. In full quality `cap()` gives 3840 x 2160.

## Tried and thrown out
- Folded ball to painted world as a cross-fade: two balls over each other. Now the pleats open.
- The slab arriving with its picture on it: nobody knew why a town was there.
- The holes opened by a light that starts at the slab's edge: nobody saw what set it off. Now the ring comes from the world.
- The castle shutting while the camera starts to turn: no reason, and the house was hardly seen. Now all pictures stay until they are seen from the front.
- The night fading to the page (grey brown); a soft spreading ring (video wipe); a ragged wet edge, with beams as red pipes and notes as flat boxes before the ink dried (a computer mask, three changes in one second). Now one change: the roll.
- The whole staff sliding into the bar as a stiff block, the world with it: a computer layer, and nobody saw the world go.
- The painted initial (a letter) and then the spray of ivy in its place: nobody knew what it was, and it drew the eye from the world. Nothing is there now.
- Grey squares of the other side of the leaf, and the hole in the third line: looked like mistakes.
- Rows of signs on the slabs: they looked like letters. The swan went too: her neck is a 2 or an S.
- Pictures of 26 x 26 equal holes: blobs. A castle whose left side was cut off flat: a wall of rings.

## Weak points
- 4.5 to 6.1 is one slow move; it lives on size and sound.
- While the slab passes, the beams run together inside the frame, near the right edge.
- The world on the page is 57 pixels wide; whoever does not know dotted notes sees a small world beside a square.
