# s15 THE FOLDED LAND. VERSION 5 (24 December, evening: the brief after the second viewing of the whole film), 25.0 s = 600 frames
One want: HOME, and hiding the hole. He makes the valley of the beginning with one arc of the Compass; a hole tears open in it; he folds the land over it: gone; it opens again beside the fold, and now the land folds itself and takes everything. Before this round: `out/versions/s15_c1r1/`. Version 4 (24.0 s): `out/versions/s15_c1r1_v4/`.
New against version 4: the one fold lasts 1.5 s and is held upright before it goes over; the second hole; hands with five painted fingers; no dark edge round him while the folds carry him; 0.75 s more for his hand to the Marotte; the pale ball sinks half a second quicker.
Faces: `sad` from the start | `concentrate` 3.25 | `happy`, eyes on the valley, 5.0; laughing from 7.125 | `worry` 9.375 | `concentrate` 11.125 | `happy`, relief, 13.125 | `shock` 14.25 | `sad` 19.625 to the end.

| s | shot | what happens |
|---|---|---|
| 0 to 2.75 | A | the pale ball, the camera comes down over the empty plain. He, alone, small, beside the broken-off top of his tower. 1.75 he gets up on his knees |
| 2.75 to 6.125 | P, he large in front | 3.25 to 3.5 the Compass is set down. 3.625 to 4.25 he draws one arc, bone-white. 4.375 the land lies inside it and runs out in rings; what stands on it stands up like a pop-up book, castle and house 5.375 to 5.75. 5.0 he lifts his face: `happy` |
| 6.125 to 8.625 | H, close | home. 6.375 the people lift their arms. 7.125 he laughs and lifts his hand to them, five fingers |
| 8.625 to 10.75 | N1 | the whole valley. 8.875 to 9.25 the hole tears open, small, violet. 9.25 the people start back. 9.375 `worry`, hand to his mouth |
| 10.75 to 15.875 | N2, near (1.13) | on his knees beside it. 11.375 he takes hold of the land, 11.625 to 11.875 he lifts it, holds it upright till 12.375; it goes over, 12.625 it lies on the hole, his hand on it. 13.125 to 14.25 relief. 14.125 to 14.5 it opens again beside the fold; 14.25 `shock`. 14.75 that strip of field rises by itself and squeezes the hole shut, then more folds, faster. 15.25 one under him throws him up |
| 15.875 to 25 | C, one shot, no cut | the folds hand him up to the castle (to 17.375), the great folding, quickest 17.4 to 18.4. 18.5 the dark tear round the cap, 19.125 it comes off. 19.625 `sad`. 20.375 to 20.75 the Marotte comes out of the ball and looks after him. 21.0 he sees her; 21.25 he throws himself to the edge, his hand out to her, 2.25 s. 23.5 the folds take her; he dwindles to the upper right. The ball alone |

## Sound events (seconds)
0 to 1.75 air, the ball rises | 1.75 a stone rolls, one tired bell | 3.25 to 3.5 the Compass is set down (point in the ground 3.5) | 3.625 to 4.25 the scratch of the arc, one stroke | 4.375 to 5.75 the valley: a riffle of card growing outward; castle and house 5.375 to 5.625 | 5.0 HOME, the tune of the valley, to 8.875 | 6.375 the arms go up | 7.125 his hand up, a bell | 8.875 to 9.25 the hole tears, the tune breaks off | 9.25 the people start back | 9.375 bells | 9.25 to 12.625 the hole hums, soft | 11.375 a hand on card | 11.625 to 11.875 the card is lifted; creaks, held, to 12.375 | 12.375 to 12.625 it goes over | 12.625 one flat clap, the hum is cut off | 12.625 to 14.125 silence, relief | 14.125 to 14.5 it tears again, shorter; the hum is back | 14.75 a crack of card by itself (the hum is pressed out by 15.25), 15.0 and 15.125 more | 15.25 to 15.875 all the folds, loud, bells | 15.875 to 17.375 a push eight times a second | 15.875 to 18.4 the great gathering, strongest 17.4 to 18.4 | 18.5 to 19.125 the tear runs round the cap | 19.125 the cap comes off, crumbs | 19.625 to 25 night wind | 20.625 one small bell, hers | 21.25 his bells, he reaches | 23.5 to 23.9 dry clicks, she is folded in | 24.5 to 25 nearly nothing
The cuts are 2.75, 6.125, 8.625, 10.75, 15.875.

