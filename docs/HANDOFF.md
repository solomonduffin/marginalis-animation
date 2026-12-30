# Handoff: start here
Written 29 December 2026, 20:46, for an agent who remembers nothing. **Version 4 is built (`out/film/the_margin_v4.mp4`, 9:50.6, draft settings). Solomon has not answered it yet.** Wait for their notes; change nothing in the film before that. No go ahead for full quality.

**Read in this order**
1. This file.
2. `docs/SOLOMON.md`: everything Solomon said, word for word. The critique of version 3 near the end is what version 4 answers. Solomon's words outrank every other file, also this one.
3. **Watch version 4** (command below) with `docs/SCENES.md` beside you.
4. `history/DIARY_version_4.md`: what was decided in this pass and why.
5. `docs/DIRECTION.md`, `docs/ACTING.md`, `docs/BUILDER.md`, `docs/SOUND.md`, the pictures in `references/`, and `docs/PROMPT.md` (HOW TO WORK begins at line 39).

When Solomon answers: save the words exactly in `docs/SOLOMON.md`, then turn them into orders. Film times they name are those of `out/film/the_margin_v4.mp4`.

## The seven points about version 3, and what became of them
| Solomon | Scenes | Now |
|---|---|---|
| the pig that runs at the screen: "too silly kid vibes"; the yokai liked | s28 | The last shot is gone. The parade goes through; all hop, and the great mouth snaps shut: cut (13.0 s) |
| "The beginning drags just a tad" | s01, s21 to s24 | 45 s to 38.4 s, each scene a little |
| no bird on the boat with laughter, no pointing at the birds; the drinking man and the birds liked | s21, s23 | No goose, no reaction; a falcon flies wide round. The men in the yard work on while the flock flies |
| the Fool's introduction "is a bad intro. [...] Can we rewrite this a bit?" | s02 | THE PAGE BROUGHT BACK, 32 to 26.6 s. The dog has stolen the poet's page, the Fool wins it back and waits for a thank-you; the red book goes up. Eyes in the dark look at him: that is why he goes into the wood |
| "Bring the portal out of view during the angel sequence" | s32 (end), s13 | The hole and the thread leave the picture while he falls; s13 never shows them |
| the rose window as "cool fractalized optical illusion" | s40 | 21.4 s: the window hangs before the room it was inside, its middle opens like a door, the same room again without an end; it bends into a spiral without a seam; the glass goes out, the gold becomes the first rings |
| the mathematics longer, version 1 and 3 combined, about 15 s, no Fool | s16 | 40 s, of which 15.5 s are the void before the eye opens; one set of 246 threads through all forms. From the lids on it is version 3 |
| "speed up the end" | s17, s18, s19 | 108 to 66 s. Beats overlap: the small ones climb out first and the great ones go home meanwhile; the land comes back at once; the daisy passes from hand to hand and the poet softens; his brush leads the camera to the snail and straight out of the book. Taken out: the row of cards, the Marotte's pratfall, the glowing last hole |

**Judgement calls of the director** (Solomon asked for them and has not seen them): the four decisions in the diary. **AI viewers' taste is not Solomon's:** they praised the goose, the pointing men and the fast fall in the rose window, which Solomon threw out.

## Open questions, asked with version 3 and again with version 4
May the signs on the disc in the ritual (s09) and the O-shaped initial at the end stay; is the licence CC BY-NC-SA 4.0 right; shall new commits use GitHub's no-reply address instead of the e-mail address. None of them blocks the work.

## Decided, do not reopen unless Solomon does
By Solomon: the angel scene (s13) keeps its 26 s ("for now") and the Fool before the rings. By the directors, never contradicted by Solomon: s04 and the calm farmyard at the start of s28 stay; the Fool need not be in s34; the additions in s24 are accepted; in s15 the Marotte is only a drawing that does not answer; the hole itself stays as it is in s15, s17 and s18. **No longer true:** "the opening keeps its length" and "the last page stands 1.5 s longer".

