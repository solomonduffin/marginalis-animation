# s02 The good valley. 32 s, 768 frames

One long travelling shot to the right through a painted spring valley. 2D. Times are scene seconds (film time = + 45 s).

## What happens
- 0.0 wide valley, plough team, sower. 0.125 a red butterfly, 0.625 a dog after it; the camera sinks and runs along. 1.5 to 4 a boat with musicians. 2.9 to 3.5 the dog runs through the sheep.
- 3.75 the butterfly sits on the easel of a woman painter, the dog stops. Camera near and still 4.0 to 5.0. 4.875 on.
- 5.5 the butterfly sits on the loose page in the poet's hand. 6.5 the dog bites the page, 6.75 pulls, 7.0 has it. 7.125 the poet: oh! 7.5 his empty hand, still. 8.25 the dog bolts.
- 9.0 it runs between the legs of the lad with the plank. 10.0 the plank hits the cap of the man in red, 10.375 the cap flies, 11.0 sits on the pig, 11.5 he sees it.
- 12.75 the camera stands: empty path, dark wood at the right edge.
- 13.625 the Fool skips in, the Marotte held before his face (`delight`). 14.3 a snail creeps out of the grass. 15.375 to 16.375 he stops and tells her something, she laughs.
- 16.625 toe on the shell, 17.125 flat (`shock`), the snail on its back. 18.0 he kneels, 18.25 `happy`, 18.625 turns it over, 18.875 it stands, 19.0 looks up at him.
- 19.625 he looks up, arm out: people! (`delight`). 20.0 to 20.5 camera to the workers. 21.375 leap, 22.0 THERE HE STANDS, held to 23.875.
- 22.125 the man in red glances, 22.75 digs on. 23.25 the poet's open red book goes up before his face.
- 23.875 the camera goes in. 24.5 his face falls (`sad`), dead still 24.875 to 26.375. To 27.0 one slow turn to the Marotte, held to 27.875.
- 28.0 he turns his back. 28.375 walks away bowed, past the snail. 30.4 to 31.2 behind the first trunk. 31.8 a trunk fills the picture.

## First and last frame
First: the wide valley, after a hard cut from the blue winter evening of s24. It need not match anything. Last: dark green bark, the first frame of s03 (`out/handover/s02_last.png`). If it changes, run `scenes/s03/fit_in.py`.

## Sound events
0.0 plough, harness | 0.125 flutter | 0.625 dog running, to 3.75 | 3.0 to 4.5 sheep scatter | 3.75 dog stops; butterfly on easel | 4.0, 4.625 soft brush stroke | 4.875 flutter, dog runs, to 5.75 | 5.5 butterfly on paper | 6.5 snap on paper | 6.75 paper stretched, small growl | 7.0 page comes free | 7.125 small "oh" | 7.5 to 8.25 quiet | 8.25 to 9.0 paws fast, again 9.375 to 10.0 | 9.0 dog against the lad's legs | 9.125 grunt, he teeters | 10.0 plank on cap | 10.375 cap flies | 11.0 cap on pig | 11.375 pat on bald head | 11.5 to 12.0 near silence | 12.75 to 13.625 STILL, wind | 13.625 bells near; hops land 14.125, 14.75, 15.375 | 15.625 to 16.375 he chatters, 15.75 she laughs | 16.375 hop | 16.625 toe on shell | 16.875 whoop | 17.125 thud | 17.25 to 17.875 silence | 17.875 hands and knees | 18.0 stick on ground | 18.5 hand on shell | 18.625 shell scrapes | 18.875 snail set down | 19.0 its eyes come out | 19.625 bright bell ("people!") | 20.25 spade, to 21.4 | 20.5 gets up | 21.125 breath in | 21.375 leap, bells | 21.875 lands | 22.0 one proud jingle, then NOTHING | 22.125 cloth, a head turns; 22.75 back | 23.25 book goes up: leather, leaves, dry | 24.0 last soft bell, his arm sinks | 24.875 to 26.375 only wind | 26.875 very small bell of the Marotte | 28.0 cloth, he turns | 28.375 slow steps, about one every 0.8 s, stick dragging; far away the spade | 30.4 to 31.2 a rustle | 30.9 to 32.0 dark whoosh of the trees

## Sound now
`audio/cues/s02.json` (50 cues). Wind, plough, lark. Drone and beat of the song without its tune, 2.0 to 11.5. The tune comes twice and its last note is missing both times: 13.55 (merry band), cut by his fall at 17.125; 19.65 (one gut string), cut by the book at 23.25. After that no music, only wind and the spade, farther each time. For a composer: the tune may not return after 23.25.

## How it is built
- `scene.py`: camera, far planes, plough team, sheep, painter, boat, drawing order. `act2.py`: all events, times as constants at the top. `zonec.py`: house, wood, builders, pig; `fd()` draws the Fool. `dog.py`: dog, butterfly. `valley.py`: the painted set in planes.
- **Other scenes load this code.** s06 and s07: valley.py. s18 (`val18.py`, `heal18.py`): valley.py, zonec.py and, from scene.py, setup, flock, painter, river_acts, ramp, back. s05 bakes: bakelib.py, bake_rim.py. s11/bake_heart.py reads the text of bake9.py. s18, s23, s24: cpu.py.
- Look without the graphics card: `python scenes/s02/cpu.py out.jpg 9.0,9.5 [columns] [width]`.
- Pictures: `assets/plates/s02`; `assets/cut/s02`, above all cast6 (poet, builder1), cast4, dog4, fool2, fool_back, v2.
- Order of the bakes: 1, 2, 3, cast, patch4, 4, patch5, 5, 6, horse, rim, patch6, cut6, cut7, 7, 8, dog, rig1 to rig4, strokes, 9, fool2, r2 to r8, touch, c1, c2, c3. (cut*, patch*, rig*.json are job lists for the cutting tools.)

## Learned the hard way
- Two clocks. act2.py is in story time: same as scene time to 4.0, stands until 5.0, then scene time - 1. zonec.py, dog.py and the sheep keep an older clock because s18 plays them. Do not change them.
- bake_c1 builds cast6/poet anew: run c2 and c3 after it. bake9 starts from copies in `assets/plates/s02/_before9`: delete the matching copy after an earlier bake. bake_r5 starts from `assets/cut/_inputs/s02`.
- The wood stands at x 4210 and moves to 3898 while his face fills the picture.
- In the close view he is drawn at depth -800 and the camera moves in; `near()` keeps his place.
- A mirrored figure bends the other way: angles change sign.
- AI viewers misread: a white butterfly on the white page, a closed book as a brown box, the back of a bald head as a helmet, two men turning away at once. A somersault was a knot of limbs. An exit of half a second was not seen; it needs three.

## Weak points
- The glance of the man in red (22.125 to 22.75) is small and easily missed.
- In the big pose (22 to 23.9) the Fool's face is small and half under his arm.
- His entrance (13.6 to 14.5) is in front of the post of the house.
- Turning poses (26.7, 28.0) are narrow and look squeezed.
- The camera hurries from poet to builders (8.3 to 9.1) and from pig to path (11.9 to 12.75).
- The poet looks past his empty hand. The lad is never seen again after 12.3.
- Lying flat (17.4), his feet rest on the upturned snail.
