# Handoff: start here
**27 December 2026, 12:40: version 3 is mostly built and paused. Read `docs/RESUME.md` first; where it differs from this file, RESUME.md is newer.**

Written 27 December 2026, 00:30, for an agent who remembers nothing. **The research of the third pass is finished, the changelist is accepted, and nothing of version 3 is built yet. Your job is the build.**

**Read in this order**
1. This file.
2. `docs/PROMPT.md`, the first prompt, whole. **HOW TO WORK begins at line 39** (the heading has a typing error, "HOW TO WORKro") and goes on with RENDERING (49), THE GAUNTLET (59) and ALWAYS HAVE A FILM (66). Solomon asked for this by name. How it applies today is in the next section.
3. `docs/SOLOMON.md`, all of it. Solomon's words outrank every other file. The third pass begins at "26 December 2026, 17:44".
4. `history/CHANGELIST_version_3.md`: the accepted list, with the plan file for every scene.
5. **Watch version 2** (command below), then the moving tests in `research/pass3/img/*.mp4` and the pictures beside them.
6. `docs/DIRECTION.md`, `docs/ACTING.md`, `docs/BUILDER.md`, the table at the top of `docs/SCENES.md` (version 2), and the pictures in `references/`.
7. `research/pass3/chaos_plan.md` and `chaos.md` section 3. The other reports of pass 3 when you come to their scenes.

## Low render settings until Solomon says go ahead
Solomon, 27 December: "definitely use lower render settings until I give the go ahead". One switch does it: **`edit/quality.json` says "draft". Only Solomon's own clear go ahead changes it to "full".** Finishing the build is not a go ahead, and neither is an agent's opinion.
- `render.py --final` still writes `out/scenes/sNN.mp4` at 1920 x 1080, so that all joins fit, but without supersampling (a quarter of the pixels). Stills with `--at` likewise. `edit/film.py` encodes fast.
- **Blender does not obey by itself.** In every Blender script: `import sys; sys.path.append('kit'); from quality import cap; W,H,SPP=cap(1920,1080,160)`. In draft that gives 1280 x 720 and at most 64 samples. While you work use less: 960 x 540. The test scripts of pass 3 take their size at the top or as arguments, and several have a `still` mode at 1920 x 1080 with 128 to 160 samples: do not use it for films. The Stave (`out/check/colossus/etch.py`) takes `--w --h --ss`: at most 1280 720 with ss 2.
- Working films: `edit/film.py build --draft` (960 x 540, about 2 minutes).
- Do not render an unchanged scene again. The finals of version 2 stay as they are.
- One single frame at full settings, to measure its time (HOW TO WORK asks for that), is allowed: `--ss 2`, or one Blender still. Multiply and write the result down; do not render the scene.
- Slowest by far at full size, seconds a frame: All his days 19, rose window 13, Loom 9, Two doors 9, solid Fool 6 to 8.

## HOW TO WORK, applied to this pass
Still valid, word for word: you are the director and alone own story, palette, characters, transitions and edit; each builder owns one scene; shared things first; rough cut before polish; picture before sound; one graphics-card job at a time through the queue, about two heavy processor jobs beside it; measure one frame before you commit to a 3D scene and simplify it above 45 minutes; keep image frames so that a crash can resume; 15 GB free; **the gauntlet for every new or changed scene**; a fresh critic for the whole film every two hours; a playable film at all times; notes and a commit after each scene; `date` at the start and often.

Changed since:
- The 10-hour clock with its hour marks, and the length of 6 to 7 minutes, belong to the first night. Now: work without stopping until the changelist is done and Solomon's eyes are needed ("work continuously until the changes are complete and you need my eyes again. 4-8 hours"), about 10:41 of film.
- "Ask me your questions now": they are answered. Decide, and write the decision down. Ask only if something would change the accepted list or cannot be undone.
- "Final quality" for the first scene means: finished work at draft settings. No full-quality final at the end either.
- Agents and the workflows in `edit/workflows` are allowed for this build. Solomon: "After we have brainstormed, and you have finished your research and I've approved the changelist, you may use agents and the workflows in edit/workflows".
- The gauntlet was not kept in pass 2: a stranger who retells the story took its place, and s21 to s25 have no benchmark. Do both now. Give every new scene a benchmark picture in `edit/bench.json` before it is built, compare blind with `tools/blind.py` (its first lines say how), at most four rounds.