## Still weak in version 4, as told to Solomon
Do not repair these unasked; they are here so that you do not make them worse.
- **Flashing light, clearly over the limit of 3 a second and not touched in version 4 because Solomon had not named it:** red firelight 6.5 in s27 (about 4:01), 5.5 in s30, 5 in s29, 4 in s28; light 4 at the cut into s35 and in s30, 3.5 in s01, s27, s29. s19 stands exactly at 3. Before a public showing: a repair and a proper test (PEAT or Harding).
- Nobody has heard the temporary sound; it is placed by picture and measured only.
- From the Reader to the solid Fool there are many wonders in a row and little of the Fool. Most demons are funny rather than frightening.
- s16: the screw becomes the sail in 0.3 s; the being stands nearly still 13.6 to 14.8; from the lids on nothing is new. Large parts of the void are the same grey.
- s18: hell-mouth, the Reader's hand and the Geometer go home within 2.5 s, the Geometer is easily missed; at 13.5 one does not see him get up.
- s02: his shoes come close to the snail when he goes behind it (24.5 to 25.3). s23: one front leg of the front pig is dark and looks loose.
- s06: one oval shadow between his feet (1.4 to 7.75 s), leaf jumps at 20.75 s. s07: the glow that calls him is weak on gold.
- **A stranger who saw the whole film (29 December, 20:50; film times)** understood the Fool from beginning to end. Their points, all in scenes Solomon has not named: the sun with puffed cheeks that screams (4:27 to 4:30) is the most childish moment left; the paper devils (4:58 to 5:14) are one joke too long; the chase (4:32 to 4:42) is small and crowded; in s15 people change places at 6:48.4, and at 6:43.1 a step is missing; the brush in his hand at 9:35.7 comes from nowhere.
- **Can be misread:** the many-headed god (5:15) comes straight after the devils; the dotted signs on the Reader's banners look faintly like Hebrew letters when small, and the white sketch face of the Fool (8:47 to 8:58) has a stronger nose than his painted one. To be decided before a public showing.
- A small brown sow with two riders still runs through s30: another drawing than the pig Solomon threw out; leave her until Solomon says something.

**When Solomon gives the go ahead for full quality:** `edit/quality.json` to "full"; measure one frame of each Blender scene first; scenes that lie inside one another as pictures must be rendered in the order of the joins below.

## Low render settings until Solomon says go ahead
Solomon, 27 December: "definitely use lower render settings until I give the go ahead". One switch does it: **`edit/quality.json` says "draft". Only Solomon's own clear go ahead changes it to "full".** Finishing the build is not a go ahead, and neither is an agent's opinion.
- `render.py --final` still writes `out/scenes/sNN.mp4` at 1920 x 1080, so that all joins fit, but without supersampling (a quarter of the pixels). Stills with `--at` likewise. `edit/film.py` encodes fast.
- **Blender does not obey by itself.** In every Blender script: `import sys; sys.path.append('kit'); from quality import cap; W,H,SPP=cap(1920,1080,160)`. In draft that gives 1280 x 720 and at most 64 samples. While you work use less: 960 x 540. The test scripts of pass 3 take their size at the top or as arguments, and several have a `still` mode at 1920 x 1080 with 128 to 160 samples: do not use it for films. The Stave (`out/check/colossus/etch.py`) takes `--w --h --ss`: at most 1280 720 with ss 2.
- **All finals are now draft settings**, also s01, s13 and s17, which were at full quality until version 3. Their old full-quality finals (version 2 pictures) are only in `out/versions/v2_finals/`: never overwrite those.
- Working films: `edit/film.py build --draft` (960 x 540, about 2 minutes).
- Do not render an unchanged scene again.
- One single frame at full settings, to measure its time (HOW TO WORK asks for that), is allowed: `--ss 2`, or one Blender still. Multiply and write the result down; do not render the scene.
- Slowest by far at full size, seconds a frame: All his days 19, rose window 13, Loom 9, Two doors 9, solid Fool 6 to 8.

## The film in five lines
"The Margin": a wordless animated film of paper puppets cut from real medieval art. A Fool who wants to be seen finds the golden Compass that drew the world. It takes him over, he makes the world perfect and breaks the page. Everything from outside pours in through the hole, and each try to close it makes it worse. Three times a hand is offered to him; the third time he lets go of the Compass. With thread, a friend and many hands he sews the page shut, and steps out into the margin.
Public, non-commercial, no words. Repository: github.com/solomonduffin/marginalis-animation (public, so nothing private goes in). Work on the branch `claude/project-thread-fvrvm8`; open no pull request unasked.

