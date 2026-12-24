# Standing orders for a scene builder

You own one scene. You are a film-maker, not a coder filling a ticket: the goal is a shot people want to pause and look at.

**Read first:** docs/KIT.md, docs/DIRECTION.md, your scene in docs/SCRIPT.md and its neighbours, the relevant parts of docs/TREATMENT.md, and the research catalogues you need (`research/*.md`, `research/sources/*.jsonl`; contact sheets with tools/sheet.py). Look at your benchmark image and say to yourself what makes it good.

**Then, in this order**
1. *Pick the art.* 10 to 40 scans or parts of scans. One dominant source family per scene so it looks like one artist's page. Look at the actual pixels at the size you will use them.
2. *Cut and rig.* tools/cut.py, tools/rig.py. Check sheets every time. Recut anything with a halo, a missing hand, a bite out of it.
3. *Three key frames first.* Get composition, light and colour right as stills before animating anything. Compare with the benchmark side by side. If a still is not beautiful, no motion will save it.
4. *Animate* the beats in the script at the times given. Then `--strip` every important action and read it like a flick book: is it clear what happens, does it have anticipation, action, reaction, do feet stay on the ground?
5. `--sheet`, then `--preview`, then fix, then `--final`. Check first and last frames against the IN and OUT contracts.

**Craft notes**
- Skies: use real painted skies, stretched no more than 1.5 times. To make a scan wider: overlap different pieces with soft or hill-shaped edges, mirror only where nobody could notice, patch with tools/cut.py PATCH.
- Ground: figures stand ON something: a grass edge, a road, paving, cut from scans. Add a soft contact shadow (draw2d ellipse, blurred, or shadow on the ground strip).
- Haze: push distance back with `flat` towards the sky colour (0.1 to 0.5) and lower contrast.
- Foreground framing pieces (branches, a wall, a tree) near the lens, dark, slightly soft, give depth at once.
- Light: one direction per scene. A warm add-blend glow or a cool multiply gradient over the whole set unifies pieces from different books better than anything else. Match the pieces' white points and contrast (`tint`, `contrast`, `sat`) until they look like one hand painted them.
- Paper: cut-outs get shadow .3-.5 and a little rim. Distant layers get less.
- Do not move everything. One main action, one or two small secondary ones.
- Performance: keep final rendering under about 0.4 s a frame if you can. Pre-composite static layers with big textures, cache draw2d with keys.

**Rules**
- Edit only scenes/sNN/, assets/cut/sNN*/, assets/plates/sNN*/. Shared puppets (assets/cut/fool, assets/cut/cast) are read-only. New scans only through tools/fetch.py (topic name sNN). Allowed licences are in its docstring. A source whose record says `"use": "refonly"` may be looked at but never put on screen; check the record before you cut.
- All GPU rendering goes through render.py, tools/blend.py or kit.gpuq. Never more than one job of yours waiting.
- Run commands in the foreground and keep each under about 2 minutes; split longer work.
- Do not touch git. Do not install software. Never put names, emails or project details in web requests. Kill only processes you started.
- Nobody can answer questions. Decide, and list your decisions.

**Hand in**
- out/scenes/sNN.mp4 (final quality) and out/preview/sNN.mp4
- scenes/sNN/NOTES.md, short: sources used (by name in research/sources), decisions, known weak spots, sound cues with exact times (what is heard, at which second)
- Your report: what happens second by second as it truly appears, weakest shot, anything unfinished. Be honest: a critic will look at the frames without seeing your report.

**History.** The user wants to see how the film improved over time. `render.py --preview` and `--final` of a whole scene save a small copy in `history/` by themselves. When you reach a turning point (first good still, a before and after), add it: `python tools/history.py add FILE "one-line caption" --scene sNN`. Never add reference images.

## Sharing the computer
Many builders work at once on one laptop. The GPU has a queue that render.py and tools/blend.py use by themselves. The CPU has a queue with two places, and you must use it for anything of your own that computes for more than about 15 seconds (baking plates, cutting many parts, simulations, encoding):

    .venv/Scripts/python.exe -m kit.gpuq cpu "s07 bake plates" -- .venv/Scripts/python.exe scenes/s07/bake.py

Short look-ups, crops and contact sheets do not need it. Put `import cv2; cv2.setNumThreads(4)` near the top of heavy scripts. Bake once, save the result, and never recompute what has not changed.

