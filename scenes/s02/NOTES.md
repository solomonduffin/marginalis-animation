# s02 The good valley: notes (round 2)

19 s, one travelling shot to the right. Files: scene.py (zones A and B, camera, the small farm), dog.py, zonec.py (builders, pig, Fool, snail, trunk), valley.py (the painted set, reusable, unchanged), cpu.py (quick look without the graphics card), bake_fool2.py and bake_r2.py (round 2 drawings).
Round 1 is kept whole in out/versions/s02_r1 (sources, s02.mp4, s02_first.png).

## Second by second
- 0.0 ploughman and white horse, sower behind them, castle on the left; the share is in the earth and a curl of clods rolls off it. 0.9 the dog runs in from the left.
- 2.2 to 4.0 river, swans, boat with musicians, the painter; paint appears under her brush.
- 5.4 the dog sees the sheep, 6.0 leaps, the flock hops apart.
- 7.75 the painter steps back to look; 8.625 the poet walks into the tree.
- 9.0 a page slides out of his book; the dog spots it and freezes; 9.75 crouch; 10.0 leap; 10.125 grab; 10.875 off.
- 11.375 to 11.625 the dog runs between the plank man's legs; 11.72 the beam knocks the digger's cap off, he starts; 12.47 it lands on the pig. The dog is past the pig by 12.2 and out of the picture by 12.9.
- 12.875 the Fool looks round the corner of the house. 13.25 knees bend on the timber, 13.375 hop, 13.625 lands.
- 14.25 the toe stops against the shell (two poses), 14.5 in the air, 14.625 flat, heels up; 15.0 rolls over his head, 15.125 on his back, 15.375 sits.
- 15.75 looks round: eye to eye with the snail, held to 16.375.
- 16.375 to 16.875 open hand to the cap, a bow. 16.875 the Marotte gives him a dry look.
- 17.125 leans on the stick, 17.25 one knee, 17.375 half way, 17.5 up, walks off.
- 17.5 leaves, then painted trunks of the dark wood cross the lens; the trunk that scene 03 opens on fills the frame at the end, in its old place.

## Sound cues
0.0 plough and harness | 0.9 dog running (steady to 5.4) | 5.4 dog stops | 6.0 leap, sheep scatter | 8.625 bump, leaves | 9.0 paper slides | 9.875 paper lands | 10.0 leap | 10.125 to 10.875 growl and tug | 11.5 dog through legs | 11.72 beam on cap | 12.47 cap on pig | 13.42 pig trots off | 12.875 bell of the cap | 13.375 hop, 13.625 landing | 14.25 toe on shell | 14.625 thud | 15.0 to 15.375 roll, bells | 15.75 to 16.375 SILENCE, only wind | 16.5 small bell | 17.125 stick on the ground | 17.6 to 18.95 leaves, dark whoosh of the trees
(Changed since round 1: 12.5, 13.0, 13.9, 14.375, 15.125, 16.25 and 17.4 are now the times above.)

## Scans on screen (all recorded in research/sources as CC0 or Public domain, use "film")
Landscape: lathem_george_castle, lathem_martin_castle, lathem_patmos, lathem_christopher_river, bles_john_baptist_cleveland, bening_baptism, bening_flight_egypt, city_getty_ms51_walled, spinola_apr_milking, spinola_may_music, spinola_jun_sheep, spinola_jul_mowing, spinola_sep_plowing, spinola_nov_threshing.
Figures: spinola_plough_sow, spinola_reaping, cleres_zenobia_triumph (horse), cleres_irene_painter, cleres_joanna (poet), cleres_flora_garden, cleres_ceres_fields, cleres_procession_women, shepherds_getty10, bening_villagers_church (dog).
Paper: vellum_ljs225_endleaf. Shared puppets: Fool and Marotte, the snail (Bodleian Douce 366, CC BY-NC, needs its credit line), and the open hand of the Waver (assets/cut/cast/waver). The trunks and leaves of the closing plate are read from assets/cut/s03.

## Rebuild order
bake1, 2, 3, bake_cast, patch4, bake4, patch5, bake5, bake6, bake_horse, bake_rim, patch6, cut6, cut7, bake7, bake8, bake_dog, rig1 to rig4, bake_strokes, bake9, then bake_fool2 and bake_r2.
bake9 is the palette pass. It keeps each plate as it was in assets/plates/s02/_before9 and always starts from that copy: after re-running an earlier bake, delete the matching file there. bake6 and bake7 take wood grain from field2.png, so run them before bake9.

## Decisions in round 2
- assets/cut/s02/fool2 is the shared Fool with extra parts, from the same scan: seat, bent legs (sit, kneel, crouch), a real upper arm, an open hand, and a right sleeve that always hangs by its own weight. assets/cut/fool is untouched. Other scenes may use fool2; it takes the same poses.
- The Fool never mirrors any more. Only his head turns, so the stick stays in one hand.
- The field, plough, wheel, sheep, swans and pig have new files (field3, v2/); valley.py still points to field2, so scenes 06, 15 and 18 look as before. To match, set PLANES['field'] to field3.png.
- One swan now faces the other (visible at t=0). Framing and positions at t=0 are the same; out/handover/s02_first.png was exported again.

## Weak spots
- The horse is still one drawing with moving legs. The digger starts and turns, but his hands never leave the spade. The sheep slide a little as they scatter.
- The far blue distance is soft in the close look at the Fool; the crisp farm in front of it helps but does not cure it.
- The last half second is the plain dark trunk, because scene 03 opens on it.
