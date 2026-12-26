# Handoff: start here
Written 26 December 2026, after the second pass, for an agent who remembers nothing. Solomon is about to give the second critique, which starts the third pass.

**Read in this order:** this file, `docs/SOLOMON.md` (everything Solomon has said, word for word), `docs/SCENES.md` (what is on screen, minute by minute), `docs/DIRECTION.md` and `docs/ACTING.md`. `docs/PROMPT.md` is the first prompt; its section on how to work still holds. Watch the film before you judge anything: `out/film/the_margin_v2.mp4` (you see it as sheets of frames: `tools/frames.py`).

**For Solomon, to start a new chat:** paste this and add your notes.
> This is the third pass on The Margin. Read docs/HANDOFF.md first and follow its reading order, then watch version 2. Below is my second critique; my notes outrank everything else. Save them word for word, turn them into a changelist by scene and show it to me before you change anything.

## The film in five lines
"The Margin": a wordless animated film of paper puppets cut from real medieval art. A Fool who wants to be seen finds the golden Compass that drew the world. It takes him over, he makes the world perfect and breaks the page. Everything from outside pours in through the hole, and each try to close it makes it worse. Three times a hand is offered to him; the third time he lets go of the Compass. With thread, a friend and many hands he sews the page shut, and steps out into the margin.
Public, non-commercial, no words. Repository: github.com/solomonduffin/marginalis-animation (public, so nothing private goes in).

## Where we have been
| | What Solomon asked | What came out |
|---|---|---|
| **Pass 1**, 23 to 24 December, 16 hours on the clock | The first prompt: 6 to 7 minutes, three acts, museum quality, marionettes from real scans, a rift with everything from demons to mathematics | Version 1: 6:16, 19 scenes. Git tag `version-1`, small copy `history/film/1041_the_margin_small.mp4` |
| **Pass 2**, 24 December, 9 h 20 on the clock, 4 of them lost to a pause and a usage limit | The first critique. In short: loves the look; everything too fast and unclear, above all the Fool's feelings; portal, giant, mirror and ending not understood; longer beginning; no real sound yet | Version 2: 9:20, 24 scenes. Git tag `version-2`, small copy `history/film/2137_the_margin_v2.mp4` |

The diaries of both passes are in `history/`. You do not need them to work.

## Where we are
**Version 2 is complete and playable, and Solomon has not commented on it yet.** All 24 scenes are rendered at 1080p. The sound is temporary and nobody has ever listened to it; it was only measured.

**The first critique, point by point.** The verdicts are those of an AI viewer who checked a late draft against the critique (24 December, 20:20). After that nine scenes were changed once more (s04, s07, s09, s10, s11, s14, s15, s18, s25) and nobody has watched the whole film since. Solomon's eye decides, not this table.

| Solomon's point | Now in the film | Verdict on the draft, and what was done after it |
|---|---|---|
| Feelings flip, movements too fast to follow | One feeling a shot, faces held, move then hold (docs/ACTING.md) | Partly, most of the way. The middle was still crowded; events were taken out of s10 and s25 |
| The Fool's introduction | 0:59 to 1:16: walks in, trips, performs, nobody looks, one long hurt face | Solved |
| Longer beginning, daily life | Four pictures of the year, 0:08 to 0:45, then the valley | Solved. An AI editor wanted them shorter; kept, because Solomon asked for time in them |
| The mirror | 3:24: he sees who he was; the old Fool begs with an open hand; the king wipes him out | Solved |
| The ritual | 3:35: he draws his circle round the whole page and breaks through it | Partly: why he does it was unclear. After it: a close view of his greedy golden face |
| Yellow, crazed eyes, then "what did I do" | Gold from the throne to 3:52, then the gold breaks out of his eyes | Solved. After it: the terror is held three seconds |
| The portal, more pushing through | 3:50 to 4:36: shapes under the page, the tear, five beings, he shuts it, it bursts wider, hell's mouth | Solved |
| Demonic chaos first | Hell's mouth and the horned devil (4:20), the demons' hour (s25, 4:36, new) | Solved in kind, only partly in strength: too many jokes. After it: two jokes fewer, the swallowed house twice as long |
| Everything relates back to the portal | The same hole hangs in almost every later world, creatures climb out of it | Solved |
| The hand offerings | Angel 5:51, giant 6:17, Geometer 7:03, staged alike; at 8:15 HE offers his hand | Angel and Geometer solved, giant partly. After it: the tower breaks while the palm waits; close view of him choosing the Compass |
| What he does with the Compass | After the tear it means one thing: trying to close the hole | Partly: why the strangers in s12 turn to blank paper, and the folding in s15. After it: s15 rebuilt, s12 not |
| The hole at the end is a different hole | One tear in the whole film (`kit/tear.py`) | Solved |
| Nothing is healed at the end | The great ones go home, the small stay, the hole is sewn, colour and people come back | Solved |

