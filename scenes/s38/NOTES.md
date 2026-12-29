# s38 TWO DOORS: 9 s, 216 frames

A vision, he is in it, carved. One take, no cut. **In one line: he cannot choose between two doors, so he goes through both; on the waves of gold that come back he stands seven times, six bow to the last one, he looks behind him to see whom they mean, a door shuts, and there is one of him.** He acts at 8 poses, doors, waves, lens at 24.

## What happens
- **0 to 0.25** the painted night as a wall, two red doors (two book covers), he between them, seen from behind: the bare hollow back of s37.
- **0.25 to 1.35 the left door opens**, gold light. 0.4 to 1.9 plain rings of gold run out of it over the dark lapis floor; the floor swells like water, he rides on it. 0.625 he points at the left door, held.
- **1.75 to 2.55 the right door opens.** 2.0 he points at that one. From 2.0 to 2.9 its rings cross the first: bright roads and black ones.
- **2.75 he comes apart**: two of him lean away from each other out of one pair of hips, each points at his door; 3.0 they stand apart; 3.25 to 4.25 both walk, each into his door, black against the gold.
- **4.15 both doors flash**, one great swell goes out from each. The lens has drawn back (3.0 to 4.95).
- **4.75 to 5.0** where the swells strengthen each other lines of gold stand up, the outer ones first; a line turns and is he (line, paper, wood: as in s37). **5.0 the one in the middle comes last.** 5.25 he stands, `shock`. **5.25 to 5.875 THE PICTURE: seven of him in stripes of light**, the six look at each other, then at him.
- **5.875 to 6.0 the six bow** and stay down.
- **6.25 me?** `curious`, his hand on his breast. **6.875 to 7.125 he turns round**: is somebody behind me?
- **7.1 to 7.55 the right door shuts** before his eyes. 7.42 to 7.85 the crossing rings go, from the right to the left; the six are lines again and gone: 7.5 the two right ones, 7.625 the pair beside him, 7.75, 7.875 the last at the left.
- **7.75 to 8.0 he turns back**: nobody. `worry`, both hands open, held to 9.0. Plain rings of one door run under him; the lens comes near.

## First and last frame
- **First:** two shut red doors in the night, he small between them, from behind. After the pale parchment of s37 a clean cut.
- **Last:** he alone, from the crown to the thighs, a little below the middle, crown on, Compass at his right hip, the open door left and the shut red door right behind him. s39 begins in the same night, he near, from the waist up.

## Sound events
0.25 a heavy door creaks, light comes out (open 1.35) | 0.4 to 1.9 rings run over the floor: a low humming tone begins, pulses 2.6 times a second to the end | 0.625 wooden arm goes out | 1.75 second door (open 2.55), 2.0 the second tone, a little against the first: they beat | 2.0 he turns, arm out | **2.75 wood parts from wood: one becomes two** | 3.25 to 4.25 steps, one every quarter, doubled | **4.15 both doors flash; a great soft wave goes out** | 4.75 (four), 4.875 (two), **5.0 (the last): lines of gold stand up, a bright tone each**; 5.0 to 5.25 paper turns, wood | 5.875 bells: six bow | 6.25 a hand on wood | 6.875 to 7.125 he turns, bells | **7.55 the door slams**, the second tone is gone | 7.5, 7.625, 7.75, 7.875 the six go out, one tone each | 7.75 to 8.0 he turns back; then only the one tone.

## How it is built
- `act38.py`: ONE clock and the mathematics: `SPOT` (the places of the seven are computed: the second row of bright roads), `light`, `level` (how bright), `height` (the floor is a real relief: two waves added), `cam`, `hero`, `act`.
- `r38.py`: Blender. `python tools/blend.py "s38 frames" scenes/s38/r38.py out/frames3d/s38 all`; number = film frame; finished pictures are kept, so move away what must be new. Small looks on the processor: `CPU=1 SMALL=640 SPP=10 python -m kit.gpuq cpu "s38 poses" -- BLENDER -b --factory-startup -P scenes/s38/r38.py -- OUT 72,135`.
- The floor is a net of 130000 points, moved for each frame; attribute `lit` makes the side of a wave that leans to its door brighter. The engraved lines stand still and swell, so nothing flickers. `calm()` darkens the floor while they stand on it.
- `sky38.py` makes the wall (`night.jpg`) from the night of s39; `bake38.py` the door wings from a real binding (LJS 300, public domain). `assets/plates/s38/`, not in git.
- `rig/`: copy of scenes/s37/rig (only the first import line differs); belly as at the end of s37.
- `scene.py` plays the pictures, graded as s39.

## Tried and thrown out
- Flat floor: a tiled pattern, clever and dead. As water it runs.
- He bows back to the six: he then seemed to know. Now he looks behind him.
- All seven come at once from the middle outwards: nobody could say who is "the one". He comes last.
- White tubes of light: a sword from another film. Now thin golden spindles.
- Hesitating with small looks from behind: not seen. He points with the whole arm.

## Weak points
- The seven stand upright for only 0.6 s (5.25 to 5.875) before six of them bow; the stripes and the seven stay to 7.4. In nine seconds there is no room for more.
- 0 to 3.25 his face is seen only in profile and small: he tells it with arm and body.
- 7.4 to 7.9 is the busiest half second: door shut, rings gone, six gone, he turns.
- Floor and Fool have the same two colours, blue and ochre; light and the dark roads keep them apart, in a small picture they grow together.
- "Is somebody behind me?" is a turn of a quarter and a bit, not a full look back, so that his face stays in profile.
- Far from the lens, at the wall, the engraved lines melt into a grey violet tone.
- The mood jumps at the cut to s39: here `worry`, there he walks smiling.
- `python tools/acting.py s38`: PASS (look 4.4 s, shock 1.1, curious 1.6, worry 1.1; at rest 64 %). It reads an invisible puppet with the same clock, only the one in the middle.
- Pictures from Blender are 1280 x 720, 64 samples (draft), about 5 s each, 20 minutes for all without the waiting.
