# s22 July, the hay. 8.5 s, 204 frames

Second of the four calm pictures. The July page of the Spinola Hours: two men mow, hay goes on a cart, a woman brings a drink. Work, then rest.

## What happens (scene seconds)
- 0 to 0.375 rest. The painting; the woman is not there yet.
- 0.375 to 1.375 far left: a boy lifts a forkful of hay, the man on the cart pulls it in.
- The two mowers in front swing together, twice: back 0.5 to 0.75, sweep 1.0 to 1.25; back 1.625 to 2.0, sweep 2.25 to 2.5. 2.75 to 3.125 back to the painted pose.
- 1.375 a woman comes out from behind the hay (clear from 1.5), a basket on her head, a flask in her hand. 2.625 she stops at the fence.
- **3.125 to 3.625 she lifts the flask beside her head and holds it up to the end. This is the event: a drink is coming.**
- 4.125 to 4.75 the red mower in front stands up, sets his scythe upright, leans on it, tilts his hat to her. 5.0 to 5.5 the second mower at the right does the same.
- From 5.9 two butterflies, a white and a yellow, come up out of the grass, circle each other and sit down again at about 7.1; their wings open and close. Wind goes through the grass at 5.4 and 7.0.
- 7.2 to 8.5 rest.
- Camera: almost still, a very small push. The meadow gets a little lighter from 4.2 to 7.2.

## First and last frame
Hard cuts on both sides, nothing to match. First: the painting without the woman. Last: two men leaning on their scythes, she with the flask up.

## Sound events
- All through: larks high up, grasshoppers, a light warm wind; from 5.5 only these
- 0.375 to 0.625 hay rustles up on the fork; 0.875 to 1.125 hay pulled over hay; 1.125 the fork slides out
- 0.5 and 1.625 cloth and wood, a breath in (scythes go back)
- 1.0 and 2.25 a long hiss of two scythes through grass, 0.25 s each
- the grey horse crops grass: 0.25, 0.875, 2.0, 2.625, 4.0, 5.0
- 1.375 to 2.625 her steps in grass, one every 0.25 s, soft, from the left
- 3.125 to 3.625 she lifts the flask: a little water in leather at 3.5
- 4.125 to 4.625 the first scythe is set upright: wood on cloth, iron on the ground at 4.5
- 5.0 to 5.375 the second scythe: wood creaks under his weight
- 5.4 and 7.0 wind in the grass; nothing for the butterflies, here the quiet is

## Sound now
Table: `audio/cues/s22.json` (31 cues). Warm wind (it takes over from the river of s21 and is gone 1 s into s23), one lark, grasshoppers; both end at the cut, there are none in November. The lute goes on from s21 at 0.5: a chord a second, 60 beats a minute, tune B A B D B G; the high D falls on the flask (3.5). One last low G at 7.5 rings 1.5 s into s23. The scythes sound at the middle of each sweep (1.125, 2.375), between the chords. From 5.5 as little as possible. The scythes are filtered noise; a real one would be better. Nobody has listened to it; checked with meters.

## How it is built
- `scene.py` (all times), `warp22.py` (bends an arm or a body smoothly as one piece), `grass22.py` (swaying grass and wind). Nothing else is loaded in a render.
- The canvas is a crop of the scan `research/raw/landscapes/spinola_jul_mowing.jpg`: 3144 x 1633 from (1202, 3918), saved as `assets/plates/s22/P.png` (no script makes it). All coordinates are in this crop; KS .690 brings it to the screen.
- Live picture files: `assets/plates/s22/land2.png` (the empty meadow, widened, with added sky) and the parts in `assets/cut/s22` (`parts.json`, red, right, woman, man, boy, hay, raker, fly).
- Bakes, in order: `tools_mask.py` (scythes, fork, rake, and the picture without them), `plate.py` (`P_ns2.png`, empty picture, hay), `cut1.py` (figures), `land.py`, `parts.py`, `parts2.py`, `parts3.py`. The first three need the cut server (`tools/cutserver.py`). Trap: `plate.py` needs the masks of `cut1.py` and `cut1.py` needs the `P_ns2.png` of `plate.py`; from nothing, run plate (it stops half way), cut1, plate.
- Unused parts of a richer version lie in `assets/cut/s22` (other heads, bread, a sitting man).
- `cpu.py`: stills without the graphics card, `python scenes/s22/cpu.py out.jpg 0,1.25 --w 1920 --cols 2 [--crop x0,y0,x1,y1]`.

## Learned the hard way
- Keep the painted heads and only tilt them (10 degrees at most). Heads from other pages, mirrored or squeezed ones, looked wrong every time.
- Cause before effect: the flask is up before the first man reacts. When both came together nobody understood it.
- Arms with a pin at the elbow broke. One-piece limbs that bend (`warp22.py`) hold.
- The second mower's far hand must stay at its painted place on the pole; the scythe turns about that hand. Else a grey stump shows.
- Taken out because it was too much: bread, grass falling in rows, a man sitting down, a turning boy and raker, the horse's tail (every flick looked like a scratch on the film).
- The rake is shortened to .62, so that it stays clear of the scythe.
- `tools/acting.py` finds nothing to measure here.

## Weak points
- The scythes cut nothing: the grass stands as before after both sweeps.
- The woman is small, pale and seen from the front while she goes sideways; her walk is a slide.
- The red mower's left foot ends in a pale scribble of grass (about x 960, y 830), and when he stands he still looks half kneeling. His eyes are under the hat: his look is only a tilt.
- The second mower looks to the right, away from her. His blade runs out of the frame.
- A pale patch behind the second mower's shoulder (about x 1370, y 540).
