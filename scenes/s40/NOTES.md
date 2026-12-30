# s40 THE ROSE WINDOW: 21.375 s, 513 frames

A vision, no Fool. The exact 120-cell (120 rooms, 720 panes, 1200 beams), built of gold and glass, turned in the fourth dimension, in a round gold rim. **The idea in one line: the room you stand in is inside the window you look at; then that goes on without an end, and bends until window and room are one spiral; then the glass goes out, the gold leads stay, and the gold rings grow out of them.** Everything moves at 24. (Version 4, 29 December: Solomon missed the optical illusion of the version they saw during the pause. The fall that got faster, the whirl and the flying panes are out. That version: `out/versions/s40_v4_before/`.)

## What happens (scene seconds)
- **0 to 0.35** a round window hangs in the lapis night: gold rim with beads, a rose of painted glass in black lead, brightest in the middle; one small red room in the middle. In the outer panes small beasts (goose, stag, birds, snail, owl).
- **0.35 to 2.8** the lens steps 34 degrees aside; from 0.8 to 1.8 the flat window swells into a deep one, the red room comes forward as a box. Back to the front.
- **2.8 to 4.2** the red room grows out of the window towards us. **4.0 to 4.25** its gold front frame passes the lens.
- **4.25 to 6.0** inside: red glass on every side, an owl, a goose, a heron, a stag in white glass; the window is a small blue flower in the far door and grows.
- **6.0 to 6.8** the window stands free in the door, rim and all, blue night round it. **6.8 to 7.7 THE IMPOSSIBLE MOMENT, slowed:** the walls of the room we are in draw together BEHIND the window. **7.7 to 8.3** it hangs still in front of the ruby glass.
- **8.3 to 10.65** the middle pane of the window opens like a door: behind it is the red room. It grows, and the panes round it make way. In its far door is the window. **11.6** its gold front leaves the picture: we are in it, for the second time.
- **To 16.6 THE ENDLESS LOOP** (`loop.py`): window, room, window, one level in a little over three seconds, always sharp. **From 12.9** a second middle comes in from above, rim and room open and flow into the window that holds them; **from about 14** one spiral, which slowly comes to rest from 17.
- **16.6 to 17.9** the panes go out one after the other, the outer ones first. What stays is the gold: beams, leads, beaded rim, one spiral. **18.5 to 18.95** the dark closes round it from the edges; the first rings are seen from 18.72 on, coming out of its middle.
- **18.5 to 19.7** out of it forty gold rings grow, one after another, each out of its own beam in .38 s, five round ones in the middle first, always once round like a clock hand.
- **19.3 to 20** they take the colours of the glass. **19.8 to 20.8** the petals fill with rings, all turns white. **From 20.8** the white weave alone. The lens rises.

## First and last frame
- **First:** the window, straight from the front, in the night of s39 (`out/check/dim/s13bg.png`), darker towards the corners.
- **Last:** 1200 white rings on black-blue, the same picture as in the rounds before (the drawn rings of the last 12 pictures are the same to the last bit).

## The rings, for s16 (it goes on from them)
- **Two times.** `scenes/s40/tl.py`, `state(t)`: the only CLOCK. It still runs to 13 (`tl.DUR = 13`, s16 counts from it) and goes on after it. The FILM is `tl.FILM` = 11.25 s: `tl.clock(film second)` is the same up to 7.875 and 1.75 more after it. `tl.FILM` seconds are NOT scene seconds any more: from `loop.T1` on the scene is later by `LATE` = `loop.T1` - 8 = 10.125 s (`scene.py`). The frames in `ringse/` and `g3/` are counted in film seconds, without `LATE`.
- `rings.pic(t)` and `rings.tone()` are what s16 bakes (`scenes/s16/bake_rings40.py`, clock); `rings.colour(t)` is the finished picture for s40 only.
- **What the rings are at clock t >= 12.5 has not changed (checked at 13, 13.25, 13.5, 14.6, and `pic(13)` is equal), so the bake of s16 is still right.** Whoever changes it there, or `four.rings`, `rings.pic`, `rings.tone`, runs that again.
- They are Hopf circles: x = (sin e cos(b+a), cos e cos a, sin e sin(b+a), cos e sin a), a from 0 to 360; axes x right, y away from us, z up, w. Four shells: e = 20, 38, 56, 74 degrees, with 200, 300, 300, 400 rings; b in 10 petals each, a petal .42, .50, .50, .60 of its place wide, the petals of the second and fourth shell half a place further. `RSH` says which shell a ring is in, `RPOS` where in its petal (0 middle, 1 edge).
- Lens: 45 mm on 36, 1920 x 1080, at clock 13 distance about 6.2, looks at the middle from above (44 degrees at clock 13.6).
- Ground: colour (.0040,.0065,.0200) as in `scene.py`.

## Sound events
Written by `scenes/s40/cues40.py` from `loop.T1` and `loop.Z`: run it again if the times change. 0.0 night, the window hums, glass | 0.8 to 1.8 the flat window swells into rooms | 2.8 to 4.0 the red room comes, very low | **4.17 the gold frame of the red room goes past, we are in** | 6.8 to 7.7 the room closes behind the window | 8.3 the middle opens | **11.58, 13.26, 14.84, 16.52 a gold frame goes past** (room, window, room, rim) | **16.6 to 17.9 the panes go out** | 18.4 nearly silent | 18.53 the first ring is seen, the next ones faster | 20.3 to 20.8 one shell of rings after the other is in place | 21.375 goes on in s16 without a cut in the sound.
The tone that rises for ever and is never any higher (`syn:outsider`) runs slowly through the whole loop: it is the same illusion for the ear. Temporary, nobody has heard it.