## Last repair, final of 21:17 (version 5 stays: no time, face, cut or sound event moved; before it: `out/versions/s15_c1r2/`)
Only what was visibly broken, by the director's order of 21:03. 11.25 to 13.25 s (the only frames that changed; first and last frame identical), his blue arm while he bends over the land: the shoulder hung on a button at the edge of the chest, the forearm was folded away, the fist lay beside the elbow. Now the shoulder goes in under the chest, the arm comes out from behind the body, and elbow, cuff and forearm are seen (`FAR`, `OUT`, `lean` in `man()`, `scene.py`). The Compass stands about 30 px lower there. Everything else is the same drawing.
Seen by the viewer and left, because it is no hole, flash or cut limb: his other hand is a little off the paper while the flap rises (it holds the edge in the held pose); the folded flap looks like an overlay on the grass and still lies under the first new folds (14.75 to 15.0); he sits stiffly while the folds carry him (15.9 to 17.2); the Compass changes from the blue to the yellow hand at the cut 15.875; the grey long house (16.6 to 17.7); the wedge behind the castle.

## How it is made now (what is new; the rest as below under version 4)
- `hands15.py`: the open hand of scene 3 with its own forearms (`assets/cut/s15/palm_*.png, sleeve_*.png`); `fingers(S,P)` puts it on a rig. In the reach of shot C it is 1.45 times larger.
- `act2.py`: `ta(t)` is the clock of shot A (half a second quicker in its middle, begins as scene 14 leaves it). `land2`: 41, 42, 43 held till `TIP`, 44, 45, 46.
- `scene.py`: `HI2, HJ2` is the place of the second hole; it is pressed shut in the land states 47 to 49.

---
# HISTORY: version 4 (24.0 s; its times are half a second to a second off now)
## s15 THE FOLDED LAND. VERSION 4 (round 1 of repairs, after the first viewing of the whole film, 24 December), 24.0 s = 576 frames
One want: HOME, and hiding the hole. He makes the valley of the beginning with one arc of the Compass; a hole tears open in it; he folds the land over it, once; gone; then the folding runs on by itself and takes everything. The version of before this round: `out/versions/s15_c1r1/`.
Faces (tools/acting.py: PASS, 9 faces, none too short): `sad` from the start | `concentrate` 3.75 | `happy`, eyes on the valley, 5.5; laughing from 7.625 | `worry` 9.875 | `concentrate` 11.875 | `happy`, relief, 13.25 | `shock` 14.375 | `sad` 19.25 to the end.

| s | shot | what happens |
|---|---|---|
| 0 to 3.25 | A | the pale ball, the camera comes down over the empty plain. He, alone, small, beside the broken-off top of his tower (battlements, great dial). 2.25 he gets up on his knees |
| 3.25 to 6.625 | P, he large in front | on his knees. 3.75 to 4.0 the Compass is set down. 4.125 to 4.75 he draws one arc, bone-white. 4.875 the land lies inside it and runs out from it in rings; what stands on it stands up like a pop-up book, near things first, house and castle 5.875 to 6.25. 5.5 he lifts his face: `happy` |
| 6.625 to 9.125 | H, close | home: he looks at them. 6.875 the people lift their arms. 7.625 he laughs and lifts his hand to them (elbow down, hand up: no plank along the lower edge any more) |
| 9.125 to 11.375 | N1 | the whole valley. 9.375 to 9.75 the hole tears open between them, small, violet. 9.75 the people start back. 9.875 `worry`, hand to his mouth |
| 11.375 to 15.5 | N2, near (1.13) | on his knees beside it. 12.125 he takes hold of the land, 12.375 to 13.0 he folds it over the hole: up in three poses, over in three. Gone. 13.25 to 14.375 relief. 14.375 beside it a fold springs up by itself, then more, faster. 14.875 one under him throws him up |
| 15.5 to 24 | C, one shot, no cut | the folds hand him up to the castle (to 17.0), the great folding, quickest 17.0 to 18.0. 18.125 the dark tear round the cap, 18.75 it comes off. 19.25 `sad`. 20.0 to 20.4 the Marotte comes out of the hole in the ball and looks after him. 20.625 he sees her; 20.875 he throws himself to the edge, his hand out over the dark, until 22.375. Then the folds take her and he dwindles into the upper right corner, gone by about 23.6. The ball alone |

