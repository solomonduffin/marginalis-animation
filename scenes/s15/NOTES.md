# s15 THE FOLDED LAND, 20.0 s

## Files
`geo.py` where everything is at time t (paper, camera, ships, line of light, pop-ups, people; numpy only). `sim.py`, `smooth.py`, `settle.py` the paper, in that order: see `fold_recipe.txt`; result `fold12.npz`. `people.py` the list of pop-ups and walkers. `ground.py` the painting on the paper. `sprites.py` walk cycles and pop-up pieces. `world.py` the Blender picture. `scene.py` the film's paper, grain and the inked moon of s14 on top. Looking tools: `soft.py` (quick pictures without the GPU), `check.py` and `seen.py` (paper through paper), `cutcheck.py` (the cut to s16), `flick.py`, `tile.py`. `fold.py` and `look.py` are the director's first test, unchanged.

Render: `python tools/blend.py "s15 final" scenes/s15/world.py final out/frames3d/s15 1920 1080 28 0 480 1 112`, then `python render.py s15 --final`. The `final` mode never takes more than 14 samples (denoised, about 1.4 s a frame) and renders coarse to fine, slow passages last, so the scene can be shown at any time. Do not edit `geo.py`, `world.py`, `people.py` or `fold12.npz` while it runs: each queue visit reads them again.

## What the paper does
One sheet, 21 by 28 folds (Miura-ori). Every triangle is kept rigid by a solver; a smooth guide surface tells the sheet where to go. Flat, rim picked up, far side gathers first, a standing mountain with a cave behind it, a ball.

## Cuts
- In, from s14: the moon at (0,0), radius 300 px. Scene 14's inked moon lies on top and fades out from 0.15 to 1.5 s; its last sky dissolves into this one until 1.9 s, round the moon. If the sky of s14 changes, change `SKY14` in `scene.py`.
- Out, to s16: the solid at (0,0), radius about 200 px, on near-black. Scene 16 keeps its own copy (`assets/plates/s16/solid.npz`, made from `fold12.npz` and `last.json`). `cutcheck.py` measures the cut in pixels: 0.0 at 21:00, after scene 16 had read the newest solid. If `fold12.npz` or the last camera changes, run `python scenes/s16/solid.py` again.
- The solid is still turning slowly at the cut; `body(t)` goes on to 22 s.

## Sound cues (seconds)
| time | what |
|---|---|
| 0.25 to 3.4 | the lens opens and the moon goes up and left and becomes small. Air, very wide |
| 3.5 to 5.0 | the largest ship turns 19 degrees. No sound, or one very low note. Ships never hum |
| 5.0 to 7.35 | the line of light runs from the horizon to us, faster and faster. A thin drawn-out breath |
| 5.87 to 5.97 | the far trees stand up, 25 of them, almost together: a riffle of card |
| 6.08 | castle, four strips. The largest paper snap |
| 6.17 / 6.26 / 6.35 / 6.38 / 6.50 | moat house / three trees / two trees / barn / two trees |
| 6.62 / 6.71 / 6.79 / 6.93 | sheep / sheep / sheep / cow, small flicks |
| 7.35 | the light passes the lens |
| 7.2 to 8.9 | the rim of the sheet is lifted. One long soft paper bend |
| 9.0 to 11.0 | folds run over the land from the far side. Many small creases, growing |
| 12.0 to 13.3 | the fastest gathering, strongest at 12.6. Heavy card, creaking |
| 13.4 to 15.0 | it stands and only settles, slowest at 14.6 (it never stops entirely). SILENCE, only the wind of the plain and small steps |
| 6.26 to 7.35 | the people stand up as the light passes them, one by one: tiny card flicks |
| from 7.0 | they set off one after another and walk at 8 poses a second, two steps a second. Paper feet, very quiet, never faster |
| 12.1 to 15.9 | trees and houses close one by one as the ground gets steep: `t1` in `geo.py` |
| 15.0 | the land leaves the ground. No thud, a weight taken away |
| 15.5 to 16.6 | the castle folds shut |
| 15.2 to 18.9 | night comes from everywhere at once |
| 16.0 to 18.3 | it folds smaller, fastest at 17.3. Dry clicks, closer and closer together |
| 16.8 to 17.9 | the last people fold away |
| 18.3 to 20.0 | the clicks thin out and stop. Nearly nothing |

## Scans on screen (all recorded as use "film", CC0 or public domain)
- Land and pop-ups, by way of the plates and cut-outs of s02: spinola_apr_milking, spinola_may_music, spinola_jul_mowing, spinola_sep_plowing, spinola_nov_threshing, spinola_plough_sow, cleres_flora_garden, lathem_patmos, lathem_george_castle, lathem_martin_castle, lathem_christopher_river, and the other landscapes named in `scenes/s02/NOTES.md`.
- People: nine sheets of the Weltchronik (Getty Ms. 33): golden_image, grapes_giant, log_hut, kneeling_brothers, temple, manna, slavery, two_walkers, astronomer. Ploughman: spinola_plough_sow. Poet: cleres_joanna. The Marotte: deck_knave_nooses (Cloisters Playing Cards).
- Back of the paper: vellum_w75_flyleaf_r.
- Drawn in code: ships, moon, plain and its ruled lines, folding screens, creases, light.

## Decisions
- The benchmark painting was only looked at, for mood: bone ground, dusty blue, long shadows, no lamps.
- The moon is squashed a little against the lens so that it stays a circle on screen: a wide lens draws a ball near the edge as an egg, and scene 14's moon is a circle.
- The castle is four strips on four ridges, cut between its buildings; the strips never stand further apart than they are wide.
- Ships neither come nor go. Three more stand out of the picture and send only their shadows.
- Trees close when the land under them gets steep, or they would stand out like bristles. The castle stays longest and turns a little of its face to us.
- The people go on over the edge and along the underside, and never look up.

## Weak spots, honestly
- The paper still passes through itself. Counted by `seen.py` with the final camera: nothing up to 10 s; at 13 s 263 places in all, nearly all hidden behind the front folds. Seen by the camera: about 10 at 12.0 s (the deepest 39 px), 5 at 14.5 s (31 px, the hem at the foot of the mountain, right of the middle), 7 at 15.0 s (17 px), and grazing contact of at most 4 px in the solid at the end.
- Stretching: on average 1 to 2.5 percent, 4.3 percent in the solid; single edges reach 27 percent for a moment near 13 s.
- The mountain never stands quite still between 13.4 and 15.0 s; it settles slowly.
- The ships are plain dark grey; the turn of the largest one, 3.5 to 5.0 s, is quiet and can be missed.
- The people are small from 13 s on.
- Walkers keep their own pace: on steep ground a foot can hang a little over the fold.
