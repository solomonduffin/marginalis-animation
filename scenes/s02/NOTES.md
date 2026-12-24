# s02 The good valley: notes

19 s, one travelling shot to the right. Files: scene.py (zones A and B, camera), dog.py, zonec.py (builders, pig, Fool, snail, trunk), valley.py (the painted set, reusable), cpu.py (quick look without the graphics card).

## Second by second
- 0.0 ploughman and white horse, sower behind them, castle on the left. 0.9 the dog runs in from the left.
- 2.2 to 4.0 river, swans, boat with musicians, the painter; paint appears under her brush.
- 5.4 the dog sees the sheep, 6.0 leaps, the flock hops apart.
- 7.75 the painter steps back to look; 8.625 the poet walks into the tree.
- 9.0 a page slides out of his book; the dog spots it and freezes; 9.75 crouch; 10.0 leap; 10.125 grab; 10.875 off.
- 11.5 the dog passes through the blue builder's legs; 11.72 the beam knocks the red builder's cap off; 12.47 it lands on the pig.
- 12.5 a cock's head, then the Fool's face, comes round the corner of the house. 13.0 out he skips, over the dog.
- 14.375 trips over the snail, 14.625 down, 15.125 sits up, eye to eye with the snail (held to 16.25).
- 16.25 lifts the point of his cap and bows. 16.625 the Marotte gives him a dry look, he notices at 16.875.
- 17.125 up, walks off; 17.4 to 18.94 the dark trunk closes the frame. Last frames: trunk only.

## Sound cues
0.0 plough and harness | 0.9 dog running (steady to 5.4) | 5.4 dog stops | 6.0 leap, sheep scatter | 8.625 bump, leaves | 9.0 paper slides | 9.875 paper lands | 10.0 leap | 10.125 to 10.875 growl and tug | 11.5 dog through legs | 11.72 beam on cap | 12.47 cap on pig | 13.42 pig trots off | 12.5 bell of the cap | 13.0 to 13.6 skip | 13.9 to 14.25 the Marotte nods | 14.375 trip | 14.625 thud | 15.125 to 16.25 SILENCE, only wind | 16.25 small bell | 17.4 to 18.94 dark whoosh of the trunk

## Scans on screen (all recorded in research/sources as CC0 or Public domain, use "film")
Landscape: lathem_george_castle, lathem_martin_castle, lathem_patmos, lathem_christopher_river, bles_john_baptist_cleveland, bening_baptism, bening_flight_egypt, city_getty_ms51_walled, spinola_apr_milking, spinola_may_music, spinola_jun_sheep, spinola_jul_mowing, spinola_sep_plowing, spinola_nov_threshing.
Figures: spinola_plough_sow, spinola_reaping, cleres_zenobia_triumph (horse), cleres_irene_painter, cleres_joanna (poet), cleres_flora_garden, cleres_ceres_fields, cleres_procession_women, shepherds_getty10, bening_villagers_church (dog).
Paper: vellum_ljs225_endleaf. Shared puppets: Fool and Marotte, and the snail (Bodleian Douce 366, CC BY-NC, accepted for this non-commercial film: needs its credit line).

## Rebuild order
bake1, 2, 3, bake_cast, patch4, bake4, patch5, bake5, bake6, bake_horse, bake_rim, patch6, cut6, cut7, bake7, bake8, bake_dog, rig1 to rig4, bake_strokes, bake9.
bake9 is the palette pass. It keeps each plate as it was in assets/plates/s02/_before9 and always starts from that copy: after re-running an earlier bake, delete the matching file there. bake6 and bake7 take wood grain from field2.png, so run them before bake9.

## Decisions
- The Fool comes from behind the house (director's note), not from the right as first written.
- The blue builder was moved away from the poet's tree, to the right: a step to the left would have put him into it.
- The close look stops at 1.78 times so that the painted ground is not enlarged past about 1.6. Standing, the Fool reaches about 60 percent of the frame in the walk before the trip and more when he gets up; sitting he is about 45 percent.
- Weak spots: the horse is one drawing with moving legs, not a painted walk cycle; the poet, painter, ploughman and builders have no swappable faces, so their looks come from head angle only; the camera runs fast from 12.8 to 14 s.
- The page is the thread: poet, dog, builders, Fool.
- Soil and grass are quilted from the calendar pages; grass blades, clods, small flowers, path ruts, rims, shadows, rope and brush are drawn in code.
