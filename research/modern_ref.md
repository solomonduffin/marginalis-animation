# Modern references: scenes 13 to 16 and the relic (scene 04)

**Style reference only. Nothing listed here goes into the film.** All 74 images are logged `refonly` in `research/sources/modern_ref.jsonl` and stay in the gitignored `research/raw/modern_ref/`. Take light, proportion, rhythm and restraint from them, never a shape, character or composition.

`docs/DIRECTION.md` and `docs/SCRIPT.md` win wherever this file disagrees. The notes under "Next push" are about the look frames as they stood at about 19:45 on 23 December.

## What separates the great ones from generic sci-fi

1. **One light, one direction, most of the frame quiet.** Sugimoto's pseudosphere is 77% near-black (#171717); his Kuen surface is 63% (#1a1a1a). Generic sci-fi lights everything.
2. **Two or three hues in big flat areas, one accent under about 5%.** The gold on the pyramid fleet covers about 0.5% of the picture.
3. **Detail in clusters, against emptiness.** Druillet is dense, but the density sits against a flat sky or a blank wall. Evenly spread detail reads as noise.
4. **One tiny known thing.** A person small in the frame, placed exactly on the edge between light and dark. The man in the Kynes lab is about 9% of the height, the one in the awoken interior about 7%. For real vastness go smaller, 2 to 5%.
5. **Shapes with a purpose they refuse to explain.** No windows, cockpits, panel lines, lens flares, blue-orange grade or haze over everything.
6. **A visible hand or tool.** Plaster scratches, stipple, dry brush, hatching that follows form.
7. **Buildings that are also faces, bodies or ornament** (Druillet).
8. **Hard long shadows, sometimes from something out of frame** (Sage, Tanguy).
9. **Depth by value sliding toward the sky colour, not by blur.**
10. **Slow constant motion.** No whoosh, no overshoot. Big things move 3 to 5 times slower than you expect.

Quick test for any frame: shrink it to 160 px wide. If you cannot name the subject, the light direction and the accent, it is not there yet.

---

## Scene 13, the blue heaven

**Benchmarks:** supplied `02-golden-angels-starry-night.png`, `hablik_firmament.jpg`, `norstein_doorway_light.jpg`.

**Palette.** Lapis `#0f0c44` `#151a73` `#2a4599`, light strokes `#4d91c0` `#9fd6ea`. Gold from crease to glint `#7f503f` `#c78e48` `#eada74` `#fff3c4`. In the supplied picture blue is about 80% of the frame and gold about 15%. Nothing else except the Fool.

**Light.** Two sources only: the pale core, and the halos. Gold is lit warm from below and in front, with a dark brown line in every crease, so it reads as carved and gilded.

**Line and texture.** Separate brush strokes with a beginning and an end, 40 to 160 px long and 3 to 9 px wide, lying along the current. Lapis grain. Stars are punched gilt dots, some with a ring of smaller punches.

**Scale.** Vary it. The Fool at 35 to 40% of frame height for the entry, then a wide where he is about 6% and the rings of angels stand at three depths. The core is never reached.

**Camera.** A slow fall upward with a roll of 20 to 30 degrees across the whole shot. The rings turn against each other at ratios that never line up (1, -0.618, 0.382).

**Motion.** Sky smooth at 24. Angels are manuscript figures, so 8 poses a second; only their orbit is smooth.

**How to build it**
- *Strokes, not marbling* (starting values, not tested)*:* seed about 20,000 points and draw each as a short textured quad bent along the flow field (curl noise plus 5 to 7 vortices). Give each stroke one flat colour picked from five blues, sort dark to light, fade it in and out over 40 to 60 frames, and stagger the births so the field never pops.
- *Hablik's idea, restated:* wide concentric bands of dark and pale lapis around the core, broken by radial brushing. This gives the eye a target, which a field of equal vortices does not.
- *Core:* pale cream `#fff3c4` falling to lapis through dry-brush radial strokes, not a smooth orange glow.
- *Blender option:* geometry nodes, strokes instanced on the inside of a sphere, normals aligned to a baked flow map, EEVEE, emission only.

**Original twist.** The vortices are geared like volvelles: where two meet they turn opposite ways and small gilt teeth show for a moment. Angels come from period gilded figures. Do not reuse Coraline's jointed wooden angels or their hair.

