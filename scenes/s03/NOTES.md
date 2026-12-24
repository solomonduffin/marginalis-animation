# s03 The dark wood (10.5 s)

## Sources (names as in research/sources)
- landscapes/david_forest_left, david_forest_right (Gerard David, about 1510): nearly all trunks, leaves, undergrowth, the far wood, the ground and the path, and the small bird on the grass. The dominant hand.
- landscapes/antwerp_rest_flight_met: the giant tree at the left, the stump, the big plants, the mushrooms.
- landscapes/spinola_woods_baptist: the forked trunk at the right and the swirling bark in the curtain.
- landscapes/bles_john_baptist_cleveland: round trees in the middle distance.
- landscapes/phebus_thicket: the stag.
- s03/harley4751_owl (British Library, Harley MS 4751, bestiary, 1230-40, CC0): the owl. Fetched for this scene.
- drolleries/charles_f112r_fox_ribbon (Hours of Charles the Noble, Cleveland, about 1405, CC0): the red fox. Ribbon and bell taken off, head cut free and turned round; the big eye, nose, contour and shading are ours.
- book/border_vegetable_gold (Hours leaf, Cleveland, about 1530, CC0): the red lantern berries.
- assets/plates/s02/closing.png: the trunk that closes s02, copied to assets/cut/s03/in_trunk.png and given a right edge.
- Shared puppets: the Fool, the Marotte, the snail (Ormesby Psalter, Bodleian Douce 366, CC BY-NC: needs its credit line).
- Drawn by us: the pairs of eyes, the owl's shut lids, grass blades along the hill edges, the gold rays, the stag's shut lid. Shaders: mist, light, cast shadow.

## How it is made
`bake.py` cuts every piece, grades all books to one dusk palette and makes a second picture of each piece as it looks when lit from the left, the right or through the leaves. `scene.py` paints 18 depths and adds that light according to where the piece stands around the glint. `bake_fox.py` makes the fox and the berries. `posecheck.py out.png n,n,n` draws the Fool's poses on the CPU. `dry.py` runs all frames without a GPU to catch mistakes. Contact and cast shadows are made from the Fool's own outline. The standing foot never slides (`lock`).

## Decisions
- IN is the very trunk that ended s02. It slides on out of frame and more trunks part behind it.
- GRANDMOTHER'S FOOTSTEPS (round 3, 2.25 to 5.0): the camera is near (he is about half the frame high) and pale mist stands behind him. 2.25 the owl hoots, he stops dead on one leg, the other up behind him, clear of the stick. 3.00 he looks round: on that very pose every eye in the wood is shut (8 poses). 4.00 he turns back, relieved: on that very pose every eye is open and on him (8 poses). Only the Marotte sees them. The three pose numbers are HOOT, LOOK, AWAY at the top of the Fool's part in scene.py.
- The fox creeps right behind him, sleeps when he looks, stares when he does not, and backs away from the light (5.9 to 6.7). Most of the eyes slip away too, so the Marotte has the stage for its two noes.
- Places in EYES, LAMPS and the fox are given as screen points during the trick; at() turns them into stage units.
- The snail from s02 follows him along the path, at its own speed.
- The cock's head looks forward while he creeps and snaps backward at 2.50, half a second before he turns.
- The camera flies the last 2.4 s with real motion blur (20 samples a frame). The stag stands still, blinks once (8.88) and watches us pass.
- The glint opens as painters drew holy light: fine gold rays, one straight, one waved, behind the trunks. They are strongest at 5.08 and fade to a whisper.
- The Marotte says no by really turning its head (mirror image on each pose), not by wobbling.

## Sound cues (seconds from the start of the scene). Changed in round 3 up to 5.0; the rest is as before, plus the fox
- 0.0-0.9 the big trunk slides off (wood, air); 0.3-1.7 trunks part (low creaks); insects and a held low note from 1.0
- creeping steps, soft leaves: 0.5 1.0 1.5 2.0 (seen from about 1.1). The fox pads after him: 1.625 1.875 2.125, lighter
- 2.25 one owl hoot, he gasps and stops dead. 2.50 cock's head clicks round. 2.50-3.0 nothing but the insects
- 3.00 he looks back: everything goes silent, one tiny click of all eyes shutting at once. SILENCE to 4.0 (at most a small false snore of the fox at 3.4)
- 4.00 all eyes open: the same click, a little brighter, and the insects start again. 4.375, 4.625 two pads of the fox. 4.75 his foot is set down, very soft
- 5.00 the glint: one soft bell, light comes up. 5.0-5.4 his gasp. 5.875-6.7 the fox pads backwards, quick and light; eyes click shut one by one
- 6.00 the Marotte turns to him. First no 6.25-6.75 (4 small shakes, small bells). Second no 7.13-7.63 (4 larger shakes)
- 7.88 he leans back; 8.13 he goes: steps 8.4 8.9
- 8.1-10.3 rushing air as we fly past him; brush of leaves 9.1; near silence at 10.5 with the bell's ring left over

## Weak spots
- The fox's legs do not walk; it rocks and hops in one piece, as a stiff cut-out. A plant in front hides half of it.
- The eyes are drawn by us and are cleaner than the painted wood round them.
- The stag is only a head and neck in the source. The grass hides the cut; do not raise it.
- Bushes and tussocks come from four cuts and repeat if one looks for it. The left end of the meadow is a mirror image for the first two seconds.
- The bottom of the hill and the ground lit at 5.0 show the brush and weave of David's panel enlarged.

## Commands
`python scenes/s03/bake.py [names]`, `python scenes/s03/dry.py`, `python render.py s03 --final` (about 0.13 s a frame)