## Sound events (seconds)
0 to 2.2 air, the ball rises | 2.25 a stone rolls, one tired bell | 3.75 to 4.0 the Compass is set down, one point into the ground (4.0) | 4.125 to 4.75 the scratch of the arc, one stroke | 4.875 to 6.25 the valley: a riffle of card growing outward, one flap after the other; castle and house 5.875 to 6.125 | 5.5 HOME, the tune of the valley, to 9.375 | 6.875 to 7.1 arms go up, cloth, far voices without words | 7.625 his hand goes up, a bell | 9.375 to 9.75 the hole: dry tearing, the sound of the tear, small; the tune breaks off | 9.75 to 10.1 the people start back | 9.875 bells, he starts back | 9.75 to 13.0 the hole hums, softly | 12.125 hand on card | 12.375 to 13.0 the fold: up (3 creaks), over (3 creaks) | 13.0 it lies: one flat clap; the hum is cut off | 13.0 to 14.375 silence, relief (perhaps two notes of the tune) | 14.375 one crack of card, by itself; 14.625, 14.75 more | 14.875 to 15.5 all folds, very loud, he is thrown up, bells | 15.5 to 17.0 pushes, eight a second, each hands him higher | 15.5 to 18.0 the great gathering, heavy card, strongest 17.0 to 18.0 | 18.125 to 18.75 a tear runs round | 18.75 the cap comes off, one dry crack, crumbs | 19.25 to 24 night, wind only | 20.25 one small bell, hers | 20.875 his bells, one jerk, he reaches | 22.375 to 22.8 dry clicks, she is folded in | 23.5 to 24 nearly nothing
The cuts are 3.25, 6.625, 9.125, 11.375, 15.5. Gone since version 2: the line of light from the horizon, the long crack, the zip, the gold seam, the pressing.

## How it is made now
- `act2.py`: all times, beats, `old(t)` (film time to 3D time), `landP`, `land2` (which land state when). `scene.py`: one function a shot. The people of P, H, N1, N2 are puppets (`folk`); places in `FOLK` are points in the picture of N1.
- `geo.py`, last block: the new land states, frame 2400+k: 30 the empty plain, 31 to 40 the land out to `RING`, 41 to 46 the one fold, 47 to 49 the first folds that come by themselves; 16 to 22 as in version 2.
- 3D frames: `need.py` writes the list `frames_r1.txt`, `render_r1.sh` renders what is missing into `out/frames3d/s15_r1` (about 2 s a frame), `inkr.py` inks it into `s15_rk`. After a change of times run `need.py` again: a frame that is missing is silently taken from an older folder with the old land.
- Changed in the 3D land: the crooked house of scene 5 stands where the moated house stood (`repair_art.py`); a tree before the straight-cut corner of the castle; no cut teal block (`land2.jpg`); nobody hangs under the land; all walkers are folded in before the ball closes (that was the pink lump on it). The cap (`lid.png`, `lid.py make`) was cut again from the new frame 359, without the two men.
- `cpu.py`: stills without the GPU queue, about one second each (the hole is only a sign there, no grade, soft shadows have hard edges): `python scenes/s15/cpu.py out.jpg 6.4,7.2 .5 2`.
- The hole is `kit/tear.py` crack(), short and wide, on the paper at rows 1.4 to 2.7, column 15.6: the flap covers columns 15 to 16.
- First and last frame as before; the ball turns at the old speed in the last picture. The grey of the moon round it is taken out.

---
# HISTORY: version 2 (13:05)
## s15 THE FOLDED LAND. VERSION 2 (24 December, 13:05), 25.0 s = 600 frames
He is home; it is torn; he wants to mend it and folds it up. Faces: `sad` 0.75 to 6.75 | `happy` 6.75 | `worry` 10.0 | `concentrate` 12.0 | `shock` 15.875 | `sad` 21.0 to the end. Own eyes everywhere. tools/acting.py: PASS (6 faces, none too short, body at rest 83 %).
Half a second over the limit of the brief (24.5): the farewell on the ball needed it.