**Next push.** The flow is beautiful but equally strong everywhere and reads as satin. Give it a dark quiet third, discrete stroke ends, and bands around the core. The core's orange rim is the only hue outside lapis and gold; take it to pale gold.

---

## Scene 14, the builders of the impossible

**Benchmarks:** `druillet_star_crossing.jpg`, `druillet_delirius_spread.jpg`, `druillet_nested_octagon.jpg`, `sparth_leaning_monoliths.jpg`, supplied `17` (yellow sun) and `08` (maze tower).

**Palette.** Sky `#f1612d` to `#ecae5e` to `#fdf1d5`. Mass `#250f0c` `#592d25` `#834b3c`. Lit face `#dcc84a` `#f1e27b`. Shadow is cool: `#4d547b` `#514d76`, teal `#558d8a` as the small accent. Ink `#121018`.

**Light.** A low sun disc behind. Three flat tones per form plus ink; no gradient on any object. The sky is the only ramp, and it carries brush or print grain.

**Line.** Outline from depth, normal and object-ID edges, 2 to 5 px, thicker on the shadow side, with small breaks. Hatching appears only in shadow and follows the surface.

**Scale.** Rivers of citizens 4 to 12 px tall as cream dots along the causeways, dust between the layers, one line of birds. Crop the builders with the frame: a god that fits in the picture is a statue.

**Camera.** Low and wide (18 to 24 mm), a slow crane up, then the frame's idea of "up" rolls 90 degrees while the citizens stay glued to their own floor.

**Motion.** Gods smooth, 3 to 5 times slower than expected. Blocks drift, then lock and hold dead still.

**How to build it**
- *Engraved tone.* Line width carries the value, so one function does light, half-tone and shadow. Compiled and measured: the printed tone comes out equal to the tone asked for. A version with a hand wobble is in `research/modern_ref_glsl_test.py`:

```glsl
// d: 0 black .. 1 paper. coord: a coordinate lying ON the surface, in lines.
float engrave(float d,float coord){ float w=fwidth(coord);
  float tri=abs(fract(coord)-.5)*2.; return smoothstep(-w,w,tri-(1.-d)); }
```
  Two faults seen in the test. It turns to moire on ground that runs to the horizon: fade it to its average tone once `fwidth(coord)` passes about 0.35. The lines also jump where the chosen surface axis changes: pick the axis per object, not per pixel.
- *Many ups:* one arch or stair module, instanced in three rotations inside one octagonal frame. Repeat the frame inside itself 5 to 7 times at 0.78 scale for the corridor with light at its end.
- *Blender option:* flat emission by facing angle in EEVEE, plus separate depth, normal and ID passes; draw the ink in numpy so it can wobble on 8s for paper things and stay steady for gods.

**Original twist.** The building parts are our own manuscript material: arcades from the Babel pages, looms, compasses, the great sphere. Do not use Druillet's skulls, spiked helmets or biomechanical ribs, or his page layouts.

**Next push.** The strongest look so far. It is centred, symmetrical and fits the frame, so it reads as an idol. Crop it, set it off-centre, and add the crowd. The detail on the torso is evenly noisy: clear two thirds of it to flat colour and keep the density on head and hands. The teal shadow is missing, and the sky's ink lines should thin out near the figure.

---

## Scene 15, the folded land

**Benchmarks:** `sage_danger_construction.jpg`, `sage_tomorrow_is_never.jpg`, `fomenko_corrugated_storm.jpg`, `destiny_white_slab_tower.jpg`, supplied `21` (Sage) and `11` (fleet, for hierarchy only).

**Palette.** `#181a13` `#4b5140` `#696e58` `#7e8d73` `#a9a489` `#d8d5c3`, sky `#93a9bd`. White slabs `#dfe0df` `#8a8a88` `#252523`. The folded painting is the only strong colour in the scene, so it needs no other accent.

**Light.** One sun at about 12 degrees, hard, everything sharing it. Shadows 4 to 5 times as long as the thing that casts them (a 12 degree sun gives 4.7). Some come from forms we never see.

**Line and texture.** Matt, nearly blank, faint dry-brush streaks along the long axis. No ink outline at all: that is the contrast with scene 14. A few 1 px hairlines (a stair, a cord).

**Scale.** One hero form, three or four middle ones, many small, fading toward the sky colour. The known thing is the crooked house, or one sheep standing on a fold.

**Camera.** Still, or a very slow sideways drift. Nearly silent.

