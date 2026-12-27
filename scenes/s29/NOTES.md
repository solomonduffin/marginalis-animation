# s29 The sun as a cork (version 3, 5.0 s, chaos)
One gag: he plugs the hole with the sun, relief, the sun's cheeks swell, POP.
## What happens
| s | picture |
|---|---|
| 0 | Hell at full strength: six streams of devils pour out of the hole on the left. He stands on the right on his broken tower, the Compass stuck in it (gold cracks) |
| 0.25 | he pulls it out, stones fly; one grey dog clings to a leg of it and climbs up. To 1.0 the crowd round sun and Compass is thinner and in shadow (`hush`), an order of the director: one must see him take the sun |
| 0.5–0.75 | the Compass opens over the sun and shuts on it like pincers; the sun gets a frightened face (0.625), its rays fall away |
| 0.75–1.25 | it sits in the pincers |
| 1.25–1.75 | off its nail, across to the hole. In the sky: a round patch of fresher blue and the nail |
| 1.75 | PLUG. It goes dark and cold, the devils stop dead in the air, two legs stick out at the rim |
| 1.875–3.25 | he wipes his brow, eyes shut, laughing (the one breath of triumph). From 2.125 the devils drop out of the picture; the sun looks sideways at him (2.0) |
| 2.75 | the sun: oh no |
| 3.0 / 3.25 / 3.5 | cheeks swell in three steps, light presses out round the rim in violet and cyan tongues, the sky goes red, all is empty. 3.25 he sees it |
| 3.875 | POP. The sun shoots at the lens, screaming, bodies burst out behind it |
| 4.125–4.25 | it goes past the lens to the right and wipes the picture |
| 4.25–5.0 | the hole wide open, he before it, hand past the lens after his golden statue; the blast throws us backwards |
## First and last frame
First: out/handover/s29_first.png, a free hard cut (s28 should end on the sow's snout). Last: out/handover/s29_last.png = first frame of s30, drawn by the same code (flight.draw at 0).
## Sound events
0.25 Compass torn out of stone, stones; 0.5 the Compass opens; 0.625 gasp of the sun; 0.75 pincers bite; 1.25 pop off the nail; 1.25–1.75 swing; 1.75 PLUG (wet cork, and nearly all noise stops); 1.875 his sigh; 2.125–2.9 devils drop one after another; 2.75 small gulp; 3.0, 3.25, 3.5 the cheeks fill, higher each time, 3.5–3.87 trembling squeak; 3.875 POP; 3.9–4.2 scream of the sun goes past from left to right; 4.2–5.0 roar of the hole and the river of devils, goes on in s30.
## How it is built
- scene.py: A(S,t) to 4.125, B(S,t) after it. Times are the constants at the top. `way` = where Compass and sun are, `face` = face of the sun, `red`/`quiet`/`mood` = light of the hour, `pour` = streams, `cork` = the sun in the hole, `spikes` = tongues of light, `pop`, `washday`, `rider`, `parapet`.
- bake_sun.py makes the seven faces (assets/cut/s29), bake_set.py sky, town and land (assets/plates/s29). The sky is the Augsburg Book of Miracles f.144 (public domain).
- flight0/ is a copy of scenes/s30/flight with one change: before second 0 the camera comes from close by. **If the first picture of s30 changes: `python scenes/s29/sync30.py`, then render again.**
- go.sh start/show = stills on one sheet; mont.py = the sheet.
## Hidden
The devil on the red roof between the towers hangs out washing, feels the sheet when the sun is gone (1.5), takes it down (2.625). The patch of fresher blue with the nail. The violet line round the cork breathes.
## Tried and thrown out
- A star of long white tongues at the POP: looked like a daisy and gave 4 light-dark changes in a second. Now bodies burst at once.
- The sun smaller than the hole (a dark ring all round): it floated and did not plug. Now it covers the hole.
- The sun over the lens for 0.25 s: too long, soft. Now about 0.15 s.
- The washing behind the hole: never to be seen. Now on the roof in front.
- Sky stretched from the plain part: coarse grain and a seam.
- The crowd at full light and number from the start: one hardly saw him take the sun.
## Weak points
- 3.5–3.8 the torn edge is nearly hidden by sun and tongues: one must have seen the plug before.
- His face is covered by bodies for about 0.15 s at the POP.
- 4.5–4.8 is very full; the golden statue is only clear from about 4.7.