| s | shot | what happens |
|---|---|---|
| 0 to 6.25 | A, wide | the pale ball, the camera comes down (as before). He lies among stones of his tower, gets up 2.25 to 3.0, stands with his head down. 4.25 the line of light leaves the horizon, 5.85 at his feet; the valley stands behind it. He lifts his head at 5.0 |
| 6.25 to 8.875 | H, close | his face over home: half a second still sad, then `happy`, the hand goes out |
| 8.875 to 11.0 | N1 | 9.25 the crack starts in the far fields, 10.5 at his feet. 10.0 `worry`, hand to his mouth, he leans back. 10.0 to 10.6 the people step back, all together |
| 11.0 to 16.875 | N2, near | on his knees, worried. 12.0 to 12.375 he sets the Compass on both sides. 12.875 to 13.6 the legs close and the crack with them. 13.625 a gold line; quiet until 14.375. Then the first fold springs up along it. 14.875 both hands on its edge, 15.25 he presses it flat. Hold. 15.875 all folds spring up, it lifts him: `shock` |
| 16.875 to 19.75 | C, wide | the great folding at the speed it was made for (old 9.3 to 12.2 s); he is carried up on the crest, holding on |
| 19.75 to 25 | D | 20.0 to 20.5 a dark tear round the cap, 20.5 it comes off. 21.0 `sad`, he looks down. 22.0 to 23.5 the Marotte on the ball looks after him; the cap hangs still. 23.5 to 23.75 the folds take her. He drifts out, gone by 24.25. The ball alone |

## Sound events (seconds)
0 to 2.2 air, the ball rises | 2.25 a stone rolls, 2.75 he stands up, one tired bell | 4.25 to 5.85 the line of light, a thin breath growing | 5.0 to 5.85 the valley stands up, riffle of card, castle 5.3 | 6.75 HOME, the tune of the valley, to 9.25 | 9.25 to 10.5 the crack: dry tearing coming nearer, the sound of the tear; the tune breaks off | 10.0 bells, he starts back | 12.375 two points on the paper | 12.875 to 13.5 it closes, step by step, 6 small creaks | 13.625 the gold line runs, 0.5 s | 14.0 silence, hope | 14.375 one hard crack of card: the first fold | 15.0 hands on card | 15.25 pressed flat, a dull push | 15.875 to 16.75 all folds, two by two, very loud; bells | 16.875 to 19.75 the great gathering, heavy card, strongest 19.0 to 19.7 | 20.0 to 20.5 a tear runs round | 20.5 the cap comes off, one dry crack, crumbs | 21 to 25 night, wind only | 22.0 one small bell, hers | 23.5 to 23.75 dry clicks, she is folded in | 24.5 to 25 nearly nothing

## How it is made now
- `act2.py`: all times, his beats, `old(t)` = film time to the time of the 3D frames. `scene.py`: one function for each shot. `act.py`, `wish.py` and the first scene are in `v1/` too; `act.py` is still read for the cut of the cap.
- New land, 24 frames, `geo.py` (end of the file, frames 2400 to 2423, T = 100 + k/24): N1 the people stand and step back, N2 the states of the fold at 8 poses a second. `python tools/blend.py "s15 crack" scenes/s15/world.py frames out/frames3d/s15_n 1920 1080 16 2400 2424`, then `python -m kit.gpuq cpu "s15 ink" -- python scenes/s15/inkn.py` (into `out/frames3d/s15_nk`). About 40 s GPU, 40 s CPU.
- Nothing else rendered again. Where the land waits, the camera goes on: the frame is turned to the new camera exactly (`plate`, sky as far, ground as a plane).
- The crack is `crack()` of `kit/tear.py`. The stones are those of scene 14.
- `out/scenes/s15.mp4` is two renders of the same scene joined at the cut 6.25 without encoding again: the first shot was rendered once more because the right edge of the picture was smeared. A plain `render.py s15 --final` gives the same film.
- After `crack()` the old small levels (mipmaps) of the pooled layer stay in its texture; `S.mesh` then reads black. `shadow()` here calls `build_mipmaps()` first. The bug is in the kit (`kit/tear.py`), not repaired there.
- First and last frame as before; the ball turns at the old speed in the last picture, so scene 16 takes it over as it did.