## The film in five lines
"The Margin": a wordless animated film of paper puppets cut from real medieval art. A Fool who wants to be seen finds the golden Compass that drew the world. It takes him over, he makes the world perfect and breaks the page. Everything from outside pours in through the hole, and each try to close it makes it worse. Three times a hand is offered to him; the third time he lets go of the Compass. With thread, a friend and many hands he sews the page shut, and steps out into the margin.
Public, non-commercial, no words. Repository: github.com/solomonduffin/marginalis-animation (public, so nothing private goes in). Work on the branch `claude/project-thread-fvrvm8`; open no pull request unasked.

## Where we have been
| | What Solomon asked | What came out |
|---|---|---|
| **Pass 1**, 23 to 24 December | The first prompt | Version 1: 6:16, 19 scenes. Git tag `version-1`, small copy `history/film/1041_the_margin_small.mp4` |
| **Pass 2**, 24 December | Too fast and unclear; longer beginning | Version 2: 9:20, 24 scenes. Git tag `version-2`, small copy `history/film/2137_the_margin_v2.mp4` |
| **Pass 3**, since 26 December | Clear now, but too calm. Livelier opening; chaos the moment the portal opens; then a climb from 2D to 3D to 4D; no stone giant | Two rounds of research, tests, the accepted changelist. **No scene changed** |

The handoff of pass 2, with its table of the first critique and the weak points of version 2, is `git show 04f5e39:docs/HANDOFF.md`. The two critics of version 2 who measured energy and strangeness: `docs/views/pass3_blind_*.md`.

## The build: order that puts the risks first
Scene numbers s26 to s40 are proposed in the changelist. Old scenes that leave (s10, s11, s12, s14, s25) go into `"skip"` in `edit/film.json` only when their replacement is there. **Never delete their folders or cut art:** s15, s18 and the new scenes load from them.

1. **Set up.** `tools/keepawake.ps1` in the background; look at `python tools/status.py`; `date`. The copy of the 24 finals of version 2 is in `out/versions/v2_finals/` already.
2. **Shared tools and drawings.** The current and the islands: a crowd that flows along a line, with one table per scene (chaos.md section 8, chaos_plan.md section 4). His palm to the front for STOP. The paper devil with four faces. The crumpling sheet. Joints for the demons that stay longer in the picture.
3. **The two untried movements:** the valley crumpling like paper (s27, shot 2c) and the flight along the river of devils (s30, shot 5a). Rough, small, moving. If one fails, find another way now, not at the end.
4. **One scene as the standard.** Suggested: the burst (s26). Through the gauntlet, before the others are given out.
5. **Rough cut of the whole new film early,** with the tests of pass 3 as stand-ins and plain cards where nothing exists. Judge length and order, then give out the scenes.
6. Chaos scenes and the opening (2D, quick to render). In parallel the 3D scenes, one render at a time.
7. The trippy part. **The Geometer's new first half has no picture yet:** make a still early.
8. Hidden events last, starred ones first, as many as each picture bears. Running jokes whole or not at all.
9. s18 and s19 last, each in one go, because they collect what the others made.
10. Whole-film critics, one finishing round, temporary sound, version 3, documents, memory.

If time runs short: Two doors goes first, then the Loom.

