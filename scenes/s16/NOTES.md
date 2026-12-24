# s16 THE GEOMETER. ROUND 1 OF REPAIRS (24 December, 14:50), 34.5 s (828 frames, the longest length allowed). In story order: he sees what the world is made of; he sees what he has lost; he lets go.

**First frame:** unchanged (the folded ball on near-black, he is not in it). **Last frames:** 34.25 to 34.5 plain near-black (8,7,12), no figure.
The version before this round is in `out/versions/s16_c1r1/` (code and video).

## What happens (screen seconds)
| s | shot | |
|---|---|---|
| 0 to 2.25 | A, wide | The ball loses its paint as a cloud of colour. He drifts in from the lower left on his scrap of the valley (270 px high, was 190). `sad`; from 0.875 his open hand goes out to the ball |
| 2.25 to 5.25 | B, near | NEW. He, large, among the last coloured grains. A scrap of the painted valley (river, field, trees) sinks down and lands in his open hand (2.875). 3.25 it turns to light; rings of light go out from it. 3.5 he sees it: `wonder`, held to 14.75 |
| 5.25 to 8.5 | C, wide | One source of rings, two, three (5.5 to 6.8); 6.9 to 7.3 the light becomes a plaster disc; 7.7 to 8.35 the saddle. He watches from his corner |
| 8.5 to 11.0 | D, near | NEW. He stands before the saddle, hand out to it; from 8.8 it opens and is the spiral at 11.0. New plaster frames. The spiral that rolled up into a ball is gone |
| 11.0 to 15.5 | E, wide | The closed ball; from 11.2 wings, tail, rings, one after another; 13.45 to 14.05 the eye opens; 14.4 to 14.8 a blink while it turns to him. 14.75 `shock`: he starts back, arms and legs apart, held |
| 15.5 to 16.2 | | The camera goes to him. Round him the picture gets black and quiet |
| 16.2 to 17.85 | | The ray from the eye 16.2; circle 16.4, triangle 16.9, square 17.4, done 17.85. All three stand till 18.1 |
| 18.1 to 19.6 | | NEW: the upper side of the square comes down over him. Above the line he is bare, his colour blows off. 19.0 it reaches the ground, 19.6 his scrap of land is dust |
| 19.5 | | `sad`: he looks at his own colourless hand. 20.0 CUT to the last close shot in the same pose, held to 21.25 |
| 20.0 to 34.25 | G, close | His own bare image stands in the pupil. 20.75 to 21.4 it goes out and the Marotte is there in its place, red and warm, larger than before; she looks at him, worried |
| 21.25 | | He looks up to her: `cry`. A tear from 21.6 to 23.8, its line stays |
| 22.75 to 23.5 | | THE THIRD HAND from the right, open, palm up. Still from 23.5 to 29.25; nothing touches it before he gives |
| 23.5 / 24.75 / 25.75 | | He looks at the hand / lifts the Compass and looks at it / looks at her. `sad` |
| 26.75 / 27.75 / 28.5 | | He holds the Compass out over the palm / lays it in (arrives 28.1) / opens his fingers and draws his hand back (arrives 29.0) |
| 29.25 to 30.25 | | The great hand closes: a real fist round one leg of the Compass, its head stands out above, its points below |
| 30.5 | | She glows once, brighter, and smiles (back to her quiet light by 31.8) |
| 31.0 | | `calm`: he smiles up at her, his empty open hand goes up towards her, held to the end |
| 32.5 to 33.75 | | The eye closes slowly, in full light. 33.65 to 34.25 it gets dark |

