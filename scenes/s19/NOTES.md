# s19 The book closes. 10.4 s, 249 frames

The painted snail turns, crawls over the edge of the page and becomes a living snail on the real table; the camera goes back over the whole living page; the book closes; the snail kisses it and blows out the candle. Times in this file are **film seconds** of the scene, unless "old" stands beside them. Version 4, second round: 10.4 s (version 3: 17.5). The last hole and the foot on the light are out. Before: `out/versions/s19_v4_first/` (13 s), `s19_v4_before/` (version 3).

**Two clocks.** The code counts in the OLD clock (version 2), because the kept 3D pictures are numbered in it. The scene begins at old 3.875 (`M1`): film = old - 3.875 until the kiss; there nine held frames are left out (`scene._OUT`), after that film = old - 4.25. `scene.OT(film)` does it.

## What happens
- **0 the camera is still under way**: it comes out of s18 after the new branch and goes on with the snail (`margin.slide`, one function for both scenes). Daylight turns to candlelight meanwhile (to 1.1). 0.25 to 0.625 the snail turns round, 0.9 crawls down. 1.3 the head passes the edge of the leaf: **paper above the line, living flesh below it**. 1.7 to 2.3 the line of light goes up over the shell.
- 1.9 to 2.9 it lifts its head and looks up at the Fool; he bows his head to it. That is the goodbye.
- 2.125 the camera goes back, one single movement. **3.3 to 5.0 the whole living page**, almost at rest, never quite (scale .405 to .37), then the eye comes down. In that time the four large jokes act one after another: 3.125 the giant head chews, 3.9 the lantern swings, 4.25 the sow jolts her rider, 4.6 the sun opens one eye. The snail goes left along the foot of the book.
- 4.9 the painted page turns (seen from 5.1), 5.5 to 6.0 three leaves as one; the snail turns round to the book. 6.2 to 7.4 the board closes; **7.4 thud**. 7.6 and 7.75 the clasps.
- 8.3 nose at the book, eyes shut to 8.8: the kiss. 8.95 it draws breath, 9.2 blows, **9.4 to 9.7 the candle goes out**. Smoke, ember. 9.8 to 10.3 to black.

## First and last frame
First = last picture of s18 one frame on, in a moving close view. Last: pure black. **The page is drawn from a kept copy of scene 18's code, `out/versions/s19_s18page4`. It is live although it lies in `out/versions` and is not in git: do not delete it.** After a new s18, s02 or s13: `python scenes/s19/keep18.py`, render s19, `python scenes/s19/join.py`. No new 3D frames are needed. The red child, the paper devil and the umbrella are now drawn by s18's own `child18.home()`.

## Sound events
0.27 it turns | 0.95, 1.35 slides | 1.3 the sound becomes real: wood 1.75 | 2.25 the Fool bows | 2.2 the room opens | 2.7 to 5 slides, further away | 3.9 lantern | 5.0 one slow leaf | 5.5 to 6.0 three leaves, a rush | 6.2 board | **7.4 THUD** | 7.6, 7.75 clasps | 7.9 small step | 8.3 nose at the book, then quiet | 8.95 breath in | **9.2 blows** | **9.4 candle out** | 9.9 one small bell in the dark

## Sound now
Temporary (`audio/cues/s19.json`, 33 lines), moved with the picture on 29 December, night; not heard and not mixed yet. The hum of the pinhole and all sounds of the light are out. The last D of the band and of the lute falls on the cut (0.0). From 1.3 everything is real and has a room.

