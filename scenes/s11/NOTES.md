# s11 THE TOWN BESIEGED (16.5 s)

One painted set, four gags read from left to right, then the point of the scene: the Marotte sees the Fool on his tower and goes to him. Then a red sun. Positions in scene.py are given as they stand in the last, wide frame. Two clocks in the code: `R` is the scene's own second, `TT(R)` the older, longer clock on which the gags were first timed. **All times below are the scene's own seconds.**

## What happens
- 0.00-1.60 The snail's shell, the painted one of s10 (assets/cut/s10/shell_big.png), slides off to the left at 1400 px/s without a stop (spiral centre at x=-1400*t). Behind it is HIS city: five crooked portraits of him on the wall, his golden statue with a small snail climbing on it, a man in the red hat of Order standing before it with the ordered smile.
- 1.38-1.88 The horn rabbit blows: the red hat flies off (1.38, gone at 2.88). The man is shocked, his hair blows. **2.00-2.50 eyes shut, he feels the wind. From 2.50 he laughs, arms up, hopping,** until the camera leaves him (3.9-4.65).
- 1.10-4.10 Four rabbits carry a hunter home on a pole. 1.62 the brown one turns its head and looks at us, blinks 2.00, is pleased 2.25, looks ahead 2.62. The first carrier starts at the horn, then looks up at the laughing man (2.38-3.38). The Marotte hops past from 2.12. 3.12 the last one, with the spear, stops dead, ears up; 3.50 stares at us; blinks 3.88; 4.12 trots on.
- 3.90-4.65 The camera goes up the wall. The snail is climbing it. 4.38-5.8 the four defenders take flowers, show them, wind up and throw them from their hands. 4.88 the snail flinches, 5.38 is delighted.
- 5.78 They take off their hats and throw them (5.9-6.1). 6.38 the straw hat lands on one of its eyes. It looks at us, blinks 6.88, looks at us.
- 7.20-7.85 Fast pan to the right behind a near tree.
- 7.85-11.0 The demon sits for the river painter, now closer. 8.0-8.25 she turns the panel: his true likeness. 8.38 he jumps. 8.88 insulted. 9.12 he takes her brush, turns the panel away, paints 9.35-10.25, paint lands on her face. 10.25-10.5 he turns it round: a crowned beauty with his horns and teeth. Sparkle 10.62. **10.62-12.0 her pleasure:** she smiles (the smile she had to wear in s06 is now her own), two little jumps, hand to her heart; she keeps the smile.
- 11.2-11.9 The camera draws back to the whole town. The statue lies on its back now. 11.54-12.32 the eyes in the windows pop shut in seven small groups.
- 11.88-12.0 The small torn hole beside the Fool's tower flares (until 12.6-13.0). 11.88 the Marotte stops, looks at us, blinks (12.12), turns round (12.12-12.25), leans back and looks up at him (until 13.0).
- **13.00-15.00 The insert, 2 s.** The Fool on the round tower, crown on, Compass up. 13.00-13.50 COMMAND: he swings his open hand at the last house with open eyes, mouth open. It looks at him and shuts one eye (13.50) and the other (13.62). 13.50-14.00 NOTHING: he stares, blinks, his arm sinks. 14.00-14.62 he turns his head to the Compass and SHAKES it, five hard swings. 14.62-15.00 it sinks, he hangs his head.
- 15.00 Wide again. The Marotte sees it, sad; 15.12 delighted; from 15.25 she hops into the picture towards the tower (15.25, 15.62, 16.0, last landing 16.38).
- 15.0-16.2 The red sun rolls up behind the roofs, everybody turns to it, birds go up, the eyes open gold in the black houses and close together at 16.24. Only the Marotte and the Fool keep some red. The camera draws back all the way to the cut and comes to rest exactly there.

## Sources (all "use":"film")
| name | used for | licence |
|---|---|---|
| city_getty_sudracae | the tower with the wooden hoarding and its defenders, the blue-roofed tower, the cream and pink houses, bushes, tree | CC0 |
| castle_getty_roussillon | the twin towers and the grey round tower on the right | CC0 |
| city_getty_jerusalem_walls | the red and blue roofs in the middle, the wall, the snail's round tower | CC0 |
| lathem_martin_castle | the brown gatehouse behind the twin towers, the road | CC0 |
| lathem_christopher_river | the chapel | CC0 |
| lathem_patmos, lathem_george_castle | sky and grass | CC0 |
| night_parade_mia | the red of the sun, so that s12 can take it over | public domain |
| cleres_irene_painter | easel, frame, pole | CC0 |
| cleres_ceres_fields | the lady in the demon's portrait of himself | CC0 |

Read only from other folders: assets/cut/s09/tower.png (the one tower), the Fool and the short Marotte, shared cast, s02's far landscape, grass, branch and near tree, the torn hole of scenes/s10/world.py (`rift`, `tear`), the page's flowers. Drawn by script: ropes, brush, flying paint, birds, light, the three strokes in front of the horn. From s06 the portrait port0.png and the painter's smile, from s08 the golden statue bk/col_0.png, from s10 the painted shell and snail, from the cast the green villager and hat_of_order.png. (shell_aged.png is no longer used.)

