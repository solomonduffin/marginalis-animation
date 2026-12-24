# s09 THE RITUAL (23.0 s, 552 frames)

Three shots: 0-12.6 the instrument, the tower, the great circle; 12.6-16.95 the point in the skin; 16.95-23 the page tears.

## Files
- `scene.py` timing and staging. `world.py` heavens, city, tower, Fool with streaming robes, compass. `macro.py` the dimple, the hole, the first rips (height field shader). `tear.py` the page as a real 3D sheet: eight cracks, seven sectors rolled back on the ring, vellum backs, light from below. `loose.py` leaves and stems that come unstitched.
- `words.py` takes the words off the wheels, `cape.py` cuts the cape. `letters.py` takes the last single letters off. Order: `prep.py`, `words.py`, `letters.py`, `cape.py`.
- `measure.py`, `centres.json`, `prep.py` cut the wheels (`prep.py SHEET.jpg` writes a contact sheet). `try.py` renders single test frames through the GPU queue.
- Cuts: `assets/cut/s09/`. Plate: `assets/plates/s09/black_clean.jpg`.

## Sources (names in research/sources)
- cosmos: `apian_black_rays`, `apian_concentric`, `apian_title`, `apian_planet_hours`, `apian_star_map`, `apian_star_wheel`, `apian_wheel_red`, `apian_dragon_disc`, `apian_eclipse_pink`, `apian_epicycle_grey`, `apian_epicycle_red`. Peter Apian, Astronomicum Caesareum, 1540. Licence CC BY-NC 2.0 AT: they need a credit line and the film must stay non-commercial.
- architecture: `city_schedel_jerusalem_ring`, `babel_schedel`, `city_schedel_nuremberg_left`, `city_schedel_nuremberg_right`. Hartmann Schedel, Nuremberg Chronicle, 1493. Public domain.
- fool: `dividers_cma_arc` (the point of the compass). CC0.
- book: `table_wood_worn`. CC0.
- Shared: the Fool puppet, his compass, the page kit (vellum, ivy border, frame).

## Changes made to the scans
- No readable words (`words.py`, run after `prep.py`; the lettered originals are kept in `assets/cut/s09/lettered/`). Month names on the calendar ring are covered with turned copies of number sectors of the same ring; the text round the gold face, on the hour wheel, the star map, the red floor wheel and the small planet wheels is painted out or covered. Numerals stay. On the small star wheel the words are painted out area by area; the star, scale and numbers stay.
- No single letters either (`letters.py`, run after `words.py`; what it started from is in `assets/cut/s09/lettered2/`): the XY tab and the second paper tab are blank, the day letters on the tower's red wheel, the corner letters of the hour wheel, the last names and AVX marks on the star map and the small planet wheels are painted out. Roman numerals stay, they are numbers.
- The streaming cape (`cape.py`, `cape.png`) is one piece of the robe's own red cloth with its own ermine, not a copy of the robe.
- `apian_black_rays` has a real red silk thread hanging across the disc. It is removed: painted out on the gold face, and covered with a turned copy of the same rays on the black. A faint dark stroke is left on the nose.
- All discs are cut round with a slightly wobbling edge and a warm paper rim.

## Decisions
- The point stands on the centre of the page, so the great circle (radius 1000 page units) is centred on the whole sheet and leaves the picture on every side.
- The tear is my own 3D sheet, not `hole()` from the kit, because the curls had to be lit and to throw shadows.
- The wedge under the tower stays, so the Fool has something to stand on; at the very end he is lifted off it.
- Leaves pass behind the Fool and behind the tower wall, so his outline stays clean against the light.
- The six planets click into one level line between 11.0 and 11.75; this is "the stars line up".
- The page loses colour and warmth in the silence after 12.0.
- Violet, cyan and hot pink appear for the first time at 15.95, only from the hole.
- The light behind the page is the drawn light of `kit/riftlight.py` (its SRC, with a round edge and a little more cyan on the Fool's side), in the close shot and in the tear: the same as in scene 10. No glow lies over it: the rays fall on the paper only, until the white comes.
- Rips are torn skin, not lightning: a dark brown cut face (thick on the upper left side of the page, thin and lit on the lower right) opens first, the light comes only behind it. Same in the close shot from 16.45.
- The buckled page and the curls carry fine ink lines that follow their shape, so that they stand beside the engraved light.
- The hole is fully open at 20.45 and stands open until 22.0 (1.55 s). In that time the border is gone and the Fool acts: thrown back (17.3), hides behind his arm (19.6-20.2), peeps (20.4), looks up and reaches for the light (20.6-21.7, wonder), is taken off his feet (21.75-22.6).
- Dark masonry closes the gap behind the battlements at the back of the tower (`world.tower`).

## Contracts
- First frame: gold ring, centre (0,0), radius 300, on black.
- Last frames (22.88 to 23.0): flat #EDE3FF.

## Sound cues (seconds in the scene)
- 0.0 ring hum; 0.6-2.8 paper wheels start one after another, each its own slow ratchet; wind from 2.6
- 5.00 the point is planted (wood and brass, one hit)
- 6.45-7.05 the rod shoots out (long metal slide)
- 7.35-12.00 the pen draws (gold scratch, rising); it starts and ends at the top, over the ivy, and crosses the painted frame eight times: 8.28 in, 8.55 out, 8.92 in, 9.04 out, 10.31 in, 10.43 out, 10.80 in, 11.07 out
- 11.00, 11.12, 11.25, 11.38, 11.62, 11.75 planet clicks
- 12.00 the ring closes: silence, wind stops too
- 12.60 cut; 13.00, 13.25, 13.75, 14.25 skin creaks as the point presses
- 14.50 small pop; nothing until 15.2
- 15.2-15.4 bells of the hood; 15.75 he bends down; 15.875 he blinks
- 15.95 a thin high tone with the thread of light
- 16.375 he jumps back; 16.45 first rips
- 16.95 cut, big hit; 17.0-18.5 eight long rips running outwards (dry, tearing leather)
- 17.6-20.5 seven curls, starting at 17.57, 17.73, 17.81, 18.05, 18.13, 18.40 and 18.54 (heavy, leathery); from 17.7 the whole page starts to crease; 18.3-21.0 leaves and stems pulled off (stitches popping, then a rush that is over at about 20.9)
- 20.45-22.0 the hole stands open: the noise falls away, only the wonder is heard (wide, still, slowly growing; the rings of the light open at about one every 1.8 s)
- 21.75-22.6 his feet leave the floor (robe flapping hard); 22.02-22.86 everything swells to white

## Shared with other scenes
- The tower of the film: `assets/cut/s09/crown.png` (parapet), `shaft.png`, `d_floor.png` (red wheel on top); drawn by `world.tower()`. Do not rename.

## Weak spots
- The ink lines on the buckled page slide a little while the page trembles (19.5-22.0).
- `assets/cut/s09/tower.png` (the card for later scenes) was not rebuilt: its red wheel still carries the small day letters that `d_floor.png` has lost. `python scenes/s09/tower_card.py OUT.png` makes a new one; compare its size (1134x2148) before replacing the old card.
- In scene 10 the Fool holds the Compass from the first picture; here it still stands in the floor when the white comes.
- The Fool is small in the wide shots (8.5-12.6); his leaning after the pen is a detail there.
- In the hold he is about a quarter of the frame high: his gesture reads, his face only just.
- A faint dark stroke on the nose of the gold face, where the thread was.
