# s23 November, the yard. 8.5 s, 204 frames (version 3: everybody works)

Third of the four calm pictures. The November page of the Spinola Hours: a farmyard under a dovecote, a bare tree, silver light. Two men beat straw, a woman strikes flax, a thresher works in the barn, a woman feeds two hogs, four pigs are about. One thing leads, the others go on small.

## What happens (scene seconds)
| | the eye follows | small, all the time |
|---|---|---|
| 0 to 1.75 | the two men in turn: blue (right) 0.75, red (left) 1.5. Golden straw jumps | the two small pigs run away from us, 0 to 1.0, and root there; the upper large pig lifts its head 0.625, turns 0.875 and trots back to the sheaf, there at 2.25. Flax woman 0.375, 1.625; thresher 1.0; basket over 1.125 to 2.25 |
| 1.5 to 3.75 | **three pigeons, one of them white, glide down from the ridge to the straw beside the man in blue** (they leave 1.5, 1.625, 1.75 and stand at 2.5, 2.625, 2.75) and pick. He strikes 2.25 while they are still in the air, then takes a long breath and goes up on his toes (3.125 to 3.625) | red strikes 3.0; flax 2.875, then she keeps her blade in the air to 4.75; thresher 2.75; the upper pig throws straw about from 2.25 |
| 3.75 to 4.25 | **the hard blow falls right beside them, 3.75; the three go up at 3.875,** past his face, alone for three poses | red is caught with his tool in the air, 3.875 to 4.125; the small pigs start aside 4.0 to 5.25 |
| 4.25 to 5.75 | the roofs follow, 4.25 to 5.0: the flock round the yard. **The two men stop: blue looks up, mouth open, one hand on his hat (4.25 to 5.625); red looks up and points at them with his whole arm (4.375 to 5.75)** | flax 5.125, thresher 4.5, basket 4.875 to 6.0 |
| 5.75 to 7.0 | the pigeons land on the roofs, 6.25 to 6.875 | blue lifts his rake 5.75, strikes 6.25; red strikes 7.0. Flax 6.375, thresher 6.125 |
| 6.25 to 8.5 | **the white one comes down last, alone, and stands again at the same place in the straw, 7.0.** Blue has his rake in the air and his face over it (7.0 to 7.5). **He strikes, 7.75: one hop at 7.875, a look at the tool, and it stays**, picks at 8.25 | basket over again 7.375 to 8.375; flax 7.625; thresher 8.0. Cut into the work, both men lifting their tools |

Rhythms: men 1.5 s each, half a cycle apart; flax woman 1.25 s; thresher 1.75 s. No side figure ever hits on the same pose as the men. Camera: leans in about 2 percent, 0.4 to 8.1.

