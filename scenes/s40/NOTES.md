# s40 THE ROSE WINDOW: 11.25 s, 270 frames

A vision, no Fool. The exact 120-cell (120 rooms, 720 panes, 1200 beams), built of gold and glass, turned in the fourth dimension, in a round gold rim that never leaves its place. **The idea in one line: the red room is in the window; then the window is in the red room; then the glass goes out and the gold becomes lines.** Nothing is ever faded over: every wall is moved from one place to the next. (29 December: the second turn of the window, 1.75 s, is cut, as three viewers asked.) Everything moves at 24.

## What happens (scene seconds)
- **0 to 0.35** a round window hangs in the lapis night: gold rim with beads, a rose of painted glass in black lead, brightest in the middle; one small red room in the middle. In the outer panes small beasts (goose, stag, birds, snail, owl).
- **0.35 to 2.8** the lens steps 34 degrees aside; from 0.8 to 1.8 the flat window swells into a deep one, the red room comes forward as a box. Back to the front.
- **2.8 to 4.2** the red room grows out of the window towards us; from 3.0 the stars behind stream outwards, because we fly to it. **4.0 to 4.25** its gold front frame passes the lens.
- **4.25 to 5.8** inside: red glass on every side, an owl, a goose, a heron, a stag in white glass; the window is a small blue flower in the far door and grows.
- **5.8 to 6.5** the far door opens wide: the whole window hangs in it before the blue night.
- **6.65 to 7.1** the gold frame of the door closes behind the window like an eye, the red glass covers the night. There is no blue any more.
- **6.75 to 7.35** the same red walls go down to deep ruby and the gold stars of the night shine through them. **7.35 to 7.95** the red room is the sky. This is the picture to remember.
- **8.0 to 8.5** the panes of the window go out one after the other (each opens like an iris), **8.1 to 8.6** the great ruby panes of the sky do the same, with their stars. Behind them it is black: the blue night does not come back. The lens stays in front.
- **8.25 to 8.67** the bare gold net of the beams stands alone and thins away; the round rim stays.
- **8.35 to 9.55** forty rings grow, ONE AFTER ANOTHER, each out of its own beam in .38 s: first five round ones in the middle of the rim, then five and five wider ones, always once round like a clock hand, last those that go out of the picture. The first come one by one with a gap, the later ones faster. The rim thins away 8.55 to 9.4.
- **9.15 to 9.85** the forty rings take the colours of the glass. **9.7 to 10.65** the petals fill with rings, the shells fall into place from the outside inwards, all turns white. **From 10.65** the white weave alone. The lens rises.

## First and last frame
- **First:** the window, straight from the front, in the night of s39 (`out/check/dim/s13bg.png`), darker towards the corners.
- **Last:** 1200 white rings on black-blue, the same picture as in the rounds before (the drawn rings of the last 12 pictures are the same to the last bit).

## The rings, for s16 (it goes on from them)
- **Two times.** `scenes/s40/tl.py`, `state(t)`: the only CLOCK. It still runs to 13 (`tl.DUR = 13`, s16 counts from it) and goes on after it. The FILM is `tl.FILM` = 11.25 s: `tl.clock(film second)` is the same up to 7.875 and 1.75 more after it. All times in this file are film seconds unless "clock" stands with them.
- `rings.pic(t)` and `rings.tone()` are what s16 bakes (`scenes/s16/bake_rings40.py`, clock); `rings.colour(t)` is the finished picture for s40 only.
- **What the rings are at clock t >= 12.5 has not changed (checked at 13, 13.25, 13.5, 14.6, and `pic(13)` is equal), so the bake of s16 is still right.** Whoever changes it there, or `four.rings`, `rings.pic`, `rings.tone`, runs that again.
- They are Hopf circles: x = (sin e cos(b+a), cos e cos a, sin e sin(b+a), cos e sin a), a from 0 to 360; axes x right, y away from us, z up, w. Four shells: e = 20, 38, 56, 74 degrees, with 200, 300, 300, 400 rings; b in 10 petals each, a petal .42, .50, .50, .60 of its place wide, the petals of the second and fourth shell half a place further. `RSH` says which shell a ring is in, `RPOS` where in its petal (0 middle, 1 edge).
- Lens: 45 mm on 36, 1920 x 1080, at clock 13 distance about 6.2, looks at the middle from above (44 degrees at clock 13.6).
- Ground: colour (.0040,.0065,.0200) as in `scene.py`.

## Sound events
0.0 night, the window hums, glass | **0.8 to 1.8 the flat window swells into rooms** (gold and glass unfolding, many small clicks) | 2.8 to 4.0 the red room comes, growing, very low | **4.1 the gold frame of the red room goes past the lens** (a heavy soft rush) | 4.25 to 5.8 inside red glass, close, warm | 5.8 to 6.5 the door opens wide, air | **6.65 to 7.1 the door closes behind the window** (gold on gold at 7.0, soft, large) | **6.75 to 7.35 the lights in the red glass go down and the stars come through** (a great breath) | 7.35 to 7.95 nearly still | **8.0 to 8.6 glass goes out**, small and many, from 8.1 also the great red panes, low; the stars with them | 8.25 to 8.67 the gold net thins away, nearly still | **8.35 to 9.55 forty gold rings grow one after another**, each one a tone: the first begin at 8.35, 8.44, 8.49, 8.53, 8.56, then faster and faster, the last at 9.17 | 9.15 to 9.85 gold turns to coloured light, high | 10.2, 10.35, 10.5, 10.65 one shell of rings after the other falls into place | 9.7 to 10.65 the petals fill, a rushing of threads | 11.25 goes on in s16 without a cut in the sound.

