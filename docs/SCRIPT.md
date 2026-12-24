# Shooting script

Times are the film clock. Each scene starts at its own t = 0. "IN" and "OUT" are contracts with the neighbouring builder: hit that composition exactly on your first and last frame. Coordinates are stage units (see KIT.md). Total 6:26.

| # | id | Start | Length | Builder technique |
|---|---|---|---|---|
| 01 | s01 | 0:00.0 | 8.5 | Blender book with real scans + kit |
| 02 | s02 | 0:08.5 | 19 | kit |
| 03 | s03 | 0:27.5 | 10.5 | kit |
| 04 | s04 | 0:38.0 | 21 | kit + small Blender or GLSL outsider |
| 05 | s05 | 0:59.0 | 16 | kit |
| 06 | s06 | 1:15.0 | 20 | kit |
| 07 | s07 | 1:35.0 | 19 | kit |
| 08 | s08 | 1:54.0 | 18 | kit |
| 09 | s09 | 2:12.0 | 23 | kit + GLSL light |
| 10 | s10 | 2:35.0 | 18 | kit |
| 11 | s11 | 2:53.0 | 17 | kit |
| 12 | s12 | 3:10.0 | 25 | kit |
| 13 | s13 | 3:35.0 | 21 | kit figures + GLSL sky |
| 14 | s14 | 3:56.0 | 21 | Blender + kit citizens |
| 15 | s15 | 4:17.0 | 20 | Blender + kit |
| 16 | s16 | 4:37.0 | 31 | GLSL + kit |
| 17 | s17 | 5:08.0 | 29 | kit |
| 18 | s18 | 5:37.0 | 28 | kit |
| 19 | s19 | 6:05.0 | 21 | kit + Blender book |

## Benchmarks
The image each scene must stand beside. Style may differ; drawing, colour, detail and composition must match. Files and crops: `edit/bench.json`. "Look only" images are copyrighted: study them, never use a pixel.

| Scene | Benchmark |
|---|---|
| s01 | Pieter Claesz, Still Life with a Skull and a Writing Quill, 1628. One light, real weight, real dust. (`landscapes/claesz_book_skull`) |
| s02 | Simon Bening workshop, Villagers on their way to church, about 1550. A big soft world full of small busy people. (`landscapes/bening_villagers_church`) |
| s03 | Gerard David, forest panel, about 1510. Dark that is full of leaves. (`landscapes/david_forest_left`) |
| s04 | Bungie, drowned temple (look only). Scale, one light, silence. (`modern_ref/destiny_drowned_temple`) |
| s05 | Regensburg Weltchronik, Manna from heaven, about 1400. A crowd where every face does something. (`people/weltchronik_manna`) |
| s06 | Livre de la chasse, forest in rows, about 1430. Pattern that is still alive. (`landscapes/phebus_forest_rows`) |
| s07 | Regensburg Weltchronik, Tower of Babel, about 1400. Clear, dense, funny labour. (`architecture/babel_getty_ms33`) |
| s08 | Getty Ms. 51, walled city at dusk. Gold domes, starry blue, menace. (`architecture/city_getty_ms51_walled`) |
| s09 | Peter Apian, Astronomicum Caesareum, 1540. Paper wheels you want to turn. (`cosmos/apian_star_wheel`) |
| s10 | Rebel angels, Bonnes meurs, about 1430. A swarm that still reads. (`heavenhell/getty_bonnes_meurs_rebel_angels`) |
| s11 | Lieven van Lathem, Saint George, about 1470. Action, jewel colour, deep space. (`landscapes/lathem_george_castle`) |
| s12 | Vishvarupa, India, 1800s (Minneapolis). Every arm counted, total authority. (`asia/vishvarupa_mia`) |
| s13 | Giovanni di Paolo, Creation of the World, 1445. Rings of colour, a hand from the sky. (`heavenhell/dipaolo_creation_rings`) |
| s14 | Philippe Druillet (look only). Impossible scale, burning gold, ink everywhere. (`modern_ref/druillet_star_crossing`) |
| s15 | Kay Sage, The Three Cities (look only). Stillness, cloth, long shadows. (`modern_ref/sage_three_cities`) |
| s16 | Hiroshi Sugimoto, Mathematical Form 0006 (look only). One light on one perfect surface. (`modern_ref/sugimoto_0006_kuen`) |
| s17 | Yuri Norstein, Tale of Tales (look only). Warm emptiness, tenderness. (`modern_ref/norstein_bull_skipping`) |
| s18 | Lieven van Lathem, Saint Michael page, about 1470. A border so alive it nearly wins over the picture. (`heavenhell/getty_lathem_michael`) |
| s19 | Pieter Claesz again: the same table as scene 01, later that night. (`landscapes/claesz_book_skull`) |