## Weak
- In A he is small (a fifth of the frame): his sadness is in the bent back, the face comes at 6.25.
- Between N2 and C he is set from the near edge to the crest beside the castle; the cut hides it, it is not shown how.
- N1: the Compass is in his right hand, in N2 in his left.
- D: the 3D picture is enlarged 1.6 to 1.7 times, softer than he and the Marotte.
- C: nobody in the baked crowd reacts, as before.
- 9.25 to 10.0 he still smiles while the crack is already running; the "hope" at 14.0 is only a held pose, the face stays `concentrate`.
- 14.375 to 14.625 the Compass in his hand lies over the rising fold.
- The ball shrinks quickly between 24.0 and 24.5.

---
# HISTORY: version 1 (all below is the state before the critique)
# s15 THE FOLDED LAND, 18.0 s (second direction)

**State (after critic round 1, 24 December).** The 432 3D frames are untouched; no new 3D. The version before is in `out/versions/s15_r1` (with its video as `s15.mp4`). New:
- `ink.py` (run by `inkall.py`, CPU only, about 6 minutes) goes over every finished 3D frame with the pen and writes `out/frames3d/s15_ink`. `geo.py` knows where everything stands, so the masks are exact: engraved lines and small stones on the plain in true perspective (lines keep their distance on the page, they double and thin out with depth), ink contour and hatching on the hanging stones and the far rocks, the people in their own colours with half the pale rim, no black slots in the castle, from 15.0 on the small 3D Marotte painted out. `scene.py` takes these frames and falls back on the bare ones.
- The moon keeps its outline and hatching to the end.
- The turning point is caused now. He drives the Compass into the crest to hold on; from its point the gold line runs round him and the castle, as at 6.75; the cap comes off along that line with him and the castle on it and leaves a scar; he finds his balance, flies, and looks where he is going. The island keeps its light and leaves the picture at the upper right.
- The Marotte (2D, large) comes over the edge of the ball too late, looks up at him, and the folds take it.
- On the crest he is larger, the page comes 20 percent nearer (11 to 16 s), and he has three thoughts: how high; what lies under him; what he has done.
- He kneels earlier and holds the Compass over the land before it touches. The climb has even footholds.
- New closed hands (`kit.hands.fists`); the points of the Compass touch the same places as before (measured).
- Checked in the finished video: 432 frames, first frame identical, last frame the same picture, no jump between frames except the two cuts (5.0 and 7.75). Best still: 14.95; also 6.9 and 16.3.
- The gold line is burnished leaf in a scored groove. His shadow bends over the folds. A little clear air behind him in the busiest shot (7.75 to 10.4).

## Files
`geo.py` where everything is at time t: the paper clock of the first version (`fold`, `cam`, `body`, 0 to 20 s) and at the end THE FILM CLOCK (`told(t)` film time to paper time, three shots A, B, C, their cameras, the first fold `ridge`/`pleat`). `act.py` what the Fool does: poses, faces, where he stands. `world.py` the Blender picture. `scene.py` puts the Fool in: puppet, long shadow carried along the sun to the ground, folds in front of him (mask from the paper mesh), the gold line, the last scrap; also the paper, the grain and the inked moon of s14. `people.py` pop-ups and walkers. `ground.py` the painting on the paper, `plain.py` the painted ground, `etch.py` the brush marks of the sky and the etched paper of the hanging forms, `rocks.py` the two rocks. `sim.py`, `smooth.py`, `settle.py` the paper, see `fold_recipe.txt`; result `fold12.npz` (unchanged). `soft.py` quick pictures without the GPU, now on film time. `pose.py` the Fool on the finished 3D frames without the GPU (seconds, not minutes: use it for poses), `ik.py` and `ikset.py` where his joints are and the arm angles that bring hand or Compass to a point, `crops.py` crops of him out of a video. `fold.py`, `look.py`: the director's first test. `ink.py`, `inkall.py`: the pen (see above); run again after any change to the 3D frames, `geo.py` or `people.py`.

Render: `python tools/blend.py "s15 final" scenes/s15/world.py final out/frames3d/s15_d2 1920 1080 14 0 432 1 112`, then `python render.py s15 --final`. The frame numbers are film frames (24 a second). It renders coarse to fine (every 40th, 8th, 4th, 2nd, then the rest); `scene.py` takes the nearest frame where one is missing. The Fool needs no new 3D frames. The frames of the first version are untouched in `out/frames3d/s15`. Do not edit `geo.py`, `world.py`, `people.py` while it runs.

