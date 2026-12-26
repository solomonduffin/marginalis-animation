# s05 MIRACLES: 22.5 s, 540 frames

All times are scene seconds, checked on the final. The film time is 1:57.5 plus the scene time.

## What happens
- **0 to 3.375, the sun.** The Fool hangs in the ring of light. The ring is the gold rim of a sleeping sun; clouds, a grey square, sad people. His eyes glow gold as in the cave. 0.5 the sun opens its eyes, rays grow, the clouds fly off. 0.5 to 1.5 he floats down; 1.5 his feet land on a tree stump, one loaf beside them. 1.65 to 2.0 camera to his face. 2.375 he shuts his eyes; 2.625 they are his OWN eyes: `delight`, held.
- **3.375 cut, the Compass.** Shut in both fists on blue. 3.875 to 4.25 he pulls the legs apart; 4.475 a glint; held.
- **5.125 cut, the bread.** One loaf on the stump, he stands behind it, hungry faces. 5.5 to 5.9 the Compass draws a circle round the loaf. 6.0 pop: a heap, growing in four poses to 6.375. 6.75 the heap shoots up; from 7.75 loaves come down among the people, arms go up. The Marotte stands at the left edge.
- **8.25 cut, the house.** One dark cloud rains into a broken roof and on a man bent under his beam. 9.0 to 9.625 the Fool walks in from the right. 9.75 to 10.17 circle round the cloud. 10.25 pop: no rain, a whole roof hangs in the air, the man starts back. 10.5 his beam is on the ground. 10.75 the roof sits, with dust. 10.875 to 11.3 camera in: gaping man, delighted Fool.
- **12.25 cut, the kneeling.** He leaps on to the stump, lands 12.5. Behind him a red disc with rays, no face now: his halo. 13.0 to 13.75 a wave of kneeling, left to right. 13.75 to 14.125 a crown comes up between the hands of two men.
- **14.5 cut, the crown.** He alone, hand on his breast. 14.75 to 15.0 four hands in pink and orange sleeves lift the crown beside him. 15.0 he turns: `wonder`. 16.125 his hand closes on it, 16.5 he lifts it, 17.0 it is ON. 17.375 hand to the breast.
- **17.75 cut, close.** 18.0 the crown tips, 18.125 slides, 18.25 drops over his eyes. 18.75 a hand finds the rim, 18.875 hooks it, **19.0 pushes it up: gold eyes, `power`, a smirk**, held to 20.5.
- **20.5 cut, the Marotte.** She is large and beams up at him. He is dark at the right edge and does not look at her. 21.0 to 21.375 her smile falls in four poses; held.
- **22.0 cut, the last picture**, half a second.

## First and last frame
- **First:** the Fool in the pose `FLOAT` inside the ring, at the place and size of the last frame of s04. Only the place around him changes.
- **Last:** the whole square: the Fool on the stump, feet (0,180), 520 tall, pose `LAST`, red disc behind him, Marotte left, everybody on their knees. s06 begins with exactly this picture, painted on a cloth. **If the last picture changes, the cloth of s06 must be baked again** (`scenes/s06/bake_cloth.py`; the still is taken at 22.458).

## Sound events
0.5 pop and sparkle, the sun; clouds rush off | 1.5 feet, cap bells | 2.625 blink, his own eyes | 3.875 to 4.25 ratchet, 4.25 knock | 4.475 glint | 5.5 circle drawn | 6.0 pop, three small ones to 6.25 | 6.75 whoosh up | 6.95 aaah | 7.75 loaves land, children laugh | 8.25 to 10.25 rain, stops dead | 9.25, 9.5, 9.625 steps | 9.75 circle | 10.25 pop, then nothing | 10.5 beam down | **10.75 the roof sits** | 12.25 whoosh, 12.5 lands, bells | 13.0 to 13.75 kneeling, cloth | 14.15 crown glints | 15.0 cap bells | 16.125 hand on metal | 17.0 crown on, small and proud | 18.0 creak, 18.12 slide, **18.25 drops** | 18.875 fingers on the rim | **19.0 POWER, the loudest moment** | 20.56 her bell | 21.25 her bell, very small.

## Sound now
Temporary, measured, never heard by anybody. One place: a crowd in a square; it runs 0.9 s into s06. A village dance from the sun to 10.25, again from 10.75 to 12.5. The hum of the ring sits in the crown from 13.75 to 17.95; after 19.0 it stays, small, over the cut into s06. Three gaps are the jokes: 10.25 to 10.75, 12.5 to 13.0, 18.3 to 19.0. The rain is only noise.

## How it is built
- `scene.py`: flat cut-outs, no 3D. `seg(t)` gives the shot. **Two clocks:** the Fool, camera, crown and Marotte use film seconds; sky, crowd, bread, house and last picture run on an older clock through `old(t)`.
- `cpu.py SECONDS SCALE NAME COLUMNS` shows the layout without the graphics card (`out/tmp_s05/`). s15 loads it too.
- Pictures: `assets/cut/s05/`, `assets/plates/s05/` (not in git, only the scripts can remake them). `cut1-4.json` cut the figures from scans (`tools/cut.py`), then `bake.py` (figures, loaves, clouds, sky, roof, buildings), `bake_ground.py` (ground, house), `bake_sun.py`, `bake_solid.py` (sun with face, two gaping heads), `bake_people.py`, `bake_builder.py`, `bake_compass.py`, `bake_marotte.py`, and `bake_arm.py` followed by `bake_bust.py` (his large bust, `fool_big`). After a change of an arm pose: `bake_bust.py NAME`.
- Order matters: the ground stage of `bake.py` would overwrite the better ground of `bake_ground.py`.
- Borrowed: far landscape and house from s02, crowd from `scenes/t_villagers`, gold from `scenes/s07/bake_top.py`. Others use from here: s06 (whole scene, for its cloth), s11 (sun), s15 (house), s18 (plates), `t_arm` (bust).

## Learned the hard way
- No pose with both arms straight out before the round sun: it reads as a cross.
- The Compass without its quarter-circle bar in the close views: with the bar it reads as a bow or a fiddle. No pale paper band round it.
- A raft of loaves hanging in the air looked wrong. A heap on the ground that grows works.
- Out, because nobody could read it: birds from the sun, flying hats, a loaf on a head, a circle round himself, the sun going dull while he is blind.
- The man with the open book is kept out of the miracles, so that nobody's belief is laughed at.
- One free arm is one painting per pose. Sleeve parts pinned together looked like sausages.
- Zigzag cuffs and buttons read as letters: keep them plain.
- Crown and cock's-head cap became one lump: the cap is folded back behind the crown. The crown slips because it is 1.38 times too large.
- Bread and roof must not be equally long: the second miracle goes quicker.
- A reddish copy of the Fool looked like another man: keep his own colours, thin ink edge, darken what is behind his face.

## Weak points
- 14.75 to 17.75: the four sleeves come up out of empty blue; only the wide shot before explains them. Four empty hands stay up after 17.0.
- 3.375 to 5.125: the upper arm in blue shows its round pinned end.
- 12.25: a jump from the house to the stump.
- 13.0 to 13.75: the wave of kneeling is small in the picture.
- 22.0: the kneelers in front are larger and rougher than the crowd, and their raised hands hold nothing. The same villagers stand on both sides.
