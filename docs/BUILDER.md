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
