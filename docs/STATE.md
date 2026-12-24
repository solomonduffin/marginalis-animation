# PAUSED 01:24 by the user, usage limit. Go on only when they say so.

Complete film: out/film/film.mp4 (01:15, 6:21.4). Later finals already in out/scenes and not in it: s02 s06 s07 s08 s10 s11 s12 s13.
All six workflows were STOPPED (not finished). Run ids: direct.js wf_409202e0-fca (s15 s16 s12 s04), wf_f25dc097-c86 (s13 s14 s17 s11), wf_7a723de2-7db (s02 s06 s08 s18), wf_d5595965-8c3 (s10 s09 s05), wf_318414e2-288 (s03 s07 s19); watch.js wf_b400e69b-bb6 on out/film/watch3.mp4.
To go on, in this order:
1. rm logs/PAUSE. Look at the queue (python -m kit.gpuq status) and at each scene's NOTES.md; a helper may have been stopped in the middle of an edit, so render one still per scene before anything else.
2. NEW FOOL ARMS are in use since 01:24 (rig.json = rig_v3, old one rig_v2.json, made by scenes/t_arm/build.py; proof out/frames/t_arm_1.50.png). The fist sits about 100 rig units further out, the left arm has a closed hand (part handL). THE BUILDERS HAVE NOT BEEN TOLD: write it into BUILDER.md, FOOL.md and the DIRECTOR.md files; every scene with the Fool needs a check of all contacts (compass tip, stick) and a new final. Scenes with their own copies of his arms (s02 s04 s05 s07 s09 s17) must take over foreR_v3, foreL_v3, handR_v3, armR_v3.
3. s15 3D frames complete in out/frames3d/s15_d2; its composite final was waiting in the line.
4. Resume the workflows (resumeFromRunId) or start direct.js again, then watch.js.
5. Move the times below by the length of the pause.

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