**Motion.** Folding travels across the land as one wave, each crease easing without overshoot. Forms close, lift and hang.

**How to build it**
- *Miura fold, exact.* Checked numerically: edge lengths and corner angles stay constant and every facet stays flat at all four fold angles tried. For edges `a`, `b`, sector angle `g`, fold angle `th` from 0 (flat) to pi/2:

```
c = cos(th)*tan(g);  q = sqrt(1+c*c)
S = b*c/q;  V = b/q;  H = a*sin(th)*sin(g);  L = a*sqrt(1-(sin(th)*sin(g))^2)
vertex(i,j) = ( S*i,  L*j + V*(i odd),  H*(j odd) )
```
  `scenes/s15/fold.py` uses the same formula, and with one `th` for the whole sheet it is exact (0% stretch). **A fold that travels is not exact.** Worst edge stretch, measured through that function for `th` going from 0.2 to 1.2, sheet 25 vertices across:

  | Ramp length | fold travels along i | fold travels along j |
  |---|---|---|
  | 12 cells | 127% | 72% |
  | 24 cells | 59% | 24% |
  | 48 cells | 28% | 7% |

  So send the wave along `j` with a ramp of 48 cells or more, or fold each strip of land with its own single `th` and cut the sheet along creases. The error builds up away from the first row, so anchoring the sums at the middle row should roughly halve it (not tested).
- *The reverse of the land is bare vellum* `#e9dfc6`, so each fold hides the painting and shows blank skin.
- *Paper shader:* diffuse plus about 15% translucency, a soft dark line in valley creases, a pale worn line on ridges. Cycles sun at 0.5 degree angular size.
- *Fog by hand:* mix toward the sky colour by distance; no volume render.

**Original twist.** The ships are folded from the same sheet as the land, so each shows a scrap of the scene 02 valley on one face. Follow the direction bible: no lights and no glow, so leave out the gold seams of the supplied fleet, and avoid plain upright black pyramids, which belong to Destiny.

**Next push.** The fold itself works while it is uniform; see the table before making it travel. The ground beyond is an empty plane with a ruler-straight horizon: let the folding be the horizon, or lose the horizon in haze as Sage does. The ships are one wedge repeated; give them a hero, unequal sizes and different tilts. Lengthen the ships' shadows and let one fall across the painting.

---

## Scene 16, the Geometer

**Benchmarks:** `sugimoto_0006_kuen.jpg`, `sugimoto_0009_pseudosphere.jpg`, `finlay_crystal_face.jpg`, `laffoley_mind_body_alpha.jpg`, `dune_worm_eye.jpg` (fibres as an iris).

**Palette.** Ground `#171717` to `#1a1a1a`, not pure black. Plaster `#454545` `#767676` `#a9a9a9` `#dadada`. The spectral moment uses manuscript pigments: `#db3b26` `#2a4599` `#eada74`. End on `#f9f6ee`.

**Light.** One soft key, upper left, grazing. No fill. A rim so faint you doubt it. The terminator should curve across the form; that curve is the drawing. Aim for 60 to 75% of the frame under `#272727`.

**Texture.** Hairline scratches along one parameter direction, a few tiny chips on the sharp edges, two or three incised lines cut slightly unevenly by hand. A full regular grid reads as wireframe.

**Scale.** The Fool, as lines, no more than 4% of the height, standing where the light ends.

**Camera.** Frontal and locked, a 2 to 4% push over the whole shot. No cuts inside the transformation.

**Motion.** Smooth 24, sinusoidal. Colours part, become points, points ride standing waves, waves close into surfaces, surfaces gather into a being, the eye turns. Collapse to a dot in about 20 frames, then white.

**How to build it**
- *Surfaces* (curvature checked numerically: Kuen -1.000 at three points, Dini -0.962 as theory predicts for a=1, b=0.2):

```
Kuen:  d = 1+u*u*sin(v)^2
       x = 2(cos u + u sin u) sin v / d;  y = 2(sin u - u cos u) sin v / d;  z = ln tan(v/2) + 2 cos v / d
Dini:  x = a cos u sin v;  y = a sin u sin v;  z = a(cos v + ln tan(v/2)) + b u
Helicoid to catenoid, t from 0 to pi/2:
       x =  cos t sinh v sin u + sin t cosh v cos u
       y = -cos t sinh v cos u + sin t cosh v sin u
       z =  u cos t + v sin t
```
  The last one bends without stretching (metric identical at all three `t` tried), so an engraved grid or a drawing on it stays true. It is the best single move for "waves close into surfaces". `research/modern_ref_math_test.py` draws all three.
