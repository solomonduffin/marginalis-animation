# s19 The book closes. 17.5 s, 420 frames

The painted snail puts out the last light, crawls over the edge of the page and becomes a living snail on the real table; the book closes; the snail kisses it and blows out the candle. Times in this file are **film seconds** of the scene, unless "old" stands beside them.

**The first 1.5 s** (`STAND` in `scene.py`) are new in the finishing round (29 December): the whole page stands. Everything after it is the scene of round 1, unchanged, 1.5 s later.

**Two clocks.** After those 1.5 s the code counts in the OLD clock (version 2), because all kept 3D pictures belong to it. `scene.OT(tf)` turns film time (minus 1.5: `tf`) into it. `tf` to old: 0 to 2.0 the same; from 2.0 add .25; between 11.25 and 12.1 thirty old pictures go by in twenty-one; from 12.9 to 13.5 the held kiss is stretched by 6 frames; after that add .375. Only `view()` and the light of the close view count in `tf`.

## What happens
- **0 to 1.75 the whole page stands, as s18 ends, and is alive.** Each of the four large jokes does its one small thing, one after another: 0 to 0.875 the giant head (upper left) chews three times; 0.75 to 1.625 the paper lantern (upper right) swings once, wide; 1.125 to 1.75 the sow lifts her front, her rider bends down and holds on; 1.5 to 2.0 the sun on its nail opens one eye. The snail and the hole wait, only breathing; the Fool goes on painting the shell as in s18, at 1.25 he lifts the brush and the drop hangs at it.
- To 2.9 in to the foot of the page, and slowly on until 4.25: the snail and the last hole nearly alone. The Fool holds his brush where the shell was, lets it sink (2.75 to 3.25) and only watches, `calm`.
- **The last hole** is the tear itself, small, 1.8 times larger in the close view than on the whole page, so that one sees torn skin and flames. 2.5 the snail sets off, 3.25 stops and looks at it, 3.5 on, 3.875 lifts its front high: the hole lies free. 4.25 the foot comes down on it, one held pose. 4.5 to 5.125 the light goes, step by step. Eyes shut 4.75 to 5.375. When it has turned (5.75) one sees whole skin there: the closed line runs on into the vine, with one last red stitch.
- 6.0 it crawls down; its whole body bends along its way. 6.4 the head passes the edge of the leaf: **paper above the line, living flesh below it**. 6.8 to 7.4 the line of light goes on up over the shell; then all of it is alive and moves smoothly.
- 7.1 to 7.6 it lifts its head and looks up at the Fool; 7.375 to 7.6 he bows his head to it. That is the goodbye.
- 7.5 to 11.25 one single movement back. From 8.75 the picture is 3D frames. The snail goes left along the foot of the book; 10.1 to 10.8 it turns, away from us, round to the book: a real turn of a solid body. 9.15 to 9.45 the painted page turns. 9.5 to 10.2 ape and green beast. 10.2 to 10.8 three leaves in a rush. 10.9 to 11.5 the school of apes in candlelight.
- 11.29 to 12.75 the board closes; 12.75 thud, the snail ducks. 13.04 and 13.25 the clasps.
- 13.21 to 13.7 it comes up again. 13.88 nose at the book, eyes shut 14.08 to 14.7: the kiss. 15.17 it draws breath, 15.67 blows (a soft pale puff out of its mouth), 16.08 to 16.3 the candle goes out. Smoke, ember, the snail lies down (16.4). 16.9 to 17.4 to black.
- **The jokes.** Left of the red child, hand in hand with it, the paper devil that was cut wrong, its smile turned round. The child wears the poet's daisy in its cap (as in s18). On the snail's tail stands the umbrella that fears rain, eye shut, trembling; 1.5 to 2.1 a drop of blue paint falls on it; 2.5 it rides off, 3.0 slips from the tail, stands on the branch, opens its eye at 3.25 and stays so. 2.625 to 3.1 the last drop falls where it stood. In the border, 0 to 2.3 and 8.5 to 9.3: green cloth with two claws (left), horned bird and chick (right), long neck and knitter (lower right), the four large ones above. The gold star lies on the wood right of the page, 0 to 1.9 and 8.95 to 13.5; it catches the light once at 9.9.

## First and last frame
First = last picture of s18 one pose on (everybody goes on moving; nothing else differs), the whole page, `S.camera(0,80,0,.4655)`. Last: pure black. **The page is drawn from a kept copy of scene 18's code, `out/versions/s19_s18page4`. It is live although it lies in `out/versions` and is not in git: do not delete it.** After a new s18: `python scenes/s19/keep18.py`, render s19, `python scenes/s19/join.py`. No new 3D frames are needed. Kept last on 29 December, from the s18 of 11:02. What scene 18 changes in `child18.home()` (the daisy) must be put into `scene.child()` by hand.

