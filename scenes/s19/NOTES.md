# s19 The book closes, Version 2 (16.0 s, 24 December, after the first critique)

What the scene must say: the last light is put out by a snail; it is only a book. But look at its margins. The Fool is content, one face: calm.

## What happens when (seconds of the scene; names are those of `margin.py` and `scene.py`)
| s | camera | what |
|---|---|---|
| 0-0.1 | the whole page = last frame of s18 | the Fool paints the snail; 0.125 the brush touches the shell |
| 0.1-1.7 | ONE way in, straight to the foot of the page | 0.375 (`GO`) the snail sets off, four slides; 0.5-0.75 he takes the brush back and holds it up, and stays like that |
| 1.7-5.125 | stands still: hare, Marotte, child, Fool, snail, light, a strip of the table | 1.6 the snail's head is over the light, 2.125 it is covered and its violet glow presses out under the foot; 2.375 (`SIT`) it sits, closes its eyes; the glow goes out in steps 2.5, 2.625, 2.75; 2.875 (`DARK`) out |
| | | 3.0-3.25 (`REST`) the Fool lays the brush in his lap and sits still to the end |
| | | 3.5 (`OFF`) the snail opens its eyes, turns, crawls to the foot of the page; 4.25 head over the edge; 4.5 it stops and looks at us; 4.875 its weight takes it; 5.375 it is off the page, on the wood |
| 5.125-9.4 | the ONE movement back (`BACK`), without a stop from the flat page (to `TN` = 6.625) into the 3D frames | 6.625 the table, the open book; 7.17 the first leaf rises, 7.88, 8.5, 9.0 the others |
| 9.63-16 | as in version 1, frame for frame, 10 frames later (`SH`) | the board closes, thud 11.42; the living snail; it blows out the candle 14.58; dark; black from 15.96 |

## Sound (seconds of the scene). Everything from the leaf on is the old time + 0.417
- 0.125 a wet dab of the brush (only one now)
- 0.375, 0.875, 1.375, 1.875 the snail: four slow wet slides, half a second each
- 0 to 2.375 the last light: the thin high tone of the TEAR, very small; muffled from 2.0; 2.5, 2.625, 2.75 fainter, 2.875 silence. No hiss, no smoke
- 2.875 to 3.5 silence (3.0 cloth: he lowers his arm)
- 3.5 to 4.5 the snail sets off again, a slide every half second; 4.25 its head is over the edge; 4.5 to 4.75 it stops; 4.875 to 5.375 it slips over the edge onto the wood (small, wet)
- 5.3 the room opens: table, candle
- 7.17, 7.88, 8.5, 9.0 a leaf turns (the last two hurry)
- 9.63 to 11.42 the board lifts and closes, creaking, leaves settling
- 11.42 thud, a small second knock at 11.62, air, dust
- 11.92 and 12.38 the clasps click
- 12.22 one horn of the snail, 12.34 the other; 12.52 to 12.82 a small step; 12.84 it looks at the candle, until 13.08; then a second of nothing but the flame
- 14.21 the snail draws breath; 14.46 it blows; 14.58 the candle goes out; ember and smoke until 16.0
- 15.82 one small bell, in the dark; it rings on into the black after the film