- *Points to surface:* keep one (u,v) per point through every morph so points never swap places.
- *An iris that is a real mechanism:* straight rods between two rings. Turn one ring by `phi` and the opening closes to `R*|cos(phi/2)|`, exactly zero at half a turn. Checked, and ray-marched in the GLSL test with 36 rods each way. No bent parts, nothing faked, and it is made only of lines and circles.
- *Plaster in Cycles:* one area light, bounces limited to 1 or 2, bump from noise stretched about 60:1 along u.

**Original twist.** The being is made from what the compass does: arcs, bisections, rotations. Its pupil is the Fool's circle. Do not reproduce Sugimoto's framing of a single model on a dark ground.

**Next push.** The seraph is a real invention. It is lit too evenly: most surfaces sit near white, so the form flattens. Move the key further round to the side, let at least half of each wing fall into the dark, lift the ground from black to `#171717`, and replace most of the grid with scratches and two or three incised lines. The ring-and-beads halo is the one part that looks like stock sci-fi.

---

## The relic, scene 04

**Benchmarks:** `destiny_drowned_temple.jpg`, `dune_kynes_lab.jpg`, `destiny_awoken_interior.jpg`, `destiny_temple_light_floor.jpg`.

- Near-black blue-green room (`#12262b`), two pale masses barely lit, and one gold light. The brightest shape is on the floor, not in the air.
- Light arrives from above or from the drawn circle, never from the walls.
- The Fool stands on the rim of the lit circle, half in and half out.
- The geometric intruder borrows scene 16's rules for a third of a second: one hard key, plaster and gold, smooth 24. That is the promise scene 16 keeps.
- Leave out the lily pads, crystals and wall lamps. They are what makes the awoken room a game level.

## Lessons for the cut-outs

- **Norstein:** thin translucent sheets, soft edges, and light treated as a place you could walk into.
- **Rock of Ages (supplied 01):** hard cut edges, separate jaw, limbs on visible hinges. Stiffness is the joke.
- **Turris Babel (Mimra, 1989):** scraps of old print hung in deep space, so black does the work of a set.

## Running the tests

`research/modern_ref_glsl_test.py` and `research/modern_ref_math_test.py` write to `research/sheets/`. They are studies of technique, not scene code. Run alone they land on the integrated AMD chip; set `SHIM_MCCOMPAT=0x800000001` to use the RTX 4080. `kit/engine.py` already handles this in its own way.

## Catalogue

Boxes are `[x0, y0, x1, y1]` in pixels of the saved file. Every box was cropped and looked at (`research/sheets/modern_ref_boxes_all.jpg`). Files are in `research/raw/modern_ref/`. Rights are reserved unless the last column says otherwise.

### Worth studying closely

