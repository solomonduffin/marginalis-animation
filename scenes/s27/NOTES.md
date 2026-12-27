# s27 Hell lands on the valley (version 3, 12.2 s, after round 2 of repairs)

Files: `scene.py` (all five shots), `crumple27.py` (the crumple of wayB, larger pieces), `wave27.py` (the crest of torn pieces; `saddle()` = the pieces under hooves and wheels, drawn after the team), `parts27.py` (Land = a painting as a folded, burning sheet; smoke, birds, flung people), `tune27.py` (copy of the tuning of s26), `bake.py` (hell sheet, ploughman with cap), `bake_panels.py` (the two torn paintings), `bake_keep.py` (`assets/cut/s27/keep.png` = the falling top of the castle, `plough.png` = the plough without the scrap of a hand on its handle). `look.sh` = sheet of stills, `q.sh` = small job through the line.

**The story for the eye:** the ploughman. He looks up, ducks, clings to his plough, is pulled at the boot, thrown, caught and carried off to hell. Then the castle, then the king.

## What happens
| s | shot | on screen |
|---|---|---|
| 0–1.875 | 2a | The first picture of s02 with the straight shadow of the end of s26. The shot runs 1.3 times as fast as its table of times (`QK`). .4 all beasts stop, the horse stands on four legs and throws up its head, the sun pulls a cloud over its face. .75–1.1 the ploughman takes off his cap, holds it before his chest and looks up. 1.35 the goose hisses. |
| 1.875–4 | 2b | Low, from the side. The sky glows, burning scraps rain. From 2.0 the corner of the other painting comes down; 2.375 he ducks with an arm over his head. **2.625 HIT**: for two poses everything in the picture stands still, only the picture shakes. 2.875 all breaks loose at once: clods, birds, horse, he runs. 3.25 he has the handle of the plough. 3.425 the ground rises under the three. |
| 4–5.25 | 2c | Same slab, same flames, same place on the screen as before the cut. The slab ploughs on and drives the crest. He hangs on the plough like a flag; the winged red one comes nearer and has him by the boot at 4.875. 4.125 a nun, 4.5 a woman in green fly over. 4.25–5.4 the woman in the orange hood runs past the lens. The painter of s02 comes in on her shard at about 4.9 and paints fire. |
| 5.25–6.4 | | **The crest breaks.** Horse and plough shoot out to the right, the red one after them; the ploughman turns over in the air, a spotted div runs in below, 6.05 catches him on his raised hands, 6.25 turns round and carries him off to the left. |
| 6.4–7.625 | | The top of the castle breaks off, tips, comes towards us, **7.05 lands**, one spire a hand's breadth from the painter's back. She paints on. The knitter sits between the two towers and comes down with them, knitting. Some of the horde run up over the walls. |
| 7.625–10.125 | 2d | A torn edge of each painting in his fists, a foot on each. Four rounds of .625 s: he hauls BOTH in to his breast (3 poses, the gap nearly shuts), then two gangs with ropes and iron hooks tear his arms open (2 poses, the gap is wider than before). The Compass sticks beside his foot. |
| 10.125–12.2 | 2e | The whole page: he goes on hauling, the two burning paintings drift apart in jerks. Left a feast round a kettle, right some haul a thing away and the porter walks off with a door. 11.62 smoke closes, about 11.95 full. |

First frame: unchanged. Last frame: dark red engraved smoke, nothing else; s28 cuts in hard.

## Sound
0 wind drops, shadow; .4 plough and hooves stop, horse snorts; 1.35 goose hisses; 1.875 silence with a low glow, crackling scraps; 2.0 falling roar; 2.625 HIT (large), then .25 s of nothing but its echo; 2.875 clods, fire, birds, horse screams; 3.425 the ground tears and rises; 3.425–5.25 paper roar and gallop, no break at the cut at 4.0; 4.125 nun flies; 4.25–5.4 steps and a scream pass close; 4.5 woman in green flies; 4.875 the red one has the boot; 5.25 the crest cracks and flies to pieces, 5.25–6.05 the ploughman's long cry; 6.05 caught (a slap); 6.4 castle top cracks, 7.05 it lands (second hit, about half as large as the first); 7.625 cut; his hauls 7.625 8.25 8.875 9.5, the gangs' heaves with creaking and tearing 8.0 8.625 9.25 9.875; 10.125 pull back, whole crowd and fire, heaves 10.5 11.125; 11.62 smoke closes, muffled by 11.95.

## How it is built
- **The cut at 4.0** is a match: `DX` = how far the stage of 2c lies from that of 2b. Slab, crest, team and camera are at the same place on both sides. Change one side only together with the other (`blade()`: last camera keys and the last place of the wave; `CT`: 2c begins at the crumple's own time 1.0).
- `CT` maps scene time to the crumple's own time. `TB CATCH TF TL` are the times of the four events.
- `veil_()` is the plan of light: one quiet dark tone over everything away from the leading figure. Without it the scraps shout as loud as the figures.
- The hit: `blade()` freezes its own time for .25 s; the shake uses the real time.
- The grip: `tongue()` (strip of the painting from the sheet to the fist) and `tongue_end()` (the crumpled end that comes out of the fist, painted through `hold=` of kit/chaosfool.py). `fight(t)` is the time table. `king()` draws it, the same in 2d and 2e.
- `keepfall()`: the crumple hides its own castle top at `TF`, the sprite takes over at the same place.

## Tried and thrown out
- The crest as pleated sheets: a fan, gave away s15. A row of shards of earth along the cut: a fence. Paper flaps in his fists that fade out: feathers.
- He sways from sheet to sheet and hauls one at a time: read as being pulled apart. Both at once, like a curtain, reads as pulling together.
- A man with a club right before the lens: nobody knew who he was, and he hid the two one was following.
- The crest that stands for 1.6 s with the team on it; the villager over the div's head (now it is the ploughman); the frog with the door in 2c (dark green on grass looked transparent, now small on brown ground in 2e with more light on him).
- Flower fires on the margin of the page: loose flames on parchment.
- The falling castle top turned by 78 degrees: a grey lump. At about 50 one still sees two towers.
- Slab drawn at the hit without fire along the ground: a card with a straight lower edge.

## Left out
V13, V15, V5 new swimmers, V6, V9, V10, V12, V14, V16, V17, V18.

## Weak points
- 2d: when he hauls, his sleeves look short and the hands hang under the cuffs; the hell side is brown on brown.
- 4.1 to 4.9 is very full: nun, woman in green, woman in the hood, red one and the team in .8 s.
- 2e: the violet hole is as strong as he is; kettle, hauled thing and door are small.
- The castle top is an enlarged scan and a little coarser than its neighbours.
- The knitter on the castle top is grey on grey: only a second look finds her.
- 12.2 s and no rest under 10 %: do not make it longer without one.