## The film clock
A 0 to 4.25 (own camera, further back) | the wish 4.25 to 5.875 (`wish.py`, over frames 120 to 141 of B) | B 5.875 to 7.75 (closer shot) | C 7.75 to 18.0: the folding as it was, paper clock 8.6 to 20; rate 1 up to 16.65, then faster, so that the ball does not hang.

## Cuts
- In, from s14: the moon at (0,0), radius 300 px, rising 14 px a second, the speed at which scene 14 lets it go. It never stops: the camera comes down under it.
- Out, to s16: the solid at (0,0), radius about 200 px, on near-black: paper clock 19.96, the same picture as before. Scene 16 keeps its own copy (`assets/plates/s16/solid.npz`), nothing to do there.
- The scrap on which he drifts away is scene 16's island (`assets/cut/s16/island_fold.png`, copied to `assets/cut/s15/last_scrap.png`), same proportion to him. If scene 16 changes it, copy it again.

## Sound cues (seconds)
| time | what |
|---|---|
| 0 to 2.4 | the moon rises, the camera comes down. Air, very wide |
| 1.3 | he comes into the picture, small. One tiny bell of the cap |
| 2.1 to 3.7 | the line of light runs from the horizon to his feet, faster and faster. A thin drawn-out breath |
| 2.7 to 3.7 | the valley stands up behind the line, far trees first, then castle, houses, sheep: a riffle of card, the castle the largest snap (about 2.9) |
| 3.5 | he hops back. Bells |
| 3.7 | the light stops at his feet |
| 3.875 to 4.25 | he sees what it is |
| 4.25 | cut: his face, large, over the valley. HOME: the valley's music of scene 2, two or three notes |
| 4.375 to 5.125 | fond: soft eyes on the small people, a small smile, his open hand goes out to them and does not touch |
| 5.125 | he blinks |
| 5.25 | the ring eyes are back. The tune breaks off |
| 5.375 to 5.6 | the hand goes, the Compass comes up between him and them. Metal, small; bells |
| 5.875 | cut, back to the closer shot: he stands with the Compass raised, the ring eyes stay until 7.0 |
| 6.25 to 6.4 | he crouches, goes down on his knees |
| 6.4 to 6.75 | he holds the Compass over the edge of the land. Nothing is heard |
| 6.75 | the Compass touches the paper: metal on paper, small and dry |
| 6.75 to 6.95 | the gold line runs over the land to the castle, the sound of the line in scene 6 |
| 6.92 | the first fold rises along the line: one hard crack of card |
| 7.0 | he jumps back. Bells |
| 7.1 to 7.75 | the next folds, two by two, about ten a second |
| 7.75 | cut, wide |
| 7.75 to 8.5 | he reaches after it with the open hand |
| 8.5 to 10.25 | he runs up the folding land, 8 poses a second, bells at every step |
| 8.0 to 10.5 | folds run over the land from the far side. Many small creases, growing |
| 10.25 / 10.5 | he throws himself down / holds on |
| 11.1 to 12.5 | the fastest gathering, strongest at 11.75. Heavy card, creaking |
| 11.9 to 13.9 | the mountain stands. He sits on top and sees what he has done. SILENCE, only wind |
| 14.1 | the land leaves the ground. No thud, a weight taken away |
| 14.4 to 17.1 | night comes from everywhere at once |
| 14.25 | he lifts the Compass |
| 14.5 | he drives it into the crest to hold on: metal on paper, as at 6.75 |
| 14.6 to 14.95 | the gold line runs round him and the castle, the sound of 6.75 |
| 15.0 | the cap tears off along the line: one dry crack, then a long tear to 15.6 |
| 15.4 to 16.0 | he finds his balance. Bells |
| 15.9 to 16.1 | the Marotte hops up on the ball. One small bell, not his |
| 15.2 to 17.4 | it folds smaller, fastest at 17.2. Dry clicks, closer and closer together |
| 16.0 to 17.5 | he drifts out of the picture at the upper right, in full light. One bell, far away |
| 16.9 to 17.2 | the folds take the Marotte |
| 17.4 to 18.0 | nearly nothing |