| File | Size | Maker | Serves | Boxes |
|---|---|---|---|---|
| druillet_star_crossing.jpg | 1200x1033 | Philippe Druillet | sc14 causeways crossing toward a black sun | black sun `[515, 285, 715, 430]`; crossing causeways `[515, 0, 710, 290]` |
| druillet_nested_octagon.jpg | 1242x1600 | Philippe Druillet | sc14 to 15 nested frame corridor with light at the end | cracked wall against carved pillar `[150, 580, 440, 1140]`; lit opening `[550, 690, 885, 1085]` |
| druillet_delirius_spread.jpg | 1440x937 | Philippe Druillet | sc14 flat orange sky, crowd, tower | flat orange sky `[15, 245, 460, 500]`; crowd, near faces to dots `[560, 690, 1250, 930]`; tower `[400, 130, 650, 820]` |
| sparth_leaning_monoliths.jpg | 990x1414 | Nicolas 'Sparth' Bouvier | sc14-15 two-tone planes, colour not detail | two-tone masses `[0, 130, 715, 610]`; ship as scale cue `[700, 1000, 895, 1170]` |
| destiny_white_slab_tower.jpg | 1600x900 | Dima Goryainov / Bungie | sc15 white slabs, hairline stair, one black slot | hairline stair `[930, 20, 1225, 890]`; black slot `[660, 90, 805, 520]` |
| destiny_temple_light_floor.jpg | 1600x900 | Dima Goryainov / Bungie | relic sc04 light pattern on floor | light on slab `[574, 500, 1446, 750]`; ring `[1095, 335, 1250, 508]` |
| destiny_drowned_temple.jpg | 1600x900 | Dima Goryainov / Bungie | relic sc04 dark roots, two lit pylons | lit pylons `[448, 475, 1200, 765]` |
| destiny_awoken_interior.jpg | 1600x900 | Sung Choi / Bungie | relic sc04 circular floor drawing, light from above | floor disc `[555, 455, 1015, 640]`; figure `[825, 600, 875, 670]` |
| sugimoto_0009_pseudosphere.jpg | 2406x3000 | Hiroshi Sugimoto | sc16 benchmark for light on plaster | tool scratches and incised line `[1000, 1650, 1420, 2500]`; blunt tip `[1150, 1190, 1240, 1335]` |
| sugimoto_0006_kuen.jpg | 962x1200 | Hiroshi Sugimoto | sc16 benchmark for curved terminator | curved terminator `[180, 160, 620, 960]`; chipped edge `[180, 870, 690, 1050]` |
| sage_tomorrow_is_never.jpg | 659x451 | Kay Sage | sc15 lattice towers in fog, no ground | near tower `[395, 15, 535, 440]`; faded tower `[200, 140, 245, 310]` |
| sage_danger_construction.jpg | 1025x726 | Kay Sage | sc15 raking light, thin bridge | blade bridge `[230, 215, 860, 465]` |
| fomenko_corrugated_storm.jpg | 640x457 | Anatoly Fomenko | sc15 pleated planes invading a hatched sky; one tiny man | pleats `[265, 90, 632, 418]`; tiny man `[198, 370, 222, 445]` |
| moebius_floating_mount.jpg | 2500x1763 | Jean 'Moebius' Giraud | sc15 land lifted off the horizon | mount `[985, 330, 2375, 1230]`; tiny figures `[1510, 1570, 1597, 1657]` |
| norstein_doorway_light.jpg | 1920x1080 | Yuri Norstein, Francesca Yarbusova | sc13/16 light as a place to walk into; layered glass | doorway `[960, 0, 1175, 300]`; light pool `[480, 290, 1190, 940]` |
| finlay_crystal_face.jpg | 1000x978 | Virgil Finlay | sc16 stipple to face; small figure made of lines | figure made of lines `[80, 470, 720, 978]`; stippled face `[500, 105, 950, 830]` |
| hablik_firmament.jpg | 3840x2560 | Wenzel Hablik (1881-1934) | sc13 planets around a pale core. Painting is PD, photo CC BY 4.0 | core and pale bands `[1100, 500, 2750, 1700]` |
| dune_kynes_lab.jpg | 1920x803 | Deak Ferrand / Rodeo FX | relic sc04: one shaft of light, round floor, tiny man | oculus `[130, 30, 1225, 470]`; lit floor `[305, 645, 1670, 770]`; man on the light edge `[1505, 690, 1560, 770]` |
| dune_spaceport.jpg | 1920x722 | Deak Ferrand / Rodeo FX | sc14-15: foreground black shape frames far mass; three figures, a crowd as a thin line | three figures `[1195, 480, 1325, 595]`; black frame `[0, 0, 1920, 225]` |
| dune_worm_eye.jpg | 1920x1080 | signed ANEV; (c) 2021 Legendary Pictures | sc14-16: ring of fine fibres as a face, two figures | fibre iris `[563, 339, 1381, 750]`; two figures `[870, 765, 1030, 940]` |
| dune_imperial_sphere.jpg | 1200x1200 | Deak Ferrand / Rodeo FX | sc16: plain sphere made huge by cloud and two cuts | sphere `[250, 180, 910, 875]` |
| dune_troop_ship.jpg | 1200x452 | Deak Ferrand / Rodeo FX | sc15: fleet of standing masses in dust haze | single lit seam `[835, 55, 990, 372]` |
| supplied 02-golden-angels-starry-night.png | 998x572 | supplied reference | sc13 gold against lapis | angel `[225, 65, 430, 530]`; vortex `[815, 375, 995, 560]` |
| supplied 08-rocket-tower-army.png | 754x928 | supplied reference | sc14 tower as maze, crowd below | maze tower `[195, 255, 500, 700]`; crowd `[0, 785, 754, 920]` |
| supplied 11-pyramid-fleet-space.png | 1174x666 | supplied reference | sc15 one large, many small, one light | hero form `[675, 70, 1065, 440]` |

