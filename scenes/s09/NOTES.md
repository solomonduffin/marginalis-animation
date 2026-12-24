# s09 THE RITUAL, version 2 (31.5 s, 756 frames; 24 December, after Solomon's first critique)

Before: `v1/` (code) and out/versions/critique1_before/. New shots in `act3.py`; `scene.py` keeps the sky machine, the point, and the burst. `assets/cut/s09/eyes_own.png` = HIS OWN EYES (white, large dark pupil), used from 17.25 on.

## What happens
| s | on screen | he |
|---|---|---|
| 0 to 14.5 | as in version 1: ring, wheels, tower, small circle, the great circle, the point presses and goes through | `mad`, gold ring eyes in every frame |
| 14.5 to 16.375 | the hole, nothing; 15.0-15.375 he bends in from the left; 15.75 the thread of light stands up and colours his face | `mad` |
| 16.375 to 19.0 | CLOSE: his face, half the frame high. 17.0 the gold flickers, 17.25 it burns away, leaf falls down his cheeks, 17.5 his own eyes; held 1.5 s | `mad`, then `shock` from 17.25 |
| 19.0 to 23.5 | THE FLOOR. 19.125 a lump runs from the hole to the right; 19.625-20.0 a horned face pushes up; 20.375 he leaps, 20.75 both hands on it, 21.25 flat; 21.25-21.75 the lump runs to the left behind him; 21.625-22.0 a clawed hand; 22.375 leap, 22.75 hands on it, 23.25 flat; two new lumps already run | `shock`, `worry` from 20.375 |
| 23.5 to 25.375 | THE SKY. 23.5 horned face right, 23.75 wing left, 24.0 hand with eight fingers over him; 24.25 he puts up his left hand against it; the Compass, half open, stays low in his right (director, 13:05: no letter A beside him); 24.625-25.2 the skin cracks, violet inside | `shock` |
| 25.375 to 26.125 | it bursts: the beam, first rips, he is thrown back | `shock` |
| 26.125 to 28.75 | THE WHOLE PAGE, framing of film 2:28 (`S.camera(0,80,0,.4655)`, `tear(S,0,80,370,...,reach=2.7,arc=..)`): open 26.825, whole outline until 28.75; circle breaks 26.3-26.7, rip along it 26.5-27.2; leaves and stems come off; he flies across the light, one slow turn, lands 27.875 on what is left of the tower | `shock` |
| 28.75 to 31.5 | HE FROM BEHIND on the broken tower (picture of s10) before the tear. In the light: tall one with many wings, pyramid, fan of arms, horned one, giant hand. Still until 30.375, then they come at us; white from 30.8, flat #EDE3FF from 31.375 | no face |

## Sound (seconds in the scene). Up to 14.5 all as before
- 0.0 ring hum; 0.6-2.8 wheels start; wind from 2.6; 5.00 the point is planted; 5.25-5.875 small circle; 6.45-7.05 the rod shoots out; 7.35-12.00 the pen; 11.00, 11.12, 11.25, 11.38, 11.62, 11.75 planet clicks; 12.00 the ring closes: silence; 12.375 he leans on the Compass; 13.00, 13.25, 13.75, 14.25 skin creaks; 14.50 small pop; then nothing
- 15.0-15.375 bells of the hood, he bends in; 15.75 a thin high tone: the thread of light (goes on until 25.375)
- 17.0, 17.125 two flickers; 17.25-17.5 the gold goes out (a small breath, a lamp); 17.3-18.3 leaf falls (tiny, dry)
- 19.125-19.625 something runs under the skin (dull, drum skin); 19.625-20.0 pushes up: skin creaks; 20.375 he leaps (cloth, bells); 20.75 both hands slap on it; 20.875-21.25 pressed down (a groan of leather)
- 21.25-21.75 runs back under him; 21.625-22.0 the claws; 22.375 leap; 22.75 slap; 22.875-23.25 pressed down; 23.125 two more run
- 23.5, 23.75, 24.0-24.375 three thumps from behind the sky, each larger; 24.625-25.2 cracks (dry tearing)
- 25.375 IT BURSTS: big hit, the beam roars; he is thrown back; 25.8 the second blow
- 26.125 cut to the whole page: 26.125-26.8 the long tear; 26.3-26.7 the gold circle snaps; 26.5-27.2 rips along it; 26.8-28.7 leaves and stems (stitches popping, a rush); 27.875 he lands (cloth, thud)
- 28.75-30.375 almost silence: a deep breath behind the light; 30.375 they come: a rising rush of everything; 31.375 all white

