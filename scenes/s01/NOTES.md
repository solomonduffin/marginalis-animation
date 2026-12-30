# s01 The book opens. 7.75 s, 186 frames (version 4)

A real 3D room (Blender): a candle, an old book, painter's things on a table. Nobody is there. The book opens by itself and we fall into its first picture.

## What happens (scene seconds)
**Two clocks.** `path.py` and the 204 frames in 3D run on their own clock of 8.5 s and were not touched. `clock(t)` in `scene.py` says which moment of it is seen; `film(o)` is the way back. Below: seconds of the film, in brackets the clock of the 3D frames where it differs. Quicker are only the closed book (the room comes up, the pause before the board) and the dive; clasps, board, leaves and the whole page keep their speed and are whole frames.
- 0.0 black. From 0.1 only two things have light: the flame, and an empty snail shell on the table, left of the middle. They are alone until about 0.65.
- 0.65 to 1.13 (0.7 to 1.4) the room comes up: closed leather book with brass, candle, quill in its ink pot, a dish of blue and a dish of red, a spool of red thread at the right, its thread running through the foreground to a needle.
- 0.95 (1.2) the far clasp springs open, its strap lies on the table at 1.47. 1.35 (1.6) the near clasp, 1.87 its strap.
- 2.08 (2.5) the heavy front board begins to rise, slowly; it stands upright at about 3.2, falls over to the left, lands at 3.83 (4.25) with a small rebound and a ring of dust. The flame ducks.
- 3.2, 3.6 and 4.04 (3.62, 4.02, 4.46) three blank vellum leaves lift and turn, one after the other. Meanwhile the camera climbs until it looks straight down (to 5.9).
- 4.5 the painted page shows under the last leaf; from about 4.9 (5.3) it is free: gold ivy with red and blue leaves, acorns, no creature in the border, in the middle the May river (s21).
- 5.5 to 6.1 (5.9 to 6.5) the whole page can be seen. The camera is never still here, only slow.
- 6.1 to 7.6 (6.5 to 8.3) we fall into the picture, a fifth quicker than before. 7.6 to 7.75 the picture fills the frame and stands.

## First and last frame
First: black (start of the film). Last: the first frame of s21, in the same place to the pixel, about 1 of 255 darker. The picture on the page is read from `out/handover/s21_first.png`. If s21 frame 0 changes: export it there again and render s01 again (no new 3D needed).

## Sound events
- 0.1 a candle flame, very soft; the shell alone in its light. 0.61 the table settles. 0.65 to 1.13 the room comes up
- 0.95 first clasp clicks open; 1.47 its strap drops on the table
- 1.35 second clasp; 1.87 its strap
- 2.08 to 3.8 leather and wood creak, getting faster; 2.9 to 3.8 air under the falling board
- 3.2, 3.6, 4.04 a vellum leaf each: lift, air, fall (about 1.1 s each; flat at about 4.33, 4.73, 5.18)
- 3.83 the board lands: deep soft thud, table and dust. The loudest moment
- 5.1 to 7.75 falling into the page: air, the room goes away

## Sound now
Table: `audio/cues/s01.json` (25 cues). Room and candle, clasps, wood, leaves, thud. At 4.98 a G and D, almost nothing: the first music of the film. From 4.88 the May river is heard, muffled, open when the picture fills the frame; light wind in leaves from 5.98. Three gut strings G D G at 6.25, 6.75, 7.25 (1.5, 1.0 and 0.5 s before the end), far, then nearer: the lute of s21 comes out of them and goes on at its 0.5 in the same beat. River and leaves ring about 1.2 s into s21. No flute, no birds. Nobody has listened to it. The table of version 3: `out/versions/s01_v4_before/cues_s01.json`.

## How it is built
- `scene.py`: puts it together and holds the clock of version 4 (`_frames`, a list: which 3D frame on which picture). `path.py`: ALL motion as plain functions of time (camera, board, leaves, straps, flame), used by Blender and by the 2D step. `book2d.py`: lays the painted page into the 3D frames; candle light, gold glints, dust, grade, the first light on the shell (`spot`).
- 3D frames: `out/frames3d/s01/00000.npz` to `00203.npz` (Cycles, 1920 px). Each holds the light, and for every pixel of the page where on the page it lies. So picture, border, light and dust can change without new 3D; camera, timing and things on the table can not.
- `book3d.py`: the whole Blender set. All frames again: `python tools/blend.py "s01 3D" scenes/s01/book3d.py s01 --a 0 --b 204 --w 1920 --samples 28 --out out/frames3d/s01` (it can be stopped and goes on). `--patch` renders only the area of clasps and cover plates again.
- `prep.py` makes the textures in `assets/plates/s01` from the scans in `research/raw/book` (cover, straps, spine: ljs300; leaf edges: w10; vellum: ljs101, ljs225, w478; table: table_wood_worn) and at its end runs `ornament.py`, which replaces the letters on the brass by a vine with beads.
- `pages.py` paints the kit page 'ivy' to `assets/plates/s01/page_ivy.png` (graphics card).
- `strip.py`: sheet of raw 3D frames without the graphics card.
- Candle, ink pot, quill, shell, dishes, thread and needle are modelled in `book3d.py`.
- **s19 (the book closes) stands on this folder**: it loads `path.py` (the functions from "scene 19" on are its clock, its snail and its camera), uses the textures in `assets/plates/s01`, and `scenes/s19/mk3d.py` makes its Blender set out of the text of `book3d.py`. `scenes/s19/book19.py` is its own copy of `book2d.py`: a new grade here does not reach s19.

## Learned the hard way
- The scans carry gothic letters on straps and cover plates. The film has no letters. Never use `strap_letters_old.jpg` and `cover_letters_old.jpg` as textures, but do not delete them: `ornament.py` reads them.
- The cover scan is upright with its clasps on another side. It was mirrored round the boss, turned to landscape and the plates moved to the front edge (`prep.py`). A new cover scan needs the same.
- Clasps must look the same in s01 and s19; strangers saw a difference at once.
- The shell must stay where it is (`SHELL` in scene.py, `tb` in book3d.py): in s19 a living snail is in it, and the film ends on it. The light on it at the start is there for that.
- If a file `logs/s01_samples` exists, `book3d.py` silently takes its number of samples from it.
- A pause on the whole page needs new 3D frames from about 5.7 on. Cheaper: from 6.3 the camera looks straight down, and s19 shows how one big 3D still with the live page over it can carry such a view (`plate`, `flat19` in `path.py`).
- **A mix of two 3D frames in the dive showed the edge of the page and the clasps twice.** Now, from frame 156 of the 3D clock on (camera straight down), one whole frame is enlarged by what the camera has fallen since (`zf` in `book2d.py`). The mix is used only while the closed book lies still (0.6 to 0.95 and 1.9 to 2.1 s of the film).
- Without supersampling (draft) the small painting on the page was clearly softer than in the fine final of 24 December. `gb` in `book2d.py` takes finer texture levels in draft only; at full quality it is 1.
- Only the falling board has motion blur. `book2d.py` can mix two neighbour frames, but a mix shows a moving leaf twice: whole frames only while leaves are in the air.

## Weak points
- `tools/flash.py` counts 3.5 changes of light a second where the board lands (3.8 s; limit 3): the pale leaves lit and shaded by the falling board. The same in versions 2 and 3.
- The whole page with its plain border is seen for little more than one second and always moves. The ending needs us to remember this border (there it is full of creatures). The director asked for half a second of stillness; it was never done.
- The clasps are dark and small: their opening is hard to see and lives from its sound.
- Turning leaves and the fast approach at the end are sharp in every frame.
