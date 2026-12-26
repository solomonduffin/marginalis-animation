# s01 The book opens. 8.5 s, 204 frames

A real 3D room (Blender): a candle, an old book, painter's things on a table. Nobody is there. The book opens by itself and we fall into its first picture.

## What happens (scene seconds)
- 0.0 black. From 0.1 only two things have light: the flame, and an empty snail shell on the table, left of the middle. They are alone until about 0.7.
- 0.7 to 1.4 the room comes up: closed leather book with brass, candle, quill in its ink pot, a dish of blue and a dish of red, a spool of red thread at the right, its thread running through the foreground to a needle.
- 1.2 the far clasp springs open, its strap lies on the table at 1.72. 1.6 the near clasp, 2.12 its strap.
- 2.5 the heavy front board begins to rise, slowly; it stands upright at about 3.6, falls over to the left, lands at 4.25 with a small rebound and a ring of dust. The flame ducks.
- 3.62, 4.02 and 4.46 three blank vellum leaves lift and turn, one after the other. Meanwhile the camera climbs until it looks straight down (3.6 to 6.3).
- 4.9 the painted page shows under the last leaf; from about 5.3 it is free: gold ivy with red and blue leaves, acorns, no creature in the border, in the middle the May river (s21).
- 5.9 to 6.5 the whole page can be seen. The camera is never still here, only slow.
- 6.5 to 8.3 we fall into the picture. 7.9 its gold frame leaves the screen. 8.33 to 8.5 the picture fills the frame and stands.

## First and last frame
First: black (start of the film). Last: the first frame of s21, in the same place to the pixel, about 1 of 255 darker. The picture on the page is read from `out/handover/s21_first.png`. If s21 frame 0 changes: export it there again and render s01 again (no new 3D needed).

## Sound events
- 0.1 a candle flame, very soft; the shell alone in its light. 0.62 the table settles. 0.7 to 1.4 the room comes up
- 1.20 first clasp clicks open; 1.72 its strap drops on the table
- 1.60 second clasp; 2.12 its strap
- 2.5 to 4.2 leather and wood creak, getting faster; 3.3 to 4.2 air under the falling board
- 3.62, 4.02, 4.46 a vellum leaf each: lift, air, fall (about 1.1 s each; flat at about 4.75, 5.15, 5.6)
- 4.25 the board lands: deep soft thud, table and dust. The loudest moment
- 5.5 to 8.5 falling into the page: air, the room goes away

## Sound now
Table: `audio/cues/s01.json` (25 cues). Room and candle, clasps, wood, leaves, thud. At 5.4 a G and D, almost nothing: the first music of the film. From 5.3 the May river is heard, muffled, open when the picture fills the frame at 8.0; light wind in leaves from 6.4. Three gut strings G D G at 7.0, 7.5, 8.0, far, then nearer: the lute of s21 comes out of them and goes on at its 0.5 in the same beat. River and leaves ring about 1.2 s into s21. No flute, no birds. Nobody has listened to it; it was checked with meters.

## How it is built
- `scene.py`: puts it together. `path.py`: ALL motion as plain functions of time (camera, board, leaves, straps, flame), used by Blender and by the 2D step. `book2d.py`: lays the painted page into the 3D frames; candle light, gold glints, dust, grade, the first light on the shell (`spot`).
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
- Only the falling board has motion blur. `book2d.py` can mix two neighbour frames, but a mix shows a moving leaf twice: whole frames only while leaves are in the air.

## Weak points
- The whole page with its plain border is seen for little more than one second and always moves. The ending needs us to remember this border (there it is full of creatures). The director asked for half a second of stillness; it was never done.
- The clasps are dark and small: their opening is hard to see and lives from its sound.
- Turning leaves and the fast approach at the end are sharp in every frame.
