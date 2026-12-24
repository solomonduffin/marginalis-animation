# s01 THE BOOK OPENS (8.5 s)

Files: `book3d.py` (the whole Blender set, used by s01 and s19), `path.py` (all motion of both scenes as plain functions of time), `book2d.py` (lays the painted page into the 3D frame; light, gold, dust, grade), `scene.py`, `prep.py` and `ornament.py` (textures from the scans; the second one takes the letters off the brass), `pages.py` (paints the kit page to a picture), `turns2.py` (my own turn-taking in the GPU queue).

3D frames: `out/frames3d/s01/00000.npz` to `00203.npz` (Cycles, 1920 px). Each holds the light in the picture and, for every pixel of the painted page, where on the page it lies. So the painting can be changed without rendering 3D again.
Again from zero: `python tools/blend.py "s01 3D" scenes/s01/book3d.py s01 --a 0 --b 204 --w 1920 --samples 28 --out out/frames3d/s01`

## Sources on screen (names as in research/sources, topic book)
- `ljs300_front_cover`, `ljs300_back_cover_straps`, `ljs300_spine`: the binding, its brass and the two straps (Public domain).
- `w10_fore_edge`: the edge of the leaves (Public domain).
- `vellum_ljs101_flyleaf2r`, `vellum_ljs101_flyleaf2v`, `vellum_ljs225_endleaf`, `vellum_w478_lowerboard`: blank leaves and the inside of the board (Public domain).
- `table_wood_worn`: the table (CC0).
- The page itself: kit page 'ivy' (docs/cast/page.md). Leaves only, nobody in the border.
- Candle, stick, ink pot, quill, snail shell, two dishes of pigment, thread and needle are modelled, no scan.

## Decisions
- The light finds the empty shell first: from 0.1 to 0.7 s only the flame and the shell are seen, then the room comes up. At the end of the film (s19) somebody lives in it. Done in the grade (`spot` in `book2d.py`), no new 3D.
- No letters: the straps and the two plates on the cover carried gothic letters in the scan. Their relief is now a vine between two rows of beads, drawn by `ornament.py` in the colour of the scanned brass. Since 23:42 on Dec 23 all 3D frames in which the clasps can be seen have it (`--patch`), the same scrollwork as in s19.
- The cover scan is upright and has its clasps on another side. It was mirrored round the boss, turned to landscape, and the clasp plates moved to the front edge.
- The clasps open by themselves, 1.2 and 1.6 s. Nobody is in the room.
- The board is heavy: a slow start, a fall, a small rebound on the table at 4.25 with a ring of dust.
- Three blank leaves follow, each later than the one before; they bend as they lift and go flat last at the free edge.
- On the way down the candlelight leaves the page little by little, so that the last frame can be the exact first frame of s02.

## Join with s02
The last frame was compared with the first frame of `out/scenes/s02.mp4`: same place to the pixel, mean difference in colour and light 0.2 of 255 (after a blur that removes the grain).

## Weak spots
- Only the falling board has motion blur. The turning leaves and the fast approach at the end are sharp in every frame.
- The brass of the clasps is dark; the opening of the clasps is a small event in the picture and needs its sound.

## Sound cues
- 0.1 a candle flame, very soft, and the empty shell alone in its light; 0.7 to 1.4 the room comes up
- 1.20 first clasp clicks open; 1.72 its strap drops on the table
- 1.60 second clasp; 2.12 its strap
- 2.5 to 4.2 leather and wood creak, getting faster
- 3.62, 4.02, 4.46 one vellum leaf each: lift, air, fall (about 1 s each)
- 4.25 the board lands: a deep soft thud, table and dust
- 5.5 to 8.5 falling into the page: air, the room goes away

## Temporary sound, round 1 (24 December, 15:48)
Table: audio/cues/s01.json, 25 cues; the one before: out/versions/cues_before/s01.json. Everything up to 5.3 is unchanged. The larks and the sheep bells are gone. New: from 5.3 the May river (`sfx_river_gentle`), muffled at first and open when the picture fills the frame at 8.0; a light wind in leaves from 6.4; three gut strings G D G at 7.0, 7.5 and 8.0, far and dull, then nearer.
For the sound of s21: my river is gone 1.3 s after the cut, my leaves 1.1 s after it; the river of s21 should be there from its 0.0. The three strings stand half a second apart and ask for the lute of s21 at its 0.5. No flute here: it begins in s21.
For a composer: the G and D of the page (5.4, almost nothing) is the first music of the film; the lute comes out of it. Loudest moment: the board at 4.25.