**Weak points we know of** are listed with film times in `docs/SCENES.md`. The worst: he is small and stiff on the rising land at 6:54; the giant looks like an older, smaller drawing for the first three seconds of 6:17; his sleeves change between red robe and bare blue arms from 4:04 to 5:51; he hangs in the air while he sews (8:29); the devil's grip on the cap at 4:40 does not convince; at the decision of the whole film, his step into the margin (8:52), his face is tiny.

**Questions waiting for Solomon**
1. Do two things break "no words"? The signs on the disc in the ritual (3:35), and the ornamental initial shaped like an O round the jewel at the end (s18, s19). Both were left in.
2. Are the four opening pictures the right length (8.5 to 11 seconds each)?

## Where we are going
**Solomon says it. This section is empty on purpose.** When the critique comes: first save it word for word at the end of `docs/SOLOMON.md`, then turn it into a changelist by scene, show it, and wait for the answer (that is how Solomon wanted it last time: "Turn them into a changelist by scene and show it to me before you change anything").

What Solomon has already said about the order of things:
- Pacing and clarity first. "Don't add new scenes until you feel much more confident in the pacing and clarity." Then more scenes at the beginning, and "some more demonic chaos scenes after the portal opening". Version 2 has four new pictures at the beginning and one demon scene; whether that is enough is Solomon's call.
- "I'll keep critiquing before we do a full render of the final film." Mixed resolutions are fine until then.
- Sound: "I'll do a sound pass once we've finalized the film." Until then only basic temporary sounds for what changes.
- Length is free: "My initial timing limit was for just limiting the initial draft."

## What must not get lost
Solomon praised: the general motion and the low frame rate; the beginning; the angel sequence; the many-armed god ("the Buddhist god"); the mathematical structures; the look of the purple portal; the horn that blows the stars off the sky; the weird characters, colours and backgrounds. "Don't dumb it down, find a good balance."

Standing rules: no words or letters anywhere. Real scans first; AI models only to cut out, fill holes and extend backgrounds. Every source logged with its licence; sources marked `"use": "refonly"` never on screen; `references/` is copyrighted and private and is never committed. One graphics-card render at a time, through the queue. At least 15 GB of free disk. Commit often. Keep `history/` growing. Holy figures of living religions are awe, never jokes or monsters. No gore, nothing sexual.

## How a pass runs (this worked last time)
1. Save the critique word for word. Watch the film at the places it names, with your own eyes. Make a safe copy of the finals.
2. **Turn the critique into something you can measure** before you give orders. "Too fast" became "426 changes of face in 240 seconds", then a rule (docs/ACTING.md), then a tool that says PASS (`tools/acting.py`). Builders then argue with the tool, not with taste.
3. Changelist by scene, in plain words: what Solomon will see, not how it is coded. Name what is NOT changed. Wait for the answer.
4. Write an order for every scene as the LAST SECTION of `scenes/sNN/DIRECTOR.md`: one feeling, the beats with times, the one picture that must stay in memory, what goes out for it, first and last frame, and as its last line `longest length N s` (render.py refuses a longer final). Shared things first (a puppet, the tear).
5. `edit/workflows/round.js`: for each scene a builder, then a viewer who knows nothing about the film and says what they understood, then a repair, twice. **That stranger is the best instrument we have.** Never tell them the story or the critique. They always find something: stop when it is clear, and write ACCEPTED into DIRECTOR.md.
6. A whole draft film as early as possible (last time after three hours), then `edit/workflows/view_film.js`: a stranger, an editor and an auditor with Solomon's points. Only they notice what goes wrong between scenes.
7. `edit/workflows/finish.js`: one small, exact order for each scene that still has a fault. Then **view the whole film once more**; last time there was no time left for that.
8. `edit/workflows/temp_sound.js` only for accepted pictures, then lengths, mix, film, joins, credits, commit. Bring this file, `docs/SCENES.md`, the diary for `history/` and the memory up to date.

