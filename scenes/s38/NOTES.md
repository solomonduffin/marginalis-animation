# s38 TWO DOORS: 9 s, 216 frames

A vision, he is in it, carved. One take, no cut. **In one line: he cannot choose between two doors, wants both and becomes two; each goes into his door and is a line of light; the two lines run to each other, touch, and are seven; each runs down one bright road of the crossing waves, and at its end he stands, seven times; six kneel to the last one, who does not know why; a door shuts, and there is one of him.** He acts at 8 poses; doors, waves, lines of light and lens at 24.

## What happens
- **0 to 0.42** the painted night as a wall, two red doors (two book covers) shut, he near before them, facing us, `wonder`.
- **0.42 to 0.95 the left door opens**; 0.625 he turns to it and points, held to 1.375. From 0.6 plain rings of gold run out of it.
- **1.10 to 1.60 the right door opens**; 1.375 he points at it, held to 1.875. From 1.25 its rings cross the first: bright roads and dark ones.
- **1.875 to 2.625 he cannot choose**, `worry`: both arms up, a finger to each door; he leans and looks to the left one, 2.25 to the right one.
- **2.625 the second steps out from behind the first**, each with one arm to his own door; **to 3.25 they look at each other**, `shock`. 3.25 each turns, 3.375 to 3.875 runs to his door, the lens goes back. 3.875 to 4.125 dark in the gold doorways, 4.125 edge-on.
- **4.25 each is a line of light; the gold of the doors goes into the lines** (the doors dim to amber, 4.14 to 4.27). **4.35 to 4.65 the lines run to each other** along the foot of the wall. **4.65 they touch and are seven.** 4.65 to 5.0 each runs down one bright road, which lights up behind it; the floor between is dark. The doors are gold again by 4.95.
- **5.0 six of him, 5.125 the one in the middle**, each in front of the last of his light. To 5.875: the outer pairs look at each other hand to hand, the inner two look at him, he looks at us, `shock`.
- **5.875 to 6.25 the six go down on one knee before him**, from the outside inwards, and stay so.
- **6.375** he looks over his shoulder: whom do they mean? `wonder`. **6.75** his hand on his breast: me?
- **6.98 to 7.50 the right door shuts**, half a second, his shadow and the light on the floor move with it; 7.375 he looks at it, `worry`. From 7.5 the end of its rings runs away from it, and as it passes the six are lines of light and go out: 7.625 (two), 7.75, 7.875 (three).
- **8.125 to 9.0** he turns back to us, alone, `worry`, both hands open, plain rings of one door under him, the lens comes near.

## First and last frame
- **First (as before):** two shut red doors in the night, he between them, facing us. Before it: s37 ends on him, facing us, on pale parchment. Clean cut.
- **Last (as before):** he alone, crown on, Compass at his right hip, the open door left, the shut red door right behind him. s39 begins in the same night, he near.

## Sound events
0.42 a heavy door creaks, light comes out (open 0.95) | 0.6 rings run over the floor: a low humming tone, pulses 2.3 times a second to the end | 0.625 wooden arm goes out, bells | 1.10 second door (open 1.60), 1.25 the second tone, a little against the first: they beat | 1.375 arm out to the other side | 1.875 both arms up, bells, 2.25 he sways, wood | **2.625 wood parts from wood: one becomes two** | 2.875 both catch their breath | 3.25 both turn, 3.375 to 3.875 running steps, one every eighth, doubled | 3.875 both stand | 4.125 wood turns | **4.25 each becomes a line, the doors' tone is sucked in** | 4.35 to 4.65 two lines rush together | **4.65 they touch: a great bright stroke, a wave goes out** | 4.65 to 5.0 seven hiss over the floor | **5.0 (six) and 5.125 (the last)** a bright tone each, wood, bells | **5.875, 6.0, 6.125 (two each) they start; the knees are on the floor at 6.0, 6.125, 6.25**, bells | 6.375 he turns | 6.75 a hand on wood | 6.98 the door creaks, **7.48 it slams** (last hair of light 7.42, none at 7.46), the second tone is cut | 7.375 he turns, bells | 7.625, 7.75, 7.875 the six go out | 8.125 he turns back; then only the one tone.

