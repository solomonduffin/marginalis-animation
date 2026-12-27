# s40 THE ROSE WINDOW: 13 s, 312 frames

A vision, no Fool. The exact 120-cell (120 rooms, 720 panes, 1200 beams), built of gold and glass, turned in the fourth dimension, in a round gold rim that never leaves its place. **The idea in one line: the red room is in the window; then the window is in the red room; then the red room is in the window again.** Nothing is ever faded over: every wall is moved from one place to the next. Everything moves at 24.

## What happens (scene seconds)
- **0 to 0.35** a round window hangs in the lapis night: gold rim with beads, a rose of painted glass in black lead, brightest in the middle; one small red room in the middle. In the outer panes small beasts (goose, stag, birds, snail, owl).
- **0.35 to 2.8** the lens steps 34 degrees aside; from 0.8 to 1.8 the flat window swells into a deep one, the red room comes forward as a box. Back to the front.
- **2.8 to 4.2** the red room grows out of the window towards us; from 3.0 the stars behind stream outwards, because we fly to it. **4.0 to 4.25** its gold front frame passes the lens.
- **4.25 to 5.8** inside: red glass on every side, an owl, a goose, a heron, a stag in white glass; the window is a small blue flower in the far door and grows.
- **5.8 to 6.5** the far door opens wide: the whole window hangs in it before the blue night.
- **6.65 to 7.1** the gold frame of the door closes behind the window like an eye, the red glass covers the night. There is no blue any more.
- **6.75 to 7.35** the same red walls go down to deep ruby and the gold stars of the night shine through them. **7.35 to 7.95** the red room is the sky. This is the picture to remember.
- **7.95 to 8.55** the walls light up again; from 7.9 the lens steps aside (40 degrees); at 8.5 the edge of the red room comes into the picture and the blue night stands outside it.
- **8.6 to 9.7** the room draws together behind the window, a red box, and slides into it from behind; the panes before it open like irises. The lens goes back to the front.
- **9.75 to 10.0** the small red room is in the middle again: nearly the picture of the beginning.
- **10.0 to 10.6** the panes go out one after the other (each opens like an iris), the red ones last (10.65). **10.3 to 11.35** the beams grow on along their own bend; from 10.35 to 10.8 all but forty sink away, and the forty become whole gold rings. Night becomes black 10.2 to 11.3.
- **10.9 to 11.6** the forty rings take the colours of the glass. **11.45 to 12.4** the petals fill with rings, the shells fall into place from the outside inwards, all turns white. **From 12.4** the white weave alone. The lens rises.

## First and last frame
- **First:** the window, straight from the front, in the night of s39 (`out/check/dim/s13bg.png`), darker towards the corners.
- **Last:** 1200 white rings on black-blue, the same picture as in the rounds before.

## The rings, for s16 (it goes on from them)
- `scenes/s40/tl.py`, `state(t)`: the only clock, and it goes on after 13 s (th grows by 15.3 degrees a second there, tw = .30 th, the lens still sinks into its place until 13.6). `rings.pic(t)` and `rings.tone()` are what s16 bakes (`scenes/s16/bake_rings40.py`); `rings.colour(t)` is the finished picture for s40 only.
- **state(t) for t >= 13 has not changed since the first version (checked number by number at 13, 13.5 and 14.6), so the bake of s16 is still right.** Whoever changes it there, or `four.rings`, `rings.pic`, `rings.tone`, runs that again.
- They are Hopf circles: x = (sin e cos(b+a), cos e cos a, sin e sin(b+a), cos e sin a), a from 0 to 360; axes x right, y away from us, z up, w. Four shells: e = 20, 38, 56, 74 degrees, with 200, 300, 300, 400 rings; b in 10 petals each, a petal .42, .50, .50, .60 of its place wide, the petals of the second and fourth shell half a place further. `RSH` says which shell a ring is in, `RPOS` where in its petal (0 middle, 1 edge).
- Lens: 45 mm on 36, 1920 x 1080, at 13 s distance about 6.2, looks at the middle from above (44 degrees at 13.6).
- Ground: colour (.0040,.0065,.0200) as in `scene.py`.

## Sound events
0.0 night, the window hums, glass | **0.8 to 1.8 the flat window swells into rooms** (gold and glass unfolding, many small clicks) | 2.8 to 4.0 the red room comes, growing, very low | **4.1 the gold frame of the red room goes past the lens** (a heavy soft rush) | 4.25 to 5.8 inside red glass, close, warm | 5.8 to 6.5 the door opens wide, air | **6.65 to 7.1 the door closes behind the window** (gold on gold at 7.0, soft, large) | **6.75 to 7.35 the lights in the red glass go down and the stars come through** (a great breath) | 7.35 to 7.95 nearly still | 7.95 to 8.55 the red glass lights up again | **8.5 the wall ends: blue night, air** | 8.6 to 9.4 the red room draws together | **9.2 to 9.75 it slides into the window**, small panes opening | 10.0 to 10.6 glass goes out, small, many | 10.3 beams ring as they grow | 10.65 the red light is out | 10.9 to 11.6 gold turns to coloured light, high | 11.95, 12.1, 12.25, 12.4 one shell of rings after the other falls into place | 11.45 to 12.4 the petals fill, a rushing of threads | 13.0 goes on in s16 without a cut in the sound.

