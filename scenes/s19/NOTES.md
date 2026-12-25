# s19 The book closes, Version 2, round 2 of repairs (16.0 s, final of 24 December, 21:09)

What the scene must say: the last hole is shut, by a snail that sits down on it; it is only a book. But look at its margins; and the snail got out. The Fool is content, one face: calm. DIRECTOR.md, last section (19:42), was the brief for this round.

## What happens when (seconds of the scene; names are those of `margin.py`, `pull19.py`, `scene.py`)
| s | camera | what |
|---|---|---|
| 0-0.17 | the whole page = last frame of s18 | |
| 0.17-1.2 | ONE way in to the foot of the page (`FOOT`) | the Fool lets the brush sink into his lap (0.125 to 0.75) and from then on only watches; at the end of the seam the last light, small and round as in s18 (`PR`, never larger), now with rays |
| 1.2-4.875 | stands still | 1.0 (`GO`) the snail sets off; 1.75 (`LOOK`) stops before the light and looks at it; 2.25 (`ONTO`) crawls on; 2.625 (`LIFT`) lifts its front, the light lies free under it; 3.0 (`PRESS`) lowers its foot on it; 3.125 to 3.625 the light gets smaller under the foot, step by step; 3.75 (`DARK`) out. 3.5 to 4.125 eyes shut, content |
| | | 4.125 to 4.375 it turns round (three poses), 4.5 (`TURN`) looks to the left: the seam is shut, a red stitch where the light was; 4.75 (`CRAWL`) it goes |
| 4.875-5.5 | a little down with the snail (`EDGE`), same size | 5.1 its head is over the edge: paper becomes flesh; 5.875 (`REST`) it stands level on the wood, golden, wet, with a shadow that lies on the table; 6.0 it looks at us |
| 6.25-10 | the ONE movement back (`BACK`), quickest at 6.9, then slower and slower; from 7.5 (`TN`) new 3D frames | 6.5 (`W0`) the snail goes on, to the left round the corner of the book, always in the picture; 9.25 it turns to the right; 10.0 (`W1`) it stands where the modelled snail stands, same size, same direction; 10.0 to 10.17 the modelled one takes over |
| | | 7.7 the first leaf rises; 8.3-9.0 ape and green beast lie open; 8.95 three leaves together; 9.6-10.9 the school of apes, the candle finds it |
| 10.04-16 | the time of round 1, unchanged | board lifts, 11.5 thud, the snail ducks; 12.83 it is up again; 13.04 its nose at the book, 13.25-13.67 eyes shut; 14.08 it draws breath; 14.58 it blows; 15.0-15.2 the candle is out; 15.29 the snail lies down; 15.5-15.9 black |

## Sound (seconds of the scene). NEW until 10.04, unchanged after it
- 0.125 to 0.75 cloth: he lowers the brush
- 1.0 to 1.75 the snail: two slow wet slides (1.0, 1.375); 2.25 to 2.625 a third; 2.625 a small wet sound, it lifts its front
- 0 to 3.125 the last light: the thin high tone of the TEAR, nearer with the camera until 1.2; 3.0 the foot comes down on it (soft, wet); 3.125 to 3.75 it gets thinner in five steps and is gone at 3.75. No hiss, no fuse
- 3.75 to 4.125 silence
- 4.125 to 4.5 the snail turns (small, wet)
- 4.75, 5.25 slides, down the page; 5.1 its head is over the edge, the sound becomes real: wood; 5.875 it stands
- 5.875 to 6.25 rest. 6.3 the room opens: table, candle
- 6.5 to 10.0 it creeps on, half a second a slide, further and further away; 9.25 it turns
- 7.7 to 8.5 a leaf turns, slow; 8.95 to 9.8 three leaves together, a rush
- 10.04 to 11.5 the board lifts and closes, creaking, leaves settling
- 11.5 thud, a small second knock at 11.71, air, dust
- 11.92 and 12.29 the clasps click
- 12.17 one horn of the snail, 12.25 the other; 12.38 to 12.67 a small step; 12.83 it is up
- 13.04 its nose at the book, 13.25 to 13.67 eyes shut: the quietest and tenderest moment
- 14.08 it draws breath, holds it 14.3 to 14.5; 14.58 it blows (until 15.0); 15.08 the candle goes out; ember and smoke until 15.9
- 15.7 one small bell, in the dark; it rings on into the black after the film

