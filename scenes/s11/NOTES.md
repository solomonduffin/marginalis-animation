# s11 THE TOWN BESIEGED (17.0 s)

One painted set, four gags read from left to right, then a red sun. All positions in scene.py are given as they stand in the last, wide frame.

## What happens
- 0.00-0.30 The spiral of the snail's shell fills the frame (spiral centre at 0,0; the same drawing as the last frame of s10). 0.30-1.50 it slides off to the left. The town is behind it.
- 1.10-4.50 Rabbits march a hunter home, tied by hands and feet to a pole. The first blows a horn, one with a spear walks behind. 2.0-2.6 and 3.2-4.2 the hunter struggles. 2.50 the brown rabbit at the back of the pole turns its head and looks at us, blinks at 3.0, is pleased at 3.75, looks ahead again at 4.25. The Marotte hops after them from 2.6.
- 4.45-5.15 The camera goes up the tower. The snail is climbing it. 4.875 the knights throw flowers. 5.375 the snail flinches, looks out again, 5.875 is delighted. Three flowers stay on it.
- 6.50 They throw their hats. 7.125 the straw hat lands on one of its eyes. It stops, looks at us, blinks at 7.625, looks at us.
- 7.95-8.60 Fast pan to the right behind a near tree.
- 8.50 The river painter at work, the demon sitting for her. We see the back of the panel. 8.75-9.0 she turns it round: his true likeness. 9.125 he jumps. 9.625 he is insulted. 9.875-10.1 he takes her brush and turns the panel away. 10.1-11.0 he paints, paint flies, some of it lands on her face. 11.0-11.25 he turns it round: a crowned beauty with his horns and teeth. A sparkle at 11.375. He is very pleased.
- 11.55-12.60 The camera draws back to the whole town.
- All through the scene ring-pupil eyes in the windows have followed whatever is going on. 12.375-13.25 they pop shut, house by house. The last one opens again at 13.75, looks left, looks right, shuts at 14.25.
- 13.125 The Marotte stops, 13.25 leans back and looks up at the far tower, where the Fool stands on the crane beside the open tear. 13.625 sad. 14.125 it hops on.
- 14.00-16.00 The red sun rolls up from behind the roofs. 14.4-15.0 everything turns to face it, birds go up from the roofs from 14.5 and are lost in the distance by 16.6. 14.5-14.8 the demon lets the brush fall. 14.9-15.5 all the eyes open again and look at it, gold in the black houses. 16.375 they close together.
- 16.4-17.0 Hold. Sun disc centred (0,-60), radius 220, roofs in silhouette.

## Sources (all "use":"film")
| name | used for | licence |
|---|---|---|
| city_getty_sudracae | the tower with the wooden hoarding and its defenders, the blue-roofed tower, the cream and pink houses, bushes, tree | CC0 |
| castle_getty_roussillon | the twin towers and the grey round tower on the right | CC0 |
| city_getty_jerusalem_walls | the red and blue roofs in the middle, the wall, the snail's round tower | CC0 |
| lathem_martin_castle | the brown gatehouse behind the twin towers, the road | CC0 |
| lathem_christopher_river | the chapel | CC0 |
| lathem_patmos, lathem_george_castle | sky and grass | CC0 |
| babel_ystoires_flemish | the Fool's far tower with its crane | public domain |
| night_parade_mia | the red of the sun: brush wash from the Night Parade scroll, so that s12 can take it over | public domain |
| cleres_irene_painter | easel, frame, pole | CC0 |
| cleres_ceres_fields | the lady in the demon's portrait of himself | CC0 |

Also, read only: shared cast (snail, rabbits, sitter, painter, soldiers, villagers, loose hats), the Fool and the short Marotte, s02's far landscape, crooked house, grass, branch and near tree, s08's window eyes (copied to assets/cut/s11), the page's flowers. Drawn by script, not from a scan: ropes, brush, flying paint, birds, light.

## Decisions nobody could be asked about
- Lathem look, as the script asks, not the flat black-outline houses of s05. It is the same kind of town, not the same drawing.
- The short Marotte is used, because its stick breaks in s08.
- The Fool stands on the crane arm. A first version seemed to hang from it; that is why he is above it.
- The eyes open once more for the sun. The script only asks that they shut; "everything turns to face it" seemed to include the houses. They are shut again before the cut.
- The beauty in the second portrait keeps the demon's own horns and teeth, so the joke needs no explanation.
- The hunter is the man in the green hood (vil_pointer): the only villager with a short coat and two free legs.

## For the neighbours
- IN from s10: dm.shell_fill(S,3600,screen=True), at rest until 0.30.
- OUT to s12: out/handover/s11_last.png; sun picture assets/plates/s11/sun.png drawn at (0,-60), w=456 (the painted disc inside has radius 220).

## Sound, exact times
0.30-1.50 a heavy wet slide, left · 1.1-4.5 drum and horn march, a step every 0.4 s, horn loudest 1.5-3.5 · 2.0-2.6, 3.2-4.2 the hunter's muffled complaint, rope creak · 2.50 one dry tick (the rabbit looks), 3.0 blink · 3.1, 3.6, 4.1, 4.6 bells of the Marotte · 4.875-7.2 soft pats of flowers, small battle cries · 5.375 squeak · 6.5, 6.625 three whooshes (hats) · 7.125 a hat on an eye: small "pock", then silence · 7.625 blink · 7.95-8.60 whoosh of the pan, a tree passing at 8.25 · 8.75 wood turning, 9.125 gasp, 9.625 growl · 9.875 wood turning · 10.1-11.0 mad scrubbing, splashes 10.25, 10.5, 10.75 · 11.0 wood turning · 11.375 a little bell "ting" · 12.375, 12.5, 12.625, 12.75, 12.875, 13.0, 13.125, 13.25 shutters clapping one after another · 12.375, 12.75, 13.125 bells · 13.25-14.0 quiet, one far high note (the tear) · 13.75 one small creak (the last eye), 14.25 clap · 14.0-16.0 a deep drum roll or gong swelling · 14.5 wings · 14.8 a brush drops on sand, soft · 14.9-15.5 a run of small clicks (eyes) · 16.375 one single clap (all eyes) · then only the low note into s12

## Files
scene.py (the scene) · bake.py (scans to plates; `bake.py NAME`) · cuts1-4.json (outlines for tools/cut.py) · late.py (loads scene.py when the render starts, not when it queues) · cpu.py (quick look without the GPU)
