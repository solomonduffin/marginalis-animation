# s19 The book closes. 16.0 s, 384 frames

The painted snail puts out the last light, crawls over the edge of the page and becomes a living snail on the real table; the book closes; the snail kisses it and blows out the candle. Times in this file are **film seconds** of the scene, unless "old" stands beside them.

**Two clocks.** The code counts in the OLD clock (version 2), because all kept 3D pictures belong to it. `scene.OT(t)` turns film time into it. Film to old: 0 to 2.0 the same; from 2.0 add .25; between 11.25 and 12.1 thirty old pictures go by in twenty-one; from 12.9 to 13.5 the held kiss is stretched by 6 frames; after that add .375. Only `view()` and the light of the close view count in film time.

## What happens
- 0 to 0.25 the whole page, as s18 ends. To 1.4 in to its foot, and slowly on until 2.75: the snail and the last hole nearly alone. The Fool holds his brush where the shell was, lets it sink (1.25 to 1.75) and only watches, `calm`.
- **The last hole** is the tear itself, small, 1.8 times larger in the close view than on the whole page, so that one sees torn skin and flames. 1.0 the snail sets off, 1.75 stops and looks at it, 2.0 on, 2.375 lifts its front high: the hole lies free. 2.75 the foot comes down on it, one held pose. 3.0 to 3.625 the light goes, step by step. Eyes shut 3.25 to 3.875. When it has turned (4.25) one sees whole skin there: the closed line runs on into the vine, with one last red stitch.
- 4.5 it crawls down; its whole body bends along its way. 4.9 the head passes the edge of the leaf: **paper above the line, living flesh below it**. 5.3 to 5.9 the line of light goes on up over the shell; then all of it is alive and moves smoothly.
- 5.6 to 6.1 it lifts its head and looks up at the Fool; 5.875 to 6.1 he bows his head to it. That is the goodbye.
- 6.0 to 9.75 one single movement back. From 7.25 the picture is 3D frames. The snail goes left along the foot of the book; 8.6 to 9.3 it turns, away from us, round to the book: a real turn of a solid body. 7.65 to 7.95 the painted page turns. 8.0 to 8.7 ape and green beast. 8.7 to 9.3 three leaves in a rush. 9.4 to 10.0 the school of apes in candlelight.
- 9.79 to 11.25 the board closes; 11.25 thud, the snail ducks. 11.54 and 11.75 the clasps.
- 11.71 to 12.2 it comes up again. 12.38 nose at the book, eyes shut 12.58 to 13.2: the kiss. 13.67 it draws breath, 14.17 blows (a soft pale puff out of its mouth), 14.58 to 14.8 the candle goes out. Smoke, ember, the snail lies down (14.9). 15.4 to 15.9 to black.
- **The jokes.** Left of the red child, hand in hand with it, the paper devil that was cut wrong, its smile turned round. The child wears the poet's daisy in its cap (as in s18). On the snail's tail stands the umbrella that fears rain, eye shut, trembling; 0 to 0.6 a drop of blue paint falls on it; 1.0 it rides off, 1.5 slips from the tail, stands on the branch, opens its eye at 1.75 and stays so. 1.125 to 1.6 the last drop falls where it stood. In the border, 0 to 0.8 and 7.0 to 7.8: green cloth with two claws (left), horned bird and chick (right), long neck and knitter (lower right), the sow's rider (top). The gold star lies on the wood right of the page, 0 to 0.4 and 7.45 to 12; it catches the light once at 8.4.

## First and last frame
First = last picture of s18, the whole page, `S.camera(0,80,0,.4655)`. Last: pure black. **The page is drawn from a kept copy of scene 18's code, `out/versions/s19_s18page4`. It is live although it lies in `out/versions` and is not in git: do not delete it.** After a new s18: `python scenes/s19/keep18.py`, render s19, `python scenes/s19/join.py`. No new 3D frames are needed. What scene 18 changes in `child18.home()` (the daisy) must be put into `scene.child()` by hand.

