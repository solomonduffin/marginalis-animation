# Standing orders for a scene builder

You own one scene of "The Margin". You are a film-maker, not a coder filling a ticket. The goal is a shot people want to pause and look at, and that a stranger understands the first time, at normal speed.

**What outranks what:** Solomon's words (docs/SOLOMON.md), then your order (the last section of `scenes/sNN/DIRECTOR.md`), then docs/ACTING.md, then everything else. A viewer's report never outranks the order.

## Read first
`scenes/sNN/DIRECTOR.md`, docs/ACTING.md, `scenes/sNN/NOTES.md` (what happens, how it is built, what failed before), your scene and its neighbours in docs/SCENES.md, docs/DIRECTION.md, docs/KIT.md, docs/cast/FOOL.md, and docs/TEAR.md if the hole is in your scene.
Then look at the present picture and at the ends of your neighbours. The picture is the truth; notes can be wrong.
`python tools/frames.py out/scenes/sNN.mp4 --every 0.5 --cols 8 --w 236 -o SHEET.jpg` (at most 80 frames a sheet; `--every 0.125` for an action; `--at 3.25` for one full frame).

## Changing a scene that exists (the usual case)
1. Copy the present version (`*.py`, `*.glsl`, the final) to `out/versions/sNN_NAME/`.
2. **Re-time first.** New list of beats, new `DUR`. Background, crowd and camera often need only a small function from new time to old time. The Fool gets new, held poses with `kit.acting.beats`.
3. **Then act.** Few poses. Each one would be understood as a still. Take out what competes with it.
4. **Then new pictures.** Art that is already in the project (docs/cast/) before new scans.
5. Do what the order says and nothing else. What it does not mention works: do not lose it, do not polish it.

"Not understood" is nearly always cured by: larger, longer, alone in the frame, cause touching effect. Not by more. Not by seconds everywhere. If something new comes in, something else goes out.

## Making a new scene
1. **Pick the art:** 10 to 40 scans or parts of scans, one main source family, looked at in the size you will use.
2. **Cut and rig:** tools/cut.py, tools/rig.py. Look at every check sheet. Recut anything with a halo or a bite out of it.
3. **Three key frames as stills.** Composition, light and colour, beside the original painting. If a still is not beautiful, no motion will save it.
4. **Animate.** Read `--strip` of each action like a flick book: anticipation, action, reaction, feet on the ground.
5. `--sheet`, repair, `--final`.

## Check before you hand in
- `--at` for the key frames at full size. Is the face large enough? Does the hand really hold the thing? Do limbs come out of their joints?
- `python tools/acting.py sNN` says PASS, or your report says why not.
- Watch the whole final once from first to last with tools/frames.py, then the joins to both neighbours.

## Length, first and last frame, finals
- "longest length N s" in DIRECTOR.md is the limit. render.py refuses a final that is more than 0.5 s over it. Only the director changes it.
- First and last frame stay as they are unless the order says otherwise. After a final export `out/handover/sNN_first.png` and `sNN_last.png`.
- Nine joins are more than a picture; the list is in docs/HANDOFF.md under Traps. If your scene is in it, say so in your report.
- Only `render.py sNN --final` writes `out/scenes/sNN.mp4`. With many builders at work a final waits about 12 minutes in the line, stills about one. Judge with stills and strips, make one or two finals.
- s01, s15, s16 and s19 play frames made in Blender (`out/frames3d/`). New figures in front of them cost nothing extra. A new full set of 3D frames takes about 4 minutes of Blender for s01, 6 for s19, 10 for s15 and 50 for s16.
- render.py reads your code when its turn comes, not when you start it. Keep `scene.py` able to run at all times.
- If the output ends with THE BRIEF HAS CHANGED, read the last section of DIRECTOR.md again. If it says PAUSE, wait as it tells you.
- A new final moves the sound. The director runs tools/lengths.py, moves the cues and mixes (docs/SOUND.md). Your part is an exact list of moved times.

- **Low settings until Solomon says go ahead** (`edit/quality.json`, only Solomon changes it): render.py obeys by itself; a Blender script takes its size and samples from `cap()` in `kit/quality.py`, see the first lines there.

