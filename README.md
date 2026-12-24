# The Margin

An animated film without words, cut out of medieval books.

A wandering Fool finds the golden compasses that drew the world, uses them to make the world perfect, and tears a hole in the page. What comes through it, and what the Fool does next, is this film's answer to an old question: why are the margins of medieval books full of snails, rabbit knights and impossible beasts?

![The hug](history/s17/the_embrace.jpg)

![The foot of the last page: the snail is on its way out of the book](history/s19/the_margin.jpg)

**The Margin**, 6 minutes 16 seconds, 1080p, 24 frames a second, 19 scenes, no words. A small version to watch here: [`history/film/1041_the_margin_small.mp4`](history/film/1041_the_margin_small.mp4). The full version (`film.mp4`, 1.5 GB) is on the computer where it was made.

## How it looks

- **The people of the page** are paper puppets. Heads, sleeves, hats and hands were cut from high-resolution scans of manuscripts, playing cards and early prints (about 1200 to 1600), jointed with pins and moved at **8 poses a second**, like stop motion.
- **What comes from outside the page** (the ones who are made of light, stone, folded space and mathematics) moves smoothly at **24 frames a second** and is drawn in ways no page ever was: ink on solids computed in 3D, engraved light, cast plaster, moire.
- Every place is built from real painted and printed landscapes, towns, skies and borders. Things were drawn from scratch only where no scan would do.
- No picture, figure or place in it came from an image generator. Two small models ran on the computer itself for repairs: one finds the outline of a figure so that it can be cut out (SAM), the other fills the hole it leaves in the painted background (LaMa).
- The code, the staging, the sound score and the edit were made by Claude (Anthropic), working through one night as director with a crew of builder and critic agents.

## Where everything comes from

[`docs/CREDITS.md`](docs/CREDITS.md) lists every picture and every recording in the film, with its collection, licence and link. It is made automatically from the code, so it lists what is really used.

## What is in this repository

| Folder | What |
|---|---|
| `history/` | How the film grew in one night: pictures and small videos in order, scene by scene |
| `docs/` | Story, script, direction, credits, sound plan and the log of the night (`docs/LOG.md`) |
| `scenes/` | The code of each scene, with the notes of its builder, its critics and the director |
| `kit/`, `tools/`, `render.py` | The shared puppet stage, the render queue and the helpers |
| `audio/`, `edit/` | The sound score as code, and the final cut |

The scans, the cut-out figures and the full-size renders are too large for the repository and stay on the computer where the film was made. The scenes cannot be rendered from the code alone.

## Licence

The film and its pictures: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). You may share and adapt them for non-commercial use, with credit and under the same licence. Many of the scans are in the public domain; some come from libraries that ask for credit and non-commercial use (see the credits).