## Round 2: what was changed and why
1. **The light goes out, seen.** It keeps the size and place it has at the end of s18 (it no longer grows into a slit). The snail stops, lifts itself, lowers its foot; the light shrinks downwards under the foot (`hole`, `pin`, `rays`, `lk`), a little of it shines through its flesh (`glow`). The shell never comes over the place. The painted scar beside the seam is gone: what one sees afterwards is the last red stitch of s18's own page.
2. **One snail.** The painted snail walks round on the table (`WAYB`, `walk`) in every frame until it stands exactly on the place of the modelled one; it grows and takes its pose on the way (`_snail`, `e`), then 4 frames of cross-fade. Its shadow lies on the table (`GR` in the shader `CROSS`).
3. **One pull-back.** `pull19.py` holds one curve for the whole movement; 3D frames 7.5 to 16 are new (`out/frames3d/s19_p`, number = 1000 + film frame; `pull3d.py` makes what is missing, three turns of 2 minutes; after 10.04 the 3D time stands on whole pictures, on twos while the snail rests, as in version 1). From 10.04 on the camera and all events are the old ones.
4. No painting, no farewell: he sits and watches.
5. The wet trail is gone everywhere (it read as dirt on the page and as torn film on the table). The wood under the snail is a 3D still four times finer (`assets/plates/s19/wood_close.npz`, mode `s19wood` in book3d19.py). The small solid in the initial stays, dimmer, and does not vanish.

## The page of s18
Its code is kept in `out/versions/s19_s18page4`. **When scene 18 has a new last final**, from the project folder: `scenes/s19/keep18.py`, then `render.py s19 --final`, then `scenes/s19/join.py` (prints the difference at the cut, writes `out/handover/s19_first.png`, `s19_last.png`). No 3D frame has to be made. `t<=0` in margin.py is what s18 shows on its last frames and was not changed.

## Known
- Leaves and board move by themselves; no hand is seen (since version 1).
- Between 6.5 and 9 s the painted snail is a flat side view on a table seen from above; it stands right only when the camera has come down (9.5). Its size against the inkpot is right from 9.6 on.
- 10.0 to 10.17: for four frames painted and modelled snail lie over each other; looked at frame by frame one sees doubled horns, in motion a glint.
- 9.25: its turn on the table is three poses, one of them seen from the front and very narrow.
- The clasps click (11.92, 12.29) at the dark right edge while the snail comes up at the left; hardly anybody will see them, the sound tells it.
- The breath is thin bright threads and the candle is as in round 1: not touched, by order.
- s18's page: a small gap between the end of the red thread and the green vine right of it.
- **The join (21:10).** The first frame is the same picture as in the final before (largest difference 13 of 255). Against the s18 final of 20:38 the mean difference is 3.56 of 255 (one pose earlier inside s18: 2.37): the Fool's arm and foot are about one pose apart and some leaves shine a little differently, because s18 has been worked on since its page was kept (13:40). Scene 18 was still being changed at 20:51. When it has its last final, do the three steps above.
- From 11.5 on the only difference to round 1 is the missing wet trail (compared picture by picture at 12.5, 13.3, 14.8).
- To go back: `out/versions/s19_c1r2` (code and video of 15:52).

---
(Below: the notes of round 1, then of version 1. Their times are old.)

# s19 The book closes, Version 2, round 1 of repairs (16.0 s, 24 December)

What the scene must say: the last hole is shut by a snail; it is only a book. But look at its margins; and the snail got out. The Fool is content, one face: calm.

## What happens when (seconds of the scene; names are those of `margin.py` and `scene.py`)
| s | camera | what |
|---|---|---|
| 0-0.08 | the whole page = last frame of s18 | the Fool paints the shell of the snail |
| 0.08-1.15 | ONE way in to the foot of the page (`FOOT`) | 0.125 the brush lies on the shell; 0.875 (`GO`) the snail sets off; the small light at the end of the seam is seen to be a HOLE, torn like the great tear (`Margin.hole`: radius 24 -> 57 page units) |
| 1.15-4.0 | stands still: child, Fool, snail, hole | 1.0-1.5 the Fool lays the brush in his lap; 1.75-2.1 (`LOOK`) the snail stops before the hole and bends down to it; 2.5 (`SIT`) it sits on it; its shell and foot cover the light completely by 2.5; the steps 2.625 to 3.0 (`DARK`) are hardly seen; eyes shut, content, until 3.375 (`OFF`) |
| | | 3.5 it turns round, 3.625 (`TURN`) looks back at the Fool; 3.75-4.25 he lifts the brush: good-bye |
| 4.0-5.125 | a little down with the snail (`EDGE`) | 4.125 (`CRAWL`) it crawls down the page (where it sat the seam is shut: a welt with a hair line), 4.6 its head is over the edge: paper becomes flesh; 5.25 (`REST`) it stands whole, golden and wet, on the table, 5.375 it looks at us |
| 5.875-10 | the ONE movement back (`BACK`); 3D frames from 7.0 (`TN`) | 6.125 (`ON`) the snail goes on, to the left, along the lower edge of the picture, and leaves a shining trail; the last of its shell leaves the picture at about 8.75 |
| | | 7.54 the first leaf rises; 8.2-8.9 the green beast, the ape and the bishop lie open, nearly still; then two quick leaves; 9.6-10.3 the school of apes, the candle finds it (`pool`) |
| 10.04-16 | the 3D frames of version 1 in a new time (`_nv`) | 11.5 thud, the snail ducks; 12.83 it is up again; 13.04 its nose at the book, 13.25-13.67 eyes shut; 14.08 it draws breath and holds it; 14.58 it blows (one sees the breath), the flame lies down; 15.0-15.2 out; 15.29 the snail lies down, still seen; 15.5-15.9 black |