## Craft
- **Skies:** real painted ones, enlarged at most 1.5 times. To widen a scan overlap different pieces with soft or hill-shaped edges; mirror only where nobody can notice.
- **Ground:** figures stand ON something cut from scans, with a soft contact shadow under every foot and some grass or earth in front.
- **Depth:** push distance back with `flat` towards the sky colour (.1 to .5) and less contrast. A dark, slightly soft piece near the lens helps at once.
- **Light:** one direction. A warm add glow or a cool multiply gradient over the whole set unites pieces from different books best. Match white points with `tint`, `contrast`, `sat`.
- **Paper:** shadow .3 to .5. Rims 2 to 3 px, colour of old vellum, never white.
- **Speed:** under about 0.4 s a frame. Bake static layers once, give draw2d a `key`.

## What strangers and critics name most
1. **Soft beside sharp.** Never enlarge a scan past 1.6 times. If a plate is softer than the figures, find a better scan or show it smaller.
2. **Thick pale rims,** worst against black. Puppets age their edge by themselves; single cut-outs need `edge=.85`. On dark pictures tint the rim down.
3. **Figures that sit on the picture** instead of in it. The plough cuts the soil, the hoof presses it.
4. **Brush marks of different scale** side by side.
5. **A gesture that hides its own point.** The hand or face that tells it is large, clear, against a plain ground, held.
6. **A jump with no pose in between.** From lying to sitting needs one pose that shows how.
7. **Cause does not touch effect.** Show the contact for one held pose.
8. **Nobody reacts.** At the key moment two or three faces near it change and look at it.
9. **Crowds fuse.** Five figures with clear gaps beat ten that overlap. Never two copies of one figure in one glance.
10. **Bodies like balloons.** A robe needs a knee, a lap, painted folds. Shade with hatching, not with airbrush.
11. **Olive paper.** The grade squeezes channels above .8, so bright vellum turns olive. Multiply it by about (1.18, 1.08, 1.0) and compare with the neighbour.
12. **Many hands in one picture.** One direction of light, one black, one sharpness, one thickness of line. One place where the eye lands first.

## Rules
- Edit only `scenes/sNN/`, `assets/cut/sNN*/`, `assets/plates/sNN*/`. Shared puppets, `kit/`, `edit/`, `audio/`, `docs/` and other scenes are read-only: several scenes import code from their neighbours. If the kit has a bug, report it.
- New scans only through tools/fetch.py (topic `sNN`). Its docstring lists the licences allowed. A source whose record says `"use": "refonly"` never comes on screen.
- No words, no letters. No generated figures. No gore, nothing sexual. Holy figures of living religions are awe, never jokes or monsters. The Fool never stands with both arms straight out and legs together.
- No git, no installs. No names or project details in web requests. Stop only programs you started.
- Nobody can answer questions. Decide, and list your decisions.
- Keep scratch files in a folder of your own. Other agents use the same scratch place and overwrite common names.

## Sharing the computer
- The graphics card does one job at a time. render.py and tools/blend.py wait in line by themselves; anything else goes through `python -m kit.gpuq run "label" -- COMMAND`. Never more than one job of yours waiting.
- Your own work of more than about 15 seconds on the processor (baking, cutting, simulating) takes one of two places: `python -m kit.gpuq cpu "s07 bake plates" -- .venv/Scripts/python.exe scenes/s07/bake_r1.py`. Put `cv2.setNumThreads(4)` into heavy scripts.
- Keep a command under about 100 seconds. Run a longer one in the background and look again. A render with an idle graphics card may still be working on the processor: do not stop it.

## Hand in
- The final, the two handover pictures, and `NOTES.md` brought up to date **in place**: replace what is no longer true, never add a dated round at the end. The list "Sound events" is complete, with exact times.
- Your report: length; what is truly on screen, second by second; what you did not do; which old times moved to which new ones; the weakest shot; what a neighbour must know. Be honest: a stranger who has read nothing watches the final next, and someone will repair what that stranger did not understand.
- `render.py --preview` and `--final` save a small copy in `history/` by themselves. Add a turning point with `python tools/history.py add FILE "one-line caption" --scene sNN`. Never add reference images.
