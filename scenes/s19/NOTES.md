# s19 The book closes. 13 s, 312 frames

The painted snail puts out the last light, crawls over the edge of the page and becomes a living snail on the real table; the camera goes back over the whole living page; the book closes; the snail kisses it and blows out the candle. Times in this file are **film seconds** of the scene, unless "old" stands beside them. Version 4 (after the third critique, "speed up the end"): 13 s instead of 17.5. The version before: `out/versions/s19_v4_before/`.

**Two clocks.** The code counts in the OLD clock (version 2), because the kept 3D pictures are numbered in it. The scene begins at old 1.5 (`M1`): film to 0.5 = old - 1.5, after that film = old - 1.75. `scene.OT(film)` does it.

## What happens
- **0 the camera is still under way**: it comes out of s18 after the new branch and arrives at the snail and the last hole at 1.25 (`margin.slide`, one function for both scenes). Daylight turns to candlelight meanwhile. The snail has set off in s18, stops, looks at the light, 0.5 on, 0.875 lifts its front high: the hole lies free. **1.25 the foot comes down on it**, 1.5 to 2.125 the light goes, step by step. Whole skin there, one last red stitch.
- 2.375 to 2.75 it turns round, 3.0 crawls down. 3.4 the head passes the edge of the leaf: **paper above the line, living flesh below it**. 3.8 to 4.4 the line of light goes up over the shell.
- 4.05 to 5.0 it lifts its head and looks up at the Fool; he bows his head to it. That is the goodbye.
- 4.25 the camera goes back, one single movement. **5.4 to 7.1 the whole living page**, almost at rest, never quite (scale .405 to .37), then the eye comes down. In that time the four large jokes act one after another: 5.25 the giant head chews, 6.0 the lantern swings, 6.4 the sow jolts her rider, 6.75 the sun opens one eye. The snail goes left along the foot of the book.
- 7.04 the painted page turns (seen from 7.25), 7.6 to 8.1 three leaves as one; the snail turns round to the book. 8.3 to 9.5 the board closes; **9.5 thud**. 9.7 and 9.875 the clasps.
- 9.7 to 10.1 it comes up again. 10.4 nose at the book, eyes shut to 11.1: the kiss. 11.375 it draws breath, 11.67 blows, **11.9 to 12.1 the candle goes out**. Smoke, ember. 12.3 to 12.8 to black, black to 13.0.

## First and last frame
First = last picture of s18 one frame on, in a moving close view. Last: pure black. **The page is drawn from a kept copy of scene 18's code, `out/versions/s19_s18page4`. It is live although it lies in `out/versions` and is not in git: do not delete it.** After a new s18, s02 or s13: `python scenes/s19/keep18.py`, render s19, `python scenes/s19/join.py`. No new 3D frames are needed. The red child, the paper devil and the umbrella are now drawn by s18's own `child18.home()`.

## Sound events
0 to 2.0 thin high tone of the tear, near from 0.2 | 0.5 to 0.88 slow wet slide | 0.9 small wet sound, the front lifts | **1.25 foot on the light, soft** | 1.4 to 2.0 the tone gets thinner in five steps, then gone | 2.03 to 2.35 SILENCE | 2.4 it turns | 3.0, 3.46 slides | 3.4 the sound becomes real: wood 3.87 | 4.375 the Fool bows | 4.3 the room opens | 4.8 to 7 slides, further away | 6.0 lantern | 7.1 one slow leaf | 7.6 to 8.1 three leaves, a rush | 8.3 board | **9.5 THUD** | 9.7, 9.875 clasps | 10.0 small step | 10.42 nose at the book, then quiet | 11.375 breath in | **11.67 blows** | **11.875 candle out** | 12.4 one small bell in the dark

## Sound now
Temporary (`audio/cues/s19.json`, 39 lines), laid anew on 29 December at the times above, not heard and not mixed yet. The hum of the pinhole begins 0.6 s before the cut, out of the band of s18; the last D of the band and of the lute falls at 0.875. The drops of paint and the umbrella have no sound. From 3.4 everything is real and has a room.

## How it is built
- `scene.py` clocks, camera, light, 3D pictures, candle, breath, fade. `margin.py` Fool, Marotte, paper snail, hole, scar, initial (**also loaded by s18: change it and s18 must be rendered again**). `pull19.py` the movement back (**also inside Blender**: SL0, SL1, W_0, W_1 are the slow stretch over the whole page, NV the time in which the book shuts). `clock19.py` clock of the 3D set. `book19.py` light and grade. `jokes19.py` the jokes; `looks()` there plays the four on the whole page from SHOW on, `bake_wink()` made the sun with one eye open (`assets/cut/s19/sun_wink.png`). `S.lag`: evens out the quarter of a second that is left out, for what only breathes. `loop19.py` (4 s loop) belongs to version 3.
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
- The hole must lie quite free before the foot comes down, or nobody sees what the foot does.
- A breath made of bright added light is a ray. Matt and pale it is air.
- The umbrella no longer folds up: nobody knew why it did. It may not stay on the tail: the sinking brush would go through it.
- `ring()` in `jokes19.py` changes functions of the kept page while it runs (goose, poet, reeds, tremble). If s18 renames `JK.stage`, `VA.poet` or `VA.valley.reeds`, it must follow.
- Never mix two 3D frames: a leaf is seen twice. From old 10.04 the 3D time stands on whole frames.
- The light must not look like a fuse: no gold rays, spark or smoke. A wet trail read as dirt.
- One way in, one movement back. More moves were seen as jerks.
- The time of the flames runs on from s18, so rays do not jump at the cut. `fists()` once only, in margin.py. No writing on the leaves (`wordless.py`).
- A second repair (27 December: snail bent flatter over the edge, hole without rays, branch turning green, slower leaves) was never finished; it needs new 3D pictures. Its code is in `out/versions/s19_v3fin2_finish/`. Taken over from it: he bows deeper, his eyes follow the snail down, the snail is less thin when it turns.

## Weak points
- 3.4 to 4.1: the line between paper and flesh is an almost level line of light. Clear, but one may read it as water.
- 2.4: the paper snail turns on the page as a thin strip.
- 7.1 to 9.5: leaves and cover move by themselves, no hand and no wind; three leaves too quick to see their pictures.
- 7.1 to 8.3 the snail slides sideways round to the book while the leaves turn.
- 11.67: from drawn back to blowing in two pictures, quick on purpose.
- The clasps close at the dark right edge.