### The rest

| File | Size | Maker | Serves | Rights |
|---|---|---|---|---|
| druillet_colossus_hall.jpg | 1600x1055 | Philippe Druillet | sc14 colossi flanking a causeway of dots of people | reserved |
| druillet_canyon_city.jpg | 800x1103 | Philippe Druillet | sc14 V-shaped canyon of buildings | reserved |
| druillet_mask_road.jpg | 800x1038 | Philippe Druillet | sc14 orange to blue sky, architecture is a face | reserved |
| druillet_bridge_stars.jpg | 1200x798 | Philippe Druillet | sc14 bridge standing on planets | reserved |
| druillet_ship_mandala.jpg | 1195x1600 | Philippe Druillet | sc14 bilateral ornament machine | reserved |
| druillet_stairs_all_gravities.jpg | 913x1200 | Philippe Druillet | sc14 many gravities in one octagonal frame | reserved |
| sparth_ribbed_wing_orange.jpg | 990x1623 | Nicolas 'Sparth' Bouvier | sc14 ribbed wing against sun disc | reserved |
| sparth_city_shapes.jpg | 990x1320 | Nicolas 'Sparth' Bouvier | sc14 shape layering | reserved |
| sparth_pale_sun_valley.jpg | 990x1320 | Nicolas 'Sparth' Bouvier | sc15 valley in flat layered planes | reserved |
| sparth_tilted_slabs.jpg | 990x1292 | Nicolas 'Sparth' Bouvier | sc15 land and slabs share one language | reserved |
| sparth_natural_arch.jpg | 990x1320 | Nicolas 'Sparth' Bouvier | sc15 land lifted into an arch | reserved |
| destiny_black_fleet.jpg | 1600x900 | Bungie | sc15 fleet: one large, many small, one light | reserved |
| destiny_white_field_citadel.jpg | 1600x900 | Dima Goryainov / Bungie | sc15 single accent colour in grey world | reserved |
| destiny_dreaming_city.jpg | 1600x900 | Sung Choi / Bungie | sc13-14 pale domes in haze | reserved |
| destiny_dreaming_shore.jpg | 1600x900 | Sung Choi / Bungie | sc13 one small white figure as brightest value | reserved |
| sugimoto_0013_helix.jpg | 961x1200 | Hiroshi Sugimoto | sc16 twisted column | reserved |
| sage_three_cities.jpg | 570x730 | Kay Sage | sc15 cloth column over blank geometry | reserved |
| sage_south_westerly.jpg | 2000x1628 | Kay Sage | sc15 frames alone in haze | reserved |
| sage_no_passing.jpg | 590x800 | Kay Sage | sc15 receding slabs, folded ground | reserved |
| sage_two_doors.jpg | 314x400 | Kay Sage | sc15 egg and arch; long soft shadows | reserved |
| escher_stars.jpg | 1544x1897 | M.C. Escher | sc16 polyhedra field | reserved |
| escher_other_world.jpg | 1280x1551 | M.C. Escher | sc14 one room, three gravities | reserved |
| escher_relativity.jpg | 853x800 | M.C. Escher | sc14 shared stairs with different up | reserved |
| escher_liberation.jpg | 1280x2708 | M.C. Escher | sc16 tiling loosens into birds: transition idea | reserved |
| escher_sphere_spirals.jpg | 1280x1283 | M.C. Escher | sc16 loxodrome ribbon sphere | reserved |
| escher_cubic_space.jpg | 865x850 | M.C. Escher | sc15-16 infinite lattice, fog gives depth | reserved |
| escher_dream.jpg | 1280x1699 | M.C. Escher | sc14 horizontal engraving lines as shading | reserved |
| escher_tetrahedral_planetoid.jpg | 770x768 | M.C. Escher | sc15 inhabited tetrahedron | reserved |
| fomenko_burst.jpg | 518x721 | Anatoly Fomenko | sc16 radiating fibres, plunge view | reserved |
| fomenko_dice_plain.jpg | 518x661 | Anatoly Fomenko | sc16 countless discrete units to the horizon | reserved |
| fomenko_tower_cells.jpg | 516x728 | Anatoly Fomenko | sc14-16 tower of circle packing | reserved |
| fomenko_red_corridor.jpg | 457x640 | Anatoly Fomenko | sc14 red pillar corridor, single tiny figure | reserved |
| fomenko_floating_beams.jpg | 457x640 | Anatoly Fomenko | sc15-16 slabs lit on one face only | reserved |
| fomenko_cobble_planet.jpg | 640x457 | Anatoly Fomenko | sc15 slab pair above cobbled horizon | reserved |
| fomenko_split_monolith.jpg | 457x640 | Anatoly Fomenko | sc15 leaning monolith with one bright seam | reserved |
| fomenko_curved_city.jpg | 457x640 | Anatoly Fomenko | sc14 city tiled on a sphere | reserved |
| laffoley_kali_yuga.jpg | 801x800 | Paul Laffoley | sc16 flat ray diagram around a black eye | reserved |
| laffoley_mind_body_alpha.jpg | 798x800 | Paul Laffoley | sc13/16 nested discs with rays: volvelle to eye | reserved |
| moebius_green_hermit.jpg | 2362x1771 | Jean 'Moebius' Giraud | sc14-15 flat sky ramp, tiny detail in clusters | reserved |
| moebius_arzach_wall.jpg | 563x813 | Jean 'Moebius' Giraud | sc14 long shadows of tiny people from above | reserved |
| tanguy_indefined.jpg | 1682x2116 | Yves Tanguy | sc15 no horizon line, hard cast shadows | reserved |
| tanguy_large_landscape.jpg | 1620x2234 | Yves Tanguy | sc15 banded ground, one plinth | reserved |
| harris_glass_slabs_crowd.jpg | 1200x738 | John Harris | sc14 crowd scale cue under slabs | reserved |
| harris_white_ziggurat.jpg | 500x708 | John Harris | sc14 two-value building against flat sky | reserved |
| pennington_pastel_city.jpg | 1023x800 | Bruce Pennington | sc14 sky colour carries mood, dry-brush texture | reserved |
| czech_cutout_babel_stills.jpg | 1000x1125 | Jan Mimra (dir.), Jiri Trnka Studio | cut-out layering of printed matter in deep space, sc07 and sc14 | reserved |
| destiny_dreaming_lighthouse.jpg | 1600x900 | Sung Choi / Bungie | sc15 land into monument, soft values | reserved |
| norstein_lamp_dance.jpg | 1000x757 | Yuri Norstein, Francesca Yarbusova | paper people lit by one warm lamp | reserved |
| norstein_bull_skipping.jpg | 1000x562 | Yuri Norstein, Francesca Yarbusova | etched sepia cut-out, scale tenderness | reserved |
| bok_carcosa_stipple.jpg | 1000x936 | Hannes Bok (signed BOK) | sc13-16 stipple gradients, black sky. NOT by Finlay | reserved |
| hablik_crystal_castle.jpg | 1280x1584 | Wenzel Hablik (1881-1934) | sc15-16 faceted colour planes | Public domain |
| dune_stepped_mass.jpg | 1920x768 | Deak Ferrand / Rodeo FX (signed) | sc14: architecture seen from above, no doors at human size | reserved |

