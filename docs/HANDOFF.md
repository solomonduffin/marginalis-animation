# Handoff: start here
Written 29 December 2026, 16:40, for an agent who remembers nothing. **Solomon has watched version 3 and answered. Your job is version 4: their seven points, and nothing they did not ask for.** Nothing of it is built yet. No go ahead for full quality.

**Read in this order**
1. This file.
2. `docs/SOLOMON.md`: the LAST section is the critique you work on, word for word. Then the rest; Solomon's words outrank every other file, also this one.
3. `research/pass4/`: six reports, one for each group of points: what is on screen now to the eighth of a second, file and line of everything that must change, what breaks, ways to do it, traps. **Read the report before you touch its scenes; it saves hours.** Its "options" are proposals of agents, not wishes of Solomon.
4. **Watch version 3** (command below) with `docs/SCENES.md` beside you, and the pictures in `research/pass4/pictures/`.
5. `docs/DIRECTION.md`, `docs/ACTING.md`, `docs/BUILDER.md`, `docs/SOUND.md`, the pictures in `references/`, and `docs/PROMPT.md` (HOW TO WORK begins at line 39).

## The seven points
Film times are those of `out/film/the_margin_v3.mp4` (10:24). "Reading" is mine where Solomon's words leave room.

| # | Solomon | Scenes | Reading and recommended way | Report |
|---|---|---|---|---|
| 1 | "I don't like the pig transition during 4:37 [...] too silly kid vibes. I do like the Yokai that run through before that" | s28 | The whole last shot goes (12.0 to 14.0 s: sow, rider, the crowd behind her, the black). The parade itself ends the scene: the code holds nine walkers, and the flag goblin, the mallet and the cloth ghost have not yet walked through the picture. By 13.0 s umbrella and lantern are out at the left and the frog is at the edge: choose the cut between 12.5 and 13.0 by looking. Hard cut into s29. A small brown sow with a rider (another drawing) runs in s30 at 4:48.7 and sits on the last page: leave her, but name her on the page for Solomon. **No other creature that runs at the lens** | pig_and_portal.md, A |
| 2 | "The beginning drags just a tad. The scenes could each be shortened slightly" | s01, s21, s22, s23, s24 | 45 s to about 39 s, each a little. No picture merged or dropped | opening.md |
| 3 | not "where the bird lands on the boat and they laugh", nor "where they point and look at the birds during the farming"; yes to "the man drinking water, and the birds flying around" | s21, s23 | The goose leaves the boat: a finished version without it exists (`out/versions/s21_v3fin_finish/scene.py`). In s23 the two men go on working while the flock flies; they must not stand still either. The drinking keeps its length | opening.md |
| 4 | "The intro of the fool could be a bit faster. It also is a bad intro. He trips on a snail and then is sad when people don't look at him? Can we rewrite this a bit?" | s02 | A new small story in the same place, about 5 to 6 s shorter: no fall, no long walk of sorrow; he does something, and the hurt gets a cause. Recommended: THE PAGE BROUGHT BACK (the dog has stolen the poet's page; he tricks the dog with the Marotte, brings the page back, waits for a thank-you, and the book goes up). The man in blue must stay the one who shuts him out (s18 answers it with the daisy), the snail stays a friend. The valley before him (0 to 12.65 s) also loses 1 to 1.5 s: that belongs to row 2, same builder. Target about 26 s | fool_intro.md |
| 5 | "Bring the portal out of view during the angel sequence" | s32 (its end) and s13 | The hole slides out over the top edge while he falls at the end of s32; s13 never shows it. Both scenes together, or it pops at the cut. Length of s13 stays 26 s | pig_and_portal.md, B |
| 6 | the rose window of "the pause [...] was cooler. It was like a fractal where it almost was an optical illusion [...] Now it just speeds through them" | s40 | The pause = `out/film/v3_pause.mp4`, 8:10.96 to 8:23.96 = `history/s40/0531_final.mp4` (proved by comparing pictures; which file they opened is not written anywhere). There the window hangs before the walls of the room it was just inside. Which seconds they mean is not said (see test B). Bring that illusion back and FINISH it: slow, sharp, window in room in window. The endless zoom and the spiral are our ideas for finishing it, not Solomon's. No blur, no whirl, no storm. The pictures of the pause still exist, no long render | rose.md |
| 7 | "The geometer sequence is very cool, but I want it to be longer [...] I liked aspects of it in v1 too. Combine them, build it up, do like 15 seconds of weird void mathematical transformations with no Fool in frame" | s16 | About 15 s before the eye opens: rings, into the hole of the ring torus, the waves and dots of version 1, disc, saddle, spiral, faster forms, the knot that fills the frame, its lines come loose as rings, petals, eye. Most pictures exist | geometer.md |
| 8 | "speed up the end. It takes too long. Just find a natural way to move things along to wrap it up quicker" | s17, s18, s19 | 108 s to about 75 s by overlapping (farewells at once, land drawn while they leave), not by faster gestures. The heart stays: the silence after the crown, the hug, the grey child turning red, the sewing, the daisy, the step into the margin, the snail and the candle | ending.md |

(Solomon wrote seven points. The new introduction of the Fool stands inside their second one; it is a job of its own, so this table has eight rows. Numbers below are rows of this table.)

**What it does to the length** (a sum of proposals, not a target from Solomon): opening -6, s02 -5 to -6, s28 -1, rose +4 to +6, Geometer +11, end -33: about 9:55 instead of 10:24.

## How to begin
**A. Build at once what the words settle:** points 1, 2, 3 and 5 (s28; s21 and s23, then s22, s24, s01; s32 with s13).

**B. At the same time make four quick, silent tests** of what is a matter of taste or not yet solved:
- Fool's intro (4): two rows of small stills, THE PAGE BROUGHT BACK and THE CAP. `scenes/s02/cpu.py` draws them without the graphics card.
- Rose window (6): side by side (1) the pause version itself, 5 to 10 s of `history/s40/0531_final.mp4`, (2) 6 to 8 s of the endless zoom, plain, (3) the same bent into a spiral. With it one question and two pictures from `research/pass4/pictures/`: did they mean `rose_pause_7.25` (the window before its own room) or `rose_pause_8.75` (the room slides into the window)? For (2) and (3) start from `research/pass4/droste_test.py`. **How it bends from plain to spiral without a seam is the one unsolved step.** Measure with `tools/flash.py`: a slow red loop may touch the limit of 3.
- Geometer (7): the order and the tempo, without Blender: plaster forms from `out/frames3d/s16/hi`, rings from `v5`. The waves and dots are a shader that stands only in git (see the report); for a first cut take 4:33.0 to 4:35.4 out of `history/film/1041_the_margin_small.mp4`.
- The end (8): a rough cut of the present finals with ffmpeg at the new times, to feel 75 s.

**C. Then show Solomon** one short page: the tests, one line for each scene with old and new length, and the few real choices. Save their answer word for word in `docs/SOLOMON.md` (never the plan part of the prompt: an agent wrote it). After their yes build 4, 6, 7 and 8, then lengths, temporary sound, mix, whole film, look at it whole, and report.

If Solomon's prompt orders it otherwise, the prompt wins.

**One writer for things that hang together:** all of s02 (first half too); s40 AND s16 (they share the rings; the last picture of s40, clock second 13, stays exactly as it is); s32 AND s13; s17, s18 and s19 in this order; settle s02 before the end is built, because the daisy and the snail pay it off.

**Old orders are dangerous now.** The DIRECTOR.md of every scene named above still holds orders this critique has overruled (the goose, the pointing, "faster and larger", "nothing changes in s13", the old lengths). Each has a notice at its end. Write the new order as the last section, with its last line `longest length N s`, before any builder or workflow starts: the workflows read the LAST section, and render.py refuses a final longer than the last such line.

The workflows also send every builder to `docs/ACTING.md`, and its rules 4 and 5 (one thing at a time, still camera) forbid what the new end needs. The orders for s17, s18 and s19 must say: these two rules do not hold between two different figures or between a figure and the camera, beats may overlap; rules 2 and 3 (a face at least 1 s; move, arrive, hold) stay.

`docs/SCENES.md`, `docs/SOUND.md`, `docs/TEAR.md`, `docs/ACTING.md` and the NOTES.md of these scenes describe version 3 as it was before the critique: the goose, its laughter and broken tune, the sow and her squeal, the hole and its draught in s13, the fall in s40. Where they ask for these, they are out of date. Say so in the note of every sound order too, and correct the pages when the scenes are done.

**Which workflow.** Always give the pass name `v4`: the names v3 and c2 exist and their copies in `out/versions/` would be overwritten.
- Small exact changes (s28, s21, s22, s23, s24, s01): `edit/workflows/finish.js`, args `{"tag":"v4","scenes":[{"id":"s28","note":"CHAOS scene: section 3 of research/pass3/chaos.md instead of the acting rules; tools/chaos.py must pass, acting.py need not"}]}`.
- Rebuilt scenes (s02, s17, s18, s19): `edit/workflows/gauntlet.js`, args `{"pass":"v4","critique":"...","scenes":[{"id":"s02","rounds":2,"note":"..."}]}`; the switches `chaos`, `blender`, `skipBuild`, `after` are explained at its top. `round.js` is the older form; it asks what the Fool feels at every moment, which is wrong for scenes without him.
- The workflows start one builder for each scene, side by side. So for s32 with s13, and for s40 with s16, start ONE agent by hand, allow it both folders in writing, and use gauntlet.js with `"skipBuild":true` only to judge. s17, s18, s19: one run after the other, each only when the scene before is accepted.
- **All three order the builder to export `out/handover/sNN_first.png`. For s21 this must not happen** (join 1 below): write it into the order.

**Test viewers are not Solomon.** They praised the goose, the pointing men and the fall in the rose window, and asked for them. If a stranger asks for these again, do not follow.

## Open questions, asked with version 3, not answered
May the signs on the disc in the ritual (s09) and the O-shaped initial at the end stay; is the licence CC BY-NC-SA 4.0 right; shall new commits use GitHub's no-reply address instead of the e-mail address. Ask again briefly with the next report; none of them blocks the work.

## Decided, do not reopen unless Solomon does
By Solomon: the angel scene (s13) keeps its 26 s ("for now") and the Fool before the rings. By the directors, never contradicted by Solomon: s04 and the calm farmyard at the start of s28 stay; the Fool need not be in s34; the additions in s24 are accepted; in s15 the Marotte is only a drawing that does not answer; the hole itself stays as it is in s15, s17 and s18. **No longer true:** "the opening keeps its length" and "the last page stands 1.5 s longer".

## Still weak in the whole film, not named by Solomon
Do not repair these unasked; they are here so that you do not make them worse.
- 6:26 to 8:05 has many wonders in a row and little of the Fool. Most demons are funny rather than frightening.
- s06: one oval shadow between his feet (1.4 to 7.75 s), leaf jumps at 20.75 s. s07: the glow that calls him is weak on gold.
- Nobody has heard the temporary sound; it is placed by picture and measured only.
- Before a public showing: a proper test for people with photosensitive epilepsy (PEAT or Harding). `tools/flash.py` (limit 3 flashes a second) finds 3.5 to 4 in light in s01, s19, s27, s29, s30, s35, and in red firelight 4 in s28, 5 in s29, 5.5 in s30 and 6.5 in s27: clearly over the limit.

**When Solomon gives the go ahead for full quality:** `edit/quality.json` to "full"; measure one frame of each Blender scene first; scenes that lie inside one another as pictures must be rendered in the order of the joins below.

## Low render settings until Solomon says go ahead
Solomon, 27 December: "definitely use lower render settings until I give the go ahead". One switch does it: **`edit/quality.json` says "draft". Only Solomon's own clear go ahead changes it to "full".** Finishing the build is not a go ahead, and neither is an agent's opinion.
- `render.py --final` still writes `out/scenes/sNN.mp4` at 1920 x 1080, so that all joins fit, but without supersampling (a quarter of the pixels). Stills with `--at` likewise. `edit/film.py` encodes fast.
- **Blender does not obey by itself.** In every Blender script: `import sys; sys.path.append('kit'); from quality import cap; W,H,SPP=cap(1920,1080,160)`. In draft that gives 1280 x 720 and at most 64 samples. While you work use less: 960 x 540. The test scripts of pass 3 take their size at the top or as arguments, and several have a `still` mode at 1920 x 1080 with 128 to 160 samples: do not use it for films. The Stave (`out/check/colossus/etch.py`) takes `--w --h --ss`: at most 1280 720 with ss 2.
- **s01, s13 and s17 in `out/scenes/` are still the full-quality finals of 24 December** (the only copies: `out/versions/v2_finals/`, never overwrite those). A new final at draft settings makes them softer. That is right, but tell Solomon in the report. Shorten s01 last; if the softer picture is not worth 0.75 s, leave it at 8.5 s until the go ahead and say so.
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
| **Pass 4**, from 29 December | The seven points above | nothing built yet |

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
| **Watch the whole film** | `mkdir -p out/frames; for i in $(seq 0 15); do t=$((i*40)); .venv/Scripts/python.exe tools/frames.py out/film/the_margin_v3.mp4 --t0 $t --t1 $((t+40)) --every 0.5 --cols 8 --w 236 -o out/frames/v3_$(printf %02d $i).jpg; done` (16 sheets, labels in seconds: 4:40 is 280) |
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
  9. s40 to s16: the rings are one clock through the cut (clock second 13). s16 plays its own copy, `out/frames3d/s16/v3r/`, made by `scenes/s16/bake_rings40.py` from `tl.py` and `rings.py` of s40. Never delete `out/frames3d/s40/g/` (the pictures of the pause), `g3/` or `ringse/`.
  10. s16 to s18: the spark goes into his breast at torso pixel (330,330), where s18 has the open seam. If one moves, move the other.
  11. s17 to s18: s18 loads the code of s17. If s17 changes, render s18 again.
  12. s18 to s19: after a new s18 `scenes/s19/keep18.py`, final of s19, `scenes/s19/join.py`. keep18.py also copies the code of s17, s02, s12 and s13, so these must be finished first.
  13. s02 to s18, s19 and s27: s18 (`val18.py`) and s27 (`crumple27.py`, `scene.py`) run `scenes/s02/scene.py` live. New things of s02 go into `act2.py`; keep the names in `scene.py` and the picture at second 0. After a change test one still of s27 and one of s18.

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

**Only on this laptop, not in git** (Solomon has said that they keep their own backups; the rigs in `out/check/` and the demons are newer than that, so assume no copy)**:** `history/film/1080p/the_margin_v1.mp4` (version 1 at full size), `out/scenes/` (39 finals: the 34 of version 3 and the 5 scenes that left the film), `out/film/`, `out/frames3d/` (Blender frames, many hours of work), `out/handover/`, `out/versions/s19_s18page4/` (code s19 needs), `assets/cut/`, `assets/plates/` and `assets/tex/` (all cut-out art, and the paper texture of every frame; no script makes that one, and the engine gives no error when it is missing), `research/raw/` and `audio/raw/` (downloaded scans and recordings), `references/`. Look twice before deleting anything there. Also `.venv/` (packages in `requirements.txt`; Python 3.12, torch for CUDA 12.4), `tools/bin/` (Blender 4.5.18) and `tools/models/` (big-lama, fills holes). Safe to delete: `out/texcache/` and `audio/raw/.cache/` (made again when needed). **In pass 4 delete nothing in `out/versions/`, `out/frames/c3/` and `out/check/`:** the s21 without the goose (`s21_v3fin_finish`), the pause version of the rose window (`s40_v3fin_finish`), `s19_s18page4` and the only full-quality finals of s01, s13 and s17 (`v2_finals`) are needed, and scenes load from `out/check/`.