## Contracts
- First frame as before: gold ring, centre (0,0), radius 300, on black. Last frames (31.375 to 31.5): flat #EDE3FF. Frame 0 is pixel for pixel that of version 1.
- Every event after 14.5 has moved, the scene is 23.0 -> 31.5 s: cues of version 1 after 14.5 are wrong.

## Checked in the final / still weak
- `tools/acting.py s09`: PASS, 6 faces, body at rest 61 %. Hands touch both bulges (20.8, 22.8).
- The whole torn outline stands about 1.9 s (26.83 to 28.75) in a shot of 2.6 s.
- 28.75: from behind he is `fool_back` of s12: sleeves blue and tan, not the red ones of the King. The Compass in his hand crosses the fan of arms.
- 23.75: the wing behind the sky pushes through a planet and is hard to read as a wing.
- On the whole page he is small and dark; his landing at 27.875 is easy to miss.
- `loose.py`: one ribbon for each piece of stem (before, thin lines ran across the gaps).
- Pictures of other scenes used, not changed: tower of s10, `fool_back` of s12, wing of s13, sitter and heads of the cast.

---
# Version 1 (history; paths and times below are of the 23 s version)
# s09 THE RITUAL (23.0 s, 552 frames)

Three shots: 0-12.6 the instrument, the tower, the great circle; 12.6-16.95 the point in the skin; 16.95-23 the page tears.

## Files
- `scene.py` timing and staging. `world.py` heavens, city, tower, Fool with streaming robes, compass. `macro.py` the dimple, the hole, the first rips (height field shader). `tear.py` the page as a real 3D sheet: eight cracks, seven sectors rolled back on the ring, vellum backs, light from below. `loose.py` leaves and stems that come unstitched.
- `words.py` takes the words off the wheels, `cape.py` cuts the cape. `letters.py` takes the last single letters off. Order: `prep.py`, `words.py`, `letters.py`, `cape.py`.
- `measure.py`, `centres.json`, `prep.py` cut the wheels (`prep.py SHEET.jpg` writes a contact sheet). `try.py` renders single test frames through the GPU queue.
- Cuts: `assets/cut/s09/`. Plate: `assets/plates/s09/black_clean.jpg`.

## THE LAST ROUND (24 Dec, 04:36). The version before is in out/versions/s09_last0/
The worst problem was the king himself in every wide shot. He is now a new actor, made of the same scans:
- `build_king.py` cuts `assets/cut/s09/king/`: his own robe (shared `robe.png`) without the empty hanging sleeves, closed at the front, hem and ermine from `cape.png`, painted belt, lap and knee folds; two real sleeves with ermine cuffs; the shared legs with the shoe cut free at the ankle. Its `rig.json` is made from the shared rig: head, crown, legs, hands and forearms ARE the shared parts (`../../fool/motley/...`).
- `actor.py`: two legs, two arms (feet and hands go to given points, knees and elbows bend), the skirt is a sheet of cloth, one or two capes. A last pass draws a thin dark contour (no pale fringe any more), hot light on the side of the hole and violet shade on the other. Head 1.25 times larger, ring eyes and mouth larger, so that the face reads in the wide shots. No shadow falls on the sky.
- `acts.py`: every held pose by name (`shield`, `drag`, `stare`, `proud`, `up`, `stab`, `look`, `nope`, `push`, `swell`, `press` ...) and the two time tables `circle_act` and `tear_act`.
- `king.py` stays only for `on_leg()` and `held()`. `try_pose.py OUT.jpg name name name` shows poses side by side.