## The three changes
1. **The page** is the page of s18 version 2. Its code is kept in `out/versions/s19_s18page4` (with what it borrows from scenes 17, 2, 12, 13, so that nobody's later work can move the join). It is the code of the s18 final of 13:40. **When scene 18 has its last final**, from the project folder:

       .venv/Scripts/python.exe scenes/s19/keep18.py
       .venv/Scripts/python.exe render.py s19 --final
       .venv/Scripts/python.exe scenes/s19/join.py

   (keep the code; render; print the difference at the cut and write `out/handover/s19_first.png`, `s19_last.png`). No 3D frame has to be made. If the kept page cannot be loaded the render stops and says so (before, it silently took an old picture).
2. **The last light** is the tear itself, small: 36 drawings (8 a second) made with `kit/tear.py` by `pinbake.py` -> `assets/cut/s19/pin00..35.png` (`pinf..`: the flames alone, for the glow after the candlelight). `Margin.pin()` and `glow()` draw it. Gold rays, yellow spark and smoke are gone (`puff.py`, `ray*.png` are not used any more).
3. **One movement back**: `view(t)` in scene.py. The old way out at 0-1.0 s is gone. From 5.125 s the scale falls with a speed that joins the speed of the 3D camera at 6.625, so there is no stop between page and table.

## Acting
- The Fool: `calm` from the second pose on, two blinks (1.75, 4.25); three pictures: paints / brush held up / brush in his lap (`PAINT`, kit/acting.py beats). The greeting to the hare, the surprise, the laugh, the look at us are out: they happened behind the snail's back.
- Snail: calm; eyes closed while it sits; looks at us on the edge. Marotte happy. The child smiles (`child()` in scene.py instead of `CH.home`). The hare stands and looks out of the page.
- `t<=0` in margin.py (what s18 shows) is as before, but for the light.

## Known
- Until s18 is rendered again its last frames still show the yellow spark, so the light changes from yellow to violet at the cut.
- In the page of s18 there is a gap of about 20 units between the end of the red thread and the green vine (page 470 to 490, 1010); one sees it in our close view.
- The violet gem in the initial is near the last light and has the same colours; it is dimmed from .2 to 1.5 s.
- `assets/plates/s19/page_s18.png` (the texture under the 3D page, only seen if the live page is off) is still the old page.
- To go back: `out/versions/s19_c1r1`.

---
(Below: the notes of version 1. Its times are the old ones.)

# s19 THE BOOK CLOSES (16 s)

Files: `margin.py` (Fool, Marotte, snail, pinhole, initial on their branch, and the table in the dark; also used by s18), `scene.py`, `props.py` (brush, paint, initial), `prep.py` and `wordless.py` (the pages of the book, their writing scraped off), `desk.py` (the table round the page, made from the plate), `pagebake.py` (fallback page), `both.py` (finals of s01 and s19 in one place of the GPU line), `cputest.py` (small parts of the 3D set on the CPU), `look3d.py` (look at one 3D frame). 3D set, motion and grade are shared with s01: `scenes/s01/book3d.py`, `path.py` (`flat19`, `s19`, `snail19`, `clock`), `book2d.py`.

0 to 6.0 s is 2D over one large 3D still taken straight from above (`assets/plates/s19/plate.npz`), so page and puppets stay sharp in the close-up and still lie in the candlelight. From 6.2 s on every frame is 3D with the living page laid into it: `out/frames3d/s19_r2` first (round 2: the new desk, 325 to 468), then `out/frames3d/s19` (264 to 324; the older desk lies there too, unused).
The 3D frames keep the clock of the first, 21 second version. `path.clock(t)` says which one is seen when. Whole numbers only from the first leaf on: a mix of two frames shows a moving leaf or board twice (that was the see-through parchment at 9.5 s).

## The touch round (24 December, 09:32-09:45): the fuse joke ends in one shot
- The crossing below (cut off at 06:31) is finished: the last 29 3D frames (233 to 261) are made, `out/frames3d/s19_f` is complete, nothing of it was dropped.
- The smoke (`puff.py`, eleven drawings, three inked strands that wind round each other and roll in at the end) starts at 3.625, .25 s after the snail has covered the light (`PUFF` in margin.py); it stands clear of the shell from 3.75 on, beside the stitches, and is gone by 5.0. The camera now stands still from 3.6 to 4.0 and only then sinks to the foot of the page (4.0 to 4.55); snail and stitches stay in the picture until 5.75.
- The page of scene 18 comes from a kept copy of the code of its final of 05:55 (`out/versions/s19_s18page`, `s18dir()`), so that work on scene 18 cannot move the join. `S18LIVE=1` takes the page of `scenes/s18` as it is now: needed only if the LAST FRAME of scene 18 changes.
- The breath of the snail is as faint as before (.05; .115 was a bright blot on the lit wood for two frames); its trail does not flash any more at 8.54 (`slime.py`, film frame 205).
- First frame bit for bit the one of 05:58, last frame too, 384 frames.
- To go back: `out/versions/s19_r1` (code and video of 05:58).

## The crossing (24 December, 05:55-06:35): the snail leaves the page and we see it
- **On the page** (`margin.py`): when the light is out the snail turns (4.125), crawls down to the foot of the page while the Fool and the hare greet each other behind its back, puts head and horns over the edge onto the dark wood (4.9), stops on the edge and looks at us (5.4 to 5.6), then its own weight takes it (5.625 to 6.1). One camera holds hare, Fool and snail together (4.15 to 5.55); then the pull back as before.
- **Paper becomes flesh** (`Margin.cross`, shader `CROSS`): the same drawing, but past the lip it is round, wet and lit by the candle, without its paper rim, bends down with the edge, throws a shadow on the wood. Above the lip it is still the cut-out. The trail (`props2.py`, `TRAIL`) is only where it has been.
- **The living snail is the painted one** (`prep3.py`, `mk3d.py`, `book3d19.py`): shell, dots and skin are the painted ones laid over a shape made from the same drawing (whorls raised along the drawn spiral), white eyes with pupils that look: at the book, at us (13.0 to 13.5, with a blink at 13.2), at the flame. Its wet trail comes from the foot of the book, round to its tail (`slime.py` breaks up the even film of the 3D set).
- **The set**: scene 19 has its own copy now, `book3d19.py`, made by `mk3d.py` out of `scenes/s01/book3d.py` (scene 1 untouched): the end of the spine has a rolled leather edge, the backs of the gatherings and a sewn headband; leather and corner plates fold over the edges of the boards (no streaks); old plaster on the wall.
- **3D frames**: `out/frames3d/s19_f/`, 1000 + number of the film frame. 203 to 261: only the lower left part, laid over the older frames; 262 on: whole frames, faded in over the older ones until 298 (`Book.raw`). 304 to 336 on twos (the camera stands). `frames3d.py` renders what `logs/s19_jobs.txt` lists. `clock19.py`: film time to the clock of the set. Without the folder s19_f the scene falls back to the older frames.
- To go back: `out/versions/s19_r1` (video `s19.mp4`; the older `s19_r1` of the night is `s19_r1_night`).

## The last round (24 December, 05:03-05:40)
- Found at the start: nothing half done. The new last picture (round 2) was already in the video of 01:25; CRITIC.md speaks of the version before it.
- His real forearms: from the shared rig; the brush sits in the new hand (`handL`).
- The glance: when the light is out the hare beside him turns its head and sees him (4.125 to 5.125); he sees the hare (4.375), lifts the brush in greeting (4.5 to 4.875), then looks at us (5.0). Until 2.5 s the hare does what it does in scene 18.
- The painted snail goes on its way at 4.375, out of our sight; in the last view of the page its place is empty and a thin shining trail (`props2.py`) runs from the pinhole over the foot of the page and off its edge.
- The violet flare is out (`FLARE=0` in margin.py): small cut-paper gold rays with a warm glint, which go in when the snail sits down. Scene 18 draws the same rays as soon as it is rendered again; its final of 05:07 still has the violet beams in the last 2.5 s.
- The last picture: the candle burns 1 s longer after the snail has lifted its eyes (`clock`, `WAIT` in scene.py; the 3D frames 446 to 449 are held, the flame sways, the horns move, the flame stands in its eyes). A warm pool lies on the snail; after the candle is out the ember still finds it, and it is the last thing that goes dark.
- Nothing on leather, table and facing page burns out any more (a soft limit in `book19.py`, scene 19's own copy of `book2d.py`; scene 01 is untouched).
- The clasps glint as they click.
- The see-through board at 9.25 to 9.83 s: every second 3D frame (361 to 379, odd) was only the mean of its neighbours. Those ten are rendered now (`out/frames3d/s19_r2`; the old ones lie in `s19_ghost`).
- New closed hands (`kit.hands.fists`), put on once in margin.py; the fingers lie over the brush. Scene 18 must NOT call `fists` again on `S.mg.fool`: the size would shrink a second time.
- The page: `s18dir()` in scene.py. While scene 18's code is newer than its video, the page comes from `out/versions/s18_r1_0522` (the code of its final of 05:07), so that it is exactly that last frame. When s18 has a new final, simply render s19 again: it takes the new page by itself.
- Newest final: 05:45, page from the kept code of the s18 final of 05:07. To go back: `out/versions/s19_last0` (state of 01:25) and `s19_0533.mp4` in it.
- The very end: the ember goes first (15.2), the snail last (about 15.5).

## Round 2: the last picture staged again
- The snail (1.3 times larger) sits front left in the strip of candlelight between the shadow of the inkwell and the shadow of the book; the red thread runs along the front of the table, once round the snail, and ends in the needle. When the board falls shut the light comes free and lands on them.
- The glare on the leather is a light of its own (`cover_g`) and is turned down while the book shuts, so the tooling shows. Softer shadows and a warm light thrown back from the left (`bounce`) grow at the same time (`warm` in `path.s19`).
- After the second click the camera goes closer, to quill, snail, candle and book (`END`, `ENDEL`, `ENDD`).
- The candle has a cause to go out: the snail looks at it, draws breath, blows. The flame leans to it, then away. Then the snail draws in its horns.
- Made by `restage.py` (3D full frames, stills and final in one place of the GPU line) and `patchcpu.sh` (frames 325 to 383: only the part with the snail, on the CPU).
- To go back: `out/versions/s19_r1`.

## Sources on screen (names as in research/sources)
- Pages of the book: `d5_f5v_ape_rabbit_duel`, `d5_f26v_ape_axe`, `d5_f152r_hare_on_initial`, `d5_f98v_ape_on_horse_target`, `d5_f2v_beaked_nun_dragon_ape`, `d5_f146r_ape_school_crowd`, `d5_f22r_bishop_dragon_ape` (Bodleian, MS Douce 5, CC BY-NC 4.0); an Ormesby leaf (CC BY-NC 4.0); `throng_noble_80r` (CC0). In all of them the ink of the writing is replaced by the vellum round it. The Ormesby leaf with writing inside its picture frame was dropped.
- The initial O: `d5_f26v_ape_axe`, mirrored, its middle cleared for the small solid.
- Fool `assets/cut/fool/motley`, Marotte `assets/cut/fool/marotte`, snail `assets/cut/cast/snail`; the red paint is the red of the Marotte's stick; the brush handle is `table_wood_worn` (CC0).
- The snail on the desk is modelled, no scan. The set: see scenes/s01/NOTES.md.

## Link with s18
- The page is scene 18's own and alive: `scene.py` loads `scenes/s18/scene.py` and calls its `fullpage()` every frame, then draws `Margin` on top. If s18's page changes, render s19 again; no 3D is needed.
- (05:32) See `s18dir()`: live only when s18's video is newer than its code.
- If that file cannot be loaded, s19 falls back to a baked page (`assets/plates/s19/page_s18.png`). `S19BAKED=1` forces this.
- s18 draws `Margin` on the foot of its page. Do not move `by`, `HX`, `HY`, `IX`, `IY`, and do not change its look at t <= 0, without telling s18.
- NEW: the facing page and the clasps lie in the dark from the first frame. s18 should draw the same table in its last wide shot: one line, `S.mg.desk()`, see `out/handover/s19_desk_NOTE.txt`. Until then the two dark strips beside the page differ across the cut (the page itself is the same).

## Decisions
- At 1.0 to 1.4 s the page has the size and place it had in s01 at 6 s: the once bare border can be compared with the full one.
- The snail is still being painted when it leaves. The Fool's next dabs land on nothing. He looks at the brush.
- The light is squeezed out in three steps when the snail sits down, then the snail looks at us.
- The Fool greets the hare and looks at US, content, from 5.0 s until the leaf covers him (6.75 s). The camera is with him from 4.35 to 5.3 s.
- One trace in the real world: a real snail with red dots on its shell. The thud drives its horns in; then they come out one by one, it makes a small step, looks at the candle and blows it out.
- The small solid in the initial calms down (smaller, dimmer) from 0.9 to 2.4 s, so that it does not draw the eye from the snail and the Fool.
- The candle is shorter than in s01 and the red thread is half used.

## Sound cues
- 0 to 1 the page is alive: tiny scratches, a chirp, a far fiddle; the room comes in under it
- 0.375 a wet dab of the brush; 1.375 and 2.0 the same dab, no shell: a small swish
- 0.5 to 3.375 the snail: five slow slides, one about every 0.58 s
- 0 to 3.875 the pinhole: a very high thin tone; 3.5 to 3.875 squeezed out in three steps; then silence
- 3.625 a tiny hiss as the light goes out, the smoke rises from behind the shell until 4.9
- 4.125 the snail sets off again (slow wet slides, one every half second), 4.9 its head is over the edge of the page, 5.4 to 5.6 it stops, 5.625 to 6.1 it slides over the edge (a small wet slip, no fall)
- 4.125 the hare turns its head (a rustle of ears), 4.375 he sees it, 4.5 to 4.875 he lifts the brush in greeting (tassels), it sinks to 5.375; 5.0 he looks at us; 5.75 he blinks
- 6.2 the room opens: table, candle
- 6.75, 7.46, 8.08, 8.58 a leaf turns (the last two hurry)
- 9.21 to 11.0 the board lifts and closes, creaking, leaves settling
- 11.0 thud, a small second knock at 11.2, air, dust (the snail pulls in its horns, the flame ducks low)
- 11.5 and 11.96 the clasps click
- 11.8 one horn of the snail, 11.92 the other; 12.1 to 12.4 a small step (one soft wet slide); 12.42 it looks at the candle, until 12.67; then a second of nothing but the flame
- 13.79 the snail draws breath (tiny); 14.04 it blows; 14.17 the candle goes out; ember and smoke until 15.6
- 15.4 one small bell, in the dark; black from 15.65

## Join with s18
Same page, same camera, same light. From its first frame s19 lets the clock of the shaders run on from the end of s18 (`S.T`), so the rays of the pinhole and the glints of the gold do not jump.
The first and last frames as pictures: `out/handover/s19_first.png`, `out/handover/s19_last.png`.

## Weak spots
- The leaves have no motion blur.
- The square with the round window still looks like a decorated initial, and a few ink squiggles in the bottom margin like figures (both belong to the page of s18).
- The table wood repeats its saw marks. Changing it means rendering all 3D frames of s01 and s19 again.
- In s18's page, not mine to change: the ink squiggles in the bottom margin (some look like figures), the paper tag with characters on the red ogre at the left border, the skin round the laced tear, the initial O (part of the join, asked for in the script).
- If s18 changes again, compare the join and render s19 once more.
- At the cut the two dark strips beside the page still differ: s18 (05:07) shows bare planks, here lie the facing page and the clasps. One line in s18 mends it: `S.mg.desk()`, see `out/handover/s19_desk_NOTE.txt`.

MOVED: 4.0 -> 4.5, he lifts his arm (now a greeting to the hare)
MOVED: 4.375-4.75 -> 4.875-5.375, the arm sinks
MOVED: 4.625 -> 5.0, he looks at us; blink 5.625 -> 5.75
MOVED: 12.79 -> 13.79, the snail draws breath
MOVED: 13.04 -> 14.04, it blows
MOVED: 13.17 -> 14.17, the candle goes out; ember and smoke until 15.1 -> 15.6
MOVED: 15.2 -> 15.4, the bell; black from 15.35 -> 15.65
NEW: 4.125 the hare turns its head; 4.375 the painted snail leaves (not seen)
MOVED: 4.375 -> 4.125, the painted snail leaves (now seen); 4.9 head over the edge of the page; 5.625 to 6.1 it slides off
NEW: 3.625 the smoke of the last light starts (gone by 5.0); MOVED: 3.6 -> 4.0, the camera begins to leave; no other event of the film of 06:22 has moved

## The child and the scar (24 December, 10:12-10:17)
- The page is the new last frame of scene 18 (its final of 10:15): the wall child of scene 4 stands behind the Fool on the branch, its hand on his sleeve, and the red zigzag is now a scar of ten short bars. `PIN` in scene.py is `out/versions/s19_s18page3` (a copy of that code); the older page is still in `s19_s18page`.
- `live()` draws the child after the Fool: `S.X.CH.home(S,t)` (scenes/s18/child18.py). It watches the brush, 1.5 blinks, 2.5 is as surprised as he is, 3.5 frowns, 4.375 sees the hare with him, 5.0 looks at us with him, 5.75 blinks with him.
- No 3D frame had to be made again: the page is laid into them alive, so the child and the scar are in all of them until the leaf covers them (looked at 6.0, 6.5, 7.0, 7.1). The baked page `assets/plates/s19/page_s18.png` is new, too (the old one is in out/versions/s19_heart).
- From 8.33 s on the pictures checked are the ones of the final of 09:44; the last frame is the same bit for bit; 384 frames. The join was compared: it differs as little as before (only the pose that changes at the cut).
- To go back: out/versions/s19_heart (code, video, baked page).

MOVED: nothing
NEW (all silent or nearly): 2.5 the child is surprised with him; 5.0 it looks at us