## What the tests taught, scene by scene
Only what must be repaired or known. The full reports are in `research/pass3/`.
| Scene | Known weak points and duties |
|---|---|
| s21 to s24, s02 | `research/pass3/life.py` measures a dying picture. The older, livelier code of s23 is `git show 9fb03b0:scenes/s23/scene.py`. **Frame 0 of s21 must stay the untouched painting** (join with s01). In s02 put the roof into `act2.py`, or s18 changes too |
| s08, s09 | Only the nose of the possessed king in close shots (about 3:32 and 3:44 of version 2). An AI critic had warned that nose, ring eyes and dividers can recall hostile caricatures. Yellow crazed eyes stay |
| Chaos, all | Demons from all cultures, European ones only a third; the yokai come as a group with the barn. One main event at a time; his only cold light; no two hits closer than 4 s. The rules of chaos.md section 3 replace some acting rules **only here**. The demons are single poses. Line drawings look flat beside painted ones when near. Four pale Siyah Qalam figures turn grey when small. No joke with Pazuzu, Lamashtu or the Sri Lankan masks; leave the masks out if in doubt. The ox-headed giant (R10) is missing: use `sq_antler_big` or `in_dog_dragon`. Also missing: sieve, real broom, two-handed saw, more black skaters, a large claw or wing for wipes, black windmills |
| | chaos_plan.md was written before the cuts were finished. Before the hidden events, go through its list with `assets/cut/hell3/index.json` and `assets/cut/demons3/index.json` (field `plan` holds event numbers) |
| s26 | The Reader slides out of the tear in place of the stone hand (aliens.md section 4) |
| s27 | The burning land `assets/plates/hell3/` (seven layers, `layers.json`) has soft filled places: not for close views |
| s33 | Design 2, "the Quire". Its first picture must take over **the paper sun at the end of s13** (`SUN` in `scenes/s13/scene.py`), as s14 did. The tree was a 332-pixel scan and goes soft: take a larger one. The sheep's leaf is too quick. Render the being alone on a transparent ground over the real scene. Every plane that can be emptied needs a second picture of bare vellum. The hand: palm too dark; the closing fist exists only as a still |
| s34 | Only a still. Needs a frame loop, the holes computed again for each pose of the hand, and a village that lives. The hand is curious, it does not offer |
| s35 | Crowded; two rocks look like posts; the Fool is missing for scale; nobody has looked why it is slow |
| s15 | Its first seconds copied the sky of s14; now it follows the Loom. Its last picture, the ball, is where the Stave begins: keep it (`out/handover/s15_last.png`) |
| s36 | 14 s exist as a draft; make it 15 and give the second to the swing. Close the holes before the ink dries, instead of a cross-fade. Crop the initial so that it cannot be read as a letter D. Its last bar line is the Fool seen edge-on in s37 |
| s37 | The rig: `out/check/solid/README.md`. Eyes flat from the side, hands smooth when close, he cannot sit |
| s38 | Only a still. Begin with one door, so that plain rings are seen first. The least surprising scene: it needs its movement |
| s39 | The right half is empty in mid-flight; the net of slats is too regular; the earlier selves should get younger |
| s40 | The path through the doors is planned, keep it. Turn too fast: give it 7 to 8 s. Fine glass shimmers at half size: that is the size, do not repair it |
| s16 | New 0 to about 9 s, from the Geometer that exists. No Fool until the eye finds him. The last eye is made of rings and the disc of the Stave (the plan still says lobes of the glove). His shadow on the vellum opens its eyes: that is his way back to ink. The giving from 7:18 of version 2 on stays |
| s18, s19 | The Reader goes home in the giant's place. The bakes for the great ones and `scenes/s19/keep18.py`: see Traps |

**Limits.** No words or readable letters. Holy figures of living religions are awe, never jokes or monsters; no caricature of a people. Painted nudity in old art is fine with Solomon; nothing sexual, no gore. Real scans first, no generated figures. Every source through `tools/fetch.py`, which logs it. Solomon: "Go ahead and download anything you want ... You don't need my permission."

**Downloads still missing** (nice to have, not needed): judgment_bruges, swanenburg_boat, mandijn_haarlem, two by Saftleven, brueghel_underworld, limbourg_fall, mandijn_fire. The server refused large files after a few. `bash out/check/hell3/slow.sh` in the background fetches one at a time with long waits and skips what is there (look in `research/raw/hell3/` first; some of these may have arrived).

## What must not get lost
Solomon loves: the low frame rate; the winter picture; the birds in November; the angels; the many-headed god; the purple portal; the horn that blows the stars off; the mathematical Geometer; "all of the weird characters, the colors, and the backgrounds"; and of the new ideas the paper devils ("LOVE it"), hell landing on the valley, the river of devils, the Reader, All his days, the rose window. The clear, slow story moments of version 2 stay clear and slow.

- Pacing and clarity in story moments, chaos in the chaos. "Some scenes are longer drawn out than they need to be."
- "I'd rather see 15 superb scenes than 30 decent ones." New scenes must "live up to the quality of the rest".
- The Fool need not be on screen all the time.
- Sound: "I'll do a sound pass once we've finalized the film." Until then basic temporary sounds.
- Figures at about 8 poses a second, beings from outside at a smooth 24.
- Commit often. Keep `history/` growing. `references/` is copyrighted and private: never committed, never on screen. Sources marked `"use": "refonly"` never on screen.
- The gold eyes, the three offered hands (angel, Reader, Geometer), the one tear (`docs/TEAR.md`).

**Still open for Solomon, not urgent; ask them together with version 3:** may the signs on the disc in the ritual (3:35) and the O-shaped initial at the end stay; is the licence CC BY-NC-SA 4.0 right; shall new commits use GitHub's no-reply address instead of the e-mail address.