What it costs, measured in pass 2 (minutes of an agent's time for one scene, median): build 42, stranger 4, repair 48, second repair 60, exact finishing order 36, sound 7. Nine builders side by side were fine; more made the laptop crawl. The graphics card is not the bottleneck: all 24 finals together take about 35 minutes. Plan for a usage limit of three hours.

New scenes: s21 to s24 worked best because each was made from ONE large painting, taken apart into layers, with three or four quiet movements (`"new": true` in round.js; docs/BUILDER.md).

Read an agent's report with doubt and look at the picture yourself. Reports say "done" for things that cannot be seen on the screen.

## Commands
Run from the project folder in Git Bash. Python is `.venv/Scripts/python.exe`.

| To | Command |
|---|---|
| Look at a film or scene | `python tools/frames.py out/scenes/s09.mp4 --every 0.5 --cols 8 --w 236 -o sheet.jpg` (or `--at 3.25 -o frame.png`) |
| Test pictures of a scene | `python render.py s09 --at 1.5,4,9.2` and `--strip 3.0` |
| The final of a scene | `python render.py s09 --final` (most take under two minutes, s15 about six; it waits in the queue for the graphics card) |
| Is the acting readable? | `python tools/acting.py s09` |
| Lengths into the film | `python tools/lengths.py` |
| The sound | `python audio/mix.py`; moved picture: `python audio/retime.py`; does it land: `python audio/sync.py`; loudest moments: `python audio/loud.py` |
| The film | `FILM_FAST=1 python edit/film.py build --name NAME` (about 16 minutes; with `--draft` about 2) |
| Look at every cut | `python tools/joins.py out/film/NAME.mp4` |
| Save a stage for Solomon | `python tools/history.py add FILE "one line"` |
| Credits | `python tools/credits.py` (stops if a picture or sound is not cleared) |
| What is running | `python tools/status.py`, `python tools/crew.py` |
| Commit and push | `bash tools/commit.sh "message"` (refuses private files and files over 40 MB) |

## Traps
- **You cannot send messages to agents inside a workflow.** Add a section to the scene's DIRECTOR.md: render.py prints THE BRIEF HAS CHANGED at the next job.
- One writer per scene. Never touch a scene that has a builder, never let two workflows hold the same scene.
- Every repair makes a scene longer. Hold the length line.
- A scene's first and last frames must match its neighbours (`out/handover/`). Two joins are more than a picture: the first frame of s21 is painted on the book page of s01, and s19 begins on the last page of s18 (after a new s18: `scenes/s19/keep18.py`, final of s19, `scenes/s19/join.py`). s12 shows the end of s11 under its first second: before a new final of s12 run `touch out/handover/s11_tail/*.jpg`.
- After any new final: `tools/lengths.py`, or the sound of every later scene is shifted.
- s01, s15, s16 and s19 play frames made in Blender (`out/frames3d/`). A new camera or new 3D there costs hours; new figures in front of them do not. Use `tools/blend.py`: the other Blender on this laptop renders silently on the processor.
- Some old-looking files are alive: `scenes/s21/scene0.py`, `scenes/s17/scene_v1.py`, `scenes/s18/scene_v1.py`, `scenes/t_villagers/`, `t_drolleries/`, `t_heavenhell/`, `t_page/`, `t_world/`, `t_arm/build_fist.py`. The clean-up of 26 December kept what is needed; do not tidy on suspicion.
- `assets/cut/_inputs/` holds the pictures that some `bake_*.py` scripts start from.
- To stop for power or internet: `date > logs/PAUSE`; no new render starts until the file is deleted. For a long unattended run start `tools/keepawake.ps1` (keeps the laptop awake for 11 hours) and stop it at the end.

## Where things are
| Path | What |
|---|---|
| `docs/SOLOMON.md`, `docs/PROMPT.md` | Solomon's words. They outrank everything |
| `docs/SCENES.md` | Scene by scene: story, feeling, what Solomon said, weak points, film times |
| `docs/DIRECTION.md`, `docs/ACTING.md`, `docs/TEAR.md`, `docs/cast/` | Story and look, acting rules, the one tear, the puppets |
| `docs/BUILDER.md`, `docs/KIT.md` | Manuals for builders |
| `docs/SOUND.md`, `docs/CREDITS.md` | The sound; every source and licence (made by `tools/credits.py`) |
| `scenes/sNN/` | Code, `NOTES.md` (what happens, sound events, how it is built, traps), `DIRECTOR.md` (its brief) |
| `edit/film.json` | Order and lengths. **Scene numbers are not the order of the film:** s01, s21, s22, s23, s24, s02 to s10, s25, s11 to s19 |
| `audio/cues/sNN.json` | The sound of each scene |
| `history/` | For Solomon: how the film grew. `render.py --final` adds to it by itself |

Everything that was removed on 26 December and was in git can be brought back: `git show version-2:PATH`.

**Only on this laptop, not in git and with no other copy:** `history/film/1080p/the_margin_v1.mp4` (version 1 at full size), `out/scenes/` (the 24 finals), `out/film/`, `out/frames3d/` (Blender frames, many hours of work), `out/handover/`, `out/versions/s19_s18page4/` (code s19 needs), `assets/cut/` and `assets/plates/` (all cut-out art), `research/raw/` and `audio/raw/` (downloaded scans and recordings), `references/`. Look twice before deleting anything there. Safe to delete at any time: `out/frames/`, `out/texcache/`, `out/check/`, `audio/raw/.cache/` (all are made again when needed), and the copies in `out/versions/` once a pass is finished, **except `s19_s18page4`**.
