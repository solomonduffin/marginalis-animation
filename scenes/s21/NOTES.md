# s21 May, the river. 6.75 s, 162 frames (version 4)

First of the four pictures (s21 to s24) before the story begins. The May page of the Spinola Hours: a boat with music, riders on a bridge. Everybody works in a round of his own, nobody ends in a hold, one thing at a time leads: the greeting, the falcon, the swan. **Version 4 (Solomon): no bird comes to the boat, nobody laughs, nobody looks after a bird or points at one.** The goose version is in `out/versions/s21_v4_before/`.

## What happens (scene seconds)
- 0.0 the untouched painting. From frame 1 the water moves; 0.25 the ferryman lifts his pole, 0.375 a push; lute, flute, the riders walk from 0.5. At 0.5 the painter's bird on the glove opens its wings and becomes ours, 0.75 folded. 1.0 the stork picks in the grass, the man in blue drinks.
- **The greeting, 1.625 to 3.25.** 1.625 hand from the reins, 2.0 the white horse stops, 1.875 hat off, held high 2.25 to 2.875, 3.25 on again. Her answer: 2.125 she lifts her head, 2.375 the hand leaves the strings, up and one wave, 3.5 down again.
- **The falcon, 3.5 to 5.375.** 3.375 opens its wings, 3.5 thrown, before the blue trees 3.9, one wide round high over barn and meadow, farthest at 4.5 before the castle (always far above the boat), home, 5.25 on the glove, wings open until 5.5. **His arm sinks after the throw (3.75 to 4.0), the hand rests in the horse's mane, and comes up again from 4.875** (held out all the time it read as pointing). **She plays again from 3.625**, the others never stop.
- **The swan, from 5.1**: crosses the front from the left with an open wake. The riders walk on from 3.5 and are still in the picture at the cut.
- Pushes of the ferryman: 0.375 and every 1.5 s, five of them; the boat goes 70 px of the painting with each. The man in blue drinks at 1.0, 3.25, 5.5. Stork again 5.125.
- The shadow of a cloud wanders over the far meadow. Camera: one slow push, 0.4 to 6.4, straight ahead.

## First and last frame
First: the picture on the page in s01. s01 reads `out/handover/s21_first.png`: the supersampled frame of version 2 (in draft the fine strokes on the water are a hair brighter). **Do not change frame 0, and do not export that file from a draft final.** Last: boat, riders and swan all under way; hard cut to s22, nothing to match.

## Sound events
- 0.0 to 6.75 slow river, light wind, a few birds
- pole, wood creaks, water at the hull: 0.375, 1.875, 3.375, 4.875, 6.375
- lute 0.5 to 2.0, rests for the greeting, again from 3.625; the tune of home 5.125, 5.625, 6.125, 6.625
- flute from 0.75 to the cut
- hooves on stone, walking, 0.75 to 2.0 and from 3.5; both horses stand 2.0 to 3.5
- 0.5 small flutter on the glove until 0.75
- 2.0 bridle, short snort; 1.875 felt hat off, 3.125 on again
- 3.375 falcon opens its wings, 3.5 thrown; strong wing beats 3.5 to 4.0; 4.0 to 4.7 a soft glide, far off; 4.7 to 5.1 wing beats; 5.25 lands on leather, ruffles until 5.75. No bell
- 5.1 to 6.75 the swan: a soft wash, a stroke about every 0.84 s

## Sound now
`audio/cues/s21.json`, 36 cues, made for this picture (version 4). Temporary, heard by nobody, not yet mixed by the builder. The table with the goose: `out/versions/s21_v4_before/cues_s21.json`.
- River and light wind all through, a little lower during the greeting.
- Lute: G chord 0.5, D 1.0, G 1.5, D 2.0, rest, G chord 3.625, D 4.125, G 4.625. **5.125, 5.625, 6.125, 6.625: G A B A, the tune of home; its last G is the first string of s22 (0.375).** These four stand 1.625, 1.125, 0.625 and 0.125 s before the cut: if one side moves, move the other.
- Pushes of the pole, hooves (worked out from `KA`), snort 2.0, one bird 2.5, falcon 3.5, glide 4.05 (soft), on the glove 5.25, swan from 5.15.
- Missing: the flute (no recording), the hat, the bridle (real harness has small bells, and the small bell belongs to the Marotte). The snort is synthetic.