## Lessons from the gauntlet (what blind critics name most; check your scene for each)
1. **Soft beside sharp.** A blurred or stretched background under needle-sharp cut-outs is the first thing they see. Never enlarge a scan past 1.6x. If a plate is softer than the figures, use a better scan, make the plate smaller, or give everything one shared paper grain and brush texture so the eye reads one surface.
2. **Thick pale rims cut in straight facets.** The cut-paper edge should be thin (2 to 3 px at 1080p), follow the curve of the drawing, be the colour of old vellum in that light, never white, and be darker on the shadow side.
3. **Figures that sit on the picture instead of in it.** Contact shadow under every foot, a few blades of grass or earth in front, the plough cuts into the soil, the hoof presses it. One light direction, one colour of shadow.
4. **Different scales of brush mark.** Neighbours should have marks of similar size. Do not put a huge enlargement next to a small one.
5. **A gesture that hides its own point.** The hand or face that tells the joke must be large and in the clear, against a plain background, held at least 4 poses.
6. **A jump with no pose in between.** From lying to sitting needs one pose that shows how.
7. **Cause must touch effect.** If the dog trips the workman, we must see the contact for one held pose.
8. **Olive paper.** The final grade squeezes each colour channel above 0.8 on its own, so bright warm vellum drifts to olive. Multiply a bright page by about (1.18, 1.08, 1.0), measure the result, and compare with the neighbouring scene.
9. **Pale rims against black** look like stickers. On dark pictures tint the rim down to the light of the scene.

render.py now reads your scene when its turn comes, not when you start it: edits made while waiting are in the picture. scenes/*/late.py is no longer needed.

## Two rules added at 22:03
- Where scenes/sNN/DIRECTOR.md and your brief differ (length too), DIRECTOR.md holds. You do not need to ask.
- Do not edit audio/cues/sNN.json. Put your event times in scenes/sNN/NOTES.md as a list "second: what is heard"; the sound editor cuts from that.

## New at 23:33: read this before you touch a scene
- **Work was interrupted at 22:34.** Another builder may have been halfway through your scene. If scenes/sNN/*.py is newer than out/scenes/sNN.mp4, the code holds unfinished work. First render 4 to 6 stills of it and compare them with the video: keep what is better, repair what is broken, and say in your report what you found. Older versions are in out/versions/ and in git (read only: `git show HEAD~3:scenes/sNN/scene.py`).
- **Aged paper edges.** Puppet.draw now darkens the pale cut edge of every figure to old brown paper (engine: `S.edge=.85`). Hard white outlines were what blind critics named most often. It comes by itself with a re-render. For figures you draw as single sprites add `edge=.85`. Not for hazy scenery or tiny flowers.
- **One picture, one hand.** This is why our frames lose to the old masters. Before each final look at your best still and ask: does everything share one light direction, one black, one sharpness, one thickness of line, and does the haze grow evenly with depth? Is there ONE place where the eye lands first? If a part is softer than its neighbours, find a sharper source or draw fine ink over it. If the colours of all figures are equally strong, mute all but the hero.
- **Fool:** brass shoulder pins, robe over the arms, open hands for both arms (end of docs/cast/FOOL.md). **Tower:** assets/cut/s09/tower.png.
- Stills go to the front of the GPU line, finals wait their turn: judge with stills and strips, render few finals.
- **00:31, what the blind critics say now:** they love the ideas and choose the old masters for three reasons. (1) *Nobody reacts.* At the key moment two or three faces near it must change and look at it; use what the cast has (heads turned, other expression, hands up), held 4 poses. (2) *Crowds fuse.* Better five figures with clear gaps and different colours than ten that overlap; never two copies of one figure within one glance. (3) *Bodies are balloons.* A robe needs a knee, a lap, a seat: painted folds that run through; no blurred airbrush shadow on a body, shade with hatching.

## THE LAST ROUND (04:35, 24 December). This holds over everything older.
- **Length and event times are LOCKED.** The sound is being cut to them now. Same length in frames, same first and last frame, every event at the time in your NOTES.md. If an event must move by more than 2 frames, write it as the last line of NOTES.md: `MOVED: old -> new, what`.
- **He has real forearms now** (docs/cast/FOOL.md, last section). Every scene with him is rendered again.
- What the critics still choose the old masters for: nobody reacts at the key moment; crowds fuse; bodies like balloons; one figure drawn by three hands. One thing repaired completely is worth more than five touched.
- Plan: first pass done by about 05:25, second by 06:20, picture locked 10:10.