**The tear, three silhouettes:** 17.375-18.25 he leans back from the light, arm up between face and light, cape blown away from it; 18.75-20.375 (after one passing pose at 18.5) the light has his cape: he hangs with both hands on the Compass that is stuck in the tower floor, body stretched out, one heel dragging, one foot in the air, and slips at 18.75, 19.25, 19.75; 21.25-22.3 he stands small, arms down, the Compass trailing, and stares. From the recoil on his eyes are his own again (white, not gold).
**Camera of the tear:** near him until 17.8 (he is half the frame high), out to the whole page 18.1-18.7, in to him by 19.45 (z 1.27 to 1.42). The page is painted at the size it is seen while the camera is near (`pv` in tear.py), so it is no longer soft. The curls leave the frame at 21 (`hsc`); leaves and stems keep clear of him.
**The great circle, why he does it:** 5.25-5.875 he draws a small circle on the tower floor; it closes; he looks down at it (5.875); a frown (6.25): not enough; then the rod shoots out at 6.45 as before. After the big ring has closed he swells with pride (12.0) and at 12.375 leans on the Compass with both hands: that is why the point goes through the skin after the cut.
- The burning point is a cut, engraved gold star.
- `vanes.py`: the two small crosses on the spires at the lower right are weathervanes now, copied from the next spire of the same print (`city_r_s.png`; the old one is in out/versions/s09_last0/).
- Close shot (15.2-16.9): same drawing and timing; only the pale tan rims round his head and pendants became a thin dark contour.
- No new sources were used.
- Director 04:55, point 1 (`tear.py`): half the relief on the page (heights, creases, hatching); coloured light only in a band of about 60 page units along the torn edges (`CB`, `tint`), warm light of about the same strength elsewhere, so parchment and vine keep their colour. The backs of the curled flaps keep a weak tint. The drawn light behind the tear is untouched.
- Director 04:55, point 2: from 20.75 he has pulled the Compass out and stands upright with it in his hand until the white.
- The step before these last two changes is in out/versions/s09_last1/.

## Round 1 of the blind critic (24 Dec, 05:48). The version before is in out/versions/s09_r1_0548/ (s09_r1 holds an older one, of 00:20)
The worst point was the cut at 16.95: the close shot ended in a burst, the wide shot opened calm and whole.
- `star.py` (new): the same torn star is now in the tower floor, from the first frame of the wide shot to the white. Its eight rips run over the floor, up the inner wall, over the parapet, and go on exactly where the rips of the page come out (`_exit`). The cut face of the floor is seen, the drawn light stands behind it. `beam`: a drawn beam from the hole through the top of the frame, 16.95-18.05. `throw`: flat wedges of light and violet shade over the page, gone at 18.0. `front`: the front of the drum lies in violet hatching with a crisp edge of light on the stones (before: a soft smear). The inner wall looks into the light (`world.tower(inner=)`).
- The king is thrown back from the first frame of the wide shot; at 17.375 the second blow. New passing poses: 18.375 he swings the Compass over (`turn`), 20.5-20.75 he lands deep in the knees (`land`), 20.75 he pulls the Compass out (`pluck`). Each of the three slips is larger; at 19.75 his right hand is torn off. From 21.5 his free hand rises, open, towards the light.
- 12.06-12.6 the camera runs in to him while he leans on the Compass: the cut to the point has a cause now.
- The arc of the Compass ends at its other leg (`world.legA`). The long rod is thicker when the whole page is seen. The needle in the close shot is engraved and has a collar (`needle_plain.png` is the old one).
- The gold face behind him no longer goes black at 3.5 (only a little darker, so that the Compass head reads).
- Close shot: torn edges have fibres and no worms; from 16.375 his eyes are his own (white), as in the wide shot after it.
- Tear: coloured light on the page is one flat band and a row of strokes, no soft glow; stems are eaten from the inner end and run out in a point; half as many leaves, brighter, never seen from the edge.
- `stamp.py`: red ownership stamp, a smudge and an H-like mark on the calendar ring covered.

