# PAUSED at 00:05, 24 December: the laptop loses power and internet for a short while

- logs/PAUSE exists: no new render starts, builders save their work and wait in tools/hold.py. To go on: delete logs/PAUSE (only after the user has said that power and internet are back).
- Running: five workflows of edit/workflows/direct.js (scenes 15 16 12 04 | 13 14 17 11 | 02 06 08 18 | 10 09 05 | 03 07 19+01). If helpers died in the outage: `python tools/flows.py`, then start direct.js again for the scenes that are missing; all work is in scenes/sNN and NOTES.md.
- Complete film: out/film/film.mp4 (22:55). New finals since then: s11 (16.5 s), s13 (22 s) and whatever finished after 00:05. Next: tools/synclen.py, audio/mix.py, edit/film.py build.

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