---
## ACT 1

**s01 The book opens.** 0-3 s: near-dark, one candle, a heavy leather book with brass corners on old wood. Dust in the light. The clasps fall open by themselves (1.2 s, 1.6 s). 3-5.5: the cover swings, a few blank leaves follow. 5.5-8.5: we fall towards a page: a painted valley in the middle, borders of ivy leaves ONLY, no creatures. The miniature fills the frame.
OUT: the miniature exactly fills the frame and is the first frame of s02 (use the still out/handover/s02_first.png).

**s02 The good valley.** One slow travelling shot to the right along a long painted scroll, about 3800 units of pan at z=0, easing in and out. Zone A (0-5.5): ploughman with oxen, sower, sheep, castle and blue hills. Zone B (5-11): the river, swans or a boat; the painter at an easel; the poet wandering in flowers, nose in a book, walking into a branch. Zone C (10-15): two builders, a crooked little house half built, one passes a beam and hits the other's hat off. From 11.5 the Fool enters from the right, skipping left to right against the flow of our attention, then turns; talks to the Marotte, which nods. At 14.5 the Fool trips over a snail, falls flat, looks at the snail (hold), tips the cap to it. 17-19: walks off right behind a big dark tree trunk that slides across the lens.
IN: wide valley, castle on the left third. OUT: frame filled by a dark tree trunk (near black-green).

**s03 The dark wood.** Trunks slide apart like curtains (IN: dark trunk fills the frame). We drift forward (camera z) through many planes of real painted trees, blue-green dusk, pairs of eyes that blink on the pose. The Fool creeps, small, lit from ahead. The cock's head on the cap swivels towards a sound before the Fool does. 5 s: a gold glint far off, between trunks. The Marotte shakes its head no, twice. The Fool goes anyway. Last 2 s we fly past the Fool towards the glint.
OUT: near-black frame with one soft gold glint at (0,-40), about 60 units wide.

