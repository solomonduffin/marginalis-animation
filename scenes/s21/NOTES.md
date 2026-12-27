# s21 May, the river. 8.5 s, 204 frames (version 3)

First of the four pictures (s21 to s24) before the story begins. The May page of the Spinola Hours: a boat with music, riders on a bridge. Version 3: the painting lives. Everybody works in a round of his own, nobody ends in a hold, one thing at a time leads, and the picture is cut while all of it is still going on.

## What happens (scene seconds)
- 0.0 the untouched painting. From frame 1 the water moves; 0.25 the ferryman lifts his pole.
- **The boat leads, 0.375 to 2.** Pushes of the pole at 0.375, 2.0, 3.625, 5.25, 6.875: five poses to lean in, eight to come up. Each push swells quickly (peak after 0.4 s) and runs out to about a fifth, never to nothing: about 230 px in all, still gliding at the cut. The hull rocks and the boughs trail a little with every push. The oar at the stern sweeps slowly.
- In the boat, all the time: lute (a stroke every half second, 0.5 to 3.625 and again from 6.875), flute player sways, the man behind him nods, the man in blue drinks (from 1.0, 3.25, 5.5, 7.75, one second each).
- **The riders, from 0.5.** As the white horse starts, the painter's bird on the glove (it has its wings open) becomes ours with open wings, and folds them at 0.75. No dissolve. The stork picks in the grass 2.25 to 3.25 and again 6.9 to 8.
- **The greeting, 3.125 to 4.875.** 3.125 his hand leaves the reins, 3.375 it is at his hat, **3.5 the white horse stops and the hat comes off**, held high by the brim 3.75 to 4.5, 4.75 on again. 3.625 she stops playing, lifts her head and looks up at the bridge; 3.875 her hand leaves the strings, **4.25 to 4.875 it is up and waves twice. From 4.25 to 4.5 both hands are up and nothing else happens.**
- **The falcon, 5.0 to 6.75.** 4.875 it opens its wings, 5.0 it is thrown; her hand has sunk to her shoulder. Up before the tree and the sky (5.25 to 5.45), dive past the barn, 5.8 to 6.05 behind the hoops and boughs of the boat (leaves shake from 5.875), up out of the leaves beside the lady, who holds her hand up to it (5.5 to 6.25) and follows it with her eyes; home before barn, trees and sky, 6.75 feet on the glove, wings open until 7.0. The man on foot leans away, the ferryman and the third man look up. The riders have ridden on since 5.0, and from 7.0 they go briskly.
- **The swan, from 6.9**: crosses the front from the left with an open wake. At the cut the white horse is out on the left, the falconer half out, the man on foot in the middle of the bridge.
- The shadow of a cloud wanders over the far meadow. Camera: one slow push, 0.4 to 8.0, straight ahead.

## First and last frame
First: the picture on the page in s01. s01 reads `out/handover/s21_first.png`. **Do not change frame 0 and do not export that file from a draft final:** the file is the supersampled frame of version 2 and still right (with `--ss 2` frame 0 of today equals it within video compression; in draft the fine strokes on the water are a hair brighter). Last: hard cut to s22, nothing to match.

## Sound events
- 0.0 to 8.5 slow river, light wind, a few birds
- pole takes the weight, wood creaks, then water at the hull swells for half a second: 0.375, 2.0, 3.625, 5.25, 6.875
- lute, a chord every second from 0.5 (0.5, 1.5, 2.5, 3.5), a single string between (1.0, 2.0, 3.0); silent 3.625 to 6.875; again 6.875, 7.375, 7.875, 8.375
- flute, quiet long notes from 0.75 to the cut, never stops
- hooves on stone, walking: white horse 1.16, 1.79, 2.44, 3.08, 5.28, 5.97, 6.67, 7.24, 7.63, 8.02, 8.40; brown horse 0.85, 1.49, 2.13, 2.77, 3.41, 5.63, 6.33, 7.06, 7.54, 7.92, 8.31. Both stand 3.5 to 5.0; from 7.0 a quicker, longer step
- 0.5 the falcon opens its wings on the glove and folds them (small flutter until 0.75)
- 3.5 the horse's bridle and a short snort as it stops; 3.5 felt hat off (a small brush of cloth), 4.75 on again
- 4.875 falcon opens its wings, 5.0 thrown; strong wing beats 5.0 to 5.5; 5.5 to 5.8 rush of the dive; 5.875 leaves rustle; 6.2 to 6.6 wing beats; 6.625 to 6.75 wings brake; 6.75 lands on leather, ruffles until 7.25. No bell: the Marotte's is the only small bell of the film
- 6.9 to 8.5 the swan: a soft wash, a stroke about every 0.84 s

