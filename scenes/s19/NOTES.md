# s19 THE BOOK CLOSES (16 s)

Files: `margin.py` (Fool, Marotte, snail, pinhole and initial on their branch; also used by s18), `scene.py`, `props.py` (brush, paint, initial), `prep.py` and `wordless.py` (the pages of the book, their writing scraped off), `pagebake.py` (fallback page). 3D set, motion and grade are shared with s01: `scenes/s01/book3d.py`, `path.py` (`flat19`, `s19`), `book2d.py`.

0 to 6.375 s is 2D over one large 3D still taken straight from above (`assets/plates/s19/plate.npz`), so page and puppets stay sharp in the close-up and still lie in the candlelight. From 6.375 s on every frame is 3D (`out/frames3d/s19/00264.npz` to `00468.npz`) with the living page laid into it.
The 3D frames keep the clock of the first, 21 second version: frame number = (t + 4.625) x 24. Where only every second frame exists, the others are the mean of their neighbours. From 14.875 the last 3D frame stands still while smoke, ember and light go on.

## Sources on screen (names as in research/sources)
- Pages of the book: `d5_f5v_ape_rabbit_duel`, `d5_f26v_ape_axe`, `d5_f152r_hare_on_initial`, `d5_f98v_ape_on_horse_target`, `d5_f2v_beaked_nun_dragon_ape`, `d5_f146r_ape_school_crowd`, `d5_f22r_bishop_dragon_ape` (Bodleian, MS Douce 5, CC BY-NC 4.0); an Ormesby leaf (CC BY-NC 4.0); `throng_noble_80r` (CC0). In all of them the ink of the writing is replaced by the vellum round it. The Ormesby leaf with writing inside its picture frame was dropped.
- The initial O: `d5_f26v_ape_axe`, mirrored, its middle cleared for the small solid.
- Fool `assets/cut/fool/motley`, Marotte `assets/cut/fool/marotte`, snail `assets/cut/cast/snail`; the red paint is the red of the Marotte's stick; the brush handle is `table_wood_worn` (CC0).
- The snail on the desk is modelled, no scan. The set: see scenes/s01/NOTES.md.

## Link with s18
- The page is scene 18's own and alive: `scene.py` loads `scenes/s18/scene.py` and calls its `fullpage()` every frame, then draws `Margin` on top. If s18's page changes, render s19 again; no 3D is needed.
- If that file cannot be loaded, s19 falls back to a baked page (`assets/plates/s19/page_s18.png`). `S19BAKED=1` forces this.
- s18 draws `Margin` on the foot of its page. Do not move `by`, `HX`, `HY`, `IX`, `IY`, and do not change its look at t <= 0, without telling s18.

## Decisions
- At 1.0 to 1.4 s the page has the size and place it had in s01 at 6 s: the once bare border can be compared with the full one.
- The snail is still being painted when it leaves. The Fool's next dabs land on nothing. He looks at the brush.
- The light is squeezed out in three steps when the snail sits down, then the snail looks at us.
- One trace in the real world: where the empty shell lay in s01 a real snail sits now, and it has red dots on its shell. It pulls in its eyes when the book falls shut.
- The candle is shorter than in s01 and the red thread is half used.

## Sound cues
- 0 to 1 the page is alive: tiny scratches, a chirp, a far fiddle; the room comes in under it
- 0.375 a wet dab of the brush; 1.625 and 2.5 the same dab, no shell: a small swish
- 0.5 to 4.375 the snail: six slow slides, one about every 0.65 s
- 0 to 4.875 the pinhole: a very high thin tone; 4.5 to 4.875 squeezed out in three steps; then silence
- 6.375 the room opens: table, candle
- 7.375, 8.095, 8.735, 9.295 a leaf turns (about 1 s each)
- 10.525 to 12.3 the board lifts and closes, creaking, leaves settling
- 12.325 thud, air, dust (the snail flinches, the flame ducks)
- 12.825 and 13.275 the clasps click
- 14.2 the flame flutters; 14.495 it goes out, a breath; smoke until 15.7
- 15.2 one small bell, in the dark; black from 15.8
