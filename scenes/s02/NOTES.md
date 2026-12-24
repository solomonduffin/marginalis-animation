# s02 The good valley: notes (round 3)

19 s, one travelling shot to the right with three rests: the page, the hat, the snail. Files: scene.py (zones A and B, camera, the small farm), dog.py (dog and butterfly), zonec.py (builders, pig, Fool, snail, the wood), valley.py (the painted set, shared, unchanged), cpu.py (quick look without the graphics card), bake_r3.py (round 3 drawings), bake_fool2.py and bake_r2.py (round 2 drawings).
Older versions are whole in out/versions/s02_r1 and out/versions/s02_r2 (sources, s02.mp4, s02_first.png).

## Second by second
- 0.0 ploughman and white horse, sower behind them, castle on the left. 0.5 a white butterfly comes in from the left, 0.9 the dog after it.
- 2.0 to 5.5 river, swans, boat with musicians, the painter; paint appears under her brush. 4.0 the dog stops at the sheep, 4.5 leaps at the butterfly, the flock hops apart.
- 5.625 the painter steps back to look and stays so. 6.5 the poet walks into the tree and stands dazed. The butterfly settles on his hat (6.9). The camera rests until 8.7.
- 6.875 a page lifts in his book, slides over its lower edge, hangs a moment on the robe, 7.375 sails off to the left. 7.125 the dog stops, ears up, watches it down. 8.0 crouch (three poses), 8.125 the page lies in the grass, 8.375 leap, 8.5 grab, 8.875 off. 8.625 the poet bends after it and throws up his arm.
- 8.625 the carrier, who was resting, takes up his walk. 9.75 and 9.875 the dog is between his legs: contact. 10.0 to 10.125 he pitches forward, 10.25 throws himself back.
- 10.5 to 10.75 the end of the beam against the cap, held three poses, pushing it over; 10.875 the cap flies; 11.5 to 11.625 it lands on the pig. 10.75 the dog stops beyond the pig and from 11.0 looks back with the page in its mouth.
- 11.25 the digger looks up, 11.375 lifts his arm, 11.5 to 11.875 feels his bald head, 12.0 sees the pig in his cap; held to the end of the shot. The camera rests from 10.3 and pushes in slowly from 11.2 to 12.
- 12.875 the Fool looks round the corner of the house, over the dog. 13.125 the dog bolts with the page. 13.375 the Fool hops, 13.625 lands, walks after the dog with his eyes on it.
- 14.25 the toe stops against the shell, 14.5 in the air, 14.625 flat; 15.0 to 15.25 one curled somersault, 15.375 sits.
- 15.75 eye to eye with the snail, held. 16.375 to 16.875 hand to the cap, a bow. 16.875 the Marotte's dry look. (15.5 to 17 is as it was in round 2.)
- 17.125 to 17.5 gets up. 17.6 the edge of a dark wood stands at the right. 17.75 he stops and looks up at it, 18.125 walks on, and by 18.4 he is behind the first tree; the trunk that scene 03 opens on fills the frame at the end, in its old place.

## Sound cues
0.0 plough and harness | 0.9 dog running (steady to 4.0) | 4.0 dog stops | 4.5 leap, sheep scatter | 6.5 bump, leaves | 6.875 paper lifts, 7.0 to 8.0 paper flutter | 8.125 paper lands | 8.375 leap | 8.5 to 8.875 growl and tug | 9.75 dog through legs | 10.0 grunt | 10.5 beam on cap | 10.875 cap flies | 11.5 pat, 11.625 cap on pig, pat, pat to 11.875 | 12.0 to 12.875 near SILENCE | 12.875 bell of the cap | 13.125 dog bolts | 13.375 hop, 13.625 landing | 14.25 toe on shell | 14.625 thud | 15.0 to 15.375 roll, bells | 15.75 to 16.375 SILENCE, only wind | 16.5 small bell | 17.125 stick on the ground | 17.6 a low breath from the wood | 18.3 to 18.95 dark whoosh of the trees
(All cues between 4 and 12.5 s moved in round 3. From 12.875 to 17.5 they are as before, except the dog at 13.125 and no pig at 13.42.)