## Where we have been
| | What Solomon asked | What came out |
|---|---|---|
| **Pass 1**, 23 to 24 December | The first prompt | Version 1: 6:16, 19 scenes. Git tag `version-1`, small copy `history/film/1041_the_margin_small.mp4` |
| **Pass 2**, 24 December | Too fast and unclear; longer beginning | Version 2: 9:20, 24 scenes. Git tag `version-2`, small copy `history/film/2137_the_margin_v2.mp4` |
| **Pass 3**, 26 to 29 December | Clear now, but too calm. Livelier opening; chaos the moment the portal opens; then a climb from 2D to 3D to 4D; no stone giant | Version 3: 10:24, 34 scenes, **draft settings**. `out/film/the_margin_v3.mp4`, small copy `history/film/1431_the_margin_v3.mp4` |
| **Pass 4**, 29 December | The seven points above | Version 4: 9:50.6, 34 scenes, **draft settings**. `out/film/the_margin_v4.mp4`, small copy `history/film/2042_the_margin_v4.mp4` |

Scenes s10, s11, s12, s14 and s25 left the film (`"skip"` in edit/film.json). **Never delete their folders or cut art:** other scenes load from them. The plan of the build and the table of what the tests taught: `git show 38570c9:docs/HANDOFF.md`.

## Holy figures, peoples, things that can be misread
Three viewers looked for this on 29 December, and it changed sixteen scenes. It holds for every new picture:
- The many-headed holy figure appears only in s32, in dignity. Never among devils, never in a joke, not in the farewell.
- No bodies of real peoples as demons or porters; bearers and devils have horns, tails, beaks, animal heads.
- An abducted person hangs upright under the demon, never bent before it. No naked rumps or spread knees near the lens.
- Openings, slits and single upright fingers are never the only thing in the frame. Thread is thin twisted wool, not a wet cord. Cut fingers are gold.

## What must not get lost
Solomon loves: the low frame rate; the winter picture; the birds in November; the angels; the many-headed god; the purple portal; the horn that blows the stars off; the mathematical Geometer; "all of the weird characters, the colors, and the backgrounds"; and of the new ideas the paper devils ("LOVE it"), hell landing on the valley, the river of devils, the Reader, All his days, the rose window. The clear story moments of version 2 stay clear; at the beginning and at the end Solomon now wants them shorter: take out beats and waits, do not hurry the gestures.

- Pacing and clarity in story moments, chaos in the chaos. "Some scenes are longer drawn out than they need to be."
- "I'd rather see 15 superb scenes than 30 decent ones." New scenes must "live up to the quality of the rest".
- The Fool need not be on screen all the time.
- Sound: "I'll do a sound pass once we've finalized the film." Until then basic temporary sounds.
- Figures at about 8 poses a second, beings from outside at a smooth 24.
- Commit often. Keep `history/` growing. `references/` is copyrighted and private: never committed, never on screen. Sources marked `"use": "refonly"` never on screen.
- The gold eyes, the three offered hands (angel, Reader, Geometer), the one tear (`docs/TEAR.md`).

## How a pass runs (this worked last time)
1. to 3. Critique saved, turned into measures and rules, changelist accepted: the same way for the next pass. "Learned the hard way" in the NOTES.md of a scene says what was tried and thrown out. Do not bring back: he measures hands or nails with the Compass (s13, s14); a flap of sky or a tug of war over the hole (s10); a zip and a gold seam (s15); the mirror without a face (s08); the violet solid (s04); a daisy that rises out of the hole alone (s17).
   For the scenes of the chaos the order must say: chaos.md section 3 replaces the acting rules named there, and `tools/acting.py` need not say PASS. The workflows send every builder to docs/ACTING.md, and a builder who follows it there makes the chaos calm again.