## Sources (names in research/sources)
- cosmos: `apian_black_rays`, `apian_concentric`, `apian_title`, `apian_planet_hours`, `apian_star_map`, `apian_star_wheel`, `apian_wheel_red`, `apian_dragon_disc`, `apian_eclipse_pink`, `apian_epicycle_grey`, `apian_epicycle_red`. Peter Apian, Astronomicum Caesareum, 1540. Licence CC BY-NC 2.0 AT: they need a credit line and the film must stay non-commercial.
- architecture: `city_schedel_jerusalem_ring`, `babel_schedel`, `city_schedel_nuremberg_left`, `city_schedel_nuremberg_right`. Hartmann Schedel, Nuremberg Chronicle, 1493. Public domain.
- fool: `dividers_cma_arc` (the point of the compass). CC0.
- book: `table_wood_worn`. CC0.
- Shared: the Fool puppet, his compass, the page kit (vellum, ivy border, frame).

## Changes made to the scans
- No readable words (`words.py`, run after `prep.py`; the lettered originals are kept in `assets/cut/s09/lettered/`). Month names on the calendar ring are covered with turned copies of number sectors of the same ring; the text round the gold face, on the hour wheel, the star map, the red floor wheel and the small planet wheels is painted out or covered. Numerals stay. On the small star wheel the words are painted out area by area; the star, scale and numbers stay.
- No single letters either (`letters.py`, run after `words.py`; what it started from is in `assets/cut/s09/lettered2/`): the XY tab and the second paper tab are blank, the day letters on the tower's red wheel, the corner letters of the hour wheel, the last names and AVX marks on the star map and the small planet wheels are painted out. Roman numerals: see `roman.py`.
- The streaming cape (`cape.py`, `cape.png`) is one piece of the robe's own red cloth with its own ermine, not a copy of the robe.
- `apian_black_rays` has a real red silk thread hanging across the disc. It is removed: painted out on the gold face, and covered with a turned copy of the same rays on the black. A faint dark stroke is left on the nose.
- All discs are cut round with a slightly wobbling edge and a warm paper rim.

