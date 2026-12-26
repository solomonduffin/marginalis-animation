# s21 May, the river. 8.5 s, 204 frames

First of the four calm pictures (s21 to s24) before the story begins. The May page of the Spinola Hours: boats with music on a river, riders on a bridge. The painting itself moves, a little.

## What happens (scene seconds)
- 0.0 the whole picture stands still. Then small lights on the water, and the water begins to move.
- 0.5 to 3.9 the big boat with green boughs glides about 175 px to the right and rocks. A lady plays the lute, one chord a second from 0.5 to 4.5. A man beside her sways with his flute (0.75 to 3.75). The ferryman in the straw hat leans on his pole (0.6 to 2.5). A man in blue drinks from a jug (1.0 to 2.9); it stays at his lips. A bottle hangs on a string in the water and swings.
- 1.5 to 3.6 on the bridge: a falconer on a white horse walks in, a second rider on a brown horse behind him (1.625 to 3.75), a man on foot with small birds on his arm (1.75 to 3.6). They stop above the boat.
- 3.75 to 4.1 the falconer's head tilts toward the boat. 4.25 his hand leaves the reins, 4.5 to 4.9 it is up. The falcon beats its wings (4.4 to 5.0).
- 4.75 the lady has stopped playing. 5.0 to 5.4 her head lifts; 5.25 to 5.75 her hand goes up.
- **5.75 to 6.4 both hands are up and nothing else moves. This is the event: two people greet each other.**
- 6.5 to 6.9 the hands go back to the reins and to the lute.
- 7.0 to 8.0 a swan slides out from behind the left pier. 8.05 to 8.5 rest.
- Camera: one slow push, 0.4 to 8.0, a little to the right.

## First and last frame
First: it is the picture on the page in s01, exact to the pixel. s01 reads it from `out/handover/s21_first.png`. **Do not change frame 0.** If you must: export it there again and render s01 again. Last: hard cut to s22, nothing to match (`out/handover/s21_last.png`).

## Sound events
- 0.0 to 8.5 slow river, light wind in leaves, a few birds
- 0.5, 1.5, 2.5, 3.5, 4.5 lute, a chord each (down and up, 0.125 apart); 1.0, 2.0, 3.0, 4.0 a single string; nothing after 4.75
- 0.75 to 4.5 flute, quiet long notes, ends just before the lute
- 0.5 water at the hull, swells to 1.5, fades by 4.5; 0.7 the pole takes the weight, wood creaks
- 1.5 to 3.75 hooves on stone, walking: white horse 1.5, 2.125, 2.75, 3.375; brown horse 1.625, 2.5, 3.75 (stands)
- 4.4 to 5.0 the falcon ruffles its wings. It has no bell: the Marotte's is the only small bell of the film
- 4.75 to 6.9 no music, only river and birds
- 7.0 to 8.0 the swan: a soft wash, almost nothing

## Sound now
Table: `audio/cues/s21.json` (31 cues). River and leaves come over from s01 and are gone 1.1 s into s22. Lute on gut strings: tune G A B A G over G and D, D alone between; beat 0.5 s. The last chord dies away during the greeting: 4.75 to 7.0 has no music, leave it so. 7.0 G, 7.5 D, 8.0 G are the three strings that end s01; the last rings 1.5 s into s22 (her hand lies on the strings then but does not pluck). One bird at 5.8. The flute is missing (no recording). This lute tune comes back in s24 and is the first music of the world. Nobody has listened to it; checked with meters.

## How it is built
- `scene.py` draws frame 1 to the end. `scene0.py` is the older version of the scene and is still live: it draws frame 0, exactly the picture that s01 shows, and lends some parts. The painter's water and trees fade in over it in the first 2 s.
- The canvas is a crop of the scan `research/raw/landscapes/spinola_may_music.jpg` (rows 4040 to 5530, columns 1420 to 4260). All coordinates are in this crop; K .74 brings it to the screen.
- Cut-outs: `assets/cut/s21`; empty picture, water, land, bridge: `assets/plates/s21`. `scene.py` loads EVERY file there, also many parts of a richer version that are not used (turned heads, a smile, flags).
- Bakes, in order: `masks.py`, `bake1.py` to `bake8.py`, `bake9.py` (`lib21.py` has the helpers, `bake8b.py` is the second half of bake8). bake1 to 4 need the cut server (`tools/cutserver.py`). They work in `out/frames/s21`, which is gone: make the folder and write the crop there as `P.png` first.
- Borrowed: the ferryman's head from `spinola_feb_vineyard` (same folder); the swan from `assets/cut/s02/v2/swan1.png`.
- `cpu.py`: stills without the graphics card, `python scenes/s21/cpu.py 0,2.5,5.5` (writes to `out/frames/s21`).
- Not by the painter: the two raised hands and her raised sleeve, the hind part of the white horse, the lower coat of the man on foot, the bower behind the musicians, the boat's reflection.

## Learned the hard way
- `S.draw2d` hands Skia colours on in a way that makes half-transparent strokes much too bright, with hard edges. `vec()` in `scene.py` works round it. Any scene with pale thin strokes can have this fault.
- `vec()` must draw once per pose, not once per frame: that took the render from 526 s to 125 s.
- The brown horse must always cover the hind part of the white one, else a pale invented block shows. The man on foot hides the end of the roadway.
- Other heads (turned, mirrored, smiling), the jug going down, flags, a bending swan: all built, all looked wrong or were too much. The director's rule became: LESS. A painting that breathes, not a comedy with parts.
- The boatman of the scan wears an orange hood with ears. He was replaced so that nobody takes him for the Fool.
- `tools/acting.py` finds nothing to measure here.

## Weak points
- The greeting on the bridge is tiny (his hand is about 25 px), and the falconer's painted face looks away from the boat. Only arm and tilt go to her.
- The lady's raised sleeve is a stiff striped tube; her hand comes up fast.
- Only the horses' upper halves are seen; walking reads as gliding.
- The third man in the boat and the stork never move; the jug stays at the lips for more than five seconds; the flute stays at the mouth after the music.
- The ferryman's head is browner and sharper than the others.
