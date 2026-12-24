# s19 THE BOOK CLOSES (21 s)

Files: `margin.py` (Fool, Marotte, snail, pinhole and initial on their branch; also used by s18), `scene.py`, `pagebake.py` (paints s18's finished page without the people who still move), `props.py` (brush, paint, initial), `prep.py` (the pages of the book). 3D set, motion and grade are shared with s01: `scenes/s01/book3d.py`, `path.py`, `book2d.py`.

0 to 11 s is 2D over one large 3D still taken straight from above (`assets/plates/s19/plate.npz`), so page and puppets are sharp in the close-up and still lie in the candlelight. From 11 s on every frame is 3D (`out/frames3d/s19/00264.npz` to `00468.npz`) with the living page laid into it. From 19.5 the last 3D frame stands still while smoke, ember and light go on.

## Sources on screen (names as in research/sources)
- Pages of the book: `d5_f5v_ape_rabbit_duel`, `d5_f26v_ape_axe`, `d5_f152r_hare_on_initial`, `d5_f98v_ape_on_horse_target`, `d5_f2v_beaked_nun_dragon_ape`, `d5_f146r_ape_school_crowd`, `d5_f22r_bishop_dragon_ape` (Bodleian, MS Douce 5, CC BY-NC 4.0); `throng_ormesby_109r` and other Ormesby leaves (CC BY-NC 4.0); `throng_noble_80r` (CC0).
- The initial O: `d5_f26v_ape_axe`, mirrored, its middle cleared for the small solid.
- Fool `assets/cut/fool/motley`, Marotte `assets/cut/fool/marotte`, snail `assets/cut/cast/snail`; the red paint is the red of the Marotte's stick; the brush handle is `table_wood_worn` (CC0).
- The set: see scenes/s01/NOTES.md.

## Link with s18
- s18 already draws `Margin` on the foot of its page and its vine runs along `margin.by(x)`. Do not move `by`, `HX`, `HY`, `IX`, `IY` without telling s18.
- s19 uses s18's people live (`scenes/s18/pagecast.py`) and paints the rest of the page once: `python scenes/s19/pagebake.py assets/plates/s19/page_s18.png`. Run it again whenever s18's page changes, then render s19 again. No 3D is needed for that.

## Decisions
- The snail is still being painted when it leaves. The Fool's last dab lands on nothing. He looks at the brush.
- The light is squeezed out in three steps when the snail sits down, then the snail looks at us.
- The book keeps the marks of the film: the candle is shorter than in s01, the red thread is half used, and the snail shell that lay by the ink has moved to the front of the book.

## Sound cues
- 0 to 3 the page is alive: tiny scratches, a chirp, a far fiddle
- 1.25, 2.25, 3.25 a wet dab of the brush; 4.50 the same dab, no shell: nothing, a small swish
- 3.75 to 7.75 the snail: six slow slides, one about every 0.67 s
- 0 to 8.4 the pinhole: a very high thin tone
- 8.0 to 8.4 the tone is squeezed out in three steps; 8.4 silence
- 11.0 the room opens: table, candle
- 12.0, 12.72, 13.36, 13.92 a leaf turns (about 1 s each)
- 15.15 to 16.9 the board lifts and closes, creaking, leaves settling
- 16.95 thud, air, dust
- 17.45 and 17.90 the clasps click
- 18.8 the flame flutters; 19.12 it goes out, a breath; smoke until 20.5
- 20.2 one small bell, in the dark