## First and last frame
Hard cuts on both sides, nothing to match. First: the painting (tools on and over the straw, all pigeons on the roofs). Last: both men are swinging (blue lifts his rake, red's tool comes down), the basket is coming up, a pig at the sheaf, the white pigeon in the straw beside blue. s28 begins with the first frame. In it only the large pig in front changed: it stands on four legs, 24 scan px further right.

## Sound events
- All through: cold yard air, pigeons cooing (stop at 3.875, again from 7.0), pigs low at the right
- Men, blow on straw: 0.75 right, 1.5 left, 2.25 right, 3.0 left, **3.75 right, hard**, 6.25 right, 7.0 left, 7.75 right (MOVED: were 6.0, 6.75, 7.5, 8.25). Straw falls for half a second after each
- Flax woman, light wooden clap, far left: 0.375, 1.625, 2.875, 5.125, 6.375, 7.625
- Thresher, dull and far, right of the middle: 1.0, 2.75, 4.5, 6.125 (was 6.25), 8.0
- Scraps fall into the trough, right: 1.125 to 2.25, 4.875 to 6.0, 7.375 to 8.375; the two hogs munch
- Wings: three single birds come down 1.5 to 2.75 (feet at 2.5, 2.625, 2.75), a little cooing and picking to 3.75
- Wings: **3.875 three birds, near and loud, beside the blow**; the flock from 4.25, thicker to 5.0; in front 5.0 to 5.9; thinner to 6.3. Landings on the roofs 6.25 to 6.875. The white one alone 6.0 to 7.0; two wing beats at 7.875 when it hops
- Pigs: the upper large one grunts 0.625, trots 0.875 to 2.25, a step every 0.125; rustles in the straw from 2.25 (half a second on, half a second off). The two small ones trip 0 to 1.0 and a few steps 4.0 to 5.25, middle left, far; one squeal at 4.0

## Sound now
`audio/cues/s23.json`, rewritten 29 December 2026 for this picture (the old table: `out/versions/cues_before_v3/s23.json`). Temporary, and nobody has heard it.
- One cold yard wind; it takes over from s22 and is taken over by s24. The lute has no tune, only a low string under each blow of the men: G for blue, D for red.
- Blows with straw: 0.75, 1.5, 2.25, 3.0, **the hard one 3.75 (three sounds, loudest of the scene)**, 6.25, 7.0, 7.75. The last one rings G and D over the cut, gone 1.45 s into s24.
- Pigeons: one coos at 0.12; three come down 2.4 to 2.85; one coos at 3.22 under the raised rake; three go up at 3.875; the flock 4.2 to 7.0, thickest 5.0 to 5.9; the roofs 6.45; the white one 6.72 to 7.0, its hop 7.875, its coo 8.1. No string from 3.75 to 6.25.
- Small: the flax woman (all six strokes), one grunt of the large pig at 0.625. **Left out on purpose:** the thresher in the barn, the trough and basket, the running small pigs and their squeal, trotting, rustling in the sheaf.

## How another scene uses the yard (s28)
`scenes/s23/yard.py` is the whole picture as a set; it needs nothing from scene.py.
```python
import importlib.util as iu
sp=iu.spec_from_file_location('yard23','scenes/s23/yard.py'); Y=iu.module_from_spec(sp); sp.loader.exec_module(Y)
def setup(S): Y.setup(S)                      # everything lies in S.y23, your own names stay free
def draw(S,t):
    S.camera(0,0,0); Y.look(S)                # look = the light of s23 (S.post)
    Y.yard(S, **Y.still())                    # exactly the first picture of s23, dead still
    # one blow of the man in red at 0.5:  n=Y.nr(step(t),.5)
    # Y.yard(S, red='red_hit', straw=[(1,'red',n,False)], hooks={'barn':eyes}, without=('blue',))
```
- Every state is a key, see the docstring of `still()`: `red`, `blue` (names in assets/cut/s23/men.json: hit rest lift1 lift2 high high2 down look1 look2 look3; blue also hitH up), `flax`, `barn`, `fed`, `slop`, `hogs`, `pigA` `pigB` `pigC` `pigD`, `straw`, `tow`, `rummage`, `shine`, `birds`. What you do not name is as painted.
- `pigC` is (x, foot y, size, looks left, drawing); `pigA` and `pigB`, the two small ones, are (dx, dy, size, looks left, drawing), (0,0,1.) is where they are painted; g0 to g2 run, h0 to h2 stand and root.
- `birds` is the TIME of the flight (scene time of s23): 0 to 1.49 all sit on the roofs; 1.5 to 3.75 three come down (`DOWN`); 3.875 to 7.0 they fly; after 7.0 all are home and the white one stands in the straw. For s28 leave it at 0.
- `hooks`: your own painting in between: `barn` (in the dark door, z about 880), `floor` (after the dovecote, under everybody), `men` (just before the two men), `front` (over all). `without=('blue','red','flax','fed','hogs','pigA','pigC','pigD','birds')` leaves figures out. 'flax' only leaves out her other poses; she herself is in the plate.
- The dark of the barn is canvas x 2014 to 2200, y 750 to 1007. Place on the stage: ((x-Y.VX)*Y.K, (y-Y.VY)*Y.K).
- Cycles ready made: `drawing()`, `stroke()` and `state()` in scene.py show the order of the poses.

## How it is built
- The canvas is a crop of the scan `research/raw/landscapes/spinola_nov_threshing.jpg`: 3160 x 1880 from (1160, 3720), saved as `assets/plates/s23/work/canvas.png` (no script makes it). The bare tree is from `bening_gathering_twigs.jpg`, mirrored.
- `scene.py` = timing only. `yard.py` = the picture.
- `men.py`: each pose of the two men as ONE whole drawing (`assets/cut/s23/men`). `python scenes/s23/men.py red blue [sheet.jpg]` (about 50 s a man); with only a sheet name it bakes nothing. Blue's near arm in the work is the painter's own sleeve, bent. `gaze()` makes the looking heads out of the painted ones: brow, eyes and nose slide up, the lids open; `mouth()` opens the lips. In blue's looking poses head, neck and body are three pieces, so that he has a throat.
- **`sleeves.py`: arms the painter never showed, painted new:** `sleeve()` (shoulder, elbow, cuff as a tube in his own cloth, light from the upper left, folds from the elbow, hatching, broken dark rim), `wrist()`, `grip()` (a hand closed round a shaft), `flathand()`, `pointing()`. Used for blue's far arm in every pose but high, high2 and up, for his hand on the hat, and for red's pointing arm. The far sleeve lies BEHIND the body, that hides the shoulder joint. Any scene can use it.
- `birds.py`: the pigeons, 9 drawings in 4 plumages, with a broken line in their own darker colour and a light upper edge, `assets/cut/s23/birds3`. The older set without contour, `assets/cut/s23/birds`, stays because t_gags reads it. In yard.py: `size()` (near ones more than twice as large as far ones; far ones also go pale and blue, `flat` in `bird()`), `flock()` (each bird has the room of its wings), `floor()` and `swoop()` (the three in the straw).
- `bake8.py`: his 23 sitting pigeons cut one by one (`pig8`). `bake9.py`: the ring of straw. `pm.py`: fills holes with paint from the same picture (used by bake2 and bake3).
- **`bake10.py` (version 3): all the others**, `assets/cut/s23/live`. Flax woman and thresher: a piece of the plate for every pose, laid on the plate at the same depth, so no edge can show. Woman with basket: one layer, bent from the hip, basket and hands turn together. Hogs: two heads over dark windows. Pigs: warped necks; the large one in front stands on four legs: in the painting its front legs hang in the air, here the painted leg is turned down and used twice; the trotting one has four cut legs, the small ones two pairs. The thresher's flail is brown wood with a leather link (`flail()`), his arms are drawn when his flail comes down, else head and arms make one lump. The flax woman's blade is darker than painted and has an edge. What is uncovered is filled with the paint beside it, mirrored over the edge. Parts can be baked alone: `python scenes/s23/bake10.py right`. It changes none of the older files.
- Bakes, in order: `bake1.py`, `bake2.py`, `bake3.py` (left, sky, right, join), `bake4.py`, `bake6.py`, `bake7.py fresh`, `birds.py`, `men.py`, `bake8.py fresh`, `bake9.py fresh`, `bake10.py`. bake1, 2, 3 and 6 need the cut server (`tools/cutserver.py`).
- bake7, 8 and 9 keep copies of the picture before them in `assets/plates/s23/work` and start from those. After a change in an earlier step always say `fresh`, else the change is lost.
- `cpu.py`: stills without the graphics card, `python scenes/s23/cpu.py out.jpg 0,0.5` or `0:3:8 [cols] [cell width] [x0,y0,x1,y1]`.
- The men stand further apart than in the painting (red 70 px left, blue 105 px right in scan pixels) and the upper pig 150 px to the right, so that the tools touch nobody.

## Learned the hard way
- Five actions at once could not be read in version 1, and four frozen figures were dull in version 2. It works when the two men lead by size and place and the others only move an arm or a head, each in his own rhythm.
- Arms cut into parts broke in every swing. Whole drawings per pose work. The man in red must not swing over his head: he lifts only to the knee.
- Tilting a painted head by 13 degrees is not seen as looking up (tried in the first round of version 3): the eyes must open and look up, and one hand must do something. Tilt now 17 (red) and 25 (blue).
- A blow at the bottom and wings on a far roof were not connected by anybody. The first birds must stand beside the blow.
- The large pig trotted at 6.25 at first; it took the eye from the landing and the white pigeon. Now it goes first and makes room for the three.
- A painted far sleeve of 60 px cannot be stretched to 200: it became a flat blue strip with a hard end and a loose hand (round 1). Paint it new.
- An even dark contour round every pigeon looked like stickers; without any contour they melt into the thatch. A broken line in the bird's own colour, and haze for the far ones, does both.
- The three pigeons and the whole flock went up within 0.25 s: nobody saw the three. Now they are alone for 0.375 s.
- The white pigeon came down on the same pose as a blow and nobody noticed it. Now it lands while blue holds his rake in the air, 0.75 s before the blow.
- The small pigs ran home at 4.0 to 5.25 and stood exactly at the tip of red's finger: he seemed to point at a pig.
- Flying straw must be thin and lie along its flight, else it looks like writing. Pale yellow scraps from the basket looked like an arrow: they are brown now.
- White pigeons draw the eye: all are toned down a little except the one that comes down.
- The pigeon that the painter set in the air is left out; it would hang still.

## Weak points
- The two tools look like a spade and a rake; nobody will know it is flax. The man in red lifts his tool only to the knee (his painted arms break higher up).
- In front of the roofs (5.0 to 5.9) the flock is a cloud, not single birds; it is densest at the dovecote (6.0 to 6.4).
- The upper large pig turns with one narrow pose; trot and run of the pigs are three or four poses with stiff legs.
- Blue looks past the white pigeon, nobody reacts to it in the face; the joke rests on his raised rake.
- The new hands are a little cleaner than the painted ones (seen only in a close still).
- The man in the small doorway at the back never moves (one dim smear of paint).
- Measured with life.py: PASS, never fewer than 9 live fields; the upper pig stands at the sheaf from 4.125 and only throws straw.
- s24 follows with a man in red and a man in blue at nearly the same places: for a moment they look like the same two people.
