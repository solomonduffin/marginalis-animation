# s16 THE GEOMETER. VERSION 2 (24 December, 13:00), 34.5 s (828 frames). In story order: he sees what the world is made of; he sees what he has lost; he lets go.

**First frame:** unchanged (the folded ball on near-black, he is not in it). **Last frames:** 34.25 to 34.5 plain near-black (8,7,12), no figure. The page, the full stop and the ink spiral of version 1 are gone; the Compass does not go into the ring any more, the great hand has it.

## What happens (screen seconds)
| s | |
|---|---|
| 0.125 to 3.3 | He drifts in from the lower left on his scrap of the valley and hangs in that corner, 190 px high. The ball loses its paint, the bare ball shrinks. He: `sad`, head down |
| 3.4 to 5.7 | Rings of light, one source, two, three. 4.75: his head goes up, `wonder`; it stays to 14.75 |
| 5.7 to 11.0 | The waves turn to plaster, saddle (8.3), spiral (9.5); NEW from 9.8: the spiral rolls up and closes into a ball (closed at 10.95). No knots. 8.0: he holds an open hand out to it |
| 11.0 to 14.1 | Wings, ring, body put themselves together. 13.5 to 14.1 the eye opens. It looks at us |
| 14.35 to 15.0 | The eye turns to him, one blink. 14.875: `shock`, he starts back; it is held |
| 15.9 to 16.9 | The camera goes to him (his face does not change) |
| 17.0 to 18.35 | The ray from the eye; circle 17.3, triangle 17.65, square 18.0, done 18.35. He stands arms and legs apart |
| 18.35 to 19.1 | His colour blows off; the scrap of land goes with it |
| 19.125 | `sad`: he holds his own colourless hand before his eyes. 19.75 CUT to the close shot in the same pose, held to 20.75 |
| 20.75 to 21.375 | The Marotte lights up in the pupil, red and warm, and stays |
| 21.375 | He looks up to her: `cry`, held 2.6 s. A tear runs down from 21.75 to 24, its line stays |
| 23.0 to 24.0 | THE THIRD HAND comes in from the right, open, palm up. Still from 24.0 to 30.6 |
| 24.0 / 25.5 / 26.6 | He looks at the hand / he lifts the Compass and looks at it / he looks at her. `sad` |
| 27.75 / 28.75 / 29.5 | He holds the Compass out over the palm / lays it in (arrives 29.0) / takes his fingers off and draws his hand back (arrives 30.0). It is open and empty from here to the end |
| 30.625 to 31.5 | The great hand closes round the Compass |
| 31.625 to 32.0 | She glows once, brighter, and smiles; back to her quiet light by 32.9 |
| 32.125 | `calm`, eyes to her |
| 32.95 to 34.15 | The eye closes slowly, she goes out of sight behind the lids, the light goes with it. 34.25 black |

## Sound events (second: what is heard)
0.04 first grains leave the seam, very quiet; 0.6 paint comes off in clouds; 2.5 last paint gone; 2.65 to 3.4 bare ball shrinks to nothing; 3.4 rings of light; 4.0 second source; 4.7 third; 5.7 to 6.4 light becomes plaster; 8.3 saddle; 9.5 spiral; 9.8 to 10.95 it rolls up and shuts (soft close at 10.95); 11.4 to 13.5 wings unfold; 13.5 to 14.1 the eye opens; 14.6 a blink; 14.875 he starts back; 15.9 to 16.9 the great head comes near; 17.0 line of light; 17.3 circle; 17.65 triangle; 18.0 square; 18.35 to 19.1 his colour blows off like dust, last grains 21.0; 19.75 cut, silence; 20.75 she lights up (her one small bell, warm); 21.75 the tear; 23.0 to 24.0 the hand arrives, almost nothing; 24.0 to 27.75 quiet; 29.0 the Compass touches the palm; 29.5 his fingers let go; 30.625 to 31.5 the hand closes, 31.45 shut; 31.625 she glows (bell again, fuller); 32.95 to 34.15 the lids close, 34.15 shut; 34.25 silence.

## Files
`act.py` (every pose, face and time of the Fool, one list for kit.acting; `ik()` brings the Compass hand to a point of the screen), `tl.py` (one clock for everything; new: `WARP`, `PLK`, the closing ball `sph_form`, the great hand `hpalm`, `hfinger`, the closing lids `lidk`), `scene.py`, `render3d.py` (new mode `v2 sph|lid|hand|fing`), `cpu_hand.sh`, `t_act.py` (close shot on the CPU, no GPU), `t_v2.py` (rough look at the new plaster forms). Version 1 of the code is in `v1/`.
New plaster frames in `out/frames3d/s16/`: `sph` (numbered by the screen, 236 to 285), `lid` (0 to 32), `hand` and `fing` (0 to 20: open to closed; `fing` = fingers only, laid over the Compass). All of them real renders, none by optical flow.