## Scans on screen (all recorded as use "film", CC0 or public domain)
- New: patinir_circle_wide_rijks (pale rock), patinir_penitence_jerome_met (blue rock), bles_john_baptist_cleveland (brush marks and clouds of the sky, colour ours), ruin_piranesi_maecenas_vault and ruin_piranesi_apollo (the hanging forms, no lettering). The ground is the ploughed fields of scene 2, bleached to bone.
- Land and pop-ups, by way of the plates and cut-outs of s02: spinola_apr_milking, spinola_may_music, spinola_jul_mowing, spinola_sep_plowing, spinola_nov_threshing, spinola_plough_sow, cleres_flora_garden, lathem_patmos, lathem_george_castle, lathem_martin_castle, lathem_christopher_river, and the other landscapes named in `scenes/s02/NOTES.md`.
- People: nine sheets of the Weltchronik (Getty Ms. 33): golden_image, grapes_giant, log_hut, kneeling_brothers, temple, manna, slavery, two_walkers, astronomer. Ploughman: spinola_plough_sow. Poet: cleres_joanna. The Fool and the Marotte: Cloisters Playing Cards, the shared rigs.
- Drawn in code: moon, line of light, gold line, creases, light.

## Decisions
- The line is ruled dead straight, as in scene 6; where the paper rises, it becomes the edge of the first fold.
- He is not swallowed by the ball. He cuts himself loose with his own line, without meaning to; scene 16 finds him standing on that piece.
- The Marotte follows him up the land from 7.75 s (lane 19) and nearly reaches him. In the closer shot it is hidden: it would have stood behind his back.
- Shadows of ships nobody sees are gone; every shadow now has an owner in the picture.
- The folding screens on the plain are gone, two rocks stand there instead. The walkers are muted a little so that he stays the strongest colour.
- The castle is four strips on four ridges; the first fold runs through its foot and pushes the tall tower up.

## Weak spots
- The paper still passes through itself in places from 11 s on, as before (`seen.py`).
- The first fold is exact across the sheet, but its running front stretches the paper a little for a tenth of a second.
- Walkers are in the 3D frames: some pass right behind or in front of him (12.5, 14.0 to 14.7) and touch his outline; from 15.0 the cap covers some of them.
- Nobody in the valley reacts to the folding; that would need new 3D frames.
- 7.75 to 10.3: he is still small against a busy land; the clear air behind him helps but does not solve it. His shadow there falls in pieces, because it only lies on the facets the sun reaches, and it also lies over sheep and people.
- 15.0: the 3D castle changes to the drawn one on the cap in one frame, under the last flash of the line. The cap is brighter than the land it comes from, and brings a tree that did not stand there.
- From 11 to 16 s the 3D picture is enlarged by up to a fifth, so it is a little softer there than the figures.
MOVED: 6.5 -> 6.25, he crouches and kneels (the touch stays at 6.75)
MOVED: 15.75 -> 15.0, the last scrap tears loose
MOVED: 17.7 -> 17.5, he is out of the picture
NEW: 14.5 the Compass goes into the crest; 14.6 to 14.95 the gold line round him; 15.9 to 17.2 the Marotte on top of the ball

## 06:27, the cut of the crown repaired (14.2 to 17.1 s; no event moved)
- The cap is now cut out of frame 359 itself (`lid.py`): the same folded castle, the same man in yellow and man in green, the same folds, along a plane through the folded paper. The gold line lies on that cut, the Compass stays in sight down to the paper, and the woman in orange stays behind on the ball. His folds spring out below the cap from 15.25 on. The drawn island `last_scrap.png` is no longer used here (only its underside, `lid_under.png`): scene 16 still shows the unfolded one.
- Under the cap is a real hole: frames 360 to 412 were made again without the cap (`inkcut.py`, into `out/frames3d/s15_ink2`; the old ones are untouched in `s15_ink`), one sees into the pleats, and the hole closes from 16.3 to 17.1. The big Marotte stands behind its rim.
- The page comes closer for the cut (1.6 times, from 13.8 to 15.7 s), so the 3D picture is softer than he is there. Open: the straight gold drop from the point of the Compass to the cut does not follow the folds. Old state: `out/versions/s15_peak/`.

