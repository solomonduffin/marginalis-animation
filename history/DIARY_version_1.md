# Production log (times are MST)

| Time | Entry |
|---|---|
| Dec 23 18:41 | Start. Deadline Dec 24 04:41. Research + script by 20:10, test scene by 21:40, rough cut by 23:40, no new scenes after 01:40, final hour from 03:40. |
| 18:41 | Machine: RTX 4080 Laptop 12 GB (driver 555.97, CUDA 12.5), Ryzen 9 7940HS 8c/16t, 31 GB RAM, 528 GB free on C:. Blender 5.3 and ffmpeg 8.1 with NVENC already installed. |
| 18:46 | On AC power, charging. Sleep lock held by tools/keepawake.ps1. |
| 18:50 | Blender 5.3 needs NVIDIA driver 580+ and silently rendered on the CPU. Not updating the driver unattended. Using portable Blender 4.5.18 LTS in tools/bin (checksum verified): same test 0.6 s vs 4.5 s, GPU confirmed active through CUDA. |
| 18:51 | OpenGL picks the AMD chip by default. Loading nvapi64.dll first puts it on the RTX 4080. |
| 18:55 | Treatment v1 written (docs/TREATMENT.md). Research starts. |

## Decisions from Solomon (before logging off)
- Release: public, non-commercial. So non-commercial scans (Gallica, Bodleian, e-codices) are allowed; each is flagged in the source log.
- AI: cut-outs only as far as possible; filling holes and extending backgrounds is allowed only where the quality holds up. Never generated figures.
- No words at all: no voice, no lettering that needs reading.

## Decisions I made
- The GitHub repo is public, so `references/` stays out of git: it holds copyrighted art and a browser screenshot with private bookmarks. Raw scans also stay local; the source log has every URL.
- Druillet, Sage, Destiny, Sparth etc. are style references only. None of their pixels appear in the film.
- Figures from living religions appear as awe, never as villains or jokes.

**19:22** Lead character finished. The Fool is cut from the Knave of Nooses (Cloisters Playing Cards, about 1475-80, Met, CC0): 21 body parts plus 20 swappable expressions drawn in the card's own ink. Props built: the Marotte (whole and broken, with its own 20 faces), the Compass (1600s dividers, Cleveland, CC0, gilded), the emperor's robe and crown (King of Horns), and an ink-only version of the Fool for s16 and s17. Checked by eye in 15 poses.
Decision: the crown sits on top of the fool's cap, so he is always readable as the same fool.
Fixed: scene variables could overwrite engine internals (S.P and others). Internals renamed with a leading underscore.

**19:28** Cosmic designs done while the cast is being built. Geometer: Blender Cycles on the GPU, 3 s a frame at 1080p with 64 samples, so 20 s of it costs about 25 minutes or less. Builder-god: a shader, near real time. Both checked as stills.
Fixed: tools/blend.py could not start Blender because of forward slashes in the path. tools/mathforms.py had a clash between two arguments called n.
Rule added after seeing scene 2's first frames: no white sticker outlines.
Edit system ready: edit/film.py always builds a complete film (6:26.0, 9264 frames checked) with slates for missing scenes.

**19:29** Licence decision. The film mixes public-domain, CC0, BY, BY-NC and BY-NC-SA sources, so the finished film has to be shared as **CC BY-NC-SA 4.0** (public, non-commercial, as asked). Plain BY-SA cannot be mixed with NC, so 17 images and 6 recordings with that licence are now reference only, and the downloaders refuse them. The Walters manuscripts are fine: the museum's manuscripts site now states CC0 (records corrected).

**19:35** Benchmarks chosen for all 19 scenes (edit/bench.json, table in SCRIPT.md). Script is final, 35 minutes before the 20:10 limit. All four worlds of Act 2 that break out of the page have working look tests (13, 14, 15, 16). History folder added at the user's request.

**19:36** Ahead of schedule, so the builders of the five hardest scenes (01+19, 13, 14, 15, 16) start now, because they need only the finished parts of the kit. Everyone else starts when the shared cast is delivered. Polish of any scene waits until the test scene has passed its critic.

**19:38** Builders for 03, 04, 09 and 17 started. Machine load is light (CPU about 35 percent, GPU mostly idle). Scene 02 second pass looks right for the film; borders by the page maker look like a real manuscript.

**19:44** Recut the Fool. The old cut sampled the paper colour from inside the sleeve, so everything counted as ink and the scissors followed my rough polygons. Now cut along the ink, card rim darkened, tassel loops open. Same file names and joints, so no scene has to change. Old version kept in out/versions/fool_v1.

