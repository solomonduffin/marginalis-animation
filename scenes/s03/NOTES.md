# s03 The dark wood (10.5 s)

## Sources (names as in research/sources)
- landscapes/david_forest_left, david_forest_right (Gerard David, about 1510): nearly all trunks, leaves, undergrowth, the far wood, the ground and the path. The dominant hand.
- landscapes/antwerp_rest_flight_met: the giant tree at the left, the stump, the plants, the mushrooms.
- landscapes/spinola_woods_baptist: the forked trunk at the right and one curtain trunk.
- landscapes/bles_john_baptist_cleveland: round trees in the middle distance.
- landscapes/phebus_thicket: the stag.
- s03/harley4751_owl (British Library, Harley MS 4751, bestiary, 1230-40, CC0): the owl. Fetched for this scene.
- Shared puppets: the Fool, the Marotte, the snail.
- Drawn by us: the pairs of eyes, the owl's shut lids. Shaders: mist, light, cast shadow.

## How it is made
`bake.py` cuts every piece, grades all books to one dusk palette and makes a second picture of each piece as it looks when lit from the left, the right or through the leaves. `scene.py` paints 18 depths and adds that light by the piece's place around the glint. `dry.py` runs all frames without a GPU to catch mistakes.
The Fool's feet are locked: the standing foot never slides (`lock`).

## Decisions
- The owl is the sound. It hoots, and when the Fool looks round it is asleep. So is everything else with eyes.
- The snail from s02 follows him along the path, at its own speed.
- The cock's head looks forward while he creeps, snaps backward at the hoot half a second before he turns.
- The camera flies the last 2.4 s with real motion blur (7 samples a frame).