## How it is built
- `four.py` the 120-cell (reads `out/check/dim/c120.npz`), the turn, the 1200 rings. `tl.py` the clock. Both numpy only.
- `glass.py` makes `assets/plates/s40/atlas_<colour>.png` and `bold_<colour>.png`: 4 x 2 five-sided panels for each of five colours out of real pieces of glass (`research/raw/solid3/glass_d, e, g`, Cleveland, CC0): three flowers, one leaf, four beasts. The beasts are cut-outs that are in the film already, turned into brush drawing on white glass. `bold` is the same panel with few plain pieces and broad black leads: small panes use it, so that they are sharp and do not glitter. No letter. (`glass_*`, `soft_*`, `skyglass.jpg` are of the rounds before, not used.)
- `r40.py` Blender. `python tools/blend.py "s40 frames" scenes/s40/r40.py film 0 276` -> `out/frames3d/s40/g/`, every 12th picture first, goes on where it stopped; 1280 x 720, 48 samples, 2 to 4 s a picture. `look OUT.png "t=0;t=5.5" 480 16` a row of small pictures (`sheet.py` puts them together); with SMALL=1 on the processor, through `python -m kit.gpuq cpu`, about 3 s a picture.
- **`redpos()` is the heart.** Before 5.8 the red room is where the turn puts it. From 5.8 to 7.5 (`morph`) every point of it goes, seen from the lens, first into its new distance and then into its new direction: the place where the same room stands after it has gone through infinity. `SIG` is the mirror turn that takes the room into itself, so its last door becomes its first and no wall has to change. After that the turn goes on.
- A pane is never half transparent: attribute A opens and closes it like an iris, from its frame inwards (C is the distance from the frame). An open pane is taken out of the picture: a great unseen one stole the light of the lamps (black rim at 2.1).
- `K` (state `sky`) turns the colours of the red glass into ruby and lets the stars through; `stars()` finds the place on the ball of the sky behind the glass, so they are the same stars at the same places. `near` lets them stream outwards at 3.0 to 4.7.
- Attribute D makes the beams of the small rooms nearly black, with gold only where the light catches them; the red room and the rim stay gold.
- `press()` makes the window flat. `before()` opens the window for the red room. `beside()` shows a beam only where there is glass beside it. `RVAL` rings of light and dark, `TONE` uneven glass, `VARI` which panel, `UPK` which corner looks up.
- Glass and sky are not sampled as lamps (`emission_sampling` NONE), and panes throw no shadow: faster, and the gold stays gold in front of the red walls.
- `assets/plates/s40/rings_table.npz` says which beam becomes which ring. It is made once by our python and read by Blender too: Blender's own numpy sorts equal beams differently, and in the rounds before the gold rings of Blender were forty OTHER rings than the drawn ones, so the picture jumped at 11.2. Do not delete it (or let our python make it again, never Blender).
- `rings.py 262 314` draws the coloured rings on the processor (`out/frames3d/s40/ringsd/`). `scene.py` puts both together; Blender fades out from 11.15 to 11.4.

## Tried and thrown out
- Going OUT of the red room through its last door into the blue night, which then turned ruby, and beams and panes that appeared out of the ruby sky: three events, seen as a dyed backdrop and a second box. Now one event.
- The door slipping behind the rim while it was just as large as the rim: the rim popped up in one picture. Now the door first grows until it stands free all round.
- A turned ball of cells without a rim. The lens on the axis all the time. The red room coming back while the glass before it fades. A ruby sky of glass pieces in lead without the room. 1200 thin white lines at once.
- Red grounds behind the beasts of the window: then there was more than one red thing. Two equal stags in the red room.
- Lens direction for the choice of panes while the window is still flat: half the rose vanished at 1.2.
- Blurred panes for the small rooms: milky. Half-transparent panes: ghosts.
- `out/frames3d/s40/v1/`, `v2/`, the frames directly in the folder, `ringsc/`, `rings/`, `look1` to `look3`: rounds before, not used.

## Weak points
- 10.4 to 10.7: for a third of a second all 1200 beams cross as they begin to grow; a tangle before the forty rings stand alone.
- 8.2 to 9.5: outer rooms of the window come and go at its left edge, each within three or four pictures.
- 9.5 to 9.65: right of the red room, as it comes in, one sees the blue night through the opening.
- The Blender pictures are 1280 wide (draft) and enlarged with some sharpening; the drawn rings are full size, so the end is sharper than the glass.