**19:46** CPU was at 98 percent with nine builders, five cast makers and the researchers cutting at once. The CPU queue (two places) existed but was not in the builders' orders and had a path bug: fixed, tested, documented. No more builders until the cast is delivered.

**20:03** Scene 02, first 10 seconds, rendered final (240 frames, 1080p) 97 minutes before the limit. Sent to a blind critic against the Bening benchmark.

**20:09** Blind critic, scene 02 round 1: story fully understood, picture loses to Bening (reads as an assembly; the dog is one frozen drawing; the joke is thrown away). Notes sent to the builder. The GPU queue had grown to 13 jobs with 3 to 4 minutes' wait because every job decoded its textures while holding the GPU: added a ready-made texture cache to the engine (19 times faster loading in a test, pixels identical in the loader test).

**20:17** The shared cast is in: 90 jointed puppets (town, drolleries, heaven and hell, the wide world) and the living page. Audit: 109 scans named in code, all cleared for film use. Builders for the other eight scenes started (05 06 07 08 10 11 12 18), due 22:45. GPU queue rebuilt: tested with 14 competing processes and a deliberate crash, never two jobs at once; stills now go ahead of long 3D jobs, files are written after the GPU is released.

**20:18** tools/credits.py writes docs/CREDITS.md from the scans and recordings the code really names: 209 sources, all cleared for film use. Run it again before the final render.

**20:20** Research complete (12 catalogues, 1068 licence-checked records). Temporary soundtrack for the whole film done and measured: 518 cues, -16 LUFS. Decisions: scene 06 runs on a 0.625 s beat; two seconds of black at the end for the last bell, so the film is 6:28. First complete draft assembled with sound (mostly title slates still).

**20:23** Cast workflow finished: all five groups delivered with documents, labelled sheets and lists of weak spots.

**20:23** Scene 17 first full preview watched as a strip: the stillness, the bell and the returning colour work. First whole-film critic will watch the rough cut, not the slates: planned for about 22:50, then every two hours.

**20:28** Scene 02 has a full 19 s preview. Director's note: the Fool's entrance must be clean, against open sky, and closer. Scenes 02 04 13 14 17 now have full previews.

**20:49** Profiled two real previews: my engine re-sent 26 unchanged settings for every paper cut-out. Now only changes are sent and the matrix sums use plain arithmetic: 0 pixel difference on 4 scenes, 25 to 45 percent faster. Previews render every second frame unless --smooth. Finals unchanged.

**20:50** Watched first previews of 09 (the ritual and the tear) and 16 (the Geometer): both already carry the film. Draft film rebuilt: 12 of 19 scenes are real pictures.

**20:53** Scene 02 final, full 19 s, delivered at 20:51 and sent into the gauntlet (rounds 2 to 4) with the ploughman frame against Bening.

**21:08** Watched first previews of 05 06 07 08 10 12: every story reads without words. Notes to builders in scenes/sNN/DIRECTOR.md. New rules: no crucifix pose for the Fool, no legible letters anywhere (scene 10 had Latin on a ribbon). GPU found held at 55 W of 125 W by the laptop's own heat limit: system setting, left alone.

**21:11** Renderer: encoding now runs beside the drawing and finishes after the GPU is freed. Frames identical, only about 5 percent faster: finals are really limited by drawing, not encoding. It also prints the director's notes to each builder. Failed encode tested: exits and frees the queue.

**21:13** Designed the shared pose FLOAT for the Fool (end of 04, start of 05). It replaces the arms-out pose that read as a cross.

**21:16** Checked the joins between scenes in the draft film (12 of 18 have both sides): all flow except 16 to 17, where the page colour jumps. Note written. New tool tools/joins.py.

**21:16** Correction to the last entry: 13 of 18 joins have both sides (not 12). Real count at 21:16: 15 scenes play (9 at final quality: 02 03 04 05 08 09 13 14 17), 4 are still slates (01 11 18 19).

**21:37** 21:37 check: 15 finals, builders of 04 08 13 17 finished. Fixed: render.py now loads scene code when the slot is granted (old: edits made while waiting were left out). Walters W.102 licence checked: museum's current site says CC0, older page BY-SA; kept, both recorded. Scenes 04 08 13 17 sent into the gauntlet.

**21:38** Watched 01 11 15 18: all tell their story; 18 is the emotional ending I wanted. Only 19 has no picture yet.

**21:39** Raised letters found on the book clasps in 01: to become ornament (rule: no words). Queue now prints director notes too, tested with the CPU line.

**21:42** First near-complete film (18 of 19 scenes, 16 at final quality) at hour 3.0. Frozen as watch1.mp4, sent to three fresh critics: story, pacing and joins, picture.

