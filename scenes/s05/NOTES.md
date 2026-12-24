# s05 MIRACLES (16.0 s)

**Hand-over to s06 (last frame, fixed; s06 `fool_wide` begins with the same pose):** camera (0,0) zoom 1.0. Fool feet (0,180), 520 tall, flip=True, seed 4, pose `dict(armL=16,foreL=20,armR=-16,foreR=-30,h_compass=60,legL=-2,legR=3,head=-3,torso=-1.5)` + dangle(p,.7), face 'power' with mouth 'smirk', eyes emit .3, show=('compass','crown'). He stands on the tub lid (centre 0,196; 210 wide). Behind his head the sun as a plain gold disc, centre (0,-236), radius 231. Horizon of the ground y 262. All others kneel. The Marotte stands at left, about (-740,508).

**IN (from s04):** ring centre (0,-40) r 330 at camera (0,-290): the painted sun, asleep, fills it. The Fool floats in it in the shared pose `FLOAT` (kit.motion), feet at y 239 in frame terms, no sway at 0.0; the sway fades in over 0.5 s.

## What happens, with exact times (sound: audio/cues/s05.json)
| t | picture |
|---|---|
| 0.0 | Ring from s04 is now the gold rim of a sleeping sun. Grey cloud banks, cold square, sad heads at the bottom edge. |
| 0.35-0.85 | a point of light runs round the ring; pause |
| 1.125 | POP: the sun opens its eyes, rays grow, clouds are thrown off to both sides (gone by 2.3), warm light |
| 1.25-3.5 | 18 birds burst out of the sun; crowd: shock, then half a second later joy. Camera tilts down, the Fool floats down behind the tub and lands 3.125 |
| 3.25 | one loaf lies on the tub. Push in to hungry faces |
| 4.08-4.58 | circle round the loaf; pause (the loaf trembles from 4.7) |
| 4.875 | POP: 4, 11, 23, 40 loaves on four poses, heaped up to the Fool's waist; he throws his arms up |
| 5.375 | the heap goes up like a fountain; the cloud bank comes down and it rains bread to 7.9 |
| 6.375 | one loaf hits the scholar on the head and stays there (small optional tock) |
| 7.65-8.12 | whip pan right; the Fool flies over the roof, lands 8.25 |
| 8.06-8.55 | circle over the crooked house; pause |
| 8.875 | POP: a whole roof hangs in the air; the house, bald, crouches |
| 9.125 / 9.25 | it hops up into its roof / sits down with a squash, dust; scaffold falls |
| 9.4 | builder drops his beam, chimney smokes |
| 9.5-11.3 | hats up and down (the shoveller's purple cap too: he is bald) |
| 11.2 | CUT with the music stop: wide, the Fool on the tub, sun without a face as his halo |
| 11.25-13.0 | the wave of kneeling, left to right |
| 12.375 | the Marotte crawls in at the left edge |
| 12.5-12.875 | two bearers lift the crown |
| 12.8-13.38 | push in to the Fool and the crown; he looks at it |
| 13.5 | he looks at us; blinks 14.0 |
| 14.125 | looks at it again, too long; at 14.25 (bell, off screen left) only the ears of his cap twitch |
| 14.625 | leans, hand out; 14.75 bearers wind up; 14.875 the crown flies; 15.0 in his hand |
| 15.125 | on, over the cap; gold eyes; flash |
| 15.36-15.92 | out to the wide: the halo clicks in line behind the crown, and the Marotte is standing there at the left |
| 16.0 | hold |

## Sources (all "use":"film")
Weltchronik, Regensburg about 1400-10 (Getty Ms. 33): weltchronik_manna (bread, cloud bank, lace, ground, bender, pair, sad man), _log_hut (hut), _temple (chapel), _samson_gate (gate, tree), _golden_calf, _miller (tub), _fire_worship. palace_getty_samson (loggia with spectators). Codex Manesse, manesse_poet_among_birds_flowers (birds). Augsburg Book of Miracles: miracles_sun_rings (sun with face), miracles_gold_ring (rim). House, hills, beams, ladder: s02 plates (Spinola Hours). Puppets: docs/cast.

## Decisions
- Director's notes of 21:08 and 21:13: no pose with both arms straight out. Every pose of the Fool is an X or a lean, one arm always higher, legs apart (X1, X2, FLOAT). A cream paper edge, like the villagers', separates him from sky, sun and crowd from 1.1 to 15.8; the sun moves beside him for the bread; a pale cloud stands behind him at the house; the joke with the crown is seen from closer.
- Deep manna-page blue down to a low horizon; hills only a haze. The first pale version killed every silhouette.
- Loaves: painted ones from the page, rounded, re-inked with crust and three cuts so that they read as bread, not stones.
- The sleeping, awake and smiling sun are one painting with redrawn lids and mouth; the halo has no face so that it does not fight with the Fool's.
- `cpu.py SECONDS SCALE NAME COLUMNS`: layout check without the GPU, about 1 s a frame.
- `bake.py STAGE.. FOLDER` makes all plates; cut1-4.json are the cuts.

## Weak spots
- 9.6-11.1: after the house has sat down only hats, smoke and small dancing carry the shot; the two builders have no faces to change, so their surprise is only a jerk and a dropped beam.
- The Marotte's crawl (12.4-12.9) is short and at the edge; the reveal at 15.7 has to do the work.
- The crowd are the shared villagers; the same green man and blue lady stand twice in the wide shots.
- The ground is the page's own ochre wash enlarged about 1.9 times: soft in the push-ins.
- Final render: about 0.25 s a frame at ss 2.

## Joins, measured 21:46 against the files then on disk
- s04 -> s05: ring and size match, but s04 (final 21:34, preview 21:35) still ends in the old straight-arm pose and its scene.py has no FLOAT yet. s05 frame 0 is FLOAT as the director asked, so the Fool's arms jump at the cut until s04 is rendered with it.
- s05 -> s06: pose, crown, crowd and Marotte match. s06 (final 21:32) opens about 7 % brighter, most in the sky just left of the sun (BGR 148,102,68 against 138,82,44 here). Reference: out/handover/s05_last.png.
