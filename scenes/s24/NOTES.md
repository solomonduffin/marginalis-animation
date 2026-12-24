# s24 Winter, dusk: notes (24 December, second version, 8 s)
8.0 s, the director's limit of 13:40. A first version ran 14.5 s (history/s24/1348_final.mp4 is a small copy of it); what went out: one chop, all waiting between two actions, half of the walk. What kept its time: the flake in the hand, the last rest. One picture, no cut, the camera only leans in (about 3 per cent near, 1 per cent far, eased from 0.4 to 7.5 s).

**The picture** is the painting itself: Simon Bening, Gathering Twigs (Getty Ms. 50 verso, CC0), inside its gold frame, 4150 of its own pixels across the screen (2.16 scan pixels to one 1080p pixel). The two gold corner ornaments, a rubbed patch in the sky and a few chips are painted shut. The cottage, the two trees, the pole, the bundles, the men are layers; the ground is one sheet whose depth runs from the front to the hills.

## Second by second
- 0.0 the painting: the older man (blue hat) with the billhook raised over his pole, the younger tying a bundle. A second bundle lies ready between them (added, from the painter's own bundle). Few flakes; one larger one is already on its way down. A brown leaf leaves the oak, in the grass at 2.0.
- 0.375 the billhook comes down, on the pole at 0.5, and stays there. The younger draws his cord tight (0.375 to 1.4).
- 0.875 the older turns his head, 1.125 face to the sky; he lets the pole go and stretches out his hand, palm up (1.375).
- 1.625 THE FLAKE lies in his hand. 1.75 to 2.0 he bends his head to it. Still until 2.5.
- 2.5 he turns and goes to the bundle, 2.875 bends, 3.125 lifts, 3.375 on the shoulder, 3.5 walks to the other.
- 4.125 to 4.5 his hand on the other's shoulder; the younger lifts his head, 4.375 gets up, 4.625 goes, the bundle on his shoulder; 4.75 the older after him. Behind the oak, then small beside the cottage, round its corner: the younger gone at about 6.25, the older at about 6.4. Dark footprints stay.
- 2.5 to 6.5 the light goes, a little with every pose, over a rose strip at the horizon to blue. Snow lies: first in the grass, then on stumps, roofs and the upper side of every branch.
- 5.5 the woman at the half door has seen them and goes in. 5.75 THE WINDOW and the half door light up, while the two are still coming: light on the wall, the snow, the wood pile. 6.125 a window in the cottage in the middle, 6.375 one on the far hill. From 5.0 a tiny lantern on the boat (hardly to be seen).
- 6.5 to 8.0 nothing but snow and the thread of smoke.

## Sound events
Background: cold open air, hardly any wind, no birds but one crow far off; from 4 s on it grows softer still, as air does when snow lies.
0.4 cord creaks tight (to 1.4) | 0.5 billhook on wood, dry | 1.125 he lets go, 1.375 the pole in the twigs | 1.625 the flake: nothing, or one tiny high tone | 1.6 to 2.5 SILENCE | 2.5, 2.75 two steps in grass | 2.875 a breath, bending | 3.125 twigs rustle, 3.375 bundle on the shoulder | 3.5 to 4.0 two steps in thin snow | 4.125 hand on cloth | 4.375 the younger gets up, 4.5 to 4.625 twigs rustle | 4.75 to 6.4 the steps of two men, the older one every 0.36 s, the younger one every 0.43 s, not together, getting smaller | 5.5 a board inside, soft | 5.75 the lamp: small and warm | 6.125 and 6.375 perhaps two very small answers | 6.5 to 8.0 snow silence, then the hard cut into the sun of s02.

## Sources
bening_gathering_twigs (whole picture, both men as they work, the older man also when he walks), village_getty_bening_church (body and legs of the younger man when he stands and walks: the man in the same clothes at the left edge of that picture; his light sleeves are dyed the blue of the coat, his head is the one from Gathering Twigs). Both Getty, CC0, logged. Drawn by me: the open palm with its cuff, the flakes, the lying snow, the leaf, the smoke, the lamplight (made from the painter's own strokes on the shutters).

## Files
bake.py makes everything: masks OUT.jpg, fill OUT.jpg (needs the cut server), mend OUT.jpg, trees, figs OUT.jpg, house, snow, in this order; the first raw cut-outs (assets/cut/s24/*_raw.png, *_sam.png) come from tools/cut.py. scene.py: all times are constants at the top. The cut lists for tools/cut.py are cuts1.json to cuts3.json. cpu.py draws the scene without the graphics card (half a minute for four stills; the light is the same formula).
How the snow lies: assets/plates/s24/sn_*.png hold for each spot when it turns white; `lying(t)` says how much; the shader GRADE lays it on and lets the evening come.