## Sound (temporary, 29 December; audio/cues/s38.json is the truth; nobody has heard it)
- **One place:** the night air of s39, sewn over the cut (same recording; second 12.6 of it stands at the cut). Change both or none.
- **The music is the two doors.** Left: low D (146.83 Hz), in at 0.45 under the last of the D of s37; it swells once for every ring that leaves the door (0.438 s = LAM/SPEED, crests at whole multiples). Right, from 1.12: the same tone 4.57 Hz higher, so they beat twice for every ring. Both sink while the gold is in the two lines (4.2 to 4.7). **The slam cuts the second; the first is alone** and goes 0.4 s into s39, into its D.
- **Laid:** door 0.42, arm 0.625, door 1.10, arm 1.375, bells 1.875, sway 2.25, **the split 2.625** (a crack, one knock left, one right), bells 2.875, two runners 3.375 to 3.875, one breath in 4.25 to 4.65, **the touch 4.66** (D and A, bright), whoosh, six wooden notes on A 5.0, one on low D 5.125, knees 6.0, 6.125, 6.25, bells, a tick 6.375, his hollow knock from s37 at 6.75, door 6.98, **slam 7.48**, three puffs 7.6 to 7.85, bells 8.125.
- **Not laid:** their breath at 2.875, both standing 3.875, wood turning 4.125, he turns at 7.375, the coming of the lens.
- If a door or the length of a wave changes: the swells are a curve (`env`) in the table and count from the start of each tone; t of the second tone is chosen so that the beats fall on the rings.

## How it is built
- `act38.py`: ONE clock and the mathematics: `LAM` (length of a wave, .46), `SPOT` and `ROAD` (places of the seven and the bright roads, computed), `light`, `quiet` (how far the engraved net melts into one tone), `calm` (how strongly the floor glows), `gather` (the gold leaves the doors), `level`, `height` (the floor is a real relief), `lines(t)`, `lit()` (the seven roads; ONE long shadow from each figure, away from the doors, the nearer door counts more), `cam`, `hero`, `act(n)` -> figures.
- Signs: `turn` + is to screen left, but the twist of hips, torso and head + is to screen RIGHT.
- `r38.py`: Blender. `python tools/blend.py "s38 frames" scenes/s38/r38.py out/frames3d/s38 all`; number = film frame; finished pictures are kept, so move away what must be new (round 1 of repairs is in out/frames3d/s38_v3r2, round 0 in s38_v3r1). 5 to 7 s a picture, about 25 minutes.
- Lamps `sp`, `him`, `backs`, `rim` light only the figures (light linking to the collection `figs`), so they throw no second shadow on the floor. `rim` is the gold of the doors on their edges.
- A line of light: spindle (core), a halo that faces the lens, a small lamp that lights the floor. When he arrives or goes, the halo alone stands behind him and covers the change: no thin figures any more.
- `kneel()`: thigh 122 forward, shin back 122; other shin 86 back; the rig stands on its lowest shoe, so the knee lands on the floor.
- `sky38.py` makes the wall (`night.jpg`), `bake38.py` the door wings from a real binding (LJS 300, public domain). `assets/plates/s38/`, not in git. `rig/`: copy of scenes/s37/rig. `scene.py` plays the pictures, graded as s39.

## Tried and thrown out
- He far off with his back to us; two bodies out of one pair of hips; gold slits in the empty floor; turning right round to look behind him; both arms level (a cross); wings of gold leaf; a flat floor.
- Leaning left, right, then both arms: five gestures of a quarter second. Now two poses with both arms up.
- Lines straight out of the doors to seven places: nobody saw why seven. Now two touch and are seven, each in its own bright road.
- A courtier's bow with an arm flung out: read as actors before their public. Now they kneel to him.
- Thin turned cards for coming and going: grey and squashed.
- The floor as a loud net under everything: the figures looked pasted on. Net melted with blue into one tone: mauve mud; the tone must be gold.
- No glow of the floor at all: beautiful and dark, but the seven roads were gone.

## Weak points
- 4.25 to 5.125 is still quick: line, meeting, seven roads, seven men in 0.9 s.
- 3.375 to 3.875: two brown wooden backs, small.
- The door shuts by itself; one sees it now, but nobody causes it.
- That the closed Compass is a compass cannot be read here (order: it hangs there).
- The mood jumps at the cut to s39: here `worry`, there he walks smiling.
- `tools/acting.py s38`: FAIL only by the number of faces: 6 in 8.1 s (0.74 a second, limit 0.70); none too short, half over 1.37 s, at rest 48 %. Each belongs to one beat of the order. It reads an invisible puppet with the same clock (at the split the left one).
- A face that is not in the list `FC` of r38.py for that figure gives a Fool without a head front.