**s04 The relic.** IN: the same glint. It opens out into a buried temple held up by roots: broken columns, a dead king's colossal stone hand rising from the floor, holding golden compasses point-up. Old painted figures cover the walls: long bodies, round heads, too many fingers. 0-5: the Fool tiptoes in, tiny, bottom left. The wall figures' heads turn on the pose, only when the Fool is not looking (three times, like a children's game). 5-8: climbs the hand, reaches, hesitates, looks at the Marotte (tiny shake of the head), touches. 8: everything stops for half a second. 8.5-13: a thin perfect gold ring draws itself round the Fool from the compass point; dust, pebbles and the Fool rise; gold light becomes the only light; the Marotte slips from the hand and clatters on the floor. 13-16: close on the Fool's face: the eyes snap to gold with ring pupils; the cock's head on the cap rears bolt upright; delight, then for exactly 6 poses something else (face `mad`). 16-17: at the right edge a small impossible solid, smooth, violet, unfolds and is gone in a third of a second. 17-21: wide: the Fool floats, arms out, inside the ring.
OUT: ring centre (0,-40), radius 330, Fool inside, ground out of frame.

**s05 Miracles.** IN: the ring is now a painted sun, same place, same size, in a bright sky over the village square; it rises to the top. The Fool floats down with the compass, eyes gold. Three miracles, each one a drawn circle that becomes a thing, each with a crowd reaction: a grey sky becomes sun and birds (0-4); one loaf becomes forty, raining on hungry people (4-8); the crooked house gets its roof with a hop (8-11). People throw hats. 11-16: they kneel in a wave from left to right. Two of them hold up a crown. The Fool looks at it. Looks at us. Looks at it. A beat too long. Puts it on over the cap. On the ground at the left, unnoticed, the Marotte has crawled in and watches.
OUT: the Fool, crowned, at (0,180), 520 tall, facing right, feet hidden by the crowd.

**s06 Order.** IN: the Fool in the same place and pose; the village background drops away like a stage flat and the valley of s02 slides up behind. The Fool opens the compass and rules a gold line; whatever it crosses obeys, on the pose, with a snap. In order: the river goes straight (2-4), the trees jump into rows (4-6.5), the fields become a chequerboard (6.5-8), houses hop into a grid and the crooked house is squeezed until it is straight, then pops flat (8-11). Laughs so far. 11-15: people: ploughman, poet, builders are lined up, same hat dropped on each head, same pose, same smile painted on. The painter must paint: we see the canvas; it is the Fool; forty canvases slide in, all the Fool. 15-18: a single flower grows crooked. The Fool leans in, very large, and straightens it. It snaps. 18-20: one last line goes straight up.
OUT: a vertical gold line at x=0, full height of the frame, everything else darkened.

**s07 The tower.** IN: the vertical gold line at x=0. Stones assemble outwards from it, and it is the edge of a tower. One continuous rise (about 5200 units) past: masons and the snail (still climbing), ramps, cranes and treadwheels, carriers in lockstep, scaffolds, a balcony of trumpeters, clouds, birds, a very small moon, then the top: the Fool enthroned and enormous, robe pouring down the tower like a waterfall, halo like a saw blade turning on the pose. Sky goes from blue through red to gold on the way up. 13: the Fool notices the Marotte at the foot of the throne, leaning towards the Fool as hard as a stick can lean. The Fool picks it up. Tenderness for four poses. Then opens the hand. 16-19: the Marotte falls, tumbling, past everything we just climbed, very fast.
OUT: the Marotte alone, tumbling, centred at (0,0), 300 tall, blurred tower streaks behind.

**s08 The city of eyes.** IN: the Marotte falling at (0,0), now against a black and gold city at dusk. It lands on a rubbish heap at lower left with a tiny ring, and sees: ring walls, towers, every window an eye with a gold ring pupil, all of them moving together. Citizens march in step, identical hats, under a huge jointed processional effigy of the Fool carried on poles. 7-10: one small citizen (the poet) looks at a flower instead of the effigy. All the eyes swing to them. The gilding climbs from the feet up and the poet is a statue, flower still in hand. Nobody turns. 11-18: high window: the Fool alone in a hall of gold, a mirror; touches it; no face in it, only the ring. We push in to the eye.
OUT: a gold ring, centre (0,0), radius 300, on black.

## ACT 2

**s09 The ritual.** IN: the ring, centre (0,0), radius 300. It is the inner ring of a vast paper instrument of the heavens: volvelles, zodiac, planets on discs, turning at different speeds, seen from above. Tilt down to the Fool on the tower top under this sky, robes flying. 5-11: plants one point of the compass and draws a circle; it is too big; it leaves the tower, crosses the sky, crosses the painted FRAME of the picture and the border leaves (pull back to show we are on a page). The stars line up. 12: the ring closes. Silence. 13: the point presses. The vellum dimples. 14.5: it goes through. A small sound. A hole. Nothing, for one second. The Fool bends to look. 16-23: light no manuscript ever had comes through; the hole tears along the ring; fibres, curling edges, the leaves of the border come unstitched and are sucked across the page; the page buckles.
OUT: the whole frame is violet-white light (#EDE3FF).

**s10 The flood.** IN: violet-white. Dark shapes swell in it. They pour out, over the torn edge and towards us and down to the right, a river of real drolleries. Stage it as clear waves, never soup: 1) one rabbit. It looks at us. (1-3) 2) a charge of snails with knights on them (3-6); 3) musicians: bagpiping pigs, a cat with a fiddle, trumpets (6-9); 4) angels and demons tumbling out together, arguing, in one long ribbon (9-13); 5) a hellmouth on small legs, trotting, eating the border leaves (13-15). At 11 the Marotte is hopping against the current, right to left, small. 15-18: a giant snail crosses close to the lens.
OUT: the snail's spiral shell fills the frame, centre of spiral at (0,0).

