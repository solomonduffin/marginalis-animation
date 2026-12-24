# WHERE THE WORK STANDS (24 December, 15:48): round 1 after Solomon's first critique, NOT finished
The film is being rebuilt (24 scenes, about 9:15). Rules: docs/ACTING.md. What was promised: docs/CHANGELIST_1.md. Diary: docs/LOG_round1.md. First viewing of the whole new film by three strangers: docs/views/whole_film_1.txt; its findings are the last section of every scenes/sNN/DIRECTOR.md. The film Solomon criticised is safe in out/versions/critique1_before/ and out/film/old/.

**Finished pictures:** s01 (dives into May), s03, s05, s06, s08, s11, s13.
**In the last repairs** (check the final in out/scenes/ against the last section of its DIRECTOR.md): s02, s04, s07, s09, s12 (its last frame must equal out/handover/s13_first.png, with the hole), s14, s17, s19, s21, s22, s23, s24 (11 s wanted).
**Still to do in pictures, most important first:** s10 (the outburst: six lit beings, one by one; the flap goes out; no stars after the horn), s18 (the great ones say goodbye; the child alone; where the thread comes from; somebody looks at him), s15 (one want: home), s16 (the shapes as one thought), s25 (his face at the end, the quiet window, the giant blows at the hole).
**Temporary sound** (docs/SOUND_TEMP.md): done for s05, s06, s07, s08, s11; begun for s01, s03, s13; all others still have old tables, s21 to s25 are empty.

**Then:** 1. s18 final, then s19 again with the three commands in scenes/s19/NOTES.md. 2. tools/lengths.py. 3. Sound for the remaining scenes, audio/mix.py (full), audio/sync.py. 4. edit/film.py build, tools/joins.py, look at every join. 5. One more viewing of the whole film by strangers, repair what breaks the story. 6. Small copy into history/, credits, commit.
A rough cut without the last changes and without the demons' hour: out/film/draft_a.mp4 (its sound belongs to the old film).

---

# Finished, 24 December 2026

**The film:** `out/film/film.mp4` (only on the laptop, too large for the repository). Small copy: `history/film/`. Length 6:16.4, 1080p, 24 frames a second, 19 scenes. Older complete versions: `out/film/old/`.

- To build it again: `python audio/mix.py`, then `python edit/film.py build --name film`. The finals in `out/scenes/` are what the film is cut from.
- To change one scene: `render.py sNN --final`, keep length, first frame and last frame, then `audio/retime.py`, `audio/mix.py --patch sNN`, `audio/sync.py sNN`, then build.
- s19 shows the last page of s18, from the kept code in `out/versions/s19_s18page3`. If that page changes: `S18LIVE=1`, `scenes/s19/pagebake.py`, then the book frames in Blender (scenes/s19/NOTES.md).

## What is still weak, as the last critics saw it (docs/watch_0957.md)
- No scene won its blind comparison with the museum pictures (docs/LOG.md, history/). Most repaired versions won against their own older version.
- s12: the crowd arrives too fast (3:12 to 3:17). s16: 13 seconds without the Fool, and one turning form too many.
- s10: the king's robe loses its sleeves at the cut from s09. s18: the leaves are soft in the four close moves along the border.
- s09 and s10: the flame feathers behind the tear are very regular.
- Nobody has listened to the sound. It was made and checked by measurement only (docs/SOUND.md lists ten moments to listen to).

## Found in the last check of the finished film (24 December, 10:37), not repaired
- 4:27.2 (s15): the Marotte at the edge of the lifted cap vanishes for about half a second, then comes up on the ball.
- 5:44.9 (s18): the Fool goes from mid-jump to sitting on the vine with no landing pose.
- 6:05.0 (s19): about three frames where two versions of the book are dissolved and do not line up (monkey and straps look double).
- 6:03.4 to the page turn (s19): the slime trail of the snail can look like a small tear.
- 4:26.4 to 4:27.5 (s15): a small pink figure sticks out of the ball like a loose scrap.
- From 5:42 (s18, s19): the frame round the jewel is an ornamental initial shaped like an O. Solomon has the last word: "no words at all".