## Doubts and gaps

- **Dates and titles not confirmed:** the Druillet pages other than the two from *Delirius* (1973), both John Harris paintings, the Fomenko plates, the Sparth pieces except the one signed 2018, `laffoley_mind_body_alpha`. My titles for the Moebius and Druillet images describe the picture.
- `bok_carcosa_stipple.jpg` is by Hannes Bok, although it was found while looking for Finlay.
- `hablik_firmament.jpg` is a public domain painting in a CC BY 4.0 photograph, and `hablik_crystal_castle.jpg` is marked public domain. They are logged `refonly` because of this brief; both could be cleared for the film with credit.
- **Small scans, style only:** all Fomenko, most Kay Sage, `harris_white_ziggurat`, `moebius_arzach_wall`.
- **Not found in usable form:** Syd Mead, Gilliam, backgrounds from Wolfwalkers or The Secret of Kells, Bungie's Vex or Traveler art. Some sites refused automated access and I left them alone.
- **Boullee's Newton cenotaph** is only the supplied browser screenshot. A clean Gallica scan is needed if it is to appear.
- **Usable in the film and right for scene 16, not fetched:** Jost Amman after Wenzel Jamnitzer, 1568, polyhedra plates, National Gallery of Art, CC0, about 2790x4000. On Commons: `File:Jost Amman, after Wenzel Jamnitzer I, Earth, 1568, NGA 154909.jpg`, with Air (NGA 155788) and Water (NGA 155789).
