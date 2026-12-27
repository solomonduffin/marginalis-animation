# s15 THE FOLDED LAND: 25 s, 600 frames

All times are scene seconds, checked on the final. The film time is 6:38 plus the scene time.

## What happens
- **0 to 2.75, one move down.** The pale ball of s14; the camera sinks over an empty grey plain under hanging stone pyramids. He is alone, small, beside the broken top of his tower. 1.75 he gets up on his knees. `sad`.
- **2.75 cut, he large at the right.** 3.25 to 3.5 he sets the Compass down, 3.625 to 4.25 draws one white arc. 4.375 his valley lies inside it and runs out in rings; people, trees, castle and crooked house stand up like a pop-up book (to 5.75). 5.0 he looks up: `happy`.
- **6.125 cut, close: home.** 6.375 the people lift their arms to him; 7.25 he laughs, 7.375 his hand goes up.
- **8.625 cut, the whole valley.** 8.875 to 9.25 a small violet hole tears open in it. 9.25 the people start back. 9.375 hand to his mouth: `worry`.
- **10.75 cut, nearer, on his knees.** 11.375 he takes hold of the land, 11.625 to 11.875 lifts a strip of it, holds it upright. 12.583 it lies over the hole, his hand on it. 13.125 relief: `happy`. 14.125 the hole tears open again beside the fold: `shock`. 14.75 the land folds by itself, squeezes the hole shut, then folds everywhere. 15.25 a fold throws him up.
- **15.875 cut, one shot to the end.** The folds hand him up to the castle (to 17.375) while the land gathers into a ball, quickest from 17.4 to 18.4. 18.5 a dark tear runs round the cap of the ball, 19.125 the cap floats off with castle and Fool. 19.625 `sad`. 20.375 the Marotte comes out of the ball, looking up at him. 21.375 he reaches for her, held two seconds. 23.5 the folds take her. He dwindles to the upper right, still a speck at 24.5. The ball is alone.

One want through the whole scene: HOME, and hiding the hole in it.

## First and last frame
- **First:** pale ball centre (0,0), radius 300, rising 14 px a second, exactly as s14 leaves it; its sky is copied here as `SKY14` and dissolves.
- **Last:** the folded ball, centre (0,0), radius about 200, near-black, turning. s16 begins with the same ball at the same speed, from its own copy `assets/plates/s16/solid.npz`. If the last frame changes, run `scenes/s16/solid.py` and render the first plaster frames of s16 again.

## Sound events
0 air | 1.75 a stone rolls, one tired bell | 3.25 to 3.5 Compass set down | 3.625 to 4.25 scratch of the arc | 4.375 to 5.75 card riffles outward; castle and house 5.375, 5.5, 5.625 | **5.0 HOME** | 6.375 arms up | 7.25 he laughs, 7.375 a bell | **8.875 to 9.25 the hole tears, the tune breaks off** | 9.25 people start back | 9.375 bells | 9.25 to 12.58 the hole hums | 11.375 hand on card | 11.625 to 11.875 card lifted, creaks | **12.583 one flat clap, the hum is cut** | silence, relief | 14.125 it tears again, hum back | 14.75, 15.0, 15.125 card cracks by itself | **15.25 to 15.875 all the folds**, bells | 15.875 to 18.4 the great gathering, a push eight times a second | 18.5 to 19.125 tear round the cap | 19.125 it comes off, crumbs | 19.625 night wind | 20.625 her one small bell | 21.375 his bells | 23.5 to 23.9 four dry clicks, she is folded in | 24.5 almost nothing.

## Sound now
Temporary, measured, never heard by anybody. One wide cold wind all through; the wind and high D of s14 ring over the first 1.85 s. HOME is the lute tune of the healed page (s21) with a lark; its last G would fall on 8.875, and there the hole tears instead: never let it reach that G here. The hum is the draught of the same hole as in s11, s13, s14, s17. The folding grows on a low G and stops at 18.45. Silences: 13.0 to 14.1, and 21.8 to 23.4 while he reaches. The last half second is empty: s16 begins in the dark.

## How it is built
Blender draws the land; `ink.py` draws pen lines over it; the figures in front are puppets.
- `scene.py`: one function a shot (`A,P,H,N1,N2,C`). `act2.py`: every time and pose, the clock `old(t)` from film to 3D, the states of the land. `geo.py`: where everything is (opens `people.py`). `act.py`: only a few pose helpers are still used. `hands15.py`: his five-fingered hands. `fold12.npz`: the solved paper. `lid.npz`: the cut of the cap. The hole is `kit.tear.crack`.
- 3D frames in use: `out/frames3d/s15_rk` (all shots), `s15_ink` (first shot, frames 0 to 49), `s15_r1/02400.png` and `s15_r1/hr/t100.00.png` (behind the close view). `s15_nk`, `s15_few`, `s15_ink2`, `s15_d2` gave no frame any more and were deleted on 26 December (the scene was rendered without them: identical).
- **After a change of times or land:** `need.py` (writes `frames_r1.txt`), `render_r1.sh` (Blender, `world.py`), then `python -m kit.gpuq cpu "s15 ink" -- python scenes/s15/inkr.py`.
- Paper: `sim.py`, `smooth.py`, `settle.py`, as in `fold_recipe.txt`. Art: `ground.py`, `plain.py`, `etch.py`, `rocks.py`, `sprites.py`, `repair_art.py` (house from s05, `land2.jpg`), `lid.py make`. No script makes `tower_top.png` and `lid_under.png`: do not lose them.
- Look without the graphics card: `python scenes/s15/cpu.py out.jpg 5,9.5,12 [scale] [columns]` (uses `scenes/s05/cpu.py`).
- Borrowed: art of s02, house of s05, stones of s14, hand of s03. Others use from here: s16 (`fold12.npz`, `last.json`, `land.jpg`), s10 (`etched.jpg`).

## Learned the hard way
- A missing 3D frame is taken silently from an older folder with the OLD land. Always run `need.py`.
- Do not edit `geo.py`, `world.py`, `people.py` while Blender runs.
- `ink.py` now reads `s15_r1`. The frames of the first shot came from another folder and cannot simply be made again.
- `ground.py`, `rocks.py` and `sprites.py` write to the temp folder of an old session: correct that path first.
- After `crack()` the picture behind has old mipmaps and shadows go black: `build_mipmaps()`.
- While the land waits, the picture is shifted to the moving camera; at the right edge it smears. `ZA`, `XA` keep that out of frame.
- Everybody must be folded in, else a figure sticks out of the ball as a pink lump.
- The first fold must be held upright, or nobody sees that HE folds the land.
- **Taken out:** zip, gold seam, pressing, line of light, a long crack. AI viewers counted eight ideas in 19 seconds and did not know what he wanted. Also the dark outline round him on the folds.

## Weak points
- 0 to 2.75: he is a fifth of the frame; only his bent back is sad.
- 10.75: he stands before the cut and kneels after it. 15.875: he jumps from the front edge to the slope, and the Compass changes hands.
- 11.875 to 12.4: the lifted strip is so pale that it looks like an overlay.
- **15.875 to 17.4: he sits stiff and small, arms out, while the land carries him.**
- 16.6 to 17.7: a grey long house slides about at the left. The crowd in the folds does not react.
- From 19 on the ball is softer than the figures (enlarged up to twice).
