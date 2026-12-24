# s19 THE BOOK CLOSES (16 s)

Files: `margin.py` (Fool, Marotte, snail, pinhole, initial on their branch, and the table in the dark; also used by s18), `scene.py`, `props.py` (brush, paint, initial), `prep.py` and `wordless.py` (the pages of the book, their writing scraped off), `desk.py` (the table round the page, made from the plate), `pagebake.py` (fallback page), `both.py` (finals of s01 and s19 in one place of the GPU line), `cputest.py` (small parts of the 3D set on the CPU), `look3d.py` (look at one 3D frame). 3D set, motion and grade are shared with s01: `scenes/s01/book3d.py`, `path.py` (`flat19`, `s19`, `snail19`, `clock`), `book2d.py`.

0 to 6.0 s is 2D over one large 3D still taken straight from above (`assets/plates/s19/plate.npz`), so page and puppets stay sharp in the close-up and still lie in the candlelight. From 6.0 s on every frame is 3D (`out/frames3d/s19/00264.npz` to `00468.npz`) with the living page laid into it.
The 3D frames keep the clock of the first, 21 second version. `path.clock(t)` says which one is seen when: two steps at a time while only the camera moves (6.0 to 6.4 and 8.9 to 9.5), one at a time while leaves and board are in the air; where the speed changes, broken numbers are the mix of two frames. Keep broken numbers out of the time a leaf flies: it would be seen twice. That won the second that the smoke needed. After 13.54 the last 3D frame stands still while smoke, ember and light go on.
The snail on the desk was rendered into the finished 3D frames 345 to 468 (only the part of the picture round it, on the CPU): `book3d.py s19 --patch --snail`. The frames before that change: `out/versions/s19_dir2/frames3d`.

## Sources on screen (names as in research/sources)
- Pages of the book: `d5_f5v_ape_rabbit_duel`, `d5_f26v_ape_axe`, `d5_f152r_hare_on_initial`, `d5_f98v_ape_on_horse_target`, `d5_f2v_beaked_nun_dragon_ape`, `d5_f146r_ape_school_crowd`, `d5_f22r_bishop_dragon_ape` (Bodleian, MS Douce 5, CC BY-NC 4.0); an Ormesby leaf (CC BY-NC 4.0); `throng_noble_80r` (CC0). In all of them the ink of the writing is replaced by the vellum round it. The Ormesby leaf with writing inside its picture frame was dropped.
- The initial O: `d5_f26v_ape_axe`, mirrored, its middle cleared for the small solid.
- Fool `assets/cut/fool/motley`, Marotte `assets/cut/fool/marotte`, snail `assets/cut/cast/snail`; the red paint is the red of the Marotte's stick; the brush handle is `table_wood_worn` (CC0).
- The snail on the desk is modelled, no scan. The set: see scenes/s01/NOTES.md.

## Link with s18
- The page is scene 18's own and alive: `scene.py` loads `scenes/s18/scene.py` and calls its `fullpage()` every frame, then draws `Margin` on top. If s18's page changes, render s19 again; no 3D is needed.
- If that file cannot be loaded, s19 falls back to a baked page (`assets/plates/s19/page_s18.png`). `S19BAKED=1` forces this.
- s18 draws `Margin` on the foot of its page. Do not move `by`, `HX`, `HY`, `IX`, `IY`, and do not change its look at t <= 0, without telling s18.
- NEW: the facing page and the clasps lie in the dark from the first frame. s18 should draw the same table in its last wide shot: one line, `S.mg.desk()`, see `out/handover/s19_desk_NOTE.txt`. Until then the two dark strips beside the page differ across the cut (the page itself is the same).

## Decisions
- At 1.0 to 1.4 s the page has the size and place it had in s01 at 6 s: the once bare border can be compared with the full one.
- The snail is still being painted when it leaves. The Fool's next dabs land on nothing. He looks at the brush.
- The light is squeezed out in three steps when the snail sits down, then the snail looks at us.
- The Fool throws up his arm, lets it sink, and looks at US, content, from 4.625 s until the leaf covers him (6.5 s). The camera goes over to him for it; he is over a third of the picture high until 5.5 s (7 poses).
- One trace in the real world: a real snail with red dots on its shell. The thud drives its horns in; after the second click they come out one by one, it makes a small step, lifts its head and turns the horns to the candle, and then the candle goes out. A weak light that only the snail and the wood under it receive stands for candlelight coming round the book.
- The candle is shorter than in s01 and the red thread is half used.

## Sound cues
- 0 to 1 the page is alive: tiny scratches, a chirp, a far fiddle; the room comes in under it
- 0.375 a wet dab of the brush; 1.375 and 2.0 the same dab, no shell: a small swish
- 0.5 to 3.375 the snail: five slow slides, one about every 0.58 s
- 0 to 3.875 the pinhole: a very high thin tone; 3.5 to 3.875 squeezed out in three steps; then silence
- 4.0 the Fool throws up his arm (tassels), 4.375 it sinks; 4.625 he looks at us; 5.625 he blinks
- 6.0 the room opens: table, candle
- 6.54, 7.25, 7.88, 8.46 a leaf turns (about 1 s each)
- 9.33 to 11.0 the board lifts and closes, creaking, leaves settling
- 11.0 thud, air, dust (the snail pulls in its horns, the flame ducks)
- 11.5 and 11.96 the clasps click
- 12.0 one horn of the snail, 12.12 the other; 12.2 to 12.6 a small step (one soft wet slide); 12.55 it looks at the candle. Nothing else moves
- 12.88 the flame flutters; 13.167 it goes out, a breath; ember and smoke until 15.1
- 15.2 one small bell, in the dark; black from 15.2


## Join with s18
Same page, same camera, same light. From its first frame s19 lets the clock of the shaders run on from the end of s18 (`S.T`), so the rays of the pinhole and the glints of the gold do not jump.
The first and last frames as pictures: `out/handover/s19_first.png`, `out/handover/s19_last.png`.

## Weak spots
- The leaves have no motion blur; at 9.5 to 9.7 two or three frames of the rising board are a mix of two frames and look slightly double when stopped.
- The camera leaves the Fool quickly (4.95 to 6.0).
- s18 was changed once more at 00:25 on Dec 24, after its last film (00:11). s19 was rendered at 00:26 with that newer page. If s18 changes again, or takes over `S.mg.desk()`, compare the join and render s19 once more (`touch logs/ready_s19; python scenes/s19/both.py`).

## PAUSE, 00:45 (round 2 half way)
- Done: the version before is in `out/versions/s19_r1` (s01 too). New desk, light, last camera move, snail and thread are written in `scenes/s01/book3d.py`, `path.py`, `book2d.py`; looked at once as a small CPU picture. `scene.py` still runs, but `out/scenes/s19.mp4` is the old one.
- Half done: 3D frames 384 to 468 must be rendered new into `out/frames3d/s19_r2` and 345 to 383 patched there (`--patch --snail`); `scenes/s19/restage.py` waits in the GPU line and reads `logs/s19_restage.txt`, which is not written yet.
- Next: one more small look, write that file, put `s19_r2` before `s19` in `scene.py`, the smaller faults of the page (star, Fool's hand, marks), then the final. To go back: copy `out/versions/s19_r1/s01/*.py` to `scenes/s01/`.