## Sound events (film seconds; in brackets the time of the final before)
0 to 2.9 thin high tone of the tear, nearer until 1.2 [to 3.125] | 0.62 a drop on the umbrella | 1.0, 1.375, 2.0 to 2.38 slow wet slides [.., 2.25 to 2.625] | 1.25 to 1.75 cloth, the arm sinks | 1.5 the umbrella slips off the tail | 1.62 the last drop on the branch | 2.38 small wet sound, the front lifts [2.625] | **2.75 foot on the light, soft [3.0]** | 2.88 to 3.5 the tone gets thinner in five steps, then gone: no hiss, no fuse [3.125 to 3.75] | 3.5 to 3.88 SILENCE [3.75 to 4.125] | 3.88 to 4.25 it turns [4.125 to 4.5] | 4.5, 5.0 slides [4.75, 5.25] | 4.88 the sound becomes real: wood [5.1] | 5.75 stands [5.875] | 5.88 the Fool bows, a breath of cloth (new) | 6.05 the room opens: table, candle [6.3] | 6.25 to 9.79 slides every half second, further away [6.5 to 10.0] | 7.65 to 7.95 one slow leaf [7.9 to 8.2] | 8.38 the star, or nothing [8.62] | 8.67 to 9.38 the snail turns | 8.71 to 9.35 three leaves, a rush [8.95 to 9.6] | 9.79 to 11.25 board, creak, leaves settle [10.04 to 11.5] | **11.25 THUD [11.5]**, 11.42 second knock, air, dust [11.71] | 11.54, 11.75 clasps [11.92, 12.29] | 11.71 horns [12.17] | 11.83 to 12.04 small step [12.38 to 12.67] | 12.38 nose at the book [13.04] | 12.58 to 13.29 quietest moment [13.25 to 13.67] | 13.67 breath in, held 13.92 to 14.08 [14.08] | **14.17 blows, to 14.58 [14.58 to 15.0]** | **14.67 candle out [15.08]** | ember and smoke to 15.5 | 15.33 one small bell in the dark, rings on after the film [15.7]. GONE: the umbrella shutting at 4.375 and 4.625.

## Sound now
Temporary (`audio/cues/s19.json`, 43 lines), still at the OLD times in brackets: it must be laid anew. No melody: the tune ended in s18. The last D of s18 rings until 1.35 and the hum of the pinhole (a D) grows out of it. Real silence while the light is out (3.5 to 3.88). From 4.88 everything is real and has a room. Loudest: the thud, then the bell. Weakest: snail, foot and breath, machine-made. Table and candle are s01's.

## How it is built
- `scene.py` clocks, camera, light, 3D pictures, candle, breath, fade. `margin.py` Fool, Marotte, paper snail, hole, scar, initial (**also loaded by s18; nothing may change what is drawn at t <= 0**). `pull19.py` the movement back (**also by s18 and inside Blender**). `clock19.py` clock of the 3D set. `book19.py` light and grade. `jokes19.py` the jokes. `loop19.py` measures the 4 s loop.
- **`walk19.py`: the way of the snail, one middle line for both bodies.** `margin._bent()` lays the puppet along it, Blender bends the modelled snail along it, so they lie exactly on each other. `margin.lip()` is the line where paper turns to flesh, `headline()` keeps the head and horns alive as a whole.
- **Living snail**, `out/frames3d/s19_sn`, 106 files (number = OLD film frame), made by `tools/blend.py "s19 snail" scenes/s19/book3d19.py s19snail --w 1920 --samples 40 --chunk 110 --out out/frames3d/s19_sn`, about 4 minutes. Each file holds a small box with the snail (A), without it (B), and what it covers (m). `scene.flesh()` makes of them its light and its shadow; `book19.py` lays both over the picture in linear light. So no room had to be rendered again. If `walk19.py` changes, empty that folder and make it again. It obeys `kit/quality.py` (at most the pixels of 1280 x 720).
- Kept 3D frames `out/frames3d/s19_p` (old 7.5 to 16 s; number = 1000 + old film frame), made by `pull3d.py`. Folders `s19`, `s19_f`, `s19_r2` are a fallback.
- Until it is upright (old 8.95) the living snail lies a little on its side, so that the camera that looks straight down sees it from the side. The light comes from the candle's side; at the join (9.79) it is where the pictures of version 1 have it.
- Borrows `scenes/s01/path.py` (the room), `scenes/t_*`, `kit/`, the page of s18. Plates `assets/plates/s19/`; cut-outs `assets/cut/s19/`.
- Look: `posecpu.py out.jpg 2.75 3` (snail poses until 4.5 old, no graphics card), `look19.py` (stills).
- The apes and beasts on the leaves come from the Ghent Psalter (Bodleian, Douce 5); see `docs/CREDITS.md`.

## Learned the hard way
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

## Weak points
- 4.9 to 5.6: the line between paper and flesh is an almost level line of light. Clear, but one may read it as water.
- 4.0: the paper snail turns on the page as a thin strip. It is paper there, but one picture is only an edge.
- 14.17: from drawn back to blowing in two pictures, quick on purpose.
- 7.5 to 11.25: leaves and cover move by themselves, no hand and no wind.
- 8.7 to 9.35: three leaves too quick to see their pictures.
- 11.5 to 11.75: the clasps close at the dark right edge.
- 0 to 0.6 and 7.0 to 7.8: on the whole page each joke is about 60 pixels and seen for less than a second. They are for a second look.
- 0 to 7: the paper devil stands before the stick of the Marotte, so that the stick seems to come out of his head.
- 5.6 to 6.1: the goodbye is small: the Fool only bows his head.
- 5.2 to 7: snail and wood were lit apart; the shadow on the wood is soft.
