# s30 The river of devils, and the horn (version 3, 20 s)
Feeling: helpless awe. The one picture: the four pictures of the year in one burning land under one black sky (from 13.5).
## First frame (s29 ends on it): out/handover/s30_first.png
`flight.draw(S,0.)`. He stands on the broken tower before the open hole (all of its blaze, his broken gold circle round it), waist up, his middle at x -90, face to the right. `CF.fool(...,REACH,'shock',flip=True,look='right')`, REACH in flight/places.py: his front hand, larger than his head, reaches past the lens to the right (palm at x 640, y 160), the other holds the crown. Behind the hand six devils run off to the right with his golden statue on a beam. Round it hell, brown and orange; devils shoot out of the hole past us. s29 may draw it with negative t: everything here works from about t = -1.
## Last frame (s31 begins there): out/handover/s30_last.png
Black. 19.5 to 19.875 the hole flickers small and cold at (0,-10) on the screen, where s31 has it (its HX,HY with its camera), and is nearly out on the last pose; s31 starts black and goes on with the same stutter.
## What happens
- 0 to 1: past his hand, off the tower behind the statue; the hole is left behind on the left. 0.8 to 1.1 the statue fills the picture.
- 1.2 to 3.6 May: under the bridge (2.1 to 2.3), the boat party rows for its life before a mouth in the water; the reflection is still May (R6); the dizzy sun (R1); the fish on legs (R5).
- 3.6 to 5.4 July: everything burns; the mice in a line, each with a lit straw (R7, 4.5 to 5); the sow with two riders (R4).
- 5.5 to 5.8 between the legs of the ox giant (his card is switched off at 1.75 from the lens, so that he never fills the picture). 5.9 to 7.6 winter, blue, slower: his circle on the ice, toadstool and umbrella (R14), the older man and the flake of ash (R12, 6.6 to 7.2), longneck and knitter (R13), the eye in the ice, it lies in the ground and blinks (R15, 6.8 to 7.4).
- 7.7 to 9.8 the good valley folded: ploughman, white horse, the painter and her sitter (R17), the crooked house runs, behind it the devil with the door (R16, 8.8 to 9.4), nest (R18), goose behind the lens head (R22), the green cloth (R23).
- 9.9 to 12.1 hell, dark blue sky with the gold stars, fires on the horizon; round the hollow giant; large ones are torn past the lens into his mouth; the washing (R20), the rabbits' window (R21), the queue between its ropes, every head turned to the statue (R19). 11.9 the statue goes in, 12.05 a glow in the mouth.
- 12.0 to 13.375 the bull stands up behind hell in three heaves, horn first. 12.2 to 13 the Compass falls. 12.4 to 12.6 he comes in on the left with a cold blue and violet rim (RIM, HALO in places.py), 12.5 HANDS ON THE HEAD, seen from behind; 12.5 to 13.4 the Marotte hangs before us, looks at us, is torn into the mouth.
- 13.5 cut: low and wide. The bull draws in: flames, smoke, sparks, bodies, the light of the hole lean to him. 15.375 to 16.0 he holds his breath: everything stands, only the light of the hole moves.
- 16.0 THE HORN. The stars fly off to the left, fires lie flat, large bodies tumble back over everything; he lies flat and holds the crown; the light of the hole bends and goes black in the middle.
- 17.1 a window lights in the empty sky (R27). 16.9 to 18.7 the stars lie on the ground, the one with the broom sweeps a heap, the last breath takes it (17.8), he looks at the broom (R24). 17.1 to 18.6 the land goes dark.
- 18.625 to 18.875 the man in the window puts out his light. 19.0 black, nothing at all. 19.5 the hole flickers.
## Sound events
0.0 roar of the hole, crowd; 0.9 statue rushes by; 2.2 under the bridge; 2.4 to 3.5 oars, water; 3.7 to 5.4 fire; 5.5 and 5.75 two steps of the giant; 5.9 to 7.6 wind, nearly quiet; 7.2 small ring: flake; 8.0 hooves; 8.6 to 9.8 the house runs, a step every 0.25; 9.9 hell opens, wide roar; 10.4 to 13.2 bodies fly past, about four a second; 12.05 gulp of the giant; 12.0, 12.625, 13.0 the bull heaves, ground trembles; 12.875 the Compass hits the ground; 13.3 the Marotte is gone; 13.5 to 15.375 one long breath in, rising; 15.375 to 16.0 nothing; 16.0 THE HORN, 2.5 s; 17.8 the heap of stars tinkles away; 18.625 and 18.75 a breath, the candle out; 19.0 to 19.5 silence; 19.5, 19.625, 19.75 small crackles.
## How it is built
- `scene.py`: 0 to 13.5 `flight/flight.py` (accepted test, mended), then `horn.py` with u = t - 13.5. The original flight code: `out/versions/s30_flight_test/`.
- `flight/ready.py` repacks the devils with the finished look and the crew of s26 into `assets/plates/s30/cards_r{0,1}.npy` and `cards_r.json` (on this laptop only). `flight/tune.py` is a copy of s26's.
- `flight/jokes.py`: the running jokes of kit/gags.py as a TABLE (time, place, size); each stands at its own depth in the land.
- `flight/places.py`: `draught()` the large ones that go into the mouth and the Marotte; `REACH`.
- `flight/w3d.py`: new numbers `skyg hotk wide mayk`; mayt = `assets/plates/s30/may.jpg`, the reflection.
- `horn.py`: land BB, wind(), bull(), rise() (the bull in the flight), close(), sweeper(), window(); u runs faster until HOLD and then stands until HIT.
- Stills: `bash scenes/s30/st.sh TAG COLS sheet.jpg 1.0,2.0`.
## Tried and thrown out
Raw cards for the jokes (nobody read them); horizon fires at different heights (floated in the sky); the bull at the far horizon (drowned in fire and smoke); red saturated smoke (looked like roses); river devils with nearly the speed of the camera (stood in one place for 1.5 s); strong halo round the statue in the first second (light changed too often).
## Weak points
The mice, the flake and the eye are small and quick. tools/chaos.py says LOOK on "15.4 s without a rest": the order wants the flight unbroken for 13.5 s.