## Sound events (film seconds; in brackets the time in version 2)
0 to 1.75 the page stands: 0 to 0.8 soft chewing | 0.75 to 1.6 paper lantern creaks on its string | 1.25 a small grunt of the sow | 1.5 the sun, or nothing (all new, very low) | 0 to 4.4 thin high tone of the tear, nearer from 1.75 to 2.7 [to 3.125] | 2.12 a drop on the umbrella | 2.5, 2.875, 3.5 to 3.88 slow wet slides [.., 2.25 to 2.625] | 2.75 to 3.25 cloth, the arm sinks | 3.0 the umbrella slips off the tail | 3.12 the last drop on the branch | 3.88 small wet sound, the front lifts [2.625] | **4.25 foot on the light, soft [3.0]** | 4.38 to 5.0 the tone gets thinner in five steps, then gone: no hiss, no fuse [3.125 to 3.75] | 5.0 to 5.38 SILENCE [3.75 to 4.125] | 5.38 to 5.75 it turns [4.125 to 4.5] | 6.0, 6.5 slides [4.75, 5.25] | 6.38 the sound becomes real: wood [5.1] | 7.25 stands [5.875] | 7.38 the Fool bows, a breath of cloth (new) | 7.55 the room opens: table, candle [6.3] | 7.75 to 11.29 slides every half second, further away [6.5 to 10.0] | 9.15 to 9.45 one slow leaf [7.9 to 8.2] | 9.88 the star, or nothing [8.62] | 10.17 to 10.88 the snail turns | 10.21 to 10.85 three leaves, a rush [8.95 to 9.6] | 11.29 to 12.75 board, creak, leaves settle [10.04 to 11.5] | **12.75 THUD [11.5]**, 12.92 second knock, air, dust [11.71] | 13.04, 13.25 clasps [11.92, 12.29] | 13.21 horns [12.17] | 13.33 to 13.54 small step [12.38 to 12.67] | 13.88 nose at the book [13.04] | 14.08 to 14.79 quietest moment [13.25 to 13.67] | 15.17 breath in, held 15.42 to 15.58 [14.08] | **15.67 blows, to 16.08 [14.58 to 15.0]** | **16.17 candle out [15.08]** | ember and smoke to 17.0 | 16.83 one small bell in the dark, rings on after the film [15.7]. GONE: the umbrella shutting.

## Sound now
Temporary (`audio/cues/s19.json`, 37 lines), laid anew on 29 December at the film seconds above. Nobody has heard it; it was only measured. No melody: the tune ended in s18. Its last D rings over the standing page to 1.3, and the hum of the pinhole (a D) grows out of it, nearer from 1.75 to 2.7. Of the four jokes only the lantern creaks, once (0.75). Silence while the light is out (5.03 to 5.35). From 6.38 everything is real and has a room: the table and the candle of s01. The Fool's cap at his bow (7.375). Loudest: the thud (12.75), then the bell in the dark (16.83). From 13.9 to 15.1 only the candle. Weakest: snail, foot and breath, machine-made. Left silent: the umbrella, the drops, the star, the horns.

## How it is built
- `scene.py` clocks, camera, light, 3D pictures, candle, breath, fade. `margin.py` Fool, Marotte, paper snail, hole, scar, initial (**also loaded by s18; nothing may change what is drawn at t <= 0**). `pull19.py` the movement back (**also by s18 and inside Blender**). `clock19.py` clock of the 3D set. `book19.py` light and grade. `jokes19.py` the jokes; `looks()` there plays the four on the standing page, `bake_wink()` made the sun with one eye open (`assets/cut/s19/sun_wink.png`). `S.lag`: how long the page has stood; what only breathes uses it, deeds do not. `loop19.py` measures the 4 s loop.
- **`walk19.py`: the way of the snail, one middle line for both bodies.** `margin._bent()` lays the puppet along it, Blender bends the modelled snail along it, so they lie exactly on each other. `margin.lip()` is the line where paper turns to flesh, `headline()` keeps the head and horns alive as a whole.
- **Living snail**, `out/frames3d/s19_sn`, 106 files (number = OLD film frame), made by `tools/blend.py "s19 snail" scenes/s19/book3d19.py s19snail --w 1920 --samples 40 --chunk 110 --out out/frames3d/s19_sn`, about 4 minutes. Each file holds a small box with the snail (A), without it (B), and what it covers (m). `scene.flesh()` makes of them its light and its shadow; `book19.py` lays both over the picture in linear light. So no room had to be rendered again. If `walk19.py` changes, empty that folder and make it again. It obeys `kit/quality.py` (at most the pixels of 1280 x 720).
- Kept 3D frames `out/frames3d/s19_p` (old 7.5 to 16 s; number = 1000 + old film frame), made by `pull3d.py`. Folders `s19`, `s19_f`, `s19_r2` are a fallback.
- Until it is upright (old 8.95) the living snail lies a little on its side, so that the camera that looks straight down sees it from the side. The light comes from the candle's side; at the join (11.29) it is where the pictures of version 1 have it.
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
- A second repair (27 December: snail bent flatter over the edge, hole without rays, branch turning green, slower leaves) was never finished; it needs new 3D pictures. Its code is in `out/versions/s19_v3fin2_finish/`. Taken over from it: he bows deeper, his eyes follow the snail down, the snail is less thin when it turns.

## Weak points
- 6.4 to 7.1: the line between paper and flesh is an almost level line of light. Clear, but one may read it as water.
- 5.5: the paper snail turns on the page as a thin strip. It is paper there, but one picture is only an edge.
- 15.67: from drawn back to blowing in two pictures, quick on purpose.
- 9.0 to 12.75: leaves and cover move by themselves, no hand and no wind.
- 10.2 to 10.85: three leaves too quick to see their pictures.
- 13.0 to 13.25: the clasps close at the dark right edge.
- 0 to 1.75: the four jokes are 100 to 150 pixels large and lie far apart, so one viewer sees two or three of them. The small ones (cloth, nest, scarf) are for a second look. At 1.5 the beam in the picture knocks the builder's hat off again (a loop of s18), at the same moment as the sun's eye.
- 0 to 8.5: the paper devil stands before the stick of the Marotte, so that the stick seems to come out of his head.
- 7.1 to 7.6: the goodbye is small: the Fool only bows his head.
- 6.7 to 8.5: snail and wood were lit apart; the shadow on the wood is soft.
