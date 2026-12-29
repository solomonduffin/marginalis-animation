# s38 TWO DOORS: 9 s, 216 frames

A vision, he is in it, carved. One take, no cut. **In one line: he cannot choose between two doors, wants both and comes apart; what went in at the doors comes back out as lines of light, and where the waves strengthen each other there he stands, seven times; six bow to the last one, who does not know why; a door shuts, and there is one of him.** He acts at 8 poses; doors, waves, lines of light and lens at 24.

## What happens
- **0 to 0.125** the painted night as a wall, two red doors (two book covers) shut, he near before them, facing us, from cap to thigh, `wonder`.
- **0.12 to 0.70 the left door opens.** 0.375 he turns to it and points, held to 1.25. From 0.3 plain rings of gold run out of it over the dark lapis.
- **1.0 to 1.5 the right door opens.** 1.25 he points at that one, held to 1.75. From 1.15 its rings run and cross the first: bright roads and black ones.
- **1.75 to 2.5 he cannot choose**, `worry`: leans to the left door (1.875), to the right door (2.25), a hand at his breast. **2.5 both!** Both arms up in a V, one finger to each door, legs wide; 2.75 it pulls.
- **2.875 the second steps out from behind the first**, 3.125 each points at his own door. **3.25 to 3.875 each runs to his door**, long leaps, the lens goes back. **3.875 to 4.25 they stand black in the two gold doorways.**
- **4.25 each is a line of light** in his door (he, seen from the edge: as in s37). 4.2 to 4.45 both doors flash, a great swell goes out. **4.28 to 4.875 the lines rush out of the doors** over the floor, three from each door to the sides, and one from each for the middle, where the two become one. Where a line stops his road flares up; it turns and is he: 4.625 the outer pair, 4.75 the other four, **4.875 the middle one, last.**
- **5.0 to 5.5** the six look at their neighbours, he looks at us, `shock`. 5.5 all six look at him. **5.875 to 6.0 the six bow**, faces up to him, arms swept wide, and stay down. The light goes a little from them to him.
- **6.25 to 7.375 me?** `curious`, his hand on his breast.
- **7.18 to 7.40 the right door slams.** 7.375 he looks at it, `worry`. **7.5 to 8.0 the end of its rings runs away from it** over the floor, and as it passes the six turn thin, are lines and go out, from the door outwards: 7.625, 7.75 (two), 7.875 (two), 8.0.
- **8.125 to 9.0** he turns back to us: nobody. `worry`, both hands open, plain rings of one door under him, the lens comes near.

## First and last frame
- **First (new):** two shut red doors in the night, he between them, facing us, cap to thigh. Before it: s37 ends on him, facing us, on pale parchment. Clean cut.
- **Last (as before):** he alone, crown on, Compass at his right hip, the open door left, the shut red door right behind him. s39 begins in the same night, he near, from the waist up.

## Sound events
0.12 a heavy door creaks, light comes out (open 0.70) | 0.3 rings run over the floor: a low humming tone, pulses 2.6 times a second to the end | 0.375 wooden arm goes out, bells | 1.0 second door (open 1.50), 1.15 the second tone, a little against the first: they beat | 1.25 arm out to the other side | 1.75, 2.125 he sways, bells, wood | 2.5 both arms up | 2.75 wood creaks | **2.875 wood parts from wood: one becomes two** | 3.25 to 3.875 running steps, one every eighth, doubled | 3.875 both stand | **4.25 each becomes a line, both doors flash; a great soft wave goes out** | **4.28 to 4.875 the lines rush out and hiss over the floor** | 4.625 (two), 4.75 (four), **4.875 (two meet, the last)**: a bright tone each, then paper turns, wood | 5.5 six heads turn | 5.875 bells: six bow | 6.25 a hand on wood | **7.40 the door slams**, the second tone is cut | 7.375 he turns, bells | 7.625, 7.75, 7.875, 8.0 the six go out, a tone each | 8.125 he turns back; then only the one tone.

## How it is built
- `act38.py`: ONE clock and the mathematics: `SPOT` (the places of the seven are computed: bright roads -3 to 3), `light`, `level`, `height` (the floor is a real relief: two waves added), `lines(t)` (the lines of light, smooth), `lit()` (the seven roads flare up and the rest steps back; two shadows from each foot, one for each open door; quieter behind him at the start), `cam`, `hero`, `act(n)` -> figures.
- Signs: `turn` + is to screen left, but the twist of hips, torso and head + is to screen RIGHT. Where the head looks = turn minus the twists.
- `r38.py`: Blender. `python tools/blend.py "s38 frames" scenes/s38/r38.py out/frames3d/s38 all`; number = film frame; finished pictures are kept, so move away what must be new (round 0 is in out/frames3d/s38_v3r1). Small looks on the processor: `CPU=1 SMALL=640 SPP=10 python -m kit.gpuq cpu "s38 poses" -- BLENDER -b --factory-startup -P scenes/s38/r38.py -- OUT 72,135`.
- The floor is a net of points, moved for each frame; attribute `lit` for its glow, `sh` for its gold. The engraved lines stand still and swell, so nothing flickers.
- A line of light: spindle, a halo that faces the lens, a small lamp that lights the floor.
- `sky38.py` makes the wall (`night.jpg`) from the night of s39; `bake38.py` the door wings from a real binding (LJS 300, public domain). `assets/plates/s38/`, not in git.
- `rig/`: copy of scenes/s37/rig (only the first import line differs); belly as at the end of s37.
- `scene.py` plays the pictures, graded as s39.

## Tried and thrown out
- Round 0: he stood far off with his back to us. Nobody saw that he cannot choose, only two gestures and a trick. Now his face is near and he sways.
- Round 0: two bodies out of one pair of hips: a head with two noses. Now the second comes out from behind the first.
- Round 0: gold slits that opened on the empty floor: nobody connected them with the two who went in. Now they come out of the doors.
- Round 0: he turned right round to look behind him: a side view that said nothing.
- Turned fully to the doors he shows only nose and hides the arm: turn 32 is enough.
- Both arms level: looks like a cross. Now a V with wide legs.
- Bows with the head down: brown lumps. Now the faces look up.
- Door wings of gold leaf inside: brown beside his brown back. Now red leather inside too.
- Flat floor: a tiled pattern, clever and dead. As water it runs.
- All seven come at once from the middle outwards: nobody could say who is "the one".

## Weak points
- 4.25 to 5.25 is quick: line, rush, seven. The way out of the doors is seen, that two lines meet for the middle one is a detail for a second viewing.
- 5.0 to 5.5 "they look at each other": 0.5 s and small faces; 5.5 to 5.875 all at him. In nine seconds there is no room for more.
- 7.75: the six are flat, darker cards for one pose (0.125 s) before they are lines.
- 3.25 to 3.6: two brown wooden backs before red door leaves and gold; they are lit now, but busy for four poses.
- The floor is loud. Behind him it is dimmed at the start (`lit`), under the seven only a little.
- The mood jumps at the cut to s39: here `worry`, there he walks smiling.
- `python tools/acting.py s38`: PASS (wonder 1.75 s, worry 2.5, shock 1.25, curious 1.1, worry 1.6; at rest 53 %). It reads an invisible puppet with the same clock, only the one in the middle (at the split the left one).
- A face that is not in the list `FC` of r38.py for that figure gives a Fool without a head front. Check it when a face is changed.
- Pictures from Blender are 1280 x 720, 64 samples (draft), 5 s each, 20 minutes for all without the waiting.