## Decisions nobody could be asked about
- The insert and the wide shot show the WHOLE tower of s09 (director's note, 22:32). s10 shows its top broken. An earlier half-finished version here used the broken one; bake_tower.py makes it (ftower_*.png), not on screen now.
- The tear stands behind him, on his left in the picture; he has turned his back on it to be looked at by the town. In the wide shots it is the same hole, small, with the drawn light of kit/riftlight.py.
- The short Marotte is used, because its stick breaks in s08.
- The tower is not drawn before 7.5 s: behind the defenders it made a pale ghost.
- The beauty in the second portrait keeps the demon's own horns and teeth.

## Weak spots
- In the wide shot the point of the green soldier's helmet still touches the crown of the Fool's tower (the defenders duck there, so that it stands clear).
- The Fool's tower hides a strip of about 40 px on the left of the sun in the last picture.
- She sets off while it is already getting dark; her red is what one follows.

- While the man laughs, the horn rabbit walks past in front of his body; head and arms stay clear.
- The easel shows her crowned with the demon's horns, not a new portrait.

## For the neighbours
- IN from s10: spiral centre at (0,0) at t=0, moving left at 1400 px/s (out/handover/s10_NOTE.txt).
- OUT to s12: out/handover/s11_last.png is the last frame of the finished video. **It has changed at 00:20 (torn hole, statue, portraits): render s12 again; its setup takes the new frame by itself.** out/handover/s11_first.png is my first frame. Sun picture assets/plates/s11/sun.png at (0,-60), w=456 (disc radius 220).

## Sound, exact times
0.00-1.50 a heavy wet slide, left, steady (goes on from s10) · 1.1-4.3 drum march, a step every 0.4 s · **1.38-1.88 the horn, one rude blast; 1.38 a hat popping off, its whirr to 2.8 · 1.5-2.5 soft wind · 2.50-4.2 a man's laugh, starting small, then full** · 1.62 one dry tick (the rabbit looks), 2.00 blink · 1.5-2.6 and 3.1-3.9 the hunter's muffled complaint · 2.12, 2.62, 3.12, 3.62, 4.12 bells of the Marotte · 3.12 the march loses one drum (the last rabbit stops), 3.88 blink · 4.38-6.0 small battle cries, soft pats of flowers from 5.0 · 4.88 squeak · 5.9, 6.0, 6.1 three whooshes (hats) · 6.38 a hat on an eye: small "pock", then silence · 6.88 blink · 7.20-7.85 whoosh of the pan, a tree passing at 7.5 · 8.00 wood turning, 8.38 gasp, 8.88 growl · 9.12 wood turning · 9.35-10.25 mad scrubbing, splashes 9.5, 9.75, 10.0 · 10.25 wood turning · 10.62 a little bell "ting", then her happy hum to 12.0, two small jumps landing 11.09 and 11.65 · 10.38, 10.75, 11.12, 11.5 bells · 11.54, 11.65, 11.76, 11.88, 11.99, 12.10, 12.32 shutters clapping one after another · 11.88-13.0 the tear flares: one far high note · 12.25-13.0 quiet · 13.00-13.50 his cap's bells, a commanding breath · 13.50 clap, 13.62 clap (the last two eyes) · 13.62-14.00 nothing · 14.00, 14.12, 14.25, 14.38, 14.50 the Compass rattles, hard · 14.62-15.00 one low sigh · 15.12 one glad bell, then hops 15.25, 15.62, 16.0 (bells) · 14.9-16.2 a deep gong swelling · 15.0 wings · 15.2 a brush drops on sand, soft · 15.2-15.65 a run of small clicks (eyes) · 16.24 one single clap (all eyes) · then only the low note into s12

## Files
scene.py (the scene; the small turret in `middle()` hides a seam of the plate) · bake.py (scans to plates; `bake.py NAME`) · cuts1-4.json (outlines for tools/cut.py) · cpu.py (quick look without the GPU) · _patch.py, _patch2.py, _p3.py, _p4.py to _p8.py (edits already applied to scene.py, kept as a record: do not run them again) · late.py (old, not needed)

## State, 00:22
All points of the director up to 00:03 are in out/scenes/s11.mp4 (00:20, 396 frames, 16.500 s). Versions: out/versions/s11_dir2/ (before; s11_0002 first new version; s11_0020 this one).

## PAUSE, 00:44 (work in progress; scene.py runs)
- Done in scene.py, seen on the CPU only: red hats on everybody, portraits on the tower, snail on the front of the statue, hair in the wind, the open-mouthed laugh, the big Marotte (stop 11.75, looks up left 12.0, joy 12.5, sets off 14.875), insert 12.75-14.75 with three shakes, eyes close in six groups with a half shut stage, birds still there at the cut. New parts: bake_city.py.
- Half done: nothing rendered on the GPU yet (stills tag q1 and the final wait in the line).
- Next: look at the stills, final, handover frames, out/handover/s11_tail for s12, new times in this file.
