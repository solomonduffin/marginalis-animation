# Temporary sound for round 1 (24 December, afternoon)

The person who ordered the film said: *do not worry about the music now, nail the pictures; for anything you change, put in some basic temporary sounds.* So: simple, clear, in the right place, never annoying. No fine work, no long search. About fifteen minutes a scene.

**What a scene needs, and no more**
1. **One place**: one ambience under the whole scene (river, wood, wind, hall, crowd...), g about -14 to -18.
2. **One feeling**: one music bed or drone that fits the ONE feeling of the scene (line 1 of its DIRECTOR.md), g about -8 to -12, or honest silence. It changes only where the feeling changes. Cut a cue rather than fight with it.
3. **The hits**: the ten to twenty-five moments a viewer must understand (a step into the picture, the point on the glass, the tear, the claw, the horn, the hand that opens, the stitch). Each on its exact pose, to 0.04 s. Give the most important ones a `"key"`.
4. **Silence** before or after the one biggest moment ("mute" or simply nothing).

**Where the times come from.** scenes/sNN/NOTES.md, the newest table of events. Check at least six of them against the finished film out/scenes/sNN.mp4 with `.venv/Scripts/python.exe tools/frames.py out/scenes/sNN.mp4 --t0 a --t1 b --every 0.125 --cols 8 --w 236 -o out/frames/sound_sNN.jpg` and look at the picture.

**Start from the old table** audio/cues/sNN.json where the event still exists: same sound, new time. Everything whose event is gone goes OUT (do not keep a cue because it was good). Old picture for comparison: out/versions/critique1_before/. Scenes s21 to s25 are new and have no table: write one.

**Rules**
- Only sounds that are already here: `audio/raw` and `syn:` names (audio/synth.py). Nothing new from the internet. No words, ever.
- The cue format is described at the top of audio/mix.py; the ideas and the key (G, with D) in docs/SOUND.md. Motifs that must stay: the Marotte's bell `syn:bell`; the perfect circle `syn:circle`; the tune `mus_strela_do_dia`, cut off before its last note until the end; the tear in 09 and in 17 is the SAME sound (`syn:rip`, same k) because it is the same tear.
- Sound may run over a cut (t below 0 or past the end) when two neighbours share a place; look at the neighbour's table and do not double it.
- Do not touch pictures, scene code, edit/film.json, audio/mix.py, audio/synth.py. No GPU.
- Test: `.venv/Scripts/python.exe audio/mix.py --only sNN` writes out/audio/sNN.wav and prints levels. Read the warnings. Nothing may be louder than the scene's biggest moment. Run it one at a time, not in parallel (memory is short).
- Never `--patch`, never the full mix: the director does that at the end, once.
- At the end put a line in docs/SOUND.md? No. Only a short "Temporary sound, round 1" paragraph at the end of scenes/sNN/NOTES.md: what plays, and what a composer should know.
