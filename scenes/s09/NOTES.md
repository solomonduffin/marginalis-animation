# s09 THE RITUAL (23.0 s, 552 frames)

Three shots: 0-12.6 the instrument, the tower, the great circle; 12.6-16.95 the point in the skin; 16.95-23 the page tears.

## Files
- `scene.py` timing and staging. `world.py` heavens, city, tower, Fool with streaming robes, compass. `macro.py` the dimple, the hole, the first rips (height field shader). `tear.py` the page as a real 3D sheet: eight cracks, seven sectors rolled back on the ring, vellum backs, light from below. `loose.py` leaves and stems that come unstitched.
- `words.py` takes the words off the wheels, `cape.py` cuts the cape. `letters.py` takes the last single letters off. Order: `prep.py`, `words.py`, `letters.py`, `cape.py`.
- `measure.py`, `centres.json`, `prep.py` cut the wheels (`prep.py SHEET.jpg` writes a contact sheet). `try.py` renders single test frames through the GPU queue.
- Cuts: `assets/cut/s09/`. Plate: `assets/plates/s09/black_clean.jpg`.

## Round 1 after the blind critic (24 Dec, 00:20). The version before is in out/versions/s09_r1/
- `king.py` (new): the Fool in his robe as an actor who bends at knee and hip; his fists close on the Compass; two-bone arms that reach a point. Used in the first and the last shot (not in the close-up).
- Last shot, new acting: over the hole (16.95), thrown back with the arm before his face (17.375), cowers (18.125), the hole pulls his cape and he braces his heels and holds his crown (18.75-20.25), it lets go (20.375), he straightens (20.75), opens his arms and lifts his chin (21.25, held to 22.28).
- Last shot, camera: starts near him, runs back with the rips until the page is whole (18.5), then one push to about half the frame height. The empty strip under the tower is out of frame at the end and keeps its ivy before that (`loose.py`).
- The Compass was lifted out at 14.75, so it no longer stands in the hole: he carries it. This also joins scene 10.
- Order: peel, then the flames gain strength (18.8-19.7), then the leaves stream in (18.7-20.8).
- `tear.py`: a pale quiet place in the light behind the Fool (`halo`), darker towards the rim; engraver's strokes in place of contour lines on the page and the curls; torn edges in soft bays. `macro.py`: soft fibres along the rips.
- First shot: fist on the Compass, the gold face behind it is eclipsed from 3.3 to 9.2 s, the drawing leg passes behind him, the rod is thicker at the leg; a stone collar joins drum and shaft.
- `roman.py` (run after `letters.py`) takes the Roman numerals off the pink ring.

**State, 01:07:** the new version exists as a full preview, 960x540 at 24 frames (out/preview/s09.mp4). out/scenes/s09.mp4 is still the version BEFORE this round: the final has to be rendered (`render.py s09 --final`, about 4 minutes on the GPU).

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
- 6.45-7.05 the rod shoots out (long metal slide)
- 7.35-12.00 the pen draws (gold scratch, rising); it starts and ends at the top, over the ivy, and crosses the painted frame eight times: 8.28 in, 8.55 out, 8.92 in, 9.04 out, 10.31 in, 10.43 out, 10.80 in, 11.07 out
- 11.00, 11.12, 11.25, 11.38, 11.62, 11.75 planet clicks
- 12.00 the ring closes: silence, wind stops too
- 12.60 cut; 13.00, 13.25, 13.75, 14.25 skin creaks as the point presses
- 14.50 small pop; nothing until 15.2
- 15.2-15.4 bells of the hood; 15.75 he bends down; 15.875 he blinks
- 15.95 a thin high tone with the thread of light
- 16.375 he jumps back; 16.45 first rips
- 16.95 cut, big hit; 17.0-18.5 eight long rips running outwards (dry, tearing leather); 17.375 he is thrown back (cloth, bells of the hood)
- 17.6-20.2 seven curls, starting at 17.57, 17.73, 17.81, 18.05, 18.13, 18.40 and 18.54 (heavy, leathery); from 18.35 the whole page creases; 18.7-20.8 leaves and stems pulled off (stitches popping, then a rush)
- 18.75-20.25 the pull has his cape: robe flapping hard, heels scrape at 18.75, 19.25, 19.75
- 20.375 the pull lets go: the noise falls away, only the wonder is heard until 22.3 (wide, still, slowly growing)
- 22.28-22.87 everything swells to white

## Shared with other scenes
- The tower of the film: `assets/cut/s09/crown.png` (parapet), `shaft.png`, `d_floor.png` (red wheel on top); drawn by `world.tower()`. Do not rename.

## Weak spots
- From about 18.0 to 19.3 he is small (the whole page is in frame): his cowering and the first pull read as shapes, not as a face.
- The painted print and the drawn light are still two hands; the pale place behind him softens it, it does not remove it.
- The ink lines on the buckled page slide a little while the page trembles (19.5-22.0).
- `assets/cut/s09/tower.png` (the card for later scenes) was not rebuilt: its red wheel still carries the small day letters that `d_floor.png` has lost. `python scenes/s09/tower_card.py OUT.png` makes a new one; compare its size (1134x2148) before replacing the old card.
- The Fool is small in the wide shots (8.5-12.6); his leaning after the pen is a detail there.
- Numerals in the close-up stay (director: numbers may stay).
- The border repeats its leaves; the page kit is shared and Act 1 borders hold only leaves.
- A faint dark stroke on the nose of the gold face, where the thread was.
