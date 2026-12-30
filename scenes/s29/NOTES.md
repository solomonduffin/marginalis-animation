# s29 The sun as a cork (version 3, 5.0 s, chaos)
One gag: he plugs the hole with the sun, relief, the sun's cheeks swell, POP.
## What happens
| s | picture |
|---|---|
| 0–0.25 | A little nearer than the rest (zoom 1.19). Six streams of devils pour out of the hole into the LEFT half. He, the sun, and the giant Compass stuck upright in the turret of his tower, both fists on it. Three heaves (0, 0.125, 0.25): he leans further back each time, the crack in the turret opens with light in it, stones jump |
| 0.375 | OUT: the turret bursts in two, stones fly, the camera is thrown back, the Compass swings up from the left (gold pen strokes show its way; one pose, points already at the height of the sun) |
| 0.5–0.625 | it stands wide open round the sun. 0.625 the sun: "oh!"; a grey dog has jumped on the right leg |
| 0.75 | the pincers bite; hinge and both fists are free above the roof now. To 1.3 its sixteen rays drop off one after another, spinning |
| 1.25–1.75 | off its nail, across to the hole. The streams go on until the sun itself covers them. In the sky: a round patch of fresher blue and the nail |
| 1.75 | PLUG. Dark and cold, the devils stop dead in the air, two legs stick out at the rim |
| 1.875 | he lets go and wipes his brow, eyes shut, laughing (to 3.25). The Compass tips over and falls out of the picture, the dog still clings to it (gone 2.5) |
| 2.0–2.4 | the devils drop out of the picture; the sun looks sideways at him. Then empty, dark, quiet; small fires in the valley |
| 2.375 | small violet points round the cork breathe in and out |
| 2.75 | the sun: oh no |
| 3.0 / 3.25 / 3.5 | cheeks swell in three steps, tongues of violet and cyan press out, the sky goes red. 3.25 he sees it: both hands to his head; 3.5, 3.625, 3.75 he leans back and makes himself smaller each time |
| 3.875 | POP. The sun shoots at the lens, screaming, large figures burst out behind it; his face stays free |
| 4.125–4.2 | it goes past the lens to the right and wipes the picture |
| 4.2–4.33 | behind it the hole wide open and he STILL AT THE RIGHT, hands on his head |
| 4.33 / 4.46 / 4.58 | the blast takes him off his feet, spins him once round (tilted front, his BACK, front again) to the middle. Beside him his golden statue, hoisted by its porters; the camera looks down to them for a moment |
| 4.58–5.0 | he throws his hand after the statue; the flood goes past faster and faster to 4.95 |
## First and last frame
First: out/handover/s29_first.png, a hard cut from the shut mouth of the giant head in s28; there everybody has just been thrown off the ground (12.625) and landed again (12.875). Last: out/handover/s29_last.png = first picture of s30 (flight.draw at 0) plus about eight last bodies at the left and top edges, which are gone in the first frame of s30.
## Sound events
0.0 roar of the hole, wings, squeals, full; 0.0, 0.125, 0.25 he heaves, stone creaks, higher each time; 0.375 the turret bursts, Compass torn out, swish of its swing, stones (to 0.95); 0.5 the Compass opens round the sun; 0.625 gasp of the sun; 0.75 pincers bite; 0.8–1.3 rays drop off, sixteen small metal pings, falling in pitch; 1.25 pop off the nail; 1.25–1.75 swing; 1.75 PLUG (wet cork, and nearly all noise stops); 1.875 his sigh; 1.875–2.4 the Compass tips and falls with a long yelp of the dog, about 2.5 a heavy clang far below; 2.0–2.4 the devils drop, all nearly at once; 2.5–2.75 near silence, a breath in and out behind the cork; 2.75 small gulp; 3.0, 3.25, 3.5 the cheeks fill, higher each time, 3.5–3.87 trembling squeak; 3.875 POP; 3.9–4.2 scream of the sun goes past from left to right; 4.2–5.0 roar of the hole and the river of devils, rising; 4.33 his gown flaps, a yell as he is spun; goes on in s30.
**What plays now** (temporary, audio/cues/s29.json, 29 December, made from the final of this picture; nobody has heard it): the hole in full (draught, devils, its hum in B flat) from the first frame to 1.75; three heaves, 0.375 the stone breaks, 0.625 the sun says oh, 0.75 the Compass bites (same metal as always), the rays drop as small dry knocks 0.82 to 1.3, pop off the nail 1.25; **1.75 the cork and everything stops**; he breathes out, soft falls and the dog's yelp from 2.0, a far clink 2.5, then only night air; 2.75 the sun gulps; cheeks 3.0, 3.25, 3.5, each higher, a low note grows; nothing at all for 0.075 s; **POP 3.875**; the sun's scream goes past from left to right; the hole is back and rings 0.4 s into s30; 4.33 his yell and his gown.
Left out on purpose: the opening of the Compass (0.5), the breath behind the cork (2.4 to 2.75: the quiet is better), the statue.
## How it is built
- scene.py: A(S,t) to 4.125, B(S,t) after it. Times are the constants at the top. `way` = where Compass and sun are, `BITE` = how tightly the legs hold the sun, `parapet` = tower and bursting turret (UP = how much higher it stands), `swing` = pen strokes, FALL/`drop` = the falling Compass, `rayfall`, `face` = face of the sun, `red`/`quiet`/`mood`/`warm` = light of the hour, `pour` = streams (ARMS), `cork`, `spikes` = tongues of light, `_duck` = he cringes, `pop`, `blast`, `washday`, `rider`. HEROES = figures that stay sharp above 620 px, only these come near.
- king29.py: kit/chaosfool.py with this scene's own arms, hands and Compass; nothing in kit/ is changed on disk. `use(S,1)` new, `use(S,0)` as in s30 (the last two poses). A bent arm takes the forearm with the elbow by itself. `sunlit` = warm light on his left edge.
- bake_king.py makes sleeves, hands, the Compass legs with a shortened arc, the broken tower. bake_sun.py the seven faces, bake_rays.py the rays (assets/cut/s29), bake_set.py sky, town and land (assets/plates/s29). The sky is the Augsburg Book of Miracles f.144 (public domain).
- tune.py: the crowd look of s26, and in `rings` no fading in and several free places (`keep` may be a list).
- flight0/ is scenes/s30/flight with changes that act only before second 0: camera, roll, look down, `sweep` (he slides in from the right), `before0` (his poses), the hoisted statue, bodies that grow instead of fading in. **All changes stand in sync30.py; never edit flight0 by hand.** Present copy: out/versions/s30_v3r2_flight (s30 was being repaired at the same time). If the first picture of s30 changes: `python scenes/s29/sync30.py`, then render again.
- go.sh start/show = stills on one sheet; mont.py = the sheet; pick.py = frames of a film on one sheet; parts.py = cut-outs on one sheet.
## Hidden
The devil on the roof hangs out washing, feels the sheet when the sun is gone (1.5), takes it down (2.625 to 2.875) and carries the rest off (3.125). The patch of fresher blue with the nail. The violet line round the cork breathes. The dog on the Compass.
## Tried and thrown out
- A star of long white tongues at the POP: looked like a daisy and gave 4 light-dark changes in a second.
- The sun smaller than the hole: it floated and did not plug.
- The sun over the lens for 0.25 s: too long, soft. Now about 0.15 s.
- Sky stretched from the plain part: coarse grain and a seam.
- Streams that cross to the right behind Compass and tower; a dark crowd there: mud. Now they stay left, fully lit.
- He in the middle at once behind the sun; then a jump with a mirror picture at 4.46: now he spins.
- The points thrust into the crowd at 0.375: read as a flicker. The full arc of the Compass: it lay across his chest.
- Strong warm light on him: Compass and nose burnt out. Thick pale swing strokes: looked like claws.
- The dog hanging in the air after letting go: too small to read as a joke.
- Tongues with pure white hearts and airbrushed cheeks: looked like another hand.
## Weak points
- 0–0.33 the left point of the Compass shows beside the turret instead of inside the stone.
- 4.33–4.42 small devils out of the hole cover half his face while he is thrown off his feet; the turn is read from his back at 4.46.
- 3.5–3.8 the torn edge is nearly hidden by sun and tongues: one must have seen the plug before.
- The washing is small and at the lower edge: only for a second look.
- The daisies of chaos_plan S4 are not built (the plan itself says S1 and S2 are enough for five seconds).
- His last two poses (from 4.83) have the old sleeves and hands again, because s30 begins with them.
- The flood here is much denser than in the first half second of s30.
## Checked
29 December, 14:19: final made again, because the statue is carried by the six devils of s30 now (flight0 copied with sync30.py). tools/chaos.py s29 on the final of 07:11: PASS (half of all poses change more than 49 % of the picture, 2 light-dark changes a second, one full-frame flash at 4.08, one large hit at 3.88, 57 figures in the middle ground). The thrown bodies must stay darker than the flames of the hole: brighter ones gave 5 light-dark changes a second (flick.py shows where).