## Decisions
- He is never flipped: the hand with the Compass is always on the side he looks to. The two plaster hands of version 1 that waited beside the being from the start are taken out of the old frames (`nohands` in scene.py), so its hand is seen once only.
- Gone: the ghost of a Compass in the ring and in the pupil, his mirror image in the pupil of the close shot (it stays in the middle shot: "it sees him"), the measuring lines of the close shot, the hug, the flight of the Compass, the click in the ring, the page.
- In the close shot the plaster stands still, breathing very slowly (few old frames, blended); the eye looks at him, down to the palm while he gives, then at him again.
- The scrap of land: he still has it when he is measured; it goes with his colour.

## Weak spots
- 0 to 16 he is small (190 px, the brief asked for an eighth): his feeling is read from the pose, not from the face. The start of the shock is seen there first; it is large only from 16.7 on.
- Saddle and spiral are still old frames enlarged up to 1.5 times.
- 8.0 to 8.6: the engraved lines smear a little on the inner lip of the saddle.
- The closed great hand shows its thumb upright behind the fingers.
- 30.0 to 30.9: his withdrawn hand still lies close against the tips of the great fingers; it is free on black only when they close.
- The great arm comes from outside the picture and is not joined to the winged body.
- The closing lids stand a little off the ball (33.3 to 34.0).
- Looked at as stills, sheets and strips only, never played with sound.

---
# Version 1 (history; its times and its last frame no longer hold)
# s16 THE GEOMETER (29.5 s)

Files: `give.py` (THE GIVING: poses, faces, the Compass on the hand), `tl.py` (one clock for everything: camera, surfaces, the being, eye, lids, hand; numpy only), `render3d.py` (the plaster, Blender/Cycles), `solid.py` (the solid of s15 and how its paint lets go), `scene.py` (paint points, waves, Fool, measuring, compass, collapse, light). Helpers: `t_points.py` (paint points over the solid, no GPU), `farm.py` (renders the plaster frames named in a plan file, one queue slot at a time), `lo.sh`, `t_pose.py` (pose sheet of the Fool, no GPU), `tween.py` (fills single missing frames in slow parts), `flick.py` (motion check on the CPU), `sheet3d.py`, `at.sh`, `pose.sh`.
Plaster frames: `out/frames3d/s16/hi/NNNNN.png`, number = seconds x 24. `scene.py` lays them under the 2D light, so scene.py changes need no new Blender frames.
If s15's last frame changes: `python scenes/s16/solid.py` (reads `scenes/s15/fold12.npz` and `last.json`), then render plaster frames 0 to 5.3 again.

## Sources on screen (names as in research/sources)
- The Fool: `assets/cut/fool/motley` and `outline`, from the `cloisters_*` playing cards (fool, CC0). The Compass: `dividers_cma_*` (fool, CC0).
- The scrap of valley he stands on (`assets/cut/s16/island_fold.png`, from `island.png`): `lathem_george_castle` (landscapes, CC0), by way of `assets/plates/s02/castle.png`.
- The paint on the solid and its points: `assets/plates/s15/land.jpg`.
- Waves, surfaces and the Geometer are computed; no picture is used. The design is the director's (`geometer.py`), refined.