**s11 The town besieged.** IN: the spiral. The shell slides off and we see the town from s05 under comic siege. Four gags on one set, read left to right, one at a time, each lit as the subject while the rest keep simmering: rabbits tie a hunter to a pole and march him past (1.5-4.5); the giant snail climbs the castle, knights on the wall throw flowers, then hats (4.5-8); a demon sits for the river painter, sees the portrait, is insulted, repaints it itself (8-12); the ring-pupil eyes in the windows pop shut one after another (12-13.5). The Marotte hops along the bottom, stops, looks up at the tower, hops on. 14-17: a huge red sun rolls up behind the roofs and everything turns to face it.
OUT: red sun disc centred (0,-60), radius 220, silhouetted roofs.

**s12 The ten thousand forms.** IN: the same red sun. It is a Japanese scroll's sun, and the night parade walks in front of it (0-5). Codex gods step out of a folding screenfold that opens across the sky (5-9). Persian winged creatures, Ethiopian angels who are only wings and eyes (9-12). Each people in its own art, side by side, sizes growing. 12: all at once they stop and turn away from us. Sound stops. 13-22: behind the tower the Universal Form rises, slowly, vast, arms and heads opening like a fan until they fill the sky. Everyone kneels or lowers their eyes: demons, rabbits, gods. The Fool, on the tower, finally looks small. The compass hangs forgotten. 22-25: we move into the breast of the Form, which is full of stars.
OUT: deep lapis field full of small gold stars, #101F5C.

