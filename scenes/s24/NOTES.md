# s24 Winter, the first snow. 9.75 s, 234 frames, one cut (3.625)

Last of the four calm pictures. Two men cut twigs in a winter wood; the first snowflake falls into an open hand; it gets dark; one puts the load on the other's back; they go home to a lit window. Painting: "Gathering Twigs" by Simon Bening.

## What happens (scene seconds)
**First picture, 0 to 3.625: it leans in on the older man (zoom 1 to 2, 0.2 to 1.95, then almost still)**
- 0 daylight, the painting. The older man (red coat) chops at the pole twice: 0.625 and 1.25. The blade meets the wood, the pole shakes a little. The billhook stays in the wood. The younger man (blue) hauls at the cord with his whole back, a pull every 0.875 s, until the picture has left him (about 1.3).
- 0.5 to 2.0 the last leaf falls from the oak.
- 1.5 the first snowflake comes down; 1.625 he looks up; 1.75 he lets go of the hook; 2.0 his open hand is out, clear of his body.
- **2.25 the flake lies in his palm, about 65 px wide. He bends his head to it until 3.5. This is the event: alone in the picture, nothing else falls near him.** 3.375 it is half melted, 3.5 gone.

**Second picture, 3.625 to 9.75: the whole painting, evening begins**
- 3.625 to 4.375 the older man takes two steps to his friend, who hauls once more. The pole lies far left.
- 4.25 to 4.375 the younger man turns round (one narrow pose in between), his back to the load.
- **4.5 the older man stoops to the bundle, 4.625 its thick end comes up to his hand, 4.75 to 5.0 he lifts it, 5.125 it lies on his friend's back**, who gives in the knees and stands again (5.375). 5.25 the cord is over his shoulder.
- The way home, behind the oak: the younger goes first (5.5 to 7.75), the older lets go of the bundle at 5.5 and follows (5.75 to 8.375).
- 5.25 to 5.75 the woman at the half door goes in. 6.25 to 6.75 the lamp grows warm in the window. 7.25 the door opens; 7.75 the younger is in, 8.375 the older. 8.625 to 8.75 the door shuts.
- Lights answer: a lantern in the boat (6.75), the middle cottage (8.625), one far on the hill (8.875).
- The evening: daylight until 1.5, a rose strip at the horizon about 4.5 to 7, full blue night at 9.1. Snow lies from about 3.6, first in broad patches.
- **3.625 to 8.0 nine far geese**, left to right: in the bare tree only until about 4.3, free against the rose sky 4.4 to 6.0, behind the oak, out over the cottage. Second thing the eye finds.
- **8.5 to 9.5 one crow** (half a second earlier in version 4) comes in low from the right, brakes at 9.125, stands on the top of the bare tree at 9.25. The twig dips, a clump of snow falls (from 9.25). Wings folded at 9.5; then he does not move.
- 9.5 to 9.75 only snow, smoke and lit windows, then the cut.

## First and last frame
Hard cuts on both sides, nothing to match. First frame: the painting, as in version 2. Last frame: blue night with small gold lights and the crow on the bare tree at the upper right, as before, only the snow on the ground lies in calmer patches. s02 begins with a sunny spring valley; the contrast is wanted (director).

## Sound events
- Place: cold open air, hardly any wind; from 4 s on softer and softer, as when snow lies
- **0.625 and 1.25 billhook on wood, dry**; the second one stays stuck
- 0.375 to 0.6 and 1.25 to 1.5 the cord creaks (soft)
- 2.25 the flake: nothing, or one tiny high tone. **1.5 to 3.5 silence**
- 4.0, 4.375 two steps of the older man in grass; 3.75 and 4.0 the cord once more
- **4.625 twigs rustle, the bundle is taken; 4.75 to 5.0 lifted; 5.125 it lands on his back, a dull bump and a creak**
- 5.95, 6.4, 6.85, 7.3, 7.75 steps of the younger man, the bundle creaks
- 6.125, 6.5, 6.875, 7.25, 7.625, 8.0, 8.375 steps of the older man in thin snow, softer and softer
- 6.25 the lamp: small and warm, grows for half a second
- 7.25 to 7.375 latch and door; 7.75 and 8.375 a foot on the sill; 8.625 to 8.75 the door shuts, soft
- 8.625, 8.875 perhaps two very small answers (the other windows)
- 3.625 to 8.0 the geese: far calls, thin, wandering from left to right; clearest 4.4 to 6.0
- 8.5, 8.75, 9.0 soft wing beats from the right; 9.125 he brakes; **9.25 the twig gives, a soft pat of snow**
- 9.5 to 9.75 the silence of snow, then the hard cut