## How it is built
- `scene.py` clocks, camera, light, 3D pictures, candle, breath, fade. `margin.py` Fool, Marotte, paper snail, last stitch, initial (**also loaded by s18: change it and s18 must be rendered again**). `pull19.py` the movement back (**also inside Blender**: SL0, SL1, W_0, W_1 are the slow stretch over the whole page, NV the time in which the book shuts). `clock19.py` clock of the 3D set. `book19.py` light and grade. `jokes19.py` the jokes; `looks()` there plays the four on the whole page from SHOW on, `bake_wink()` made the sun with one eye open (`assets/cut/s19/sun_wink.png`). `S.lag` is always 0 now. `loop19.py` (4 s loop) belongs to version 3.
- **`walk19.py`: the way of the snail, one middle line for both bodies.** `margin._bent()` lays the puppet along it, Blender bends the modelled snail along it, so they lie exactly on each other. `margin.lip()` is the line where paper turns to flesh, `headline()` keeps the head and horns alive as a whole.
- **Living snail**, `out/frames3d/s19_sn4`, 106 files (number = OLD film frame), made by `tools/blend.py "s19 snail" scenes/s19/book3d19.py s19snail --w 1920 --samples 40 --chunk 110 --out out/frames3d/s19_sn4`, about 4 minutes. Each file holds a small box with the snail (A), without it (B), and what it covers (m). `scene.flesh()` makes of them its light and its shadow; `book19.py` lays both over the picture in linear light. So no room had to be rendered again. If `walk19.py` changes, empty that folder and make it again. It obeys `kit/quality.py` (at most the pixels of 1280 x 720).
- 3D frames `out/frames3d/s19_p4` (old 7.5 to 14.3; number = 1000 + old film frame), made by `pull3d.py`, 1280 x 720 as long as `edit/quality.json` says draft, about 2 s each. The set of version 3 is `s19_p` and `s19_sn`.
- Until it is upright (old 8.95) the living snail lies a little on its side, so that the camera that looks straight down sees it from the side. The light comes from the candle's side; at the join (11.29) it is where the pictures of version 1 have it.
- Borrows `scenes/s01/path.py` (the room), `scenes/t_*`, `kit/`, the page of s18. Plates `assets/plates/s19/`; cut-outs `assets/cut/s19/`.
- Look: `posecpu.py out.jpg 2.75 3` (snail poses until 4.5 old, no graphics card), `look19.py` (stills).
- The apes and beasts on the leaves come from the Ghent Psalter (Bodleian, Douce 5); see `docs/CREDITS.md`.

## Learned the hard way
- Leaves flap light and dark over a third of the picture: three leaves .07 s apart right after the first made 4 flashes a second (limit 3). They go as one now, and the board lifts more than a second after the first shadow. After any change of LEAF or NV run `tools/flash.py`.
- The flat painted snail on the table read as a sticker, and its turn as a thin strip. No shader cured that; the modelled one did.
- Two Blender runs into one folder need different `_tmp` folders, or they take each other's pictures.
- The box round the living snail must be large enough for its horns and its shadow (book3d19 now fits the scale to it); once it was not, and the shell had a flat top.
- The line of flesh must not run through the horns, nor the head's own line through the shell.
- The nine frames left out at the kiss (`scene._OUT`) were chosen where the pictures before and after are nearly the same; elsewhere the camera still moves and a gap is a jerk.
- A breath made of bright added light is a ray. Matt and pale it is air.
- `ring()` in `jokes19.py` changes functions of the kept page while it runs (goose, poet, reeds, tremble). If s18 renames `JK.stage`, `VA.poet` or `VA.valley.reeds`, it must follow.
- Never mix two 3D frames: a leaf is seen twice. From old 10.04 the 3D time stands on whole frames.
- A wet trail read as dirt.
- One way in, one movement back. More moves were seen as jerks.
- The time of the flames runs on from s18, so rays do not jump at the cut. `fists()` once only, in margin.py. No writing on the leaves (`wordless.py`).
- A second repair (27 December: snail bent flatter over the edge, hole without rays, branch turning green, slower leaves) was never finished; it needs new 3D pictures. Its code is in `out/versions/s19_v3fin2_finish/`. Taken over from it: he bows deeper, his eyes follow the snail down, the snail is less thin when it turns.

## Weak points
- 1.3 to 2.0: the line between paper and flesh is an almost level line of light. Clear, but one may read it as water.
- 0.4: the paper snail turns on the page as a thin strip.
- 5.0 to 7.4: leaves and cover move by themselves, no hand and no wind; three leaves too quick to see their pictures.
- 5.0 to 6.2 the snail slides sideways round to the book while the leaves turn.
- 9.2: from drawn back to blowing in two pictures, quick on purpose.
- The clasps close at the dark right edge.