**21:51** THREE FRESH CRITICS on the whole film (watch1). Beginning and end excellent, but the hero vanishes from 2:35 to 4:56. Checked their main claims in the picture: true. DECISION: one spine, 'the open hand' (docs/DIRECTION.md, THE SPINE): he wants to be seen; he refuses the angel's and the giant's hand; he folds his own home; he gives the Compass back; he chooses the margin. Crown stays on until 17, colour is lost only in 16, one tower, new lengths (film about 6:19). Notes written for 17 scenes.

**21:56** Fool's shoulders rebuilt (brass pins from the Compass joint), slit behind the fist, robe over the arms. Live in the shared rig; old one in out/versions/fool_v2.

**21:58** The Fool can open his hand: new forearms for both arms, in colour and as a drawing (from the salute arm of scene 02, same playing card).

**22:00** GPU queue: stills now go before previews, previews before full renders. Stills took 6 s but waited up to 15 min; they were only 4 % of the GPU time.

**22:01** Watched s02, s03, s09, s11, s12, s14, s16, s18 as contact sheets: s02, s03, s09, s14, s18 strong; s16 pure forms still look like default 3D, first half of s12 is small and sparse (both already in the notes).

**22:02** s06 builder asked which length holds: 19.375 s (31 beats). Retiming now; sound to be re-cut from the scene's NOTES.

**22:03** s02 gauntlet: three rounds, every new version beat the old one, a stranger now understands the story; the still loses to the Bening each time. Fourth and last round started with the story direction (his trick, nobody looks) and the critic's points.

**22:17** Builders of s03, s11, s12 finished. Sent on to direction and gauntlet. s12's first half is sparse, s15's empty plain weak, s15's folding superb.

**22:18** GPU queue: the render that holds the GPU now runs above normal CPU priority, CPU jobs below normal. Profile: renders wait mostly on the CPU (same scene 27 s quiet, 47 s with the machine busy).

**22:55** Usage limit reached. All agents stopped, complete film built (6:23.5, 1080p, all scenes full renders, temporary sound). What is unfinished and how to go on: docs/STATE.md.

**23:32** Work resumed. Hour 4.85 of 10, 5.15 h left. Complete film exists (22:55). Plan: direction and gauntlet for all scenes, weakest first; whole-film critics now; sound from about 02:30; no new scenes after 01:40; last hour from 03:40.

**23:34** Started: direction + gauntlet for 12 scenes (15 16 12 04 | 13 14 17 11 | 02 06 08 18) and three fresh critics on the whole film (watch2, 6:23). Next wave: 03 05 07 09 10 01 19.

**23:36** New shared rift light (kit/riftlight.py): an endless funnel of engraved tongues instead of the blurred rays the blind critic called tie-dye

**23:38** Started the remaining scenes: 10 09 05 | 03 07 19+01. All 19 scenes are now in work.

**23:41** Whole-film critics (23:41): story now clear to strangers, ending moves them; the middle (s11-s15) lacks cause: he is absent or tiny. New thread written into DIRECTION.md and all notes. Two broken joins named: 05-06 (other sun), 07-08 (fall plays twice).

**23:59** Midnight: 15 builders at work, GPU line healthy (154 short jobs in 15 min, longest wait 71 s), final renders cost 30-140 s each.

**00:04** User: internet and power will drop for a moment in about 10 minutes. Bringing all work to a safe pause.

**00:07** Safe point reached: pause on, 6 helpers wait locally, the rest wait for renders already in line (finish on battery without harm, files are only replaced when complete). Waiting for the user's word.

**00:14** User: the cut is not happening yet, time unknown, they will announce it. Pause lifted after 10 minutes (00:04-00:14), work goes on.

**00:14** GPU line: finals waited up to 18 min behind stills; now stills get 5 min head start instead of 15, finals wait at most about 6 min.

**00:20** All scenes but 10, 15, 16, 17 have a new version with the new direction in place.

**00:31** Blind critics this round: s07 r1, s08 r1, s09 r1 lost to their benchmarks (figures assembled from parts; witnesses do not react in 08; the Fool stiff in 09); fixes running. Fresh-eyes checks: 04 09 05 11 08 02 03 07 done.

**00:42** User: power and internet go in about 5 minutes. PAUSE is on.

**00:43** Pause complete: render line held (task bgy3tflbp), film build stopped (tasks bt6tjz6ad, b69a4fkvj; finished segments kept), 3D frames of s15 done (out/frames3d/s15_d2). After the user says power and internet are back: rm logs/PAUSE, tools/flows.py, restart direct.js for dead helpers, film build again.

