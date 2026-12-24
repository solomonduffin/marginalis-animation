# s24 Winter, dusk: notes (24 December, round c1, 11.0 s = 264 frames)
Before: 8.0 s, whole in out/versions/s24_c1r1/ (code and film). One picture, no cut; the camera only leans in (about 3 per cent near, 1 per cent far, eased from 0.4 to 10.4 s). All times below hold for this version only.

**The picture** is Simon Bening, Gathering Twigs (Getty Ms. 50 verso, CC0), inside its gold frame, 2.16 scan pixels to one 1080p pixel. Cottage, two trees, pole, bundles and men are layers; the ground is one sheet whose depth runs from the front to the hills.

## What round c1 changed, and why (a stranger's look at the 8 s version)
- **Time for the people.** 1.5 s of dry day before the first flake, the flake 1 s in the hand, 2.4 to 2.6 s of walking for each man, 1.9 s of night with nothing but snow and smoke.
- **Both men are Bening's own bodies.** The coat man from the companion picture is gone. The younger man is cut at hips, legs, neck and rises as himself (blue2_rig). The older man is never mirrored any more: his body stays as painted, only head and boots turn (red2_rig). His raised fist from the painting now holds the bundle on his shoulders.
- **The hand** that catches the flake is by Bening too: the baptist's open palm from his Baptism of Christ. Sleeve from the man's own red coat.
- **They go INTO the house**: the half door is a real door with a lit room behind it; the woman stands in it, opens, the two walk in, one after the other, it closes.
- **Feet stand.** Each foot is placed on the ground and stays there until it is lifted (class Way, reach()); the prints lie exactly where the feet stood.
- **Snow** lies as drifts that follow the painter's strokes and get smaller with distance; thin snow is blue-grey, thick snow white; walls stay bare, so the middle cottage stays solid. The flakes are dabs of the brush; only the one in his hand is a small star.
- Repaired: lump and gap on the pole, streak on the apron, the pale veil beside the older man. The rider and two tiny men on the hill are painted shut, because they stood frozen in the night; the woman on the path goes slowly behind the oak (0.75 to 5.2), the man at the middle door is in by 5.0.

## Second by second
- 0.0 the painting. 0.375 the billhook goes up, 0.5 comes down, 0.625 on the pole; it stays there. 0.75 to 2.3 the last leaf of the oak falls between the two. The younger draws his cord tight (1.0 to 2.1).
- 1.5 the first flake, small, above the middle cottage. 1.625 the older man looks up at it. 1.75 he lets the pole go, 1.875 to 2.125 holds out his hand.
- 2.375 THE FLAKE lies in his hand. 2.5 he bends his head to it. Still until 3.375. A few other flakes from about 2.2.
- 3.5 to 4.125 two steps to the younger. 4.375 hand on his shoulder, held to 4.875. 4.625 the younger lifts his head.
- 4.875 to 5.5 both take up their bundles, the older one on his shoulders, the younger one on his back, the cord in his hands; 5.5 he turns round.
- 5.625 the younger goes, 5.875 the older one, behind the oak, to the door: one step every 0.475 and 0.44 s.
- 6.25 THE WINDOW and the half door light up, the woman dark against the light. 7.75 she has opened. 8.0 the younger goes in, 8.5 the older, 8.75 the lower door is shut.
- 8.875 a window in the middle cottage, 9.125 one on the far hill. From 6.75 a small lantern on the boat.
- 9.125 to 11.0 nothing but snow and smoke.
- The light: untouched to 1.5, a little greyer under the snow cloud to 3.4, then evenly down to blue at 9.1, a rose strip at the horizon about 4.5 to 7. The snow begins to lie at about 3.6.

## Sound events
Background: cold open air, hardly any wind, one crow far off in the first 1.5 s; from 4 s on softer and softer, as air is when snow lies.
0.625 billhook on wood, dry | 1.0 to 1.9 cord creaks tight | 1.75 he lets go, 2.0 the pole in the twigs | 2.375 the flake: nothing, or one tiny high tone | 2.375 to 3.375 SILENCE | 3.625, 3.875 two steps in grass | 4.375 hand on cloth | 5.0 to 5.375 twigs rustle, two bundles | 5.625 to 8.0 steps of the younger in thin snow, one every 0.475 s | 5.875 to 8.5 steps of the older, one every 0.44 s, smaller and smaller | 6.25 the lamp: small and warm | 7.75 latch and door | 8.0, 8.5 a foot on the sill | 8.75 the door shuts, soft | 8.875 and 9.125 perhaps two very small answers | 9.125 to 11.0 snow silence, then the hard cut into the sun of s02.

## Sources
bening_gathering_twigs (everything), bening_baptism (the open hand: the baptist's, colour matched to the woodcutter's face). Both Getty, CC0, logged. No longer used: village_getty_bening_church. Made by me: flakes, lying snow, leaf, smoke, the room behind the door, the eye of the older man when he looks up (two small strokes), the cord on the younger man's back.

## Files
bake.py (first version: masks, fill, mend, trees, figs, house, snow), then bake2.py: men, ground OUT.jpg, house, snow. bake2 writes new files only (assets/cut/s24/red2_rig, blue2_rig, pole2.png; assets/plates/s24/bg2, house_open, room, doorlow, woman, man, wife, lit2, s2_*.png). scene.py: all times are constants at the top. cpu.py draws the scene without the graphics card: `python scenes/s24/cpu.py out.jpg 0,3.5,7 [cols] [cell width] [x0,y0,x1,y1]`.
How the snow lies: s2_*.png hold in red the order in which a spot turns white, in green the light on the snow, in blue how much it covers; `lying(t)` says how much has fallen; the shader GRADE lays it on and lets the evening come.