**s13 The blue heaven.** IN: the lapis field. The Fool falls slowly upward, cap streaming. The sky begins to move in great painted currents (smooth 24). Golden jointed angels on 8 poses a second drift in and join hands in rings, ring within ring. They hum. They make room. One little angel offers the Fool its hand; the Fool reaches with the hand that holds the compass, and has to choose; keeps the compass; drifts on past. (The film's hinge. Give it time: 11-16.) The rings turn like a rose window.
OUT: rings of angels centred (0,0); inner opening radius 300, in which burning orange light grows.

**s14 The builders of the impossible.** IN: orange sun, centre (0,0), radius 300. We drop back from it: a sky of banked orange and teal. Beings as big as weather, more architecture than animal, lift blocks the size of towns and set them on nothing. Towers grow downwards from the sky. A stair leads up the outside of a sphere. At the bottom, tiny paper citizens on a strip of vellum at 8 poses a second, holding hats. One architect-god leans down and looks at the Fool's own tower. It is the size of its fingernail. It moves it slightly to the left. (The joke must land.)
OUT: a colossal pale sphere rises across the sun and stops, centre (0,0), radius 300, bone white against dusty blue.

**s15 The folded land.** IN: the pale sphere, a moon over an empty plain with long shadows. Silence, wide air. A fleet of dark four-sided forms hangs there, not arriving, simply there. A line of light runs under them across the plain, and the plain is the valley of s02, painted, with its castle and river. It lifts at the edges like a sheet. It folds: hills to pleats, river to a ribbon standing on its edge, castle inside out, trees to a comb. Slow, exact, gorgeous. Small people walk calmly round the corners of it, onto walls, onto undersides. It keeps folding: smaller, denser.
OUT: one faceted solid, painted with bits of the valley, centre (0,0), about radius 200, on near-black.

**s16 The Geometer.** IN: that solid, centre (0,0), radius 200, on near-black. It turns once and its paint comes off as points (0-5). The points become waves crossing each other: interference, moire (5-10). The waves close into surfaces, pale plaster curves lit from one side, one becoming another without a seam (10-17). They assemble: a presence, huge, made of these forms, with one eye that is a perfect circle (17-21). It sees the Fool: a small paper cut-out, wobbling at 8 poses a second in all that smoothness. It tilts its head like a cat. With a line of light it measures the Fool: circle for the head, triangle, square, as in Villard's sketchbook; the paint falls away and the construction lines are all that is left (21-26). It holds out something like a hand. The Fool looks at the compass for a long moment, and gives it back (26-29). The Geometer draws one full stop.
OUT: everything collapses to a single black dot at (0,0), radius 14, on bare vellum colour (#E9DDC0).

## ACT 3

**s17 The blank page.** IN: the dot on vellum. We push in and it is a ragged hole in a real parchment. A little wind comes through. 3-10: nobody. The Fool, an ink outline with no colour, sits beside it, turned away from us, the cock's head on the cap hanging limp. Looks left. Nothing. Looks right. Nothing. Takes off the crown (an outline too); it blows into the hole. 10-15: HOLD. 15: one small bell. The cock's head on the cap lifts, all by itself. Bell again, nearer. 17-21: the Marotte, in full colour, muddy, hops into frame from the far left, falls over, gets up, hops on. They look at each other. It hops straight into the Fool's lap. 21-25: red spreads from where they touch into the cap, then the face; the eyes are ordinary eyes again. The Fool laughs or cries; it is hard to tell. 25-29: behind them, from the hole's edge, a paw, a wing-tip, a claw: the others are clinging there, looking in, frightened, with nowhere to go. The Marotte tugs at the loose end of the red silk round its neck.
OUT: the Fool and Marotte left of the hole, red thread held between them, taut, crossing the frame.

**s18 The mending.** IN: that frame. 0-7: they help everybody out onto the page first (rabbits, demons, an angel, an oni, a small smooth polyhedron), then sew: big crooked stitches, demons pulling the edges together, a tongue sticking out in concentration. The seam is the real red silk seam from the scan. 7-9: done. Everyone stands about on the bare page. Awkward. Now what? 9-22: the thread runs on from the last stitch, wobbles, sprouts a leaf. Colour floods along it: a vine, a rinceau, a whole border racing round the page, and wherever it curls somebody climbs up and settles: demon with a laundry basket, rabbits at cards, angel asleep, a codex god watering it, pyramids as birdhouses, polyhedra as fruit, hellmouth as a flowerpot. 22-28: in the middle, the valley paints itself back in: river bent again, trees anyhow, crooked house and all. The gilded poet turns back to flesh and finishes sniffing the flower.
OUT: the complete page, straight on, filling the frame height; saved as a high-resolution still for s19 (out/handover/page_full.png, 4000 px wide).

**s19 The book closes.** IN: the full page. Slow pull back, page alive in small ways. Bottom margin: the Fool and the Marotte sit on a branch, feet dangling, painting the snail's shell. One pinhole remains and light leaks from it. The snail crosses, very slowly, and sits on it. The light goes out. (5-10) In an initial letter a tiny polyhedron turns, smoothly, at 24, forever. 10-15: we are out in the candlelit room, the book on its table; pages turn: every page has creatures in its margins now. 15-19: it closes. The clasps click. 19-21: the candle goes out. In the dark, one small bell.
OUT: black.