## How a pass runs (this worked last time)
1. to 3. Critique saved, turned into measures and rules, changelist accepted: done for this pass. "Learned the hard way" in the NOTES.md of a scene says what was tried and thrown out. Do not bring back: he measures hands or nails with the Compass (s13, s14); a flap of sky or a tug of war over the hole (s10); a zip and a gold seam (s15); the mirror without a face (s08); the violet solid (s04); a daisy that rises out of the hole alone (s17).
   For the scenes of the chaos the order must say: chaos.md section 3 replaces the acting rules named there, and `tools/acting.py` need not say PASS. The workflows send every builder to docs/ACTING.md, and a builder who follows it there makes the chaos calm again.
4. Write an order for every scene as the LAST SECTION of `scenes/sNN/DIRECTOR.md`: one feeling, the beats with times, the one picture that must stay in memory, what goes out for it, first and last frame, and as its last line `longest length N s` (render.py refuses a longer final; the old limits of version 2 are still in the files, so every changed scene needs a new last line). Shared things first (a puppet, the tear).
5. `edit/workflows/round.js`: for each scene a builder, then a viewer who knows nothing about the film and says what they understood, then a repair, twice. **That stranger is the best instrument we have.** Never tell them the story or the critique. They always find something: stop when it is clear, and write ACCEPTED into DIRECTOR.md.
6. A whole draft film as early as possible (last time after three hours), then `edit/workflows/view_film.js`: a stranger, an editor and an auditor with Solomon's points. Only they notice what goes wrong between scenes.
7. `edit/workflows/finish.js`: one small, exact order for each scene that still has a fault. Then **view the whole film once more**; last time there was no time left for that.
8. `edit/workflows/temp_sound.js` only for accepted pictures, then lengths, mix, film, joins, credits, commit. Bring this file, `docs/SCENES.md` and the memory up to date, write a diary of the pass into `history/`. The first lines of `history/README.md` are written by `index()` in tools/history.py: add the new version there.