## Sound events (second: what is heard)
0.04 first grains leave the seam, very quiet; 0.5 paint comes off in clouds; 2.25 cut, close and quiet; 2.875 a scrap of painted land lands in his hand (paper on skin); 3.25 it turns to light, one clear small tone, rings go out from it; 5.25 cut, the rings are everywhere; 5.5 second source; 6.2 third; 6.9 to 7.3 light becomes plaster; 7.7 to 8.35 disc becomes saddle; 8.8 to 11.0 the saddle opens slowly into the spiral; 11.0 cut, the ball; 11.2 to 13.4 wings unfold; 13.45 to 14.05 the eye opens; 14.6 a blink; 14.75 he starts back; 15.5 to 16.2 the great head comes near; 16.2 line of light; 16.4 circle; 16.9 triangle; 17.4 square; 18.1 to 19.0 the line comes down over him, his colour blows off like dust; 19.0 to 19.6 his land goes; last grains 20.8; 20.0 cut, silence; 20.75 she lights up (her one small bell, warm); 21.6 the tear; 22.75 to 23.5 the hand arrives, almost nothing; 23.5 to 26.75 quiet; 28.1 the Compass touches the palm; 28.6 his fingers let go; 29.25 to 30.25 the hand closes, 30.2 shut; 30.5 she glows (bell again, fuller); 32.5 to 33.75 the lids close, 33.75 shut; 34.25 silence.

MOVED against version 2: 20.75 she lights up (as before); 21.75 -> 21.6 the tear; 23.0-24.0 -> 22.75-23.5 the hand; 29.0 -> 28.1 the Compass in the palm; 29.5 -> 28.6 fingers off; 30.625-31.5 -> 29.25-30.25 the hand closes; 31.625 -> 30.5 she glows; 32.95-34.15 -> 32.5-33.75 the lids; 14.875 -> 14.75 the shock; 17.0-18.35 -> 16.2-17.85 the measuring; 18.35-19.1 -> 18.1-19.6 colour and land.

## Files
`act.py` (every pose, face and time of the Fool, the six shots `shot()`, his places, how he and the great hand hold the Compass `compass_m`, `laid`), `tl.py` (one clock for 2D and 3D: `WARP`, `PLK`, cuts `CB_..S0`; the fist `hfinger`, `thumb`), `scene.py`, `render3d.py` (new mode `c1`), `t_look.py` (ANY moment of the scene on the CPU in a few seconds, no GPU), `t_fist.py` (the great hand on the CPU).
New plaster frames in `out/frames3d/s16/`: `spi` (saddle to spiral, near shot D), `q` (the being growing, and the way to him, without its old hands and without the thin grid), both numbered by the old clock T x 240; `hand2`, `fing2` (0 to 24: open to fist; `fing2` = fingers and thumb only, laid over the Compass). All real renders. Again: `python tools/blend.py "s16 plaster" scenes/s16/render3d.py c1 all out/frames3d/s16/c1_all.txt` with MORE=3.
New cut: `assets/cut/s16/chip.png`, a torn scrap of `assets/plates/s15/land.jpg` (the land of the ball).

## Decisions
- He is never flipped: the hand with the Compass is always on the side he looks to. In the last shot the COMPASS is turned over, so that its arc lies on his side and not over the waiting fingers.
- His fist now lies round one leg of the Compass (`act.compass`), in every shot.
- In the closing of the great hand he does nothing; his hand is well away from it.
- The being has no hands of its own in the wide shots (`nohands` for the old frames, new frames made without): its hand is seen once only.
- In the close shot the plaster stands nearly still; the eye looks at him, down to the palm while he gives, then at him again.

## Weak spots
- In the wide shots (A, C, E) he is 270 px high: his face is read in the near shots B and D, in the wide ones only the pose.
- Whose hand it is: it comes from the right edge and is not joined to the winged body; it has the same stripes, no more.
- The lower right wing has a hard step in its edge (its own form, a notch in the feather); it is put in the shade (`dark2`), not rebuilt.
- 14.2 to 14.75 uses the frames of version 1, some shown twice.
- The two fingers of light and the drawing of circle, triangle and square are still quick (0.45 s each), but thick, on black, and all three stand together for 0.25 s.
- The arc of the Compass lies on the other side in the last shot than in the shots before (the cut hides it).
- The closing lids stand a little off the ball (33.2 to 33.7).
- Not played with sound.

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