**00:58** User: power and internet are back. PAUSE is off.

**00:58** All 18 helpers alive after the outage; about 16 minutes of rendering lost. New film build started 00:58.

**01:10** 3D renders lost their place in the line after every 2-minute turn (s15 waited 21 min); tools/blend.py now keeps the place. Missing frames of s15 rendered first.

**01:15** NEW COMPLETE FILM 01:15: 6:21.4, 9153 frames, 1080p, -16.1 LUFS, peak -2.6 dBFS. All 18 joins checked in the picture: 05-06 and 07-08 are repaired; only the page tone jumps a little at 16-17 (note written).

**01:17** Whole-film critics (third time) started on the 01:15 film, copy out/film/watch3.mp4.

**01:24** User: pause for usage limit. PAUSE is on; all workflows are being stopped.

**04:31** User: continue. PAUSE is off.

**04:35** Last round started for 18 scenes (edit/workflows/finish.js): interrupted work, new forearms, worst critic point, then blind critic, repair, blind old/new. Lengths locked. New finish about 07:45.

**04:49** Complete film of 04:47: 6:19.4, 9105 frames, all joins hold, -16.1 LUFS. s18: hole must be sewn shut (note). Sound editor starts on the locked picture; whole-film critics running on watch4.mp4.

**04:55** Whole-film critics (04:50) reported: story understood, ending moves them; docs/watch_0450.md. Notes to all 19 scenes: Marotte in the great pupil as the reason for the giving (16), hole stays sewn (18), hurt face longer (02), close-up when the city closes its eyes (11), s14 cut to 18 s, one robe, one tower, drawn ground in 15.

**04:55** Decision: s01 stays as it is. The ivy page is seen whole and nearly still from 5.25 to 6.75 s; a hold would need new 3D frames or would judder.

**05:01** Watched new finals s05 s10 s12 s13: arms read well; s05 Fool too dark (note).

**05:25** New closed hands for the Fool (kit/hands.py, opt-in), notes to all scenes with him. s14 still 21 s: first point for its next fix. s19 and s03 good.

**05:28** s06 (05:27) and s09 (05:24) watched: both strong, protect.

**05:32** s16: the hinge built by the director: the eye blinks, the Marotte stands in it. Final rendering. s02 (05:31) watched: lovely.

**05:36** s14 cut to 18 s and ring of light added by the director; final rendering. s16 final 05:35 with the hinge: right.

**05:39** README written (honest about the two small local models: SAM for cutting, LaMa for holes). s14 final 18 s watched: good. s17 hug: right.

**05:42** s15 final 05:42 watched: superb.

**05:43** s13 final 05:43 watched: finished.

**05:45** s10 and s08 finals 05:44 watched: finished.

**05:46** s07, s19, s11 finals 05:45-05:46 watched: finished.

**05:55** s16: Compass on the ring read as a letter A; now without bar, standing on the ring, one point to the eye. Final rendering. s04, s12, s18 finals watched: finished.

**05:59** 05:59 all joins checked on the new finals: 16 seamless, 2 deliberate match cuts (4>5 ring, 13>14 sun). s16 Compass standing on the ring final; s15 black shadow repaired, final rendering; s19 re-rendered on the new page of s18. Next: complete film.

**06:01** Picture lock moved from 06:30 to 06:45. New workflow peaks.js: one repair each for s04 s05 s07 s10 s11 s12 s13 s15 s17 (the moments the second critics named), then blind new against old.

**06:02** Credits refreshed: 259 sources, all licences fit CC BY-NC-SA. s15 final 06:00 checked: black shadow gone.

**06:04** s09 final 06:04 watched: finished. s16: the blind comparison brought back the version with the letter A; its reason (ring does not close) was right, so now the Compass sits hinge down and its bar closes the ring; final rendering.

**06:07** s16 final 06:06 watched: the Compass closes the ring. Finished, copy in out/versions/s16_crown.

**06:11** s14 final 06:10 watched: finished (brass ring on the nail).

**06:12** s03 final 06:12 watched: finished.

**06:14** s02 final 06:14 watched: finished (the exit is seen).

**06:19** 06:16 complete film built: 6:16.4, 9033 frames, all scenes final. Watch-through by three fresh critics running.

**06:19** s13 final 06:19 watched: the refusal reads now. Finished. Film 06:16 measured: -16.1 LUFS, peak -2.2 dBFS.

**06:20** s07 final 06:19 watched: letting go and fall read. Finished.

**06:20** s11 final 06:20 watched: he pulls the sun down himself. Superb, finished.

