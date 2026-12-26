# s16 THE GEOMETER: 29 s, 696 frames

All times are scene seconds, checked on the final. The film time is 7:03 plus the scene time.

## What happens
Two shots. The Fool is at the left in both, the strange thing at the right.
- **0 to 9.85, wide.** The folded ball of s15 on near-black. From 0.2 his scrap of land with the castle comes out from behind it and drifts to the lower left (there at 1.6); he stands on it, `sad`. 0.4 the paint blows off the ball in grains and runs past him. 1.75 he turns to it. The white ball shrinks to a point (2.46); its light is rings from one, two (3.0), three (3.42) sources: `wonder`. 4.3 to 4.75 the light becomes a rippled plaster disc, 4.75 to 6.2 the disc closes into a ball, 6.3 to 7.8 wings, a tail and thin rings grow out. 8.0 to 8.54 it opens: one great eye. 9.12 it blinks and looks at him. 9.25 he starts back: `shock`.
- **9.85 to 10.55 the camera goes to him.** The being's long white arm hangs in the shade. 10.7 a line of light from the eye draws on him a circle (10.75), a triangle (11.25), a square (11.75 to 12.25). 12.45 to 13.7 a bar of light comes down over him; his colour blows off like dust, then his land goes too.
- **14.625 cut, close, same pose.** He is an outline on bare paper; only the Compass is still gold. 15.0 he lowers his arms and looks at his empty hand: `sad`. The last coloured grains run out of it (15.45 to 17.0). In the pupil his own image goes out (by 16.5); **16.75 the Marotte lights up there, red and warm**. 17.0 he looks up at her: `cry`, one tear.
- **18.5 to 19.25 the third hand** comes up, palm open, and waits. 19.25 he looks at it, 20.25 at the Compass, 21.125 at her. 22.0 he holds the Compass out, 23.25 it lies in the palm, 23.625 he opens his fingers. 24.5 to 25.375 the great hand closes and folds the Compass shut.
- 25.5 the Marotte smiles and glows. 25.75 a spark of her light leaves the eye, 26.5 it rests in his empty hand. 26.625 `calm`. 27.25 to 28.25 the eye closes. 28.35 it gets dark, black from 28.75.

## First and last frame
- **First:** the last picture of s15: folded ball, centre (0,0), same size, light and turning. He is not in it.
- **Last:** plain near-black (8,7,12), nobody in it. s17 begins inside the hole.

## Sound events
0.1 first grains | 0.4 the paint comes off in clouds, to 2.5 | 2.46 first rings | 3.0 a second source | 3.42 a third | 4.3 the light turns to plaster | 4.75 to 6.2 the disc closes | 6.3 to 7.8 wings unfold | **8.0 to 8.54 the eye opens** | 9.12 it blinks | 9.25 he starts back, two steps, bells | 10.67 line of light | 10.75 circle, 11.29 triangle, 11.79 square | 12.45 to 13.7 his colour blows off, to 14.5 the land | **14.625 cut: silence** | 15.5 last grains | **16.75 her one small bell** | 17.42 one tear | 18.6 to 19.25 the arm, almost nothing | 22.0 one breath | **23.25 the Compass touches the palm** | 23.625 his fingers let go | 24.6 the great hand closes | 25.04 a small click: the Compass is shut | **25.5 she glows, her bell fuller** | 26.48 the spark in his hand | 28.25 the lids are shut | 28.75 nothing.

## Sound now
Temporary, measured, never heard by anybody. No wind: one very low G from 0 to the cut, too low for a laptop, and nothing depends on it. The same sound of grains three times: his world, his colour, the last of it. From 4.3 a chord grows; it locks into the "perfect circle" (the sound of the Compass) as the eye stands open. After the cut nothing until the last grains, then her bell alone. **19.6 to 22: he decides. Do not fill it.** At 25.5 three seconds of the warm chord of s17: the loudest moment. The bell is D, as in the whole film. The blink has no sound.

## How it is built
The plaster being is rendered in Blender; dust, light and the eye's picture are shaders; the Fool is a puppet.
- `scene.py`. `act.py`: every pose, face and time of the Fool, and how the two hands hold the Compass. `tl.py`: one clock for 2D and 3D, camera, forms, hand. `solid.py`: the ball of s15; run as a script it bakes `assets/plates/s16/solid.npz` from s15's `fold12.npz` and `last.json`. The forms: `tools/mathforms.py`.
- Cut-outs: `fool/motley`, `fool/outline`, `fool/compass`; `assets/cut/s16/marotte` (`cut_marotte.py`); `assets/cut/s16/island_fold.png`, which no script makes: do not lose it.
- Plaster frames, `out/frames3d/s16/`: `scr` (4.25 to 14.6), `hi` (before 4.25, and the close shot), `q`, `li2` (lids), `swg`, `arm`, `fing3` (the hand). Other folders there are old. Made by `render3d.py` through `tools/blend.py "s16 plaster" scenes/s16/render3d.py c1 all out/frames3d/s16/r2_full.txt`; it skips what exists. `TEST=1` gives a tiny quick picture. About half of the `hi` frames of the close shot are in-betweens made by `tween2.py` (needs `tween.py`).
- Look without the graphics card: `python scenes/s16/t_look.py out.jpg 3,9.5,16 [width]`: places and poses are true, light is not.
- s18 uses the being on its way home (`bake_great.py`, reads `hi/03055.png`: keep that frame).

## Learned the hard way
- **Three clocks:** the screen; the plaster clock (`WARP`); 100 plus seconds for the close shot (`PLK`). Change `WARP` between 4.25 and 14.6 and all of `scr` must be rendered again, hours of work.
- In-between frames only for slow parts. Blinks and hands break up.
- A thin mesh on the plaster looks like computer graphics. One set of engraved lines that bends with the light does not.
- Forms shown one after another, without him, looked to AI viewers like a different film. Now it is one thought in eight seconds and he is always there.
- The being's hand is seen in action only once. Two early hands are painted out.
- The Compass must not cross his face. He holds it by one leg and lays it flat. He is never mirrored.
- The cut at 14.625 lies on one held pose. Keep both sides equal.
- The lower right wing has a hard step in its form: it stays in shade.

## Weak points
- 0 to 9.85: his face is only about 60 pixels high. Sad and wonder can hardly be told apart.
- 7.5 to 9.25: a hard step in the lower right wing can be seen.
- 14.5: the picture without his land stands three frames, then the cut.
- 15.5 to 16.75: he looks slightly past his hand.
- 17.0 to 19.25: the crying face is small and drawn in thin lines; the tear carries it.
- 24.75 to 25.1: fingers cover the Compass as it folds. After that its arc stands out behind the wrist.