What it costs, measured in pass 2 (minutes of an agent's time for one scene, median): build 42, stranger 4, repair 48, second repair 60, exact finishing order 36, sound 7. Nine builders side by side were fine; more made the laptop crawl. For the 2D scenes the graphics card is not the bottleneck: all 24 finals of version 2 together took about 35 minutes. The new Blender scenes are different. Plan for a usage limit of three hours.

New scenes: s21 to s24 worked best because each was made from ONE large painting, taken apart into layers, with three or four quiet movements (`"new": true` in round.js; docs/BUILDER.md). Numbers for the new scenes are in history/CHANGELIST_version_3.md (s20 was never used). Put `["s26", 8.5, "Name"]` at its place in `edit/film.json`, write `scenes/s26/DIRECTOR.md`, and `[]` into `audio/cues/s26.json`, or some sound tools stop with an error. Do not put it between s01 and s21: the book dives into the first frame of s21. The cuts from s21 to s22, s23, s24 and s02 are hard cuts with nothing to match.

Read an agent's report with doubt and look at the picture yourself. Reports say "done" for things that cannot be seen on the screen.

## Commands
Run from the project folder in Git Bash. Python is `.venv/Scripts/python.exe`.

| To | Command |
|---|---|
| **Watch the whole film** | `mkdir -p out/frames; for i in $(seq 0 13); do t=$((i*40)); .venv/Scripts/python.exe tools/frames.py out/film/the_margin_v2_small.mp4 --t0 $t --t1 $((t+40)) --every 0.5 --cols 8 --w 236 -o out/frames/v2_$(printf %02d $i).jpg; done` (14 sheets, labels in seconds: 4:40 is 280) |
| Look at a scene | `python tools/frames.py out/scenes/s09.mp4 --every 0.5 --cols 8 --w 236 -o sheet.jpg` (or `--at 3.25 -o frame.png`). **One sheet holds at most 80 frames** |
| Start a workflow | The Workflow tool with `scriptPath` = the full path of `edit/workflows/round.js` and `args` as a JSON object, for example `{"pass":"v3","critique":"...","scenes":[{"id":"s25","note":"...","rounds":2}]}`. The args of each script stand in the comment at its top |
| Test pictures of a scene | `python render.py s09 --at 1.5,4,9.2` and `--strip 3.0` |
| The final of a scene, **at draft settings until the go ahead** | `python render.py s09 --final` (most take under two minutes, s15 about six; it waits in the queue for the graphics card) |
| Is the acting readable? | `python tools/acting.py s09` |
| Lengths into the film | `python tools/lengths.py` |
| The sound | `python audio/mix.py`; moved picture: `python audio/retime.py`; does it land: `python audio/sync.py`; loudest moments: `python audio/loud.py` |
| The film | `FILM_FAST=1 python edit/film.py build --draft --name NAME` (960 x 540, about 2 minutes; without `--draft` 1920 x 1080, 16 minutes in version 2) |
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
- A scene's first and last frames must match its neighbours (`out/handover/`). **Nine joins of version 2 are more than a picture.** Version 3 changes numbers 4, 5, 8 and 9 (s11, s12 and s14 leave; s13 now follows s32 and is followed by s33; s15 is followed by s36, and s16 follows s40); the rest hold:
  1. s21 to s01: the first frame of s21 is painted on the book page of s01. If it changes, render s01 again.
  2. s02 to s03: if the last frame of s02 changes: `render.py s03 --at 0`, `scenes/s03/fit_in.py`, final of s03.
  3. s05 to s06: the last picture of s05 is a painted cloth in s06. Bake it again with `scenes/s06/bake_cloth.py` (the still is taken at 22.458).
  4. s11 to s12: s12 rolls up the end of s11. After every new final of s11: `touch out/handover/s11_tail/*.jpg`, then the final of s12.
  5. s14 to s15: the last sky of s14 is copied as `SKY14` in `scenes/s15/scene.py`.
  6. s17 to s18: s18 loads the code of s17. If s17 changes, render s18 again.
  7. s18 to s19: after a new s18 `scenes/s19/keep18.py`, final of s19, `scenes/s19/join.py`.
  8. s15 to s16: s16 opens with its own copy of the folded ball. If the last frame of s15 changes: `scenes/s16/solid.py`, then the first 3D frames of s16 and its final.
  9. (s32 is made from the end of s12: it follows s31 now, so take out the rolled-up picture of s11.) s12 to s13: the stars at the end of s12 are made from the sky of s13. If that sky changes: `scenes/s12/bake_stars.py`, then the final of s12.

  The great ones in s10 (4:05 to 4:12) and s18 (8:06 to 8:15) are copies from s12, s13, s14 and s16. In version 3 the Reader takes the place of the stone hand in both. The scripts for the copies: `scenes/s10/bake_six.py`, `bake_six2.py`, `scenes/s18/bake_hand.py`, `bake_great.py`.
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
| **`out/check/solid`, `reader`, `colossus`, `dim`, `alien`, `chaos`, `hell3`** | The working rigs of the third pass, with textures and meshes. The scripts name these paths, so use them where they are and move them into the scenes when these are finished. **Only on this laptop** |
| `assets/cut/hell3/`, `assets/cut/demons3/` | 293 cut demons, machines and props, each folder with `index.json`; `hell3/tint/` holds coloured engravings |
| `history/` | For Solomon: how the film grew. `render.py --final` adds to it by itself |

Everything that was removed on 26 December and was in git can be brought back: `git show version-2:PATH`.

**Only on this laptop, not in git** (Solomon has said that they keep their own backups; the rigs in `out/check/` and the demons are newer than that, so assume no copy)**:** `history/film/1080p/the_margin_v1.mp4` (version 1 at full size), `out/scenes/` (the 24 finals), `out/film/`, `out/frames3d/` (Blender frames, many hours of work), `out/handover/`, `out/versions/s19_s18page4/` (code s19 needs), `assets/cut/`, `assets/plates/` and `assets/tex/` (all cut-out art, and the paper texture of every frame; no script makes that one, and the engine gives no error when it is missing), `research/raw/` and `audio/raw/` (downloaded scans and recordings), `references/`. Look twice before deleting anything there. Also `.venv/` (packages in `requirements.txt`; Python 3.12, torch for CUDA 12.4), `tools/bin/` (Blender 4.5.18) and `tools/models/` (big-lama, fills holes). Safe to delete at any time: what is IN `out/frames/` (keep the folder itself, scripts save test pictures there), `out/texcache/`, `audio/raw/.cache/` (all are made again when needed), and the copies in `out/versions/` once a pass is finished, **except `s19_s18page4`**. **`out/check/` is NOT safe to delete in this pass:** the rigs of version 3 are in it. `out/versions/v2_finals/` stays until Solomon has accepted version 3.