## Sound now
`audio/cues/s21.json` still belongs to version 2 (greeting 5.0, boat stops at 3.9, last hooves 3.75, falcon 4.4 only). The lute kept its beat of half a second, so the tune still fits up to 3.6 and from 6.9 on. The flute is missing (no recording). This lute tune comes back in s24.

## How it is built
- `scene.py` draws frame 1 to the end. `scene0.py` is an older version and still live: it draws frame 0 and lends some parts. The repaired water and trees fade in over it in the first 2 s.
- Canvas: a crop of the scan `research/raw/landscapes/spinola_may_music.jpg` (rows 4040 to 5530, columns 1420 to 4260), kept as `assets/cut/_inputs/s21/P.png`. All coordinates are in this crop ("P pixels"); K .74 brings it to the screen.
- Clock at the top of `scene.py`. `glide(p)`: way and speed of the boat from the list PUSH. `KA`: the road of the white horse; the others hang on it. `ROAD`, `WING`, `falcon()`: path (screen pixels, or offsets from the glove), wing poses. The bird moves on every picture, its wings 12 times a second; everything else 8 a second.
- `bake10.py`: pole with a long shaft, ferryman without pole and cut at the hem, third man's head, stork, cloud shadow. `falcon.py`: the bird, 9 drawings, quill by quill, `assets/cut/s21/fal2` (`fal` is the older grey set). `bake11.py`: hat loose, hair under it, `landfix` = clean ground beside barn and trees, fades in with the water.
- `bake12.py` (round 2 of the repairs): `lady_fore`, `lady_fore2` = her forearm, wrist and hand as one drawing in a slipped-down sleeve, origin at the elbow (fingers spread / nearly closed); her own painted sleeve and its white lining stay in place, nothing is exchanged. `lady_up2` = her head with the pupils up and left. `grip` = fingers over the brim. `hullshade` = a shade on the planks that lifts the boat off the water. `flut2` = flute player without the green scrap. `horse1d` = white horse without the piece of road under it.
- Older bakes: `masks.py`, `bake1.py` to `bake9.py` (1 to 4 need `tools/cutserver.py`). `lady_arm2`, `lady_cuff`, `lady_sh`, `horse1c` are no longer drawn.
- Borrowed: the ferryman's head from `spinola_feb_vineyard`; the swan from `assets/cut/s02/v2/swan1.png`.
- `cpu.py`: stills without the graphics card, `python scenes/s21/cpu.py 0,2.5,5.5 [scale] [columns]` (writes to `assets/cut/_inputs/s21`), very fast.
- Not by the painter: the falcon (from 0.5), the hair under his hat, the raised hands, her raised forearm and her turned pupils (3.625 to 6.75), the hind part of the white horse, the lower coat of the man on foot, most of the pole, the boat's reflection.

## Learned the hard way
- `S.draw2d` hands Skia colours on so that half-transparent strokes come out much too bright. `vec()` works round it, and draws once per pose.
- The brown horse must always cover the hind part of the white one: keep their distance within about 10 P pixels. The man on foot hides the end of the roadway.
- Falcon, first path: low over riders and bridge. Dark bird on dark ground, nobody would have seen it. Now it crosses blue trees, pale field and sky.
- The falconer must still be in the picture at 6.75 or the bird lands outside it: so the riders walk slowly before and faster after.
- Built and bad: turned, mirrored, smiling heads, the jug going down to the lap (it now sinks only a hand's breadth), flags, a bending swan.
- Her raised arm with the whole sleeve exchanged for a narrow one, a patch on her lap and a round cuff: read as a stamp with a bracelet. Leave the painted sleeve alone and draw only what comes out of it.
- Painted bird dissolving into ours: a ghost. Exchange it inside a movement (wings open).
- The bright dashes of frame 0 may not vanish: they stay, open and close slowly, and end at about 40 percent.
- A bare raised hand on the bridge was taken for the throw of the bird. The hat is not: it needs its own second, over before the wings open.
- The hat in his hand must stay above the gap between the two riders (arm at most 18 degrees out), or it covers the second man's face.
- A surface of Skia over a numpy array keeps its colours unmultiplied: multiply by alpha before averaging down.
- `tools/acting.py` finds nothing to measure here; use `research/pass3/life.py`.

## Weak points
- The greeting happens in two places 900 px apart, his in the upper left corner. Hat, stop, her eyes and her hand tell it; a viewer who watches only the boat sees her answer first.
- Her mouth is the painter's and does not smile: friendly by the hand, not by the face.
- The falcon is over in 1.75 s (order); behind the boughs it is for a quarter of a second.
- His hair without the hat looks a little like a brown hood.
- The pole goes down behind the hull: one never sees it touch the water.
- Only the upper halves of the horses are seen: the walk is told by bobbing backs and nodding heads.