## Sound now
`audio/cues/s24.json`, version 4 (the table of version 3: `out/versions/s24_v4_before/cues_s24.json`). Temporary, and nobody has heard it.
- One cold wind. It dies down 1.4 to 2.2, holds its breath for the flake, comes back at the cut and gets darker and softer with the snow. It ends with the scene; s02 begins with a lark.
- Two chops (0.625, 1.25), one creak of the cord (0.35). **One tiny high G on the flake (2.25), then nothing to 3.625.**
- The lute of s21, slower, a note every 1.31 s: G 3.625, A 4.94, **B on the lamp 6.25**, A 7.56, low G 8.875. Three soft notes for the windows: B 6.25, D 8.625, G 8.875.
- Two steps (4.0, 4.375), twigs (4.625), the bump on his back (5.125) and a creak; far geese 4.4 to 6.0; steps in snow 5.95 to 8.0; latch 7.25, sill 7.75 and 8.375, door shut 8.75; the crow's wings 8.6 to 9.25, a pat of snow 9.25. The strings of the last two windows are shorter now: all is gone before the cut, which carries nothing on purpose.
- **Left out on purpose:** the lantern in the boat, the last leaf, the second and third pull of the cord. The far crow of the old table at 1.15 is out: it spoilt the silence before the flake.

## How it is built
- `scene.py`: all times are constants at the top. `near()` is the camera of the first picture: it mostly shifts the finished picture (`S.shake`) and hardly pans, because a real pan at zoom 2 opens the painted-out strip beside the oak. `Way` makes steps with standing feet, `reach()` a leg, `aim()` an arm to a point, `load()` the bundle (one thing on one path: ground, hand, back; it is never swapped), `GRADE` lays snow and evening over the picture (`lying(t)`, `dusk(t)`).
- Coordinates are pixels of the scan `research/raw/landscapes/bening_gathering_twigs.jpg`. At zoom 2 one pixel of the scan is about one pixel of the screen.
- Live pictures: `assets/plates/s24`, `assets/cut/s24/red3_rig` (older man), `blue2_rig` (younger man), `pole2.png`. In `s2_*.png` and `s3_bg.png` red is the order in which a spot turns white, green the light on the snow, blue how much it covers.
- Bakes, in order: `cuts1.json` to `cuts3.json` (tools/cut.py), `bake.py`, `bake2.py`, `bake3.py` (run it once: it writes over its inputs; the pictures from before it are in `assets/cut/_inputs/s24`), then `bake4.py arm` (red3_rig: his own painted left sleeve laid level, with the baptist's open palm from `bening_baptism.jpg`; the hook with a bare handle; the apron cleaned) and `bake4.py snow` (s3_bg: the snow gathered in patches). bake4 writes only new files.
- Birds: `birds24.py`, `assets/cut/s24/birds/`. Wings are poses at 8 a second, the glide runs at 24.
- `cpu.py`: stills without the graphics card, `python scenes/s24/cpu.py out.jpg 0,3.5,7 [cols] [cell width] [x0,y0,x1,y1]`. It draws vertical stripes under the crow's tree after 9.25; the real picture has none.

## Learned the hard way
- The flake at 20 px in the wide picture was missed by a stranger. Near, on an arm that leaves the body, it needs no explaining.
- The old open arm lay red on red across his chest and looked like a man wiping his coat. The new one starts at the bulge of his right shoulder.
- Whatever changes hands or turns round is hidden in the cut or done in the open with a pose in between; whole figures mirrored in one pose read as a jump.
- 8 s was too short for flake, walk and window: these keep their time (to 8.75). Only the crow and the empty snow at the end were shortened (11 to 9.75 s).
- The flakes are drawn by lot up to 11 s (`while t<11.`): with another number every flake of the scene would fall elsewhere.
- Snow on the walls made the cottage vanish; grey footprints became smudges.
- The two riders on the hill were painted out: they stood frozen in the night.
- An orange flash at the open door and a dark woman before the lamp looked like fire and threat. Both are out.
- The man at the far hut goes in at 1.0: in the near picture he seemed to grow out of the red shoulder.

## Weak points
- `research/pass3/life.py` says FAIL twice: 0.75 s of stillness (2.62 to 3.38) and fewer than two of the cast alive (2.0 to 3.38). Both are the flake, wanted. Its boxes were set for the wide picture and mean nothing before 3.6. `tools/acting.py` only knows the Fool.
- At 4.5 to 4.625 his hand is just above the bundle; it holds it from 4.75.
- His face is the painted one and cannot smile; wonder comes from head, hand and stillness only.
- From 6.0 to 7.1 first one, then the other passes behind the oak; at 7.0 only a strip of the older man is seen.
- The younger man leans back while he waits for the load; his legs are the crouching legs of the painting.
- Door, two far windows and the crow come close together (8.5 to 9.25).
- The evening is fast: white ground and night within about five seconds.