4. Write an order for every scene as the LAST SECTION of `scenes/sNN/DIRECTOR.md`: one feeling, the beats with times, the one picture that must stay in memory, what goes out for it, first and last frame, and as its last line `longest length N s` (render.py refuses a longer final; the old limits of version 2 are still in the files, so every changed scene needs a new last line). Shared things first (a puppet, the tear).
5. `edit/workflows/gauntlet.js` (its older form is round.js): for each scene a builder, then a viewer who knows nothing about the film and says what they understood, then a repair, twice. **That stranger is the best instrument we have.** Never tell them the story or the critique. They always find something: stop when it is clear, and write ACCEPTED into DIRECTOR.md.
6. A whole draft film as early as possible (last time after three hours), then `edit/workflows/view_film.js`: a stranger, an editor and an auditor with Solomon's points. Only they notice what goes wrong between scenes.
7. `edit/workflows/finish.js`: one small, exact order for each scene that still has a fault. Then **view the whole film once more**; last time there was no time left for that.
8. `edit/workflows/temp_sound.js` only for accepted pictures, then lengths, mix, film, joins, credits, commit. Bring this file, `docs/SCENES.md` and the memory up to date, write a diary of the pass into `history/`. The first lines of `history/README.md` are written by `index()` in tools/history.py: add the new version there.

