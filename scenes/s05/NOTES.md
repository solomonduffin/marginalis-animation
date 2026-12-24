# s05 MIRACLES (16.0 s)

**Hand-over to s06 (last frame):** camera (0,0) zoom 1.0. Fool feet (0,180), 520 tall, flip=True, seed 4, pose `dict(armL=16,foreL=20,armR=-16,foreR=-30,h_compass=60,legL=-2,legR=3,head=-3,torso=-1.5)` + dangle(p,.7), face 'power' with mouth 'smirk', eyes emit .3, show=('compass','crown'): the same as before. The compass is in the hand at screen left from the cut at 10.25 to the last frame. He holds this pose from 15.625. Halo centre (0,-236), radius 231. Horizon of the ground y 262.
**Changed for s06, 22:06:** new sun; calmer sky; the Marotte stands beside the barrel at (-262,506), 375 tall, sad; chapel at x -545 and tree at -476; the kneeling people left of the barrel moved left (x' = -985+(x+985)*.62), the blue kneeler to x -600. `scenes/s06/bake_flat.py` must run again.

**IN (from s04):** ring centre (0,-40) r 330 at camera (0,-290): the engraved sun, asleep, fills it. The Fool floats in it in the shared pose `FLOAT`, feet at y 239 in frame terms, no sway at 0.0; the sway fades in over 0.5 s.

## What happens, with exact times. Sound: everything up to 6.9 is as before; **after that all cues move**
| t | picture | old time |
|---|---|---|
| 0.0 | Ring from s04 is the gold rim of a sleeping sun. Grey clouds, cold square, sad heads | same |
| 0.35-0.85 | a point of light runs round the ring; pause | same |
| 1.125 | POP: the sun opens its eyes, rays grow, clouds thrown off to both sides (gone by 2.3) | same |
| 1.25-3.5 | 18 birds out of the sun; crowd: shock, then joy. The Fool floats down behind the tub, lands 3.125 | same |
| 4.08-4.58 | circle round the loaf; pause | same |
| 4.875 | POP: 4, 11, 23, 40 loaves on four poses | same |
| 5.375 | the heap goes up like a fountain, it rains bread until the camera leaves | same |
| 6.375 | one loaf hits the scholar on the head and stays | same |
| **6.85-7.37** | whip pan right; the Fool flies over the roof, lands **7.5** | 7.62, 8.25 |
| **7.31-7.80** | circle over the crooked house; pause | 8.06 |
| **8.125** | POP: a whole roof hangs in the air | 8.875 |
| **8.375 / 8.5** | the house hops up into it / sits with a squash, dust; scaffold falls | 9.125 / 9.25 |
| **8.625** | builder drops his beam; 8.75 hats go up | 9.4 / 9.5 |
| 8.75-9.45 | push in to the Fool | new |
| **9.25** | he crouches; 9.375 up; 9.5-9.625 a paper turn on his toes | new |
| **9.37-9.87** | the compass draws a circle of light round HIMSELF (syn:circle); fist on the hip, compass high; pause | new |
| **10.08-10.25** | the ring swells to a flash | new |
| **10.25** | CUT on the flash: same place, same size, he stands on the barrel and the ring is his halo. MUSIC STOPS here | 11.2 |
| **10.25-12.0** | the wave of kneeling, left to right | 11.25-13 |
| **10.5-11.25** | the Marotte hops in from the left: small wooden taps at 10.625, 10.875, 11.125 (landings), up in between | 12.375 |
| **11.25-12.3** | the Marotte stands in the open beside the barrel and looks up at him, glad; two little jumps at **11.625** and **12.0** (tiny bell each); 12.0 worried. He never looks down | new |
| **11.375 / 11.5** | two bearers lift the crown | 12.5 |
| 11.625 | he sees the crown, mouth open | 12.875 |
| 12.2-12.68 | push in to him and the crown | 12.8 |
| **12.625** | he looks at us; blinks **13.125** | 13.5, 14.0 |
| **13.25** | looks at the crown again, too long; **13.375** (bell, off screen left) only the ears of his cap twitch | 14.125, 14.25 |
| **13.75** | leans, hand out; 13.875 wind-up; **14.0** the crown flies; **14.125** in his hand | 14.625 .. 15.0 |
| **14.25** | on, and it DROPS OVER HIS EYES (crown sound, then a soft felt thud). The camera jumps close (14.25-14.5) | 15.125 |
| 14.375-14.75 | he stands quite still, hand in the air. Silence | new |
| 14.75 | mouth wobbles; **15.0** he grins, blind | new |
| **15.375** | pushes it up with one hand: gold eyes (the big crown chord or ring tone belongs here) | new |
| 15.05-15.92 | out to the wide; 15.625 the last pose; the Marotte alone beside the barrel, sad | 15.36-15.92 |
| 16.0 | hold | |

## Sources (all "use":"film")
Weltchronik, Regensburg about 1400-10 (Getty Ms. 33): weltchronik_manna (bread, cloud bank, lace, ground, bender, pair, sad man), _log_hut (hut), _temple (chapel), _samson_gate (gate, tree), _golden_calf, _miller (tub), _fire_worship. palace_getty_samson (loggia with spectators). Codex Manesse, manesse_poet_among_birds_flowers (birds). Augsburg Book of Miracles: fludd_sun_face (the engraved sun, since 22:00; before: miracles_sun_rings, miracles_gold_ring), gold_worn_luke (its gold leaf). House, hills, beams, ladder: s02 plates (Spinola Hours). Puppets: docs/cast.

## Decisions
- Director's notes of 21:08 and 21:13: no pose with both arms straight out. Every pose of the Fool is an X or a lean, one arm always higher, legs apart (X1, X2, FLOAT). A cream paper edge, like the villagers', separates him from sky, sun and crowd from 1.1 to 15.8; the sun moves beside him for the bread; a pale cloud stands behind him at the house; the joke with the crown is seen from closer.
- Deep manna-page blue down to a low horizon; hills only a haze. The first pale version killed every silhouette.
- Loaves: painted ones from the page, rounded, re-inked with crust and three cuts so that they read as bread, not stones.
- The sun (`bake_sun.py`): Fludd's engraved face re-inked at three times its size on gold leaf, in a tooled gold ring with a red band like the halo of s07; straight gold rays and wavy red ones by turns. Lids and smile are drawn with the same kind of line. As his halo it has no face and a dark red ground, so that face, cap and crown stand clear.
- `cpu.py SECONDS SCALE NAME COLUMNS`: layout check without the GPU, about 1 s a frame.
- `bake.py STAGE.. FOLDER` makes all plates; cut1-4.json are the cuts.

- 21:51 notes: (4) crown over the eyes 14.25 to 15.375, nine poses, in close-up; the time comes from the bread (0.75 s) and from the slack after the house sat down. (5) one hand from the cut to the end; before the cut he faces the other way, and the change of side happens in the paper turn at 9.5, in plain sight. (6) the crowd, the chapel and the tree make room for the Marotte. (7) new sun, median-filtered sky. (8) match cut on his own circle: his fault in one picture, he puts the circle round himself.
- No pose with two arms out in front of the halo: compass high and fist on the hip, or one arm up and one down.

## Weak spots
- The house has only 0.4 s after it sits down before the camera leaves it; the joke with the shoveller's purple cap is now at the edge of the push-in.
- The kneeling man in red hides part of the barrel, so the Marotte stands beside his back as much as beside the barrel.
- The crowd are the shared villagers; the same green man and blue lady stand twice in the wide shots.
- The ground is the page's own ochre wash enlarged about 1.9 times: soft in the push-ins, most at 9.5 to 10.2.
- 0.0 to 1.0: the Fool hangs in front of the sleeping face and hides its nose; the ring contract with s04 asks for it.

## Joins, measured 22:18
- s04 (preview of 22:13, out/handover/s04_last.png) -> s05: same pose FLOAT, same ring; the Fool of s04 is 3 px further left and 7 px higher. Not visible at the cut from dark to blue; if anyone renders again, move one of them.
- s05 -> s06: out/handover/s05_last.png is the true last frame. s06 baked its cloth again at 22:16 from the final code; the tree by the chapel matches now. s06's own video was not rendered yet when this was written.
- audio/cues/s05.json is still timed to the old picture from 6.9 s on; the new times are in the table above. The village dance has to end at 10.25, not 11.2.

Older version: out/versions/s05_dir.