## Decisions
- Every surface shares one sheet of (u,v), so each becomes the next without a cut or a dissolve. There are exactly three: saddle (catenoid), spiral (helicoid), knot (Boy's surface), which closes into the eyeball. Since 24 December, 04:50, the spiral goes straight into the knot (`tl.KS`, `KZ`, frames in `out/frames3d/s16/knot`, numbered by the SCREEN second x 24), and the knot comes so near that it leaves the frame on all sides.
- The plaster looks engraved: `scene.py` (shader PL) warms the white like parchment and draws ruled ink lines that bend with the light on the form. One set of lines only, nothing crosses. From T 19.0 on (`tl.NOWIRE`) the 3D frames have no thin grid at all; before that (the wave disc, saddle, spiral, first wings) the shader hides it.
- THE OPEN HANDS of the being (24 December, `tl.palm2, finger2, hand2`): palm up, thumb apart, held out beside him like the little angel's hand in scene 13. They come closed and open at 12.6 to 13.4; the left one waits beside him until the cut at 19.625.
- THE GIVING: the Compass stands on its round head in his open palm (`give.stand, compass_matrix`), so the hand below it is free to see. In the air it follows `give.FLY`; the eye follows the older path `tl.comp_path`, which goes the same way.
- The paper of the drawn forearms was a little greyer than his body: `HAND` in `scene.py` tints them to one paper.
- The scrap of land stands on a piece of the folded ball (`assets/cut/s16/island_fold.png`, made from the first plaster frame).
- The being takes his colour, not his crown.
- The waves are spectral because each colour really has its own wavelength in the shader. The same wave heights then drive the plaster, so the light turns into plaster in place.
- The inner ring of the halo has a gap at the top. It is the Compass's home. The ring closes when the Compass is back.
- The Compass keeps its gold when the Fool loses his paint: the one colour left is the thing he gives away.
- THE GIVING (19.625 to 26.375) is its own close, locked shot with its own plaster frames. He is unflipped there (from 17.6 on), head mirrored, so the Compass hand is on the side of the eye. The forearm of the open hand is mirrored: thumb up, the palm is a cradle. The being's own hand is not in this shot: it would compete with his.
- The measuring lines stay faintly round him and fade away as the Compass leaves his hand.
- The ring is out of the picture in the close shot, so the empty place in the shape of the Compass shows in the pupil instead.
- On the great eye the engraving is one set of circles round the pupil. They are computed on the true ball (the ray of sight meets the sphere), so they curve with it, close up towards its edge and turn with the eye. Lids too.
- He sees himself in the pupil, and sees the Compass go there too.
- The crown becomes a drawing together with him, and stays on.
- The last page is drawn by scene 17's own code (`World.page`, its first camera and grade), so the cut to s17 is the same picture. If that import fails the page is flat, as before, and the log says so.
- The last camera puts the pupil at exactly (0,0). The full stop is the pupil.
- The Fool moves at 8 poses a second. Everything from outside is smooth.

## Three clocks
- T, the old clock (31 s): the plaster frames up to 713, `tl.py`, most times inside `scene.py`. `scene.py` turns screen time into T with `WARP`.
- From 19.625 to 28.22 there is a second clock: 100 + plaster seconds. `tl.S0, S1, SCL` are the cut in, the cut out and the click on the SCREEN; `tl.G0, G1` the same moments in the plaster; `tl.pl()` turns one into the other (it runs a little slower at both ends of the close shot). Plaster frames 02883 to 03077 in `out/frames3d/s16/hi`. Camera, eye, lids, lean and the path of the Compass for these two shots are in `tl.py` (look for `t>90`), the acting in `give.py`.
- Paper moves at 8 poses a second of screen time everywhere.
All times below are SCREEN times.

## Sound cues (second: what is heard)
- 0.04: the first grains leave the seam, very quiet. 0.5 to 0.8: the seam opens. 0.59: the paint begins to come off in clouds. 2.52: the last paint leaves.
- 2.65 to 3.4: the bare ball shrinks to nothing.
- 3.4: rings of light. 3.81: a second source. 4.51: a third.
- 5.3 to 6.01: the light becomes plaster.
- 7.44: first form, the saddle. 8.44: second form, the spiral, faster.
- 8.8 to 9.65: the spiral folds into the third form, the knot; 9.65 to 10.5 it is on top of us and leaves the frame; 11.35: it is a closed ball, small.
- 11.65 to 13.46: wings open. 12.6 to 13.4: two open hands. 12.3: the Fool comes into the picture from below on his scrap of folded land; 13.21 he stops.
- 13.16: the empty place in the ring begins to glow faintly, in the shape of the Compass. 14.41: it flares once.
- 13.71 to 14.31: the eye opens. 14.91: blink. 15.21: the Fool starts back.
- 15.71 to 16.72: the great head tilts.
- 16.77: a line of light from the eye. 17.09 to 17.62: circle. 17.69 to 18.19: triangle. 18.25 to 18.79: square.
- 18.42 to 19.57: his paint falls away.
- 19.625: CUT, close: silence round him. To 20.875 he looks at the Compass (blinks at 20.375).
- 20.75 to 21.1: in the eye a pale ghost of the Compass appears: this is what is asked. 20.875: he looks up. 21.35 to 21.9: the eye closes and opens once, slowly.
- 21.75: he hugs the Compass, eyes shut. He does not want to.
- 22.375: his hand opens, the Compass lies on it.
- 22.75: he holds it out to the eye; the Compass rises on its round head and stands on his palm (22.875).
- 23.5: the Compass lifts off his palm, by itself. 23.5 to 25.3: it floats up past the pupil and out of the picture; the eye follows.
- 24.25: his face is calm; the hand stays open and empty (blinks at 24.875). 25.4 to 26.375: nothing but his calm face.
- 26.375: CUT, wide: the Compass rises to the ring.
- 26.85: CLICK, it is home; light, the ring closes, a light runs round it.
- 27.2 to 27.5: the eye comes down and looks at us.
- 27.48: a line from the Compass. 27.66 to 28.2: it draws a circle round the pupil.
- 28.22: everything goes, a spiral of ink. 29.22: the dot. Silence to 29.5.

## How the plaster frames were made
- 24 December, 04:40: `farm3.py` with `plan_last.txt` (close shot, every frame real), `plan_hand.txt`, `plan_odd.txt`. The frames before that are in `out/frames3d/s16/hi_wire`. `t_hand.py`, `t_knot.py`: both without the GPU. TEST=1 before the Blender command: a tiny quick picture.
- Every even frame is rendered. In slow parts (surfaces while they are held, the still close-ups T 23.3 to 25.6 and 26.8 to 27.6, the opening of the wings up to T 20.1 except where the halo comes in, the hold T 29.2 to 29.7) the odd frames are made from their two neighbours by optical flow (`tween.py`; list in `out/frames3d/s16/hi/tween.txt`). Blinks, hands and quick moves break up that way, so those frames must be real: `farm.py` with a plan. A frame that is missing altogether shows its neighbour.
- The solid (0 to 5.3), part of the surfaces, the halo coming in and the opening of the eye were rendered on the CPU through the CPU queue, on purpose, because the GPU line was long. Close-ups cost over a minute each on the CPU: use the GPU for those.

- The giving and the click: `farm2.py` with `plan_dir2.txt` (GPU queue), a part of the wide shot on the CPU queue (`CPU=1`). Odd frames between slow even ones are made by `tween.py`; the blink and the wide move are real.
- `t_give.py`: every pose of the giving on the CPU, over a plaster frame, no GPU.

## Known weak spots
- The bare ball is gone at 3.4 s, 1.1 s earlier than before the notes of 23:41 (asked: 1.2).
- Saddle and spiral are closer by enlarging finished frames up to 1.62 times; the knot is a true close render.
- The being's arms end in a point like its other feathers: at 14 s one may ask where the hand comes from.
- The ruled lines are drawn on the picture, not on the form: in fast turns they slide over the surface a little.
- On the saddle (7.3 to 8.1) a few ink lines smear like small flames along the inner lip, where bright and dark forms touch.
- The 31 s version made before the director's notes of 21:51 is kept as `out/frames3d/s16/s16_31s_2210.mp4`, with its code beside it (`scene_31s.py`).
- The version before the close shot (22:30) is in `out/versions/s16_dir2/`, code and video.
- The knot has three round lobes; while it draws back (10.6 to 11.2) it can look a little like a body. A turn of the form there would need new frames (`tl.knot`, about 75 s of GPU).
- Code and video before this round: `out/versions/s16_last0/`.
- The Fool stands 58 px higher in the locked shot 16.7 to 19.6, and his piece of the ball is a little smaller (.80 of his height), so that the whole folded half-ball is in the picture.
- In the collapse (28.22 to 29.2) the last plaster picture of the wide shot (03077) stays; before, the old hands came back there.
- 05:35, 24 December, MISTAKE of the builder: the director's final with the Marotte in the eye (done 05:35:27) was overwritten at 05:35:52 with a patched copy of the older final of 05:29, without the Marotte. No copy of it was left. The director renders it again from the same code (log `logs/s16_final_hinge2.log`, copy in `out/versions/s16_hinge/`). A video of `out/scenes/s16.mp4` dated 05:35:52 is the wrong one.
- Final in place: 05:40:17, 708 frames, 29.5 s, with the Marotte from 21.8 to 23.7. First frame identical to the video before this round, last frame the same picture (only fine grain differs). Only `render.py` writes `out/scenes/s16.mp4`, never a copy or a patch.
- Seen, not touched: the last frame of s15 and the first of this scene show the folded ball a little differently (some pleats further open). It was so before this round.
- Plaster frames made by optical flow, not rendered: the odd ones of the first wings (11.4 to 12.4), of the hands opening (12.9 to 13.9) and of the slow parts up to 18.6 and after 26.4. Blinks, the close shot and the knot are all real.

MOVED: 10.40 -> 9.65, the third form (the knot) is there; the rush through many forms before it is gone (8.80 to 9.65 is one smooth fold), and from 9.65 to 10.5 the knot is on top of us
MOVED: new, 21.62 the eye blinks (closed for a moment) and opens on the Marotte, 21.9; her only sound here: one small bell, close and dry
MOVED: 21.75 -> 22.375, he holds the Compass to his heart
MOVED: 22.375 -> 22.75, the hand opens; 22.875 -> 23.0 he holds it out; 23.5 it leaves the hand (as before)
MOVED: 22.75 -> 23.5, the hand opens; 23.0 -> 23.75 he holds it out; 23.5 -> 24.25 it leaves the hand (flight as long as before, gone at the top at 26.3; click in the ring unchanged)
MOVED: new, 22.875 he opens his eyes and looks once more at the Marotte; 23.25 closes them
MOVED: 23.35-23.75 -> 24.35-24.85, the Marotte fades from the eye