## Decisions
- The point stands on the centre of the page, so the great circle (radius 1000 page units) is centred on the whole sheet and leaves the picture on every side.
- The tear is my own 3D sheet, not `hole()` from the kit, because the curls had to be lit and to throw shadows.
- The wedge under the tower stays, so the Fool has something to stand on.
- Leaves pass behind the Fool and behind the tower wall, so his outline stays clean against the light.
- The six planets click into one level line between 11.0 and 11.75; this is "the stars line up".
- The page loses colour and warmth in the silence after 12.0.
- Violet, cyan and hot pink appear for the first time at 15.95, only from the hole.
- The light behind the page is the drawn light of `kit/riftlight.py` (its SRC, with a round edge and a little more cyan on the Fool's side), in the close shot and in the tear: the same as in scene 10. No glow lies over it: the rays fall on the paper only, until the white comes.
- Rips are torn skin, not lightning: a dark brown cut face (thick on the upper left side of the page, thin and lit on the lower right) opens first, the light comes only behind it. Same in the close shot from 16.45.
- The buckled page and the curls carry fine ink lines that follow their shape, so that they stand beside the engraved light.
- The hole is fully open at 20.2 and stands open until 22.28 (2 s).
- Dark masonry closes the gap behind the battlements at the back of the tower (`world.tower`).

## Contracts
- First frame: gold ring, centre (0,0), radius 300, on black.
- Last frames (22.88 to 23.0): flat #EDE3FF.

## Sound cues (seconds in the scene)
- 0.0 ring hum; 0.6-2.8 paper wheels start one after another, each its own slow ratchet; wind from 2.6
- 5.00 the point is planted (wood and brass, one hit)
- NEW, small: 5.25-5.875 the first small circle on the floor (short soft gold scratch), it closes with a small glint at 5.875
- 6.45-7.05 the rod shoots out (long metal slide)
- 7.35-12.00 the pen draws (gold scratch, rising); it starts and ends at the top, over the ivy, and crosses the painted frame eight times: 8.28 in, 8.55 out, 8.92 in, 9.04 out, 10.31 in, 10.43 out, 10.80 in, 11.07 out
- 11.00, 11.12, 11.25, 11.38, 11.62, 11.75 planet clicks
- 12.00 the ring closes: silence, wind stops too
- 12.375 he leans on the Compass (cloth, a creak of brass; may stay silent)
- 12.60 cut; 13.00, 13.25, 13.75, 14.25 skin creaks as the point presses
- 14.50 small pop; nothing until 15.2
- 15.2-15.4 bells of the hood; 15.75 he bends down; 15.875 he blinks
- 15.95 a thin high tone with the thread of light
- 16.375 he jumps back; 16.45 first rips
- 16.95 cut, big hit; 17.0-18.5 eight long rips running outwards (dry, tearing leather); he is thrown back AT THE CUT now (cloth, bells of the hood), the beam roars 16.95-18.0; 17.375 the second blow
- 17.6-20.2 seven curls, starting at 17.57, 17.73, 17.81, 18.05, 18.13, 18.40 and 18.54 (heavy, leathery); from 18.35 the whole page creases; 18.7-20.8 leaves and stems pulled off (stitches popping, then a rush)
- 18.75-20.25 the pull has his cape: robe flapping hard; at 18.75, 19.25, 19.75 he slips: heel scrapes, the Compass creaks
- 18.5 the Compass is stabbed into the floor (one hit); 19.75 his right hand is torn off
- 20.5 he lands (cloth, two feet); 20.75 he pulls the Compass out (small scrape); 21.5 his hand rises (silent)
- 20.375 the pull lets go: the noise falls away, only the wonder is heard until 22.3 (wide, still, slowly growing)
- 22.28-22.87 everything swells to white

## Shared with other scenes
- The tower of the film: `assets/cut/s09/crown.png` (parapet), `shaft.png`, `d_floor.png` (red wheel on top); drawn by `world.tower()`. Do not rename.

## Weak spots
- 18.4-19.0: the whole page is in frame and he is small; turning round and catching hold of the Compass are three poses there.
- In the wide shot 9.5-12.6 he is about a sixth of the frame high: his leaning after the pen is a detail.
- The painted print and the drawn light are still two hands.
- The ink lines on the buckled page slide a little while the page trembles (19.5-20.5).
- The floor of the tower is torn from 16.95 on; the card for later scenes (`tower.png`) has a whole floor.
- `assets/cut/s09/tower.png` (the card for later scenes) was not rebuilt: its red wheel still carries the small day letters that `d_floor.png` has lost.
- Numerals stay (director: numbers may stay). 
- While the great circle is drawn (about 9-11 s) the long rod still disappears behind the drum of the tower.
- 18.4-19.0 (whole page in view) and 9.5-12.6 he is small; the poses read there only as an outline.
- The border repeats its leaves; the page kit is shared and Act 1 borders hold only leaves.

Before round 1 nothing had moved; new then were the small circle at 5.25-5.875 and the lean at 12.375.
MOVED: 17.375 -> 16.95, he is thrown back (at 17.375 there is a second, smaller blow). All other events are at the old times.

## Last touch (24 Dec, 09:35): the torn page is held. The version before is in out/versions/s09_touch/
The whole page stays in the frame from 18.45 to 19.25 (before: to 18.75); in that time the hole opens and the flaps lift and curl; then the camera goes in to him, 19.25-20.0. Only `zoom3` and the pan in `scene.py` and the pose times in `acts.tear_act` changed. The tear, the leaves, the light and the white are at their old times. The time comes from his landing (one pose shorter) and from his standing still before 21.25. The list of sound cues above still gives the OLD times for the events in the next line.
MOVED (his poses, all 0.375 later unless noted): 18.5 -> 18.875, the Compass is stabbed into the floor; 18.75, 19.25, 19.75 -> 19.125, 19.625, 20.125, the three slips (at the third his right hand is torn off); 20.375 -> 20.75, the pull lets go; 20.5 -> 20.875, he lands; 20.75 -> 21.0, he pulls the Compass out. From 21.25 on everything is at the old times.