## How it is built
- `scene.py` draws frame 1 to the end. `scene0.py` is an older version and still live: it draws frame 0 and lends some parts. The repaired water and trees fade in over it in the first 2 s.
- Canvas: a crop of the scan `research/raw/landscapes/spinola_may_music.jpg` (rows 4040 to 5530, columns 1420 to 4260), kept as `assets/cut/_inputs/s21/P.png`. All coordinates are in this crop ("P pixels"); K .74 brings it to the screen.
- Clock at the top of `scene.py`. `glide(p)`: way and speed of the boat from the list PUSH. `KA`: the road of the white horse; the others hang on it. `ROAD`, `WING`, `falcon()`: path (screen pixels, or offsets from the glove), wing poses. The bird moves on every picture, its wings 12 times a second; everything else 8 a second.
- `bake10.py`: pole with a long shaft, ferryman without pole and cut at the hem, third man's head, stork, cloud shadow. `falcon.py`: the bird, 9 drawings, quill by quill, `assets/cut/s21/fal2` (`fal` is the older grey set). `bake11.py`: hat loose, hair under it, `landfix` = clean ground beside barn and trees, fades in with the water.
- `bake12.py` (round 2 of the repairs): `lady_fore`, `lady_fore2` = her forearm, wrist and hand as one drawing in a slipped-down sleeve, origin at the elbow (fingers spread / nearly closed); her own painted sleeve and its white lining stay in place, nothing is exchanged. `lady_up2` = her head with the pupils up and left. `grip` = fingers over the brim. `hullshade` = a shade on the planks that lifts the boat off the water. `flut2` = flute player without the green scrap. `horse1d` = white horse without the piece of road under it.
- The goose of version 3 is gone from `scene.py` (tilting boat, frightened and laughing heads, splashes with it). `bake13.py`, its heads and wings stay on disk; `kit/gags.py` goose is still used by s27, s28, s30, s32 and s18.
- Older bakes: `masks.py`, `bake1.py` to `bake9.py` (1 to 4 need `tools/cutserver.py`). `lady_arm2`, `lady_cuff`, `lady_sh`, `horse1c` are no longer drawn.
- Borrowed: the ferryman's head from `spinola_feb_vineyard`; the swan from `assets/cut/s02/v2/swan1.png`.
- `cpu.py`: stills without the graphics card, `python scenes/s21/cpu.py 0,2.5,5.5 [scale] [columns]` (writes to `assets/cut/_inputs/s21`), very fast.
- Not by the painter: the falcon (from 0.5), the hair under his hat, the raised hands, her raised forearm and her turned pupils (2.125 to 3.5), the hind part of the white horse, the lower coat of the man on foot, most of the pole, the boat's reflection.

## Learned the hard way
- `S.draw2d` hands Skia colours on so that half-transparent strokes come out much too bright. `vec()` works round it, and draws once per pose.
- The brown horse must always cover the hind part of the white one: keep their distance within about 10 P pixels. The man on foot hides the end of the roadway.
- Falcon, first path: low over riders and bridge. Dark bird on dark ground, nobody would have seen it. Now it crosses blue trees, pale field and sky.
- The falconer must still be in the picture when the bird comes home: so the riders stop early (`KA` 108) and never hurry.
- The falcon first dived behind the hoops of the boat: beside the heads of the men it looked for a moment like a bird that lands on the boat. Then it passed above the hoops: still too near the lady's hat. Now it never leaves the sky and the far meadow.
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
- From 0.75 to 1.6 there is only work and water, no event. It is short now.
- The swan has come only a sixth of the way across at the cut.
- His hair without the hat looks a little like a brown hood.
- The pole goes down behind the hull: one never sees it touch the water.
- Only the upper halves of the horses are seen: the walk is told by bobbing backs and nodding heads.