## Scans on screen (all recorded in research/sources as CC0 or Public domain, use "film")
Landscape: lathem_george_castle, lathem_martin_castle, lathem_patmos, lathem_christopher_river, bles_john_baptist_cleveland, bening_baptism, bening_flight_egypt, city_getty_ms51_walled, spinola_apr_milking, spinola_may_music, spinola_jun_sheep, spinola_jul_mowing, spinola_sep_plowing, spinola_nov_threshing.
Figures: spinola_plough_sow, spinola_reaping, cleres_zenobia_triumph (horse), cleres_irene_painter, cleres_joanna (poet), cleres_flora_garden, cleres_ceres_fields, cleres_procession_women, shepherds_getty10, bening_villagers_church (dog). New: the white butterfly from border_isabella_8v_blue (CC0).
Paper: vellum_ljs225_endleaf. Shared puppets: Fool and Marotte, the snail (Bodleian Douce 366, CC BY-NC, needs its credit line), and the open hand of the Waver (assets/cut/cast/waver). The leaves of the closing plate are read from assets/cut/s03.

## Rebuild order
bake1, 2, 3, bake_cast, patch4, bake4, patch5, bake5, bake6, bake_horse, bake_rim, patch6, cut6, cut7, bake7, bake8, bake_dog, rig1 to rig4, bake_strokes, bake9, then bake_fool2, bake_r2, bake_r3.
bake9 is the palette pass. It keeps each plate as it was in assets/plates/s02/_before9 and always starts from that copy: after re-running an earlier bake, delete the matching file there. bake6 and bake7 take wood grain from field2.png, so run them before bake9.

## Decisions in round 3
- assets/cut/s02/cast3 holds s02's own copies of poet, painter and the two builders: thinner and darker cut edge, poet in old rose, carrier in sage green, so the painter is the one blue figure until the Fool comes. The shared cast is untouched, so scene 06 still shows them in blue. To match, load these folders instead of the cast rigs (same parts, same poses).
- Digger: new faces (calm, feel, see), torso with one free arm, a raised arm (show=('feel',), swap torso 'one'). His arm, eyes and mouth are new drawing. Carrier: face 'fright'.
- The horse team covers 88 units a second and the strides are matched to that. t=0 is the same.
- New files beside the old ones: clump_b3, patmos3 (without the pillar), closing3, tree_flora3 (roots). valley.py still points to the old ones, so 06, 15 and 18 look as before.
- The near branch, the shepherd on the far bank and half of the flowers are gone; no flowers on the path beyond x=1000.
- The Fool's stick is drawn a little longer when he stands and leans on it, so that it reaches the ground.
- Frame 0: same framing and positions; the only change is about 12 x 40 px in the top right corner, where the tip of the removed branch used to show. out/handover/s02_first.png was exported again.

## Weak spots
- The horse is still one drawing with moving legs. The far blue distance is soft in the close looks.
- The digger's arm and eyes are simpler drawing than his coat. The sheep slide a little as they scatter.
- The camera runs fast from 8.9 to 10.1 s, because it follows the dog.
- The last frame sits within 8 px of out/handover/s02_last.png; a few dark leaves of the crown still show in its top left corner (scene 03 opens without them).

## Not done
scenes/s02/DIRECTOR.md (written 21:51, while this round was being rendered) asks for a new beat after the snail: his best trick for the villagers, nobody looks, his face drops, he looks at the Marotte, then walks to the wood. This round does not have it. It needs about 2 s: about 1 s from 1 to 6.5 (the pan) and 1 s from 11.2 to 14 (the hat's hold and his entrance). Times to move: HIT, PEEL, LAND, T_STR, CAM, ZOOM in scene.py; the constants and _K in dog.py; BUMP, GAG, PEEK, OUT and those after it, and carrier() in zonec.py.
