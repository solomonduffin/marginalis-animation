# s23 November, the yard. 8.5 s, 204 frames

Third of the four calm pictures. The November page of the Spinola Hours: two men thresh corn in a farmyard under a dovecote, women and pigs around them. A bare tree, silver light.

## What happens (scene seconds)
- 0 to 0.5 rest.
- Two men beat the straw in turn: the man in blue (right) at 0.75 and 2.25, the man in red (left) at 1.5 and 3.0. Straw jumps at each blow and falls for half a second.
- 3.0 to 3.5 a breath: red stays down, blue stretches up high.
- **3.75 blue strikes hard, much straw flies. 3.875 three pigeons go up from the roof; after them the whole flock (about 23). This is the event.**
- 4.25 to 4.875 both men stand up, lift their faces a little and stay so to the end.
- The flock flies past the bare tree (4.25 to 5.0), in front of barns and dovecote (4.9 to 5.9), round the right side and behind the dovecote (5.6 to 6.2).
- 6.25 to 7.125 they land on the roofs. 7.0 to 7.5 the last one, white, comes alone and sits down.
- 7.5 to 8.5 rest.
- The two women, the pigs and the man in the barn door stand still all the time. Camera: leans in about 2 percent, 0.4 to 8.1.

## First and last frame
Hard cuts on both sides, nothing to match. First: painting, tools on and over the straw. Last: two men looking up a little, pigeons on the roofs.

## Sound events
- All through: still, cold yard air; a few pigeons cooing, they stop at 3.875 and one comes back from about 7.5; pigs, low, at the right
- 0.75 blow on straw, dull thump and rustle, right of the middle; 1.5 left; 2.25 right; 3.0 left; **3.75 right, hard**. Straw falls for half a second after each
- 3.875 wings: three birds; thicker to 4.75; passing in front 5.0 to 5.9; thinner to 6.3
- 6.25 to 7.125 landings, single small flaps
- 7.375 to 7.5 the last one lands
- then only the air and one coo until 8.5

## Sound now
Table: `audio/cues/s23.json` (29 cues). Cold wind (the same recording as in s24, thinner), one coo at 0.12 and at 7.95, two pig grunts, a hen far away. The threshing takes over the music: under each blow one very soft low lute string, G for blue, D for red; a blow every 0.75 s (80 a minute, s22 goes at 60). The hard blow is the loudest moment. Then no music from 3.875 to 7.5: the wings are the event, left and right follow the birds. At 7.5, when the last pigeon sits, the lute comes back with G and D and rings 1.8 s into s24. Blows, first claps and animals are synthetic; real ones would be better. Nobody has listened to it; checked with meters.

## How it is built
- `scene.py` puts it together. It loads only pictures.
- The canvas is a crop of the scan `research/raw/landscapes/spinola_nov_threshing.jpg`: 3160 x 1880 from (1160, 3720), saved as `assets/plates/s23/work/canvas.png` (no script makes it). The bare tree is from `bening_gathering_twigs.jpg`, mirrored.
- `men.py`: each pose of the two men as ONE whole drawing (`assets/cut/s23/men`); body bends as one piece, each arm one sleeve with its fist. `birds.py`: the flying pigeons (`assets/cut/s23/birds`). `bake8.py`: women, pigs and man in the barn exactly as in the scan, and his 23 sitting pigeons cut one by one (`pig8`). `bake9.py`: the ring of straw. `pm.py`: fills holes with paint from the same picture (used by bake2 and bake3).
- Bakes, in order: `bake1.py`, `bake2.py`, `bake3.py` (left, sky, right, join), `bake4.py`, `bake6.py`, `bake7.py fresh`, `birds.py`, `men.py`, `bake8.py fresh`, `bake9.py fresh`. bake1, 2, 3 and 6 need the cut server (`tools/cutserver.py`).
- bake7, 8 and 9 keep copies of the picture before them in `assets/plates/s23/work` and start from those. After a change in an earlier step always say `fresh`, else the change is lost.
- `cpu.py`: stills without the graphics card, `python scenes/s23/cpu.py out.jpg 0,0.5` or `0:3:8 [cols] [cell width] [x0,y0,x1,y1]`. It stands on `scenes/s02/cpu.py`.
- The men stand further apart than in the painting (red 70 px left, blue 105 px right in scan pixels) and the upper pig 150 px to the right, so that the tools touch nobody.

## Learned the hard way
- Five actions at once could not be read by anyone. Women, pigs and the man in the barn had to stop. One action, one answer.
- Arms cut into parts broke in every swing. Whole drawings per pose work. The man in red must not swing over his head: he lifts only to the knee.
- No other heads: only the painted ones, tilted up to 13 degrees.
- Flying straw must be thin and lie along its flight, else it looks like writing.
- White pigeons draw the eye: all are toned down except the last one.
- The pigeon that the painter set in the air is left out; it would hang still.

## Weak points
- The two tools look like a spade and a rake, not like flails; nobody will know it is threshing. The strokes of the man in red are small.
- The flock cannot be followed well: lost in front of the roofs (5.0 to 5.9), crowded at the dovecote (5.6 to 6.1).
- The men look up only a little; their faces are painted looking down.
- Everybody else is frozen for 8.5 s, and after 7.5 nothing moves at all.
