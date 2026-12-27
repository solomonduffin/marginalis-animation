# s40 THE ROSE WINDOW: 13 s, 312 frames

A vision, no Fool. The exact 120-cell (120 rooms, 720 panes, 1200 beams), built of gold and glass, turned in the fourth dimension, in a round gold rim that never moves out of its place: by the rim one sees what is before the window and what is behind it. Everything moves at 24.

## What happens (scene seconds)
- **0 to 0.95** a round window hangs in the lapis night: gold rim with beads, a flat rose of gold, blue and yellow glass, one small red room in the middle. From 0.35 the lens steps aside.
- **0.95 to 2.15** seen from the side (40 degrees) the flat window swells into a deep one: rooms push out before and behind the rim. To 3.2 the lens goes back to the front.
- **2.8 to 4.6** the red room grows out of the window towards us, before the rim.
- **4.6 to 6.5** it opens round us: red glass on every side, the window seen through its far door.
- **6.5 to 7.2** out through that door. The sky is still blue; from 6.8 to 7.45 ruby flows into it from the edges. The gold stars stay where they are.
- **7.2 to 8.2** the ruby sky, free, gold stars, the window in it. This is the picture to remember.
- **8.1 to 8.7** gold beams grow out of the ruby sky behind the rim, then one pane after the other lights up: the red room is behind the window. The lens steps aside again (46 degrees, 8.2 to 9.4).
- **9.0 to 9.7** the night outside is blue again. From the side: the window on the left, the great red room behind it on the right, two things apart.
- **9.7 to 10.6** the red room shrinks and slides into the window from behind; the window opens for it where it comes. The lens goes back to the front: the small red room is in the middle again.
- **10.5 to 11.1** the panes go out one after the other, like lamps; the red ones last (to 11.45). **10.75 to 11.4** every beam grows on along its own bend into a whole circle; the rim thins to a wire.
- **11.1 to 12.3** forty great rings stay clear, broad, in the colours of the glass (ruby, gold, lapis, white), the rest sinks back into the dark. **12.0 to 12.9** the shells fall into place from the outside inwards, every petal fills up with rings from its middle outwards, and all turns white. The lens rises.

## First and last frame
- **First:** the flat window, straight from the front, in the night of s39 (`out/check/dim/s13bg.png`).
- **Last:** 1200 white rings on black-blue, the same picture as in the round before; `out/handover/s40_last.png`.

## The rings, for s16 (it goes on from them)
- `scenes/s40/tl.py`, `state(t)`: the only clock, and it goes on after 13 s (th grows by 15.3 degrees a second there, tw = .30 th, the lens still sinks into its place until 13.6). `rings.pic(t)` and `rings.tone()` are what s16 bakes (`scenes/s16/bake_rings40.py`); `rings.colour(t)` is the finished picture for s40 only.
- **state(t) for t >= 13 has not changed since the first version, so the bake of s16 is still right.** Whoever changes it there, or `four.rings`, `rings.pic`, `rings.tone`, runs that again.
- They are Hopf circles: x = (sin e cos(b+a), cos e cos a, sin e sin(b+a), cos e sin a), a from 0 to 360; axes x right, y away from us, z up, w. Four shells: e = 20, 38, 56, 74 degrees, with 200, 300, 300, 400 rings; b in 10 petals each, a petal .42, .50, .50, .60 of its place wide, the petals of the second and fourth shell half a place further. `RSH` says which shell a ring is in, `RPOS` where in its petal (0 middle, 1 edge).
- Lens: 45 mm on 36, 1920 x 1080, at 13 s distance about 6.2, looks at the middle from above (44 degrees at 13.6).
- Ground: colour (.0040,.0065,.0200) as in `scene.py`.

