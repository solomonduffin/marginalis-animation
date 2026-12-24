# s03 The dark wood (10.5 s)

## Sources (names as in research/sources)
- landscapes/david_forest_left, david_forest_right (Gerard David, about 1510): nearly all trunks, leaves, undergrowth, the far wood, the ground and the path, and the small bird on the grass. The dominant hand.
- landscapes/antwerp_rest_flight_met: the giant tree at the left, the stump, the big plants, the mushrooms.
- landscapes/spinola_woods_baptist: the forked trunk at the right and the swirling bark in the curtain.
- landscapes/bles_john_baptist_cleveland: round trees in the middle distance.
- landscapes/phebus_thicket: the stag.
- s03/harley4751_owl (British Library, Harley MS 4751, bestiary, 1230-40, CC0): the owl. Fetched for this scene.
- assets/plates/s02/closing.png: the trunk that closes s02, copied to assets/cut/s03/in_trunk.png and given a right edge.
- Shared puppets: the Fool, the Marotte, the snail (Ormesby Psalter, Bodleian Douce 366, CC BY-NC: needs its credit line).
- Drawn by us: the pairs of eyes, the owl's shut lids, grass blades along the hill edges, the gold rays, the stag's shut lid. Shaders: mist, light, cast shadow.

## How it is made
`bake.py` cuts every piece, grades all books to one dusk palette and makes a second picture of each piece as it looks when lit from the left, the right or through the leaves. `scene.py` paints 18 depths and adds that light according to where the piece stands around the glint. `dry.py` runs all frames without a GPU to catch mistakes. Contact and cast shadows are made from the Fool's own outline. The standing foot never slides (`lock`).

## Decisions
- IN is the very trunk that ended s02. It slides on out of frame and more trunks part behind it.
- The owl is the sound. It hoots, and when the Fool looks round it is asleep. So is everything else with eyes.
- The snail from s02 follows him along the path, at its own speed.
- The cock's head looks forward while he creeps and snaps backward at the hoot, half a second before he turns.
- The camera flies the last 2.4 s with real motion blur (20 samples a frame). The stag stands still, blinks once (8.88) and watches us pass.
- The glint opens as painters drew holy light: fine gold rays, one straight, one waved, behind the trunks. They are strongest at 5.08 and fade to a whisper.
- The Marotte says no by really turning its head (mirror image on each pose), not by wobbling.

## Sound cues (seconds from the start of the scene)
- 0.0-0.9 the big trunk slides off (wood, air); 0.3-1.7 trunks part (low creaks); insects and a held low note from 1.0
- creeping steps, soft leaves: 0.25 0.75 1.25 1.75 2.25 2.75 (he is behind the tree until about 1.8)
- 2.88 one owl hoot. 3.00 cock's head clicks round. 3.63 he looks back: everything goes silent, tiny click of all eyes shutting. 4.25 eyes open again. 4.4 foot set down
- 5.00 the glint: one soft bell, light comes up. 5.0-5.4 his gasp
- 6.00 the Marotte turns to him. First no 6.25-6.75 (4 small shakes, small bells). Second no 7.13-7.63 (4 larger shakes)
- 7.88 he leans back; 8.13 he goes: steps 8.4 8.9
- 8.1-10.3 rushing air as we fly past him; brush of leaves 9.1; near silence at 10.5 with the bell's ring left over

## Weak spots
- The dusk part (1.5 to 4.9) is held in one blue-green; it is meant to make the gold strike, but it is the plainest stretch.
- The stag is only a head and neck in the source. The grass hides the cut; do not raise it.
- Bushes and tussocks come from four cuts and repeat if one looks for it. The left end of the meadow is a mirror image for the first two seconds.
- The bottom of the hill and the ground lit at 5.0 show the brush and weave of David's panel enlarged.

## Commands
`python scenes/s03/bake.py [names]`, `python scenes/s03/dry.py`, `python render.py s03 --final` (about 0.13 s a frame)