## How it is built
- `four.py` the 120-cell (reads `out/check/dim/c120.npz`), the turn, the 1200 rings. `tl.py` the clock. Both numpy only.
- `glass.py` makes `assets/plates/s40/atlas_<colour>.png` and `bold_<colour>.png`: 4 x 2 five-sided panels for each of five colours out of real pieces of glass (`research/raw/solid3/glass_d, e, g`, Cleveland, CC0): three flowers, one leaf, four beasts. The beasts are cut-outs that are in the film already, turned into brush drawing on white glass. `bold` is the same panel with few plain pieces and broad black leads: small panes use it, so that they are sharp and do not glitter. No letter. (`glass_*`, `soft_*`, `skyglass.jpg` are of the rounds before, not used.)
- `r40.py` Blender. Film pictures 0 to 189 are in `out/frames3d/s40/g/` (made before the cut, unchanged; the ones above 189 there are the old end). `python tools/blend.py "s40 frames" scenes/s40/r40.py film 190 235` -> `out/frames3d/s40/g2/`, every 12th picture first, goes on where it stopped; 1280 x 720, 48 samples, 2 to 4 s a picture. `look OUT.png "t=0;t=5.5" 480 16` a row of small pictures (`sheet.py` puts them together); with SMALL=1 on the processor, through `python -m kit.gpuq cpu`, about 3 s a picture.
- **`redpos()` is the heart.** Before 5.8 the red room is where the turn puts it. From 5.8 to 7.5 (`morph`) every point of it goes, seen from the lens, first into its new distance and then into its new direction: the place where the same room stands after it has gone through infinity. `SIG` is the mirror turn that takes the room into itself, so its last door becomes its first and no wall has to change. After that the turn goes on.
- **How the cut is hidden.** Turned by 72 degrees along the ring of rooms the cell is the same cell. So the window goes on turning evenly (`tha`), and the rings, which must arrive at 300 degrees at clock 13, are counted 72 degrees further (`th`); every ring still lies exactly on a beam. `turning()` leads both evenly into the old clock, which it meets at 12.5.
- `grows()` and `ORDER` say when each of the forty rings grows; `bars` thins the beams (`ribs`, `knots`) away; Blender's `hoops` are only the forty. In setup() `go` and `goR` put out the panes of the window and of the red room.
- A pane is never half transparent: attribute A opens and closes it like an iris, from its frame inwards (C is the distance from the frame). An open pane is taken out of the picture: a great unseen one stole the light of the lamps (black rim at 2.1).
- `K` (state `sky`) turns the colours of the red glass into ruby and lets the stars through; `stars()` finds the place on the ball of the sky behind the glass, so they are the same stars at the same places. `near` lets them stream outwards at 3.0 to 4.7.
- Attribute D makes the beams of the small rooms nearly black, with gold only where the light catches them; the red room and the rim stay gold.
- `press()` makes the window flat. (`before()` opened the window for the red room as it came back; `iris` is 0 now, so it does nothing.) `beside()` shows a beam only where there is glass beside it. `RVAL` rings of light and dark, `TONE` uneven glass, `VARI` which panel, `UPK` which corner looks up.
- Glass and sky are not sampled as lamps (`emission_sampling` NONE), and panes throw no shadow: faster, and the gold stays gold in front of the red walls.
- `assets/plates/s40/rings_table.npz` says which beam becomes which ring. It is made once by our python and read by Blender too: Blender's own numpy sorts equal beams differently, and in the rounds before the gold rings of Blender were forty OTHER rings than the drawn ones, so the picture jumped at 11.2. Do not delete it (or let our python make it again, never Blender).
- `rings.py 222 270` (film pictures) draws the coloured rings on the processor (`out/frames3d/s40/ringse/`). `scene.py` puts both together; Blender fades out from 9.4 to 9.65.

## Tried and thrown out
- The red room drawing together behind the window and sliding back into it, 8.0 to 9.75 (`out/versions/s40_v3fin_finish/`): the window turned a second time. All 1200 beams growing at once: a tangle. The rings that go through the middle first: needles, not rings.
- Going OUT of the red room through its last door into the blue night, which then turned ruby, and beams and panes that appeared out of the ruby sky: three events, seen as a dyed backdrop and a second box. Now one event.
- The door slipping behind the rim while it was just as large as the rim: the rim popped up in one picture. Now the door first grows until it stands free all round.
- A turned ball of cells without a rim. The lens on the axis all the time. The red room coming back while the glass before it fades. A ruby sky of glass pieces in lead without the room. 1200 thin white lines at once.
- Red grounds behind the beasts of the window: then there was more than one red thing. Two equal stags in the red room.
- Lens direction for the choice of panes while the window is still flat: half the rose vanished at 1.2.
- Blurred panes for the small rooms: milky. Half-transparent panes: ghosts.
- `out/frames3d/s40/v1/`, `v2/`, `ringsd/`, the frames directly in the folder, `ringsc/`, `rings/`, `look1` to `look3`: rounds before, not used.

## Weak points
- 9.1 to 9.45: when all forty gold rings are there and not yet coloured, they are thin and many cross in the middle; it is an orderly star, but the busiest picture of the end.
- 8.6 to 9.55: the first rings follow each other so fast (one or two pictures) that one sees a wheel opening, not forty single rings.
- The Blender pictures are 1280 wide (draft) and enlarged with some sharpening; the drawn rings are full size, so the end is sharper than the glass.