**06:23** 06:22 whole-film watch by three fresh critics (docs/watch_0622.md): story retold correctly without help, all 18 joins work, nothing breaks the film. Last touches: s16 (me: decision +1 s), s02 poet in blue, s18 brush frees the poet, s09 torn page +0.5 s, s11 veil, s08 elbow, s06 arm. Picture lock now 06:55.

**06:26** 06:27 s05 final approved (arm joint right, the Marotte's worry reads). s16: the decision now lasts 0.75 s longer with a second look at the Marotte; s17 keeps the page without the wire to its end. Both finals rendering.

**06:29** 06:30 s16 final 06:28 approved and locked (decision 22.4 to 24.25 s). Robe part of the shared rig: red shoes, blue stocking like everywhere else (old one: robe_darkshoes.png); s10 final again, s08 s11 s12 pick it up.

**06:31** 06:31 PAUSE for the usage limit. All agents stopped; docs/STATE.md says how to go on. Complete film: out/film/film.mp4 of 06:16.

**09:31** 09:31 resumed after the pause

**09:33** 09:35 s04 final 09:32 approved: close shot of the child losing its colour at the ring; match cut to s05 exact. 10-11 checked frame by frame: the shell rolls evenly through the cut. Seven interrupted repairs restarted (close.js), lock about 10:10.

**09:34** 09:36 s12 final 09:34 approved: tipping point held, the whole fall in one shot until the Fool is a star; joins 11-12 (1.3) and 12-13 (0.9) seamless.

**09:39** 09:39 s09 final 09:38 approved: the torn page is held 0.8 s while the flaps curl; joins 8-9 and 9-10 seamless. s17_gap.mp4 ready, goes in together with s18.

**09:39** 09:40 s08 final 09:39 approved: arm no longer cut by the door post, the turn takes one frame.

**09:40** 09:42 s18 final 09:40 approved: the Fool's brush frees the golden poet. s17 without the wire swapped in; join 17-18 seamless, 18-19 1.2.

**09:42** 09:43 s11: grey veil gone (builder); in the wide sunset the sun starts lower (me), final rendering.

**09:42** 09:44 s19 final 09:41 approved: smoke under the snail, it crawls off the page, last lit picture 1 s longer. s11 final with one sunset 09:42.

**09:46** 09:47 PICTURE LOCK. All 19 scenes final; s06 arm joint, sheep, green jacket; s02 poet in blue. Last mix ordered, picture build started.

**09:54** 09:55 film with all locked scenes built 09:53 (watch6.mp4), three fresh critics watching; credits refreshed; last mix under way.

**09:56** 09:56 last mix (09:54) in the film: numbers in docs/SOUND.md, ten moments for a human ear in docs/SOUND.md.

**10:01** 10:02 three fresh critics on the finished film (docs/watch_0957.md): story retold in full without help, 'I would release it', no point worth holding it back. Safe copy out/film/old/film_0956.mp4. One last round for the heart of the story: the wall child comes back and the stitches become a seam (s18, s19), the grey child held longer (s04), the giant's thumb (s14), the wish before the fold (s15), the siege (s11). In line by 10:32.

**10:07** 10:08 s04 final 10:07 approved: joined hands parted, the grey child looks at its hand, then up at him (0.9 s).

**10:09** 10:10 s14 final 10:09 approved: the tower leans clearly, he holds on, the thumb with his ring pushes it upright.

**10:12** s11 final 10:12 approved: new crisp ground, ink on the enlarged buildings, arm under the robe, shocked sun. s14 second final 10:11 approved. Joins 11-12 1.33, 10-11 as before.

**10:15** s18 final 10:15 approved: the wall child comes home, the stitches are a scar, the hole shuts in heaves, the join from 17 is softer. s19 must follow with the same page.

**10:17** s19 final 10:16 approved: the child is on the page in all shots until the page turns; last frame unchanged.

**10:25** s15 final 10:25 approved: the wish before the fold, the Fool free of the haze. PICTURE LOCKED. Last mix and last build follow.

**10:31** 10:29 FINAL FILM built: 6:16.4, 9033 frames, -16.1 LUFS, LRA 10.5, peak -2.7 dBFS, 1484 MB. All 18 cuts checked, no frozen or stray black frames, sound offset 0.0 ms at 7 places. drone_ominous_storm (title names a film studio) taken out of the sound of s14.

**10:43** FINISHED. Final film built 10:38 and checked: 6:16.4, 9033 frames, -16.1 LUFS, peak -2.7 dBFS, decodes without errors. s18 final 10:37: the child no longer pops in at 17.5. Small copy history/film/1041_the_margin_small.mp4.
