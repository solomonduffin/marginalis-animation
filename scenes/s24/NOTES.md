# s24 Winter, the first snow. 11 s, 264 frames

Last of the four calm pictures. Two men cut twigs in a winter wood; the first snowflake falls; it gets dark; they go home to a lit window. Painting: "Gathering Twigs" by Simon Bening.

## What happens (scene seconds)
- 0 daylight, the painting. 0.375 to 0.625 the older man (left, in front, red coat) hacks at a pole. 0.5 to 2.0 the last leaf falls from the oak. 0.875 to 1.75 the younger man (in blue) ties his bundle.
- 1.5 the first snowflake appears above the older man's hat and sinks. 1.75 to 2.0 he holds out his open hand.
- **2.25 the flake lies in his palm. He looks at it until 3.5. This is the event: nothing else falls near his face or hand.**
- 3.625 to 3.875 he lays the pole down and turns toward home. 4.125 to 5.03 two steps, then he waits.
- 4.375 to 5.5 the younger man looks up, stoops, takes the bundle on his back, turns.
- The way home, behind the oak, to the cottage at the right: the younger goes first (5.625 to 7.75), the older follows (5.75 to 8.375).
- 5.25 to 5.75 the woman at the half door goes in. 6.25 to 6.75 the lamp grows warm in the window. 7.25 the door opens; 7.75 the younger is in, 8.375 the older. 8.625 to 8.75 the door shuts.
- Lights answer: a lantern in the boat (6.75), the middle cottage (8.625), one far on the hill (8.875).
- The evening: daylight until 1.5, a rose strip at the horizon about 4.5 to 7, full blue night at 9.1. Snow lies from about 3.6.
- 8.875 to 11 only snow, smoke and lit windows. Camera: leans in only.

## First and last frame
Hard cuts on both sides, nothing to match. The last frame is a blue night with small gold lights; s02 begins with a sunny spring valley. This contrast is wanted (director).

## Sound events
- Place: cold open air, hardly any wind, one far crow in the first 1.5 s; from 4 s on softer and softer, as when snow lies
- 0.625 billhook on wood, dry
- 0.9 to 1.6 the cord creaks tight
- 2.25 the flake: nothing, or one tiny high tone. **2.25 to 3.5 silence**
- 3.625 to 3.875 the pole goes down in the twigs
- 4.58, 5.03 two steps of the older man in grass
- 4.875 twigs rustle, the bundle is lifted; 5.25 to 5.375 again, onto his back
- 6.05, 6.475, 6.9, 7.325, 7.75 steps of the younger man, the bundle creaks
- 6.19, 6.625, 7.06, 7.5, 7.94, 8.375 steps of the older man in thin snow, softer and softer
- 6.25 the lamp: small and warm, grows for half a second
- 7.25 to 7.375 latch and door; 7.75 and 8.375 a foot on the sill; 8.625 to 8.75 the door shuts, soft
- 8.625, 8.875 perhaps two very small answers (the other windows)
- 8.875 to 11 the silence of snow, then the hard cut

## Sound now
Table: `audio/cues/s24.json`. One cold wind that holds its breath for the flake (2.25 to 3.4). One tiny high G on the flake. The lute of s21 with the same tune, G A B A G, slower (every 1.31 s: 3.625 to 8.875); its highest note falls on the lamp. The three windows are round soft notes B, D, G. After 8.875 nothing new begins; the lark of s02 is the contrast.
**The step sounds do not fit the picture:** they still follow an older version in which the older man went first (4.625 to 7.35, the younger 6.62 to 7.97). Use the times above. Nobody has listened to it; checked with meters.

## How it is built
- `scene.py`: all times are constants at the top. `Way` makes steps with standing feet, `reach()` the arm, the shader `GRADE` lays the snow and the evening over the picture (`lying(t)`, `dusk(t)`).
- Coordinates are pixels of the scan `research/raw/landscapes/bening_gathering_twigs.jpg`. The open hand is the baptist's from `bening_baptism.jpg` (same folder).
- Live pictures: `assets/plates/s24`, `assets/cut/s24/red2_rig` (older man), `blue2_rig` (younger man), `pole2.png`. In the `s2_*.png` plates red is the order in which a spot turns white, green the light on the snow, blue how much it covers.
- Bakes, in order: `cuts1.json` to `cuts3.json` (jobs for `tools/cut.py`, need the cut server), `bake.py` (masks, fill, mend, trees, figs, house, snow), `bake2.py` (men, small, ground, house, snow, flakes; one word per call), `bake3.py` last. bake3 writes over its own inputs (`s2_oak.png`, `blue2_rig/bundle.png`): run it once, after bake2. The two files from before it are kept in `assets/cut/_inputs/s24`.
- `cpu.py`: stills without the graphics card, `python scenes/s24/cpu.py out.jpg 0,3.5,7 [cols] [cell width] [x0,y0,x1,y1]`. It stands on `scenes/s02/cpu.py`.

## Learned the hard way
- 8 s was too short for flake, walk and window. It needs the 11 s.
- Both men are painted looking left, the house is right. Head alone turned looked broken: each turns as a whole while bent or loaded.
- The hand goes to where his painted eyes already look, down and left.
- When both men walked at once they went through each other. One waits.
- Snow on the walls made the cottage vanish; grey footprints became smudges. Prints only take light.
- The two riders and tiny men on the hill were painted out: they stood frozen in the night.
- An orange flash at the open door and a dark woman before the lamp looked like fire and threat. Both are out.

## Weak points
- The flake is tiny (about 20 px), and the arm that holds it is a short stiff sleeve like a mitten. The event of the scene is easy to miss.
- The walk home is small and quick (a step in about 0.43 s); the bodies stay bent like puppets. His turn at 3.875 is one jump.
- The evening is fast: white ground and night within about five seconds.
- The step sounds (see above).