## How it is built
- **`loop.py` the endless loop**, a shader over one still picture. Its first lines explain the mathematics: one level (window with rim, room, far door) is a tile in the plane of log(z), periodic both ways; the point shown is log p - i a log(1 - p/c) - Z. With c far away it is plain nesting; as c moves into the middle it becomes Escher's Print Gallery. It is moving c, not a, that keeps it free of a seam at every moment.
- **Where it bends there is always ONE place that is stretched** (just beside the second middle). `U0` (when) and the angle in `C()` (from where) are chosen so that this place runs over sky, beads and small panes. If the speed or the times change, look at 12.9 to 14 picture by picture, or run `scenes/s40/pinch.py` again.
- `r40.py tiles` renders the still pictures (`out/frames3d/s40/loop/`; the sets with `_g` are the gold alone), `loopbake.py` makes `assets/plates/s40/loop/` of them: `level.png` (6144 wide, one level is 10.41 times as large as the next), `level_gold.png`, `pane_id.png` (every pane its own grey, for the order in which they go out), `sil.png`, `pause.png`. `r40.py slow A B` renders 5.4 to 9.0 again (`out/frames3d/s40/g4/`, frames 130 to 216, clock `loop.moment`).
- **`hold` in `r40.py`:** from 5.6 on no pane in the middle of the window opens any more. Without it four orange panes broke open at 5.8 to 6.3 and the middle went white.
- What to turn: `V` speed, `_c` when and how far it bends, `size()` how the red room grows, `TG` the panes go out, `T1` the rings.
- The first round of version 4 (black instead of the gold spiral, the room laid over the middle pane): `out/versions/s40_v4_first/`.
- Not used any more, kept for the older version: `fall.py`, `shards.py`, `roomgeo.py`, `assets/plates/s40/fall/`.
- `four.py` the 120-cell (reads `out/check/dim/c120.npz`), the turn, the 1200 rings. `tl.py` the clock. Both numpy only.
- `glass.py` makes `assets/plates/s40/atlas_<colour>.png` and `bold_<colour>.png`: 4 x 2 five-sided panels for each of five colours out of real pieces of glass (`research/raw/solid3/glass_d, e, g`, Cleveland, CC0): three flowers, one leaf, four beasts. The beasts are cut-outs that are in the film already, turned into brush drawing on white glass. `bold` is the same panel with few plain pieces and broad black leads: small panes use it, so that they are sharp and do not glitter. No letter. (`glass_*`, `soft_*`, `skyglass.jpg` are of the rounds before, not used.)
- `r40.py` Blender. Film pictures 0 to 119 are in `out/frames3d/s40/g/` (the red room of the fall is made of 80 to 143 there: do not delete). `python tools/blend.py "s40 frames" scenes/s40/r40.py film 200 235` -> `out/frames3d/s40/g3/`, the rings alone (`when()` takes rim, beams and glass away; `g2/` is the round before, with them), every 12th picture first, goes on where it stopped; 1280 x 720, 48 samples, 2 to 4 s a picture. `look OUT.png "t=0;t=5.5" 480 16` a row of small pictures (`sheet.py` puts them together); with SMALL=1 on the processor, through `python -m kit.gpuq cpu`, about 3 s a picture.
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
- **The fall** (version 3): room after room, faster and faster, a whirl, flying panes. Solomon: "Now it just speeds through them." Bending the exponent `a` to get the spiral: the picture tears along a ray.
- The red room drawing together behind the window and sliding back into it, 8.0 to 9.75 (`out/versions/s40_v3fin_finish/`): the window turned a second time. All 1200 beams growing at once: a tangle. The rings that go through the middle first: needles, not rings.
- Going OUT of the red room through its last door into the blue night, which then turned ruby, and beams and panes that appeared out of the ruby sky: three events, seen as a dyed backdrop and a second box. Now one event.
- The door slipping behind the rim while it was just as large as the rim: the rim popped up in one picture. Now the door first grows until it stands free all round.
- A turned ball of cells without a rim. The lens on the axis all the time. The red room coming back while the glass before it fades. A ruby sky of glass pieces in lead without the room. 1200 thin white lines at once.
- Red grounds behind the beasts of the window: then there was more than one red thing. Two equal stags in the red room.
- Lens direction for the choice of panes while the window is still flat: half the rose vanished at 1.2.
- Blurred panes for the small rooms: milky. Half-transparent panes: ghosts.
- `out/frames3d/s40/v1/`, `v2/`, `ringsd/`, the frames directly in the folder, `ringsc/`, `rings/`, `look1` to `look3`: rounds before, not used.

## Weak points
- About 13.3 to 13.7 the one stretched place passes over the picture; it is short, but whoever stops the film there sees it.
- 18.85 to 19.6: the first rings follow each other so fast that one sees a wheel opening, not forty single rings; at the end of it many thin ones cross in the middle.
- The Blender pictures to 9.0 are 1280 wide (draft) and enlarged with some sharpening; the loop is made of a sharper still.