## Next: Solomon's own critique
- Nobody but AI critics had seen the film when it was finished, and nobody had heard it. Solomon's notes outrank every critic in docs/.
- A time in the film belongs to a scene: `python edit/film.py times`. Then read that scene's `scenes/sNN/NOTES.md` and `DIRECTOR.md`, and docs/DIRECTION.md for the story.
- How builders work and the render line: docs/BUILDER.md, docs/KIT.md. The lock times in them are over.
- Before a change: copy the scene's code and final to `out/versions/`. The finished film of 10:38 stays as it is until a new one is checked: copy it to `out/film/old/` first.
- Open question to Solomon: upload the full 1080p film (1.5 GB) as a GitHub release? Not done, not answered.

# History of this file: notes from the night

# How to pause everything (the user will announce a power and internet cut, time unknown)

- On: `date > logs/PAUSE`, then commit and push. No new render starts; builders save, write notes and wait in tools/hold.py without using the internet.
- Off: delete logs/PAUSE, only after the user says that power and internet are back. Then `python tools/flows.py` and restart direct.js for scenes whose helpers died.
- First pause, 00:04 to 00:14 on 24 December, was a false alarm: nothing lost.

# Where the film stands (Dec 23, 22:56): work stopped at a usage limit, about 4 h 15 min into the 10 h

**Complete film:** out/film/film.mp4, 6:23.5, 1080p, all 19 scenes as full renders, with a temporary soundtrack (-16.1 LUFS, peak -2.3 dBFS). Small copy: history/film/2255_film_complete.mp4.

## Not finished
- **No scene has beaten its benchmark in the blind test.** Tested: 02 (3 rounds), 04, 08, 17 (2), 10, 13 (1). Each lost every time. Never tested: 01, 03, 05, 06, 07, 09, 11, 12, 14, 15, 16, 18, 19.
- **Story direction (scenes/sNN/DIRECTOR.md, "THE SPINE" in docs/DIRECTION.md).** Checked on screen by a fresh critic: 10 (all MUST points visible), 05 (two still missing: the crown slips over his eyes; the Marotte ignored). Rendered but unchecked: 07, 09, 16, 18, 19. Not in the film yet: 02, 03, 04, 06, 08, 11, 12, 13, 14, 15, 17.
- **Agents were stopped in the middle of work** on 01+19, 02, 03, 04, 05, 06, 07, 08, 10, 11, 12, 13, 15, 16, 17, 18. Their scene.py files all parsed at 22:34 but may be half changed: look at stills before rendering a final. Earlier versions are in out/versions/ and in git.
- **New since most finals were rendered,** so not yet visible in most scenes: the Fool's brass shoulder pins and open hand, robe over the arms, aged paper edges on all puppets (kit/engine.py `edge`), the shared tower assets/cut/s09/tower.png. A re-render picks up all but the tower and the hand.
- **Sound:** cue files 02, 03, 05 were moved for pictures that are not rendered yet, so they may be off; 01, 06, 08, 11, 15, 16, 18, 19 need a check against the present lengths. Nobody has listened to any of it.
- Not done: second whole-film critique, final sound pass, final credits run.

## Going on
1. For each scene, weakest first (15, 16, 12, 04, 11): edit/workflows/direct.js with args {"rounds":3,"scenes":[{"id":"s15","t":12}]}. It directs, checks with fresh eyes, then runs the gauntlet.
2. Update lengths in edit/film.json when a scene's length changes (targets are in docs/DIRECTION.md and the DIRECTOR.md files), then: python audio/mix.py ; python edit/film.py build --name film ; python tools/joins.py out/film/film.mp4
3. tools/keepawake.ps1 keeps the laptop awake during a long run; it is off now.