## 10:20, the wish before the fold, and the Fool set free from the folds (old state: `out/versions/s15_heart/`)
- `wish.py`, 4.25 to 5.875 s: his face large over the little valley. First fond (own eyes `assets/cut/s15/eyes_fond.png`, made by `softeyes.py` out of the shared `left` and `half` eyes; shared brows and mouth), his open hand goes out to the small people and does not touch them; he blinks; the ring eyes come back; the hand goes and the Compass comes up, its two points round the valley. The picture behind him is shot B nearer (1.5 times), the people in it are drawn again sharp in their exact places. The jump for joy (4.4 to 5.0) and the foot over the edge (5.4 to 5.9) made room for it. Kneeling, touch and fold stay at their times; he keeps the ring eyes until the land cracks.
- 7.75 to 11.9 s (`calm`, `calm_k` in `scene.py`): the pale haze is gone; the folds behind him lie in quiet shade (only the paper, never the sky); a dark paper edge all round him and a close shadow; he is a little lighter.
- `fewer1.py` (frames 186 to 235) and `fewer.py` (236 to 405), both run by `fewerall.py`, CPU, into `out/frames3d/s15_few`, which `scene.py` looks at first: the astronomer in red (ridge 15) and the lady in orange (ridge 17) are gone from the whole folding shot. What they covered is painted again facet by facet, in the colours of the painting of the land and the light of that facet; sky, castle and trees behind them likewise. `s15_ink` and `s15_ink2` are untouched. The two are still there in the shots before the cut at 7.75.
- Open: from about 10.5 s on, some mended patches of paper are a little rough when one stops the picture, and the shadows of the two are still there (before that they are gone).
MOVED: 5.0 -> 5.875, the cut to the closer shot
MOVED: 5.9 -> 5.25, the tune breaks off (now on the ring eyes)
MOVED: 3.9 -> 4.25, HOME, the tune of the valley (now on his face)
GONE: 4.4 to 5.0 the jump for joy (its bells); 5.4 to 5.9 the foot over the edge
NEW: 4.25 cut to his face; 5.25 the ring eyes; 5.5 the Compass comes up

---
# Temporary sound, round 1 (24 December, for version 5, the 25.0 s final of 21:01)
audio/cues/s15.json, 55 lines: 52 sounds, 1 mute, 2 holds; 23 named hits. The table before: out/versions/cues_before/s15.json. Measured and compared with the picture, not heard by anybody.
**What plays.** Place: one wide cold wind from the first second to 24.95, under the last wind and the cold D of s14 (gone at 1.6 and 1.85). A stone and one tired bell 1.75; the Compass is set down 3.5; one scratch, the arc, 3.625 to 4.25; a riffle of card, eight rings a second, from 4.375; castle and house 5.375, 5.5, 5.625. HOME from 5.0: the lute of s21 and its tune, G A B A, a note every 0.97 s, with a lark. The last G would fall on 8.875: there the hole tears open instead and the music is cut, echo too. The arms go up 6.375; he laughs 7.25. The hole hums (the draught of s11, s13, s14, s17) from 9.0. The people start back 9.25, his hand to his mouth 9.375, he takes hold 11.375, lifts 11.625 to 11.875, over, ONE FLAT CLAP 12.583; the hum is cut off with it. Air and one breath. It tears again 14.125 (the same small tear, shorter), hum again; one crack of card by itself 14.75; two more 15.0, 15.125; all at once 15.25, he is thrown up; the great folding 15.875 to 18.4, faster and faster, on a low G that grows and stops at 18.45. A slow tear round the cap, the crack 19.125, crumbs. Night wind. Her bell 20.625. He reaches 21.375. Wind alone for two seconds. Four dry clicks 23.5, 23.625, 23.75, 23.875. The last half second is about -57 dB: s16 begins in black.
**The silence.** 12.95 to 14.1: only air, about -38 dB.
**Where the finished picture differs from the list at the top, the sound follows the picture:** the flap lies down at 12.583 (list 12.625); he laughs at 7.25 and his hand is seen from 7.375 (list 7.125 for both); the first pose of the reach is 21.375, the arm is out at 21.5 (list 21.25).
**For a composer.** The loudest moment is the folding at 17.8 (-14.4 LUFS for 0.4 s), 4 dB under the tear of s09 (-10.3); keep it so. The small tears are `sfx_paper_rips`, not `syn:rip`: that sound belongs to s09 and s17. Do not let the tune reach its G here. Do not fill 21.8 to 23.4.