## Sound (seconds of the scene). ALL TIMES ARE NEW
- 0.125 a wet dab of the brush, it stays on the shell
- 0.875 to 1.75 the snail: two slow wet slides (0.875, 1.375); 2.125 to 2.5 a third
- 0 to 2.5 the last light: the thin high tone of the TEAR, nearer with the camera until 1.15; 2.25 muffled by the snail; 2.5 covered, gone to the eye; fade to silence by 3.0. No hiss
- 1.0 to 1.5 cloth: he lowers his arm; 3.0 to 3.4 silence
- 3.5 the snail turns (small, wet); 3.75 to 4.25 he lifts the brush (cloth, tassels)
- 4.125, 4.625, 5.125 slides, down the page; 4.6 its head is over the edge, the sound becomes real: wood; 5.25 it stands
- 5.4 to 5.875 rest. 5.9 the room opens: table, candle
- 6.125 to 8.75 it creeps on, half a second a slide, to the lower left and away
- 7.54, 8.21 (slow, the leaf only lifts its corner; it flies at 8.9), 9.12, 9.38 a leaf turns
- 10.04 to 11.5 the board lifts and closes, creaking, leaves settling
- 11.5 thud, a small second knock at 11.71, air, dust
- 11.92 and 12.29 the clasps click
- 12.17 one horn of the snail, 12.25 the other; 12.38 to 12.67 a small step; 12.83 it is up
- 13.04 its nose at the book, 13.25 to 13.67 eyes shut: the quietest and tenderest moment
- 14.08 it draws breath, holds it 14.3 to 14.5; 14.58 it blows (until 15.0); 15.08 the candle goes out; ember and smoke until 15.9
- 15.7 one small bell, in the dark; it rings on into the black after the film

