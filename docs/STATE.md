# PAUSED 06:31, 24 Dec (usage limit): how to go on

Complete, in sync, playable: `out/film/film.mp4` (built 06:16, 6:16.4, 1080p). Finals newer than that film: s05 06:25, s16 06:28, s15 06:30, s17 06:21, s10 (red shoes, 06:31 or later).
The mix (out/audio/mix.wav, 06:28) already has the moved events of s16. A new film from the present finals was started at the pause (log: logs/film_pause.log); it replaces out/film/film.mp4 when it is done and has NOT been watched or measured. The checked film of 06:16 is kept as out/film/old/film_0616.mp4.

1. `rm logs/PAUSE`. All workflows are stopped (peaks.js, finish.js, last.js); their builders were cut off in the middle.
2. Repairs that were finished in code but whose final had not run yet: s12 (leap held, whole fall), s04, s06 (arm in the poppy close-up). Look at stills, then `render.py sNN --final`.
3. Half-done touches, check or restore from out/versions/sNN_touch: s02 (poet in blue), s18 (brush touches the golden poet; page vellum_gap.png), s09 (torn page +0.5 s), s11 (grey veil), s08 (elbow at the door), s19 (snail). s19 has no final after 05:58.
4. s17 and s18 must go to the page vellum_gap.png TOGETHER (s17's code already has it, its final of 06:21 has the old page and fits s18's final of 05:55).
5. Shared rig: motley/robe.png has red shoes now; s08, s11, s12 pick it up with their next final.
6. Then: joins 11-12, 12-13, 17-18, 18-19; last sound pass (s16 above all); `edit/film.py build`; loudness; small copy to history; README file name and length; final report.
What the critics said: docs/watch_0622.md.

# RUNNING since 04:35, 24 December
Pause for the usage limit was 01:25 to 04:31. New times: first pass of the last round 05:25, second 06:20, picture locked 06:30, sound until 07:00, final film, watch-through and report by about 07:45.
Running: edit/workflows/finish.js (18 scenes); film build with s15 and all finals up to 04:35; then the whole-film critics (watch.js) on out/film/watch4.mp4; then the sound editor. If this session stops: finals are always complete files in out/scenes; build with tools/synclen.py, audio/mix.py, edit/film.py build.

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