What it costs, measured in pass 2 (minutes of an agent's time for one scene, median): build 42, stranger 4, repair 48, second repair 60, exact finishing order 36, sound 7. Nine builders side by side were fine; more made the laptop crawl. For the 2D scenes the graphics card is not the bottleneck: all 24 finals of version 2 together took about 35 minutes. The new Blender scenes are different. Plan for a usage limit of three hours.

New scenes: s21 to s24 worked best because each was made from ONE large painting, taken apart into layers, with three or four quiet movements (`"new": true` in round.js; docs/BUILDER.md). Numbers for the new scenes are in history/CHANGELIST_version_3.md (s20 was never used). Put `["s26", 8.5, "Name"]` at its place in `edit/film.json`, write `scenes/s26/DIRECTOR.md`, and `[]` into `audio/cues/s26.json`, or some sound tools stop with an error. Do not put it between s01 and s21: the book dives into the first frame of s21. The cuts from s21 to s22, s23, s24 and s02 are hard cuts with nothing to match.

Read an agent's report with doubt and look at the picture yourself. Reports say "done" for things that cannot be seen on the screen.

## Commands
Run from the project folder in Git Bash. **In every row `python` means `.venv/Scripts/python.exe`;** the plain python of this laptop fails with "No module named PIL".

| To | Command |
|---|---|
| **Watch the whole film** | `mkdir -p out/frames; for i in $(seq 0 15); do t=$((i*40)); .venv/Scripts/python.exe tools/frames.py out/film/the_margin_v4.mp4 --t0 $t --t1 $((t+40)) --every 0.5 --cols 8 --w 236 -o out/frames/v4_$(printf %02d $i).jpg; done` (16 sheets, labels in seconds: 4:40 is 280) |
| Look at a scene | `python tools/frames.py out/scenes/s09.mp4 --every 0.5 --cols 8 --w 236 -o sheet.jpg` (or `--at 3.25 -o frame.png`). **One sheet holds at most 80 frames** |
| Start a workflow | The Workflow tool with `scriptPath` = the full path of `edit/workflows/gauntlet.js` and `args` as a JSON object, for example `{"pass":"v4","critique":"...","scenes":[{"id":"s02","note":"...","rounds":2}]}`. The args of each script stand in the comment at its top |
| Test pictures of a scene | `python render.py s09 --at 1.5,4,9.2` and `--strip 3.0` |
| The final of a scene, **at draft settings until the go ahead** | `python render.py s09 --final` (most take under two minutes, s15 about six; it waits in the queue for the graphics card) |
| Is the acting readable? | `python tools/acting.py s09` |
| Lengths into the film | `python tools/lengths.py` |
| The sound | `python audio/mix.py`; moved picture: `python audio/retime.py`; does it land: `python audio/sync.py`; loudest moments: `python audio/loud.py` |
| The film | `FILM_FAST=1 python edit/film.py build --draft --name NAME` (960 x 540, about 2 minutes; without `--draft` 1920 x 1080, 16 minutes in version 2) |
| Could it flash dangerously? | `python tools/flash.py out/scenes/s40.mp4` (limit 3 flashes a second; a help, no certificate) |
| `docs/SCENES.md` after a new length | `python tools/scenes_doc/make.py` (write changes into its parts, not into the page) |
| Is a picture dying? | `python research/pass3/life.py s23` |
| A Blender job | `python tools/blend.py "label" script.py args` |
| Look at every cut | `python tools/joins.py out/film/NAME.mp4` |
| Save a stage for Solomon | `python tools/history.py add FILE "one line"` |
| Credits | `python tools/credits.py` (stops if a picture or sound is not cleared) |
| What is running | `python tools/status.py`, `python tools/crew.py` |
| Commit and push | `bash tools/commit.sh "message"` (refuses private files and files over 40 MB) |

## Traps
- **You cannot send messages to agents inside a workflow.** Add a section to the scene's DIRECTOR.md: render.py prints THE BRIEF HAS CHANGED at the next job.
- One writer per scene. Never touch a scene that has a builder, never let two workflows hold the same scene.
- Every repair makes a scene longer. Hold the length line.
- A scene's first and last frames must match its neighbours (`out/handover/`). **These joins are more than a picture:**
  1. s21 to s01: the first frame of s21 is painted on the book page of s01. If it changes, render s01 again. **Never export `out/handover/s21_first.png` from a draft final: it is the fine frame of 24 December, s01 shows it, and it is not in git** (copy: `s21_first_KEEP.png` beside it).
  2. s02 to s03: if the last frame of s02 changes: `render.py s03 --at 0`, `scenes/s03/fit_in.py`, final of s03.
  3. s05 to s06: the last picture of s05 is a painted cloth in s06. Bake it again with `scenes/s06/bake_cloth.py` (the still is taken at 22.458).
  4. s29 and s30 share the flight: s29 keeps a copy in `scenes/s29/flight0`. After a change in `scenes/s30/flight/`: `scenes/s29/sync30.py`, finals of both.
  5. s31 to s32: s32 draws the last picture of s31 live (`scenes/s31/lastpage.py`); the comment line `DUR=21.0` in scenes/s31/scene.py is read by `scenes/s32/stop.py` and must stay.
  6. s32 to s13: the stars at the end of s32 are made from the sky of s13. s13 to s33: s33 begins on the paper sun at the end of s13.
  7. s15 to s36: if `out/handover/s15_last.png` changes, delete `out/frames3d/s36_r4/0000` to `0040.png` and make them again.
  8. s36 to s37: the last bar line of the music is the Fool seen edge-on. s37 to s38 is a clean cut.
  9. s40 to s16: the rings are one clock through the cut (clock second 13, `LATE` in s40 shifts it to second 21.375 of the scene). s16 plays its own copy, made by `scenes/s16/bake_rings40.py` from `tl.py` and `rings.py` of s40. The endless window is `scenes/s40/loop.py` (the maths is explained at its top) with pictures from `loopbake.py`; `cues40.py` writes the sound from the same times, so never edit audio/cues/s40.json by hand. Never delete `out/frames3d/s40/`, nor `out/frames3d/s16/v6/` (the void: pictures 0 to 86 and 121 to 369).
  10. s16 to s18: the spark goes into his breast at torso pixel (330,330), where s18 has the open seam. If one moves, move the other.
  11. s17 to s18: s18 loads the code of s17. If s17 changes, render s18 again.
  12. s18 to s19: one camera movement goes through the cut (`scenes/s19/margin.py` carries it for both). After a new s18, s02 or s13: `scenes/s19/keep18.py`, final of s19, `scenes/s19/join.py`. The page in s19 is drawn from `out/versions/s19_s18page4/`: alive, only on this laptop. keep18.py also copies the code of s17, s02, s12 and s13, so these must be finished first.
  13. s02 to s18, s19 and s27: s18 (`val18.py`) and s27 (`crumple27.py`, `scene.py`) run `scenes/s02/scene.py` live. New things of s02 go into `act2.py`; keep the names in `scene.py` and the picture at second 0. After a change test one still of s27 and one of s18.

- Never put a `timeout` around a render that waits in the queue: it is killed just before its end.
- render.py reads only the first number after `DUR=` in a scene: write `10.375`, not `249/24`.
- After any new final: `tools/lengths.py`, or the sound of every later scene is shifted.
- s01, s15, s16 and s19 play frames made in Blender (`out/frames3d/`). New figures in front of them cost nothing extra. A full new set of 3D frames, in Blender time measured from the files: s01 about 4 minutes, s19 about 6, s15 about 10 (and its ink step), s16 about 50. So new timing is affordable in all but s16. Use `tools/blend.py`: the other Blender on this laptop renders silently on the processor.
- `scenes/s18/bake_hand.py` runs the code of s14, `great18.py` that of s12 and s13. s15 uses stones from `assets/cut/s14/`.
- Some old-looking files are alive: `scenes/s21/scene0.py`, `scenes/s17/scene_v1.py`, `scenes/s18/scene_v1.py`, `scenes/t_villagers/`, `t_drolleries/`, `t_heavenhell/`, `t_page/`, `t_world/`, `t_arm/build_fist.py`. The clean-up of 26 December kept what is needed; do not tidy on suspicion.
- `assets/cut/_inputs/` holds the pictures that some `bake_*.py` scripts start from.
- To stop for power or internet: `date > logs/PAUSE`; no new render starts until the file is deleted. For a long unattended run start `tools/keepawake.ps1` (keeps the laptop awake for 11 hours) and stop it at the end.

## Where things are
| Path | What |
|---|---|
| `docs/SOLOMON.md`, `docs/PROMPT.md` | Solomon's words. They outrank everything |
| `research/*.md`, `research/sources/*.jsonl`, `research/raw/` | What was found, with licences, and the scans. Much of it was never used |
| `references/` | The pictures Solomon gave with the first prompt to show the look. Look at them before you judge or design anything. For style only: never on screen, never committed |
| `docs/SCENES.md` | Scene by scene: story, feeling, what Solomon said, weak points, film times |
| `docs/DIRECTION.md`, `docs/ACTING.md`, `docs/TEAR.md`, `docs/cast/` | Story and look, acting rules, the one tear, the puppets |
| `docs/BUILDER.md`, `docs/KIT.md` | Manuals for builders |
| `docs/SOUND.md`, `docs/CREDITS.md` | The sound; every source and licence (made by `tools/credits.py`) |
| `scenes/sNN/` | Code, `NOTES.md` (what happens, sound events, how it is built, traps), `DIRECTOR.md` (its brief) |
| `edit/film.json` | Order and lengths. **Scene numbers are not the order of the film** |
| `audio/cues/sNN.json` | The sound of each scene |
| `research/pass3/` | The reports, pictures and moving tests of the third pass; `code/` holds copies of the test scripts |
| **`out/check/solid`, `reader`, `colossus`, `dim`, `alien`, `chaos`, `hell3`** | The working rigs of the third pass, with textures and meshes. Some scenes load from them. **Only on this laptop** |
| `assets/cut/hell3/`, `assets/cut/demons3/` | 293 cut demons, machines and props, each folder with `index.json`; `hell3/tint/` holds coloured engravings |
| `history/` | For Solomon: how the film grew. `render.py --final` adds to it by itself |

Everything that was removed on 26 December and was in git can be brought back: `git show version-2:PATH`.

**Only on this laptop, not in git** (Solomon has said that they keep their own backups; the rigs in `out/check/` and the demons are newer than that, so assume no copy)**:** `history/film/1080p/the_margin_v1.mp4` (version 1 at full size), `out/scenes/` (39 finals: the 34 of version 4 and the 5 scenes that left the film), `out/film/`, `out/frames3d/` (Blender frames, many hours of work), `out/handover/`, `out/versions/s19_s18page4/` (code s19 needs), `assets/cut/`, `assets/plates/` and `assets/tex/` (all cut-out art, and the paper texture of every frame; no script makes that one, and the engine gives no error when it is missing), `research/raw/` and `audio/raw/` (downloaded scans and recordings), `references/`. Look twice before deleting anything there. Also `.venv/` (packages in `requirements.txt`; Python 3.12, torch for CUDA 12.4), `tools/bin/` (Blender 4.5.18) and `tools/models/` (big-lama, fills holes). Safe to delete: `out/texcache/` and `audio/raw/.cache/` (made again when needed). **Delete nothing in `out/versions/`, `out/frames/c3/` and `out/check/`:** the s21 without the goose (`s21_v3fin_finish`), the pause version of the rose window (`s40_v3fin_finish`), `s19_s18page4` and the only full-quality finals of s01, s13 and s17 (`v2_finals`) are needed, and scenes load from `out/check/`.