## The three changes
1. **The page** is the page of s18 version 2. Its code is kept in `out/versions/s19_s18page4` (with what it borrows from scenes 17, 2, 12, 13, so that nobody's later work can move the join). It is the code of the s18 final of 13:40. **When scene 18 has its last final**, from the project folder:

       .venv/Scripts/python.exe scenes/s19/keep18.py
       .venv/Scripts/python.exe render.py s19 --final
       .venv/Scripts/python.exe scenes/s19/join.py

   (keep the code; render; print the difference at the cut and write `out/handover/s19_first.png`, `s19_last.png`). No 3D frame has to be made. If the kept page cannot be loaded the render stops and says so (before, it silently took an old picture).
2. **The last light** is the tear itself, small: 36 drawings (8 a second) made with `kit/tear.py` by `pinbake.py` -> `assets/cut/s19/pin00..35.png` (`pinf..`: the flames alone, for the glow after the candlelight). `Margin.pin()` and `glow()` draw it. Gold rays, yellow spark and smoke are gone (`puff.py`, `ray*.png` are not used any more).
3. **One movement back**: `view(t)` in scene.py. The old way out at 0-1.0 s is gone. From 5.875 s the scale falls with a speed that joins the speed of the 3D camera at 7.0, so there is no stop between page and table.

## Acting
- The Fool: `calm`, one blink at 2.25, one at 4.875; three gestures: paints / brush in his lap / brush lifted (`PAINT`, kit/acting.py beats). While he lowers the brush the snail is already crawling; the farewell he has for himself.
- Snail: calm; bends down to the light; eyes shut while it sits; looks back at him; looks at us on the table. Marotte happy, child smiles, hare stands.
- `t<=0` in margin.py is what s18 shows on its last frames: meant to be unchanged. See Known for the measured cut.

## Round 1: what was changed and why
- The light is large enough to be seen as a hole with torn lips; nothing swells when the snail sits down (`glow`). The solid in the initial above stops and goes out by 1.0 s.
- The snail turns to the left, away from the green devil, and leaves the page in the middle of the picture. `CROSS` no longer bends the picture (that was the smear at the lower edge): the snail stands flat on the wood, grows by a third, all of it is flesh once it is out (`Margin.lip`).
- It stays in the picture while the camera goes back (`cross3`: the painted snail on the 3D table), and its trail (`Margin.wet`, `table`, `table3`; `slime.py` with `GLOW` in the 3D frames) leads to the real one. It goes left; the real one sits lower left.
- The 3D frames are the old ones. `_nv` says which one is seen when; broken numbers are the frame before, moved on with the camera (`Moved`), so that a page can lie open while the camera goes on.
- The breath is drawn (`breath`), the inhale and the blowing are held; after the candle the snail stays visible until it has lain down.

## Known
- The cut from s18, measured with join.py against the s18 final of 16:07: mean difference 3.57 of 255; two neighbouring poses inside s18 differ by 2.17. Looked at side by side: the same page, the figures are in another pose. The kept code of s18 is still that of 13:41.
- 6.0 to 7.0 the beam knocks the cap off the man in red in the painted valley (scene 2's own gag, it was there in version 1 too). It happens during the movement back.
- In the page of s18 there is a gap of about 20 units between the end of the red thread and the green vine (page 470 to 490, 1010); one sees it in our close view.
- The leaves turn and the board closes by themselves: no hand, no wind.
- The painted snail (7.0 to 8.75) and the 3D snail (from 9.4) are two pictures; the second is about a third larger. Between them the picture has no snail for about 0.6 s.
- The clasps click at the dark right edge while the snail comes up at the left.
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

---
# Temporary sound, round 1 (24 December, for the 16.0 s final of 21:19)
audio/cues/s19.json, 43 lines: 42 sounds, 1 hold; 20 named hits. The table before: out/versions/cues_before/s19.json. Measured and compared with the picture, not heard by anybody.
**What plays.** No melody: the tune ended in s18, and the first second belongs to its last D (bowl and two lute strings of s18, gone 1.35). Out of that D grows the last pinhole: the hum of the tear, thin and high, also a D (1176 Hz), near at 1.2. The snail, small and dry on the page: 1.0, 1.4, 2.25; it lifts its front 2.66; THE FOOT ON THE LIGHT 3.0; the tone gets thinner in five steps from 3.125 and is gone at 3.76. It turns 4.125, goes 4.75. From 5.05 the sound is real: the same slide with a room round it (5.22), the creak of the table of s01 (5.55), the candle of s01, very soft; 6.3 the room opens; slides 6.5, 7.0, 8.5, further and further away. One leaf 7.72 to 8.2; three leaves 8.95 to 9.6. The board 10.04, leather, air, the last leaves; THUD 11.5, small knock 11.71; clasps 11.92, 12.29; horns 12.17; a step 12.4; the nose at the book 13.04; then only the candle. Breath 14.08, it blows 14.58, the candle is out and its crackle stops 15.08, the wick, ONE SMALL BELL 15.7, which rings through the black.
**The silence.** 3.79 to 4.11: only a floor of air, about -57 dB; protected with a hold. Do not fill it.
**Where the finished picture differs from the list at the top, the sound follows the picture:** the first leaf is seen to move only from 7.92 (list 7.7; until then there is only soft air), stands on edge at 8.04 and is flat at 8.2; the three leaves stand up at 9.19, 9.27 and 9.44 and are flat at 9.58 (list 8.95 to 9.8).
**Left out on purpose:** the cloth of the brush (0.125; the D is still ringing), the snail's turn at 9.25 (under the leaves), the ducking flame, all creatures, cats and the far fiddle of the old table.
**For a composer.** Loudest: the thud, -16.9 LUFS for 0.4 s, 3 dB under the last bars of s18; then the bell (-19.8). The scene alone is -24.7 LUFS. The bell is the recipe of the whole film, not changed, only in a larger space (hall instead of room) so that it lasts into the black. The snail, the foot and the breath are made by a machine and are the weakest sounds. In the recording `sfx_large_wood_set_down` the heavy knock is at 7.34, not at 7.11 (there the wood only touches): here it lies on 11.5.