## Sound events
0.0 night, the window hums, glass | **0.95 to 2.15 the flat window swells into rooms** (gold and glass unfolding, many small clicks) | 2.8 it begins to turn, very low | 3.2 to 4.5 the red room comes, growing | **4.65 the gold frame of the red room goes past the lens** (a heavy soft rush) | 4.7 to 6.5 inside red glass, close, warm | **7.0 the second gold frame goes past; 6.8 to 7.45 the sky turns ruby** (a great breath) | 7.45 to 8.1 nearly still | 8.1 to 8.7 beams grow, then panes light up behind | **9.0 to 9.7 the red room draws together, blue night, air** | **10.0 to 10.5 it slides into the window** | 10.5 to 11.1 glass goes out, small, many | 10.75 beams ring as they grow | 11.45 the red light is out | 11.0 to 11.5 gold turns to light, high | 12.25, 12.42, 12.59, 12.76 one shell of rings after the other falls into place | 12.0 to 12.9 the petals fill, a rushing of threads | 13.0 goes on in s16 without a cut in the sound.

## How it is built
- `four.py` the 120-cell (reads `out/check/dim/c120.npz`), the turn, the 1200 rings. `tl.py` the clock. Both numpy only.
- `glass.py` makes `assets/plates/s40/`: 15 five-sided panels out of real pieces of glass (vine leaves, trefoils, scroll-work) cut from `research/raw/solid3/glass_d, e, g` (Cleveland, CC0). No figure, no letter. `soft_*.png` are the same panels blurred (sigma 34 of 1024, dark edge): small panes use them, so that they are calm fields of colour and do not glitter. `goldworn.jpg` is a copy from out/check/solid. `skyglass.jpg` is not used any more.
- `r40.py` Blender, from the rig out/check/solid/r_rose.py. `python tools/blend.py "s40 frames" scenes/s40/r40.py film 0 276` -> `out/frames3d/s40/`, every 12th picture first, goes on where it stopped; 1280 x 720, 48 samples. `look OUT.png "t=0;t=5.5" 480 20` a row of small pictures (`sheet.py` puts them together); with SMALL=1 on the processor, through `python -m kit.gpuq cpu`, about 4 s a picture of 400 x 225: that is how it was tuned while the graphics card was busy. `dry 10` only checks that the program runs.
- `press()` makes the window flat: every point slides along its line of sight from the front place of the lens into the plane of the rim, so from the front nothing changes. `before()` is the opening for the red room. `mist()` hides the red room while it goes through infinity. `beside()` shows a beam only where there is glass beside it. `RVAL` rings of light and dark.
- Ruby sky: the painted blue sky with its colours changed, so stars are the same stars. The change back to blue happens unseen, behind the red walls (th 199).
- Colour and drawing of a pane go by its ring round the axis (`RING`): the turn never changes a pane's ring.
- Motion blur from 3.0 to 11.2 (half as much from 7.9 to 10.6): the mesh carries a `velocity` attribute.
- `rings.py 260 314` draws the coloured rings on the processor (`out/frames3d/s40/ringsc/`). `scene.py` puts both together; Blender fades out from 11.1 to 11.45.

## Tried and thrown out
- A turned ball of cells without a rim: nobody saw a window, and nobody knew what was before and what behind. The lens on the axis all the time: the red room behind the window looked like a picture on a moving background.
- The red room coming back in the middle while the glass before it fades: a cross fade. Now the lens stands aside, the place opens first, then the room comes in.
- A ruby sky of glass pieces in lead: taken for another red wall.
- 1200 thin white lines at once: a grey scribble.
- The glass of the test (yellow rings, salmon pieces): looked stamped in close view. Mirrored scroll-work: makes faces. Colour by distance from the red room: only blue, or confetti. Motion blur on the wires after 11.2: hairy.
- `out/frames3d/s40/v1/` the frames of the first version, `rings/` its white lines, `look1` to `look3` tries: not used.

## Weak points
- 8.4 to 8.6: the red panes light up out of the ruby sky; for about a quarter of a second some are half there.
- 8.8 to 9.8: from the side the window itself is small and crowded inside; the red room is the clear thing.
- 9.2: one fading pane hangs outside the rim on the left for four or five pictures.
- 11.35 to 11.5: when gold turns into coloured light the picture gets darker for a moment.
- The Blender pictures are 1280 wide and enlarged with some sharpening; the drawn rings are full size, so the end is sharper than the glass.
