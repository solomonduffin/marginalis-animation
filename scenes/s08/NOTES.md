# s08 The city of eyes. 27.0 s, 648 frames

Every window of the king's city has an eye, and nobody may look at anything but him. One man looks at a daisy and is turned to gold. Then the king wipes his own old face out of the mirror.

**Last change (29 December 2026): only the king's arm at the mirror is new** (21.375 to 25.4). It was the blue sleeve without elbow; now it is the red sleeve of his robe with the white fur cuff of s07: out of the shoulder, bent at the elbow, in front of the robe. Hand, Compass, poses, times, sounds, first and last frame are the same. Before: `out/versions/s08_r4_finish/`.

**Version 3 (27 December 2026): only the nose of the possessed king is new** (13.75 to 26.9). Shorter, one straight bridge line, a round tip, a clear nostril, a shadow with a few pen strokes under the tip; same ink, same paint, a little less red. Times, poses, sounds, first and last frame are those of version 2. Before: `out/versions/s08_v3_before/` (old hooked nose), `out/versions/s08_v3r1/` (first soft nose, a round blob without structure, with its `nose_soft.png`).

## The soft nose: how to use it (s09, or any other close shot of the king)
A patch, `assets/cut/s08/nose_soft.png`, hung into the puppet as one more part, `nose`, between head and mouth, eyes, brows. `assets/cut/fool` is not touched.

```python
sys.path.insert(0,os.path.join(ROOT,'scenes/s08'))   # ROOT = project folder; append instead of insert if your folder has files called scene.py, crop.py, cpu.py
from nose import soft_nose
soft_nose(S,S.fool,always=True)                      # once in setup, after the puppet is made
```
- `soft_nose(S,P)`: soft only with `face=` cruel, mad, power, blank; every other face keeps the old nose. s08 uses this for the king and for the man in the glass, so the reflection has the king's nose and the old Fool his own.
- `soft_nose(S,P,always=True)`: soft with every face. **For s09**, where the gold falls out of his eyes (`act3.close`: `mad`, then `shock`): the nose does not jump. Tried with the size and turn of that shot (5300 high, rot 9, `mad` and `shock`): no seam.
- For one single draw: `swap=dict(nose='soft')` or `swap=dict(nose='none')`; with a `swap` that is already there: `dict(sw or {},nose='soft')`.
- It fits any puppet with the head of `assets/cut/fool/motley`, also `assets/cut/s09/king` (S.kingP), which uses the same head. Draws that hide all parts but the eyes (`only=[n for n in S.fool.parts if n!='eyes']`) hide the nose too, if the list is made after `soft_nose`.
- Made by `scenes/s08/bake_nose.py` (3 seconds, no graphics card). The shape is the list `MOVE`: old point, new point, in pixels of `head.png`; the pen lines on top are the list `INKED`, the shadow and the light are the lines above it. Light comes from the side the tip points to, where the mirror is. Name, size and place of the picture never change, so whoever uses it gets a new nose without touching code.

## What happens (scene seconds)
**A, the street (0 to 6.125)**
- 0 the Marotte falls past red-brown streaks. 0.4 to 1.0 the whole city, eyes shut, a small daisy at the lower right. 1.375 she lands on a heap at the left, `shock`.
- 2.125 one eye opens; 2.25 she looks up, `worry`; 2.5 to 3.1 all the others open.
- 3.0 trumpeters come from the right. 3.375 every eye turns to them; the camera draws back. The golden statue (the king with the Compass) is carried in, stops 4.625, is set down 4.875. 5.0 everybody bows.
- 5.25 only the man in blue stays lit. 5.375 he turns away, 5.5 bends to the daisy.

**B, the daisy (6.125 to 13.75), the same place, nearer**
- 6.875 the daisy breaks off, 7.25 it is at his nose, eyes shut until 9.125.
- 8.75 the great eye turns to him, 9.0 a ring lights up in it, 9.125 he looks up, afraid. 9.5 the beam is on his shoes; from 9.75 gold climbs. 10.5 the neighbours turn their backs, 10.75 creep away. 10.875 he holds the daisy away from himself.
- 11.5 close: the gold waits under his collar (11.875), he looks at the daisy (12.125 to 12.75), the gold goes over his face, 13.25 over his eyes. The daisy stays white.

**C, the window (13.75 to 16.5)**
- One picture: the king above in his window, the golden man below. 14.375 to 15.125 up to the king. 15.0 one slow smile. 16.0 he turns to the mirror behind him.

**D, the mirror (16.5 to 27)**
- King left, mirror right, both faces large. 16.875 to 17.25 both lean in: it is his reflection. 17.625 to 18.125 robe, crown and gold go out of the glass. The Fool as he was is left: motley, Marotte, own eyes, `sad`. The king's smile dies.
- 19.5 to 19.875 the old Fool lays his open palm on the glass, `worry`. 20.5 the king looks down at it. 21.25 his head comes up: no.
- 21.875 he sets the Compass point in the middle of the face. 22.125 to 23.75 his fist leads it round, 13 poses; the red arm bends at the elbow with it. 23.75 the face goes black. 24.0 to 25.0 the palm slides down and leaves tracks. 25.125 the king grins, `mad`.
- 26.125 to 26.875 into the ring. The ring alone on black to 27.0.

## First and last frame
- **First** matches the last frame of s07: the falling Marotte, turned -126 degrees, same place, same size, same streaks. The streaks are one file, `assets/cut/s08/streak.png`, at y = 327 - 1760 t; s07 draws them too.
- **Last** is the first frame of s09: a gold ring, centre (0,0), radius 300, on black.

## Sound events
- 0 to 0.6 falling air, bells; 1.375 thud, bell; 2.125 one wet click (first eye); 2.25 small rattle; 2.5 to 3.1 small clicks, one after the other
- from 2.9 trumpets and drum, two steps a second; 3.375 one hard "tock" (all eyes turn); 4.625 march and drum stop; 4.875 heavy wood on stone; 5.0 a hundred bells and cloth: the bow
- 5.25 to 8.75 silence, wind; 6.875 small pop of the stem, a little earth; 7.3 to 8.2 breath in
- 8.75 one large wet click; 9.0 the ring's note, very low, soft clicks of the other eyes; 9.5 the beam: a thin high string; 9.625 bells, short: heads come up
- 9.75 to 13.125 rising shimmer (gold leaf), waits 11.875 to 12.75; 10.5 to 11.5 bells and feet, they creep away; 13.25 small clink (the eyes), then silence
- 13.75 empty street, wind; 14.375 to 15.125 wind thinner, going up; 15.0 one low held note (the smile); 16.0 cloth, he turns
- 16.5 the room: no room tone; 16.875 cloth (both lean in); 17.625 to 18.125 a breath off glass; 18.0 the held note breaks off; 19.875 a palm touches glass, very soft
- 21.375 cloth, the arm (a heavy red sleeve with fur, was thin); 21.875 metal point on glass: tick; 22.125 to 23.75 a point scratching round, thirteen small steps, the ring's note grows out of it; 23.75 the note full, a lamp blown out
- 24.0 to 25.0 skin sliding down glass, alone; 25.125 bells shiver once; 26.125 to 27.0 the note alone, into s09

## Sound now
Table: `audio/cues/s08.json` (44 cues). Music only as the procession (two beats a second, 2.625 to 4.625) and as ONE low note, the note of the ring: 9.0 to 13.25, 15.0 to 18.1, and from 23.75 on; it runs 0.45 s over the cut into s09. A lark sings while the man smells the daisy and stops dead when the eye finds him. Meant silences: 13.36 to 13.75, and almost 18.4 to 21.8. Loudest: 23.75. The point on glass is the sound of the point in s07; the circle is `syn:circle`, the perfect circle of the whole film. Nobody has listened to it; checked with meters.

## How it is built
- Render: `scene.py` (A, B, C, D as functions, all times), `nose.py` (the soft nose), `bake_kingarm.py` (the red arm: one picture for every pose, `assets/cut/s08/karm/a_NN.png`, `karm.json` says which; run it again after any change of `grip`, `king_arm`, `SET`, `MAD` or the times of the circle; 1 minute, no graphics card; it uses the brush of `scenes/s07/bake_r2.py`), `eyes_table.py` with `win_auto.json` and `win_small.json` (where the eyes sit in the windows).
- Pictures: `assets/cut/s08/` (`bk/`: people as finished poses, `_g` gold, `_r` rim light; `hold/`: the king's hands, Compass legs) and `assets/plates/s08/`.
- Bakes, in this order: `crop.py` (from `research/raw`), `bake_city.py`, `bake_rest.py SCRATCHDIR`, `bake_r2.py city,window,mirror,lids`, `bake_r3.py`, `bake_r4.py` (daisy), `bake_folk.py poet,crowd,kings,colossus`, `bake_r5.py`, `bake_hold.py`, `bake_robe.py`, `bake_v2.py` (bows, turned backs), `bake_window3.py`, `bake_c1.py away,frame,hands,boots,handle` (creeping, mirror, palm, fist), `bake_c2.py city,roof,legs` (sharp city), `bake_nose.py`. c1 and c2 run code of r2, r5 and bake_city: keep all. `boots` and `roof` once only. `bake_rest.py` makes the streaks from `assets/cut/_inputs/s08/s07_18.95.png`.
- Borrowed: s02 (window sill, things on the heap), s03 `p_palm8.png`, s13 `fool13/hand_open.png`, cast hats, the shared Fool, Marotte and Compass.
- Used by others: s07 `streak.png`; s18 (and through it s19) `flower.png`, `bk/poet_*`, `bk_poet.json`; s25 `bk/col_1.png`; s11 a copy of `col_0`. Do not overwrite them.
- Look without the graphics card: `python scenes/s08/cpu.py 1.5,5,20 .5 name 3` (seconds, scale, name, columns). First set OUT at the top to a folder that exists.

## Learned the hard way
- The mirror must first show the king moving with him, and only then lose the crown. When the old Fool stood in it at once, viewers took him for a prisoner. Solomon did not understand the faceless robe of version 1.
- His hand leads the Compass all the way. Turning by itself it was not believed. The hand can follow only because the hinge leans toward us and the legs get shorter.
- No shaking of the head: with this puppet it is a jerk. His no is the head coming up.
- Raised hands in the crowd look like applause; turned backs and creeping away read as fear.
- The great eye must be the same eye of the same palace in A, B and C (`GREAT` in scene.py).
- `cityR.png` is baked at the size of the scan. `city2` was enlarged twice and has soft fat lines.
- The lettering of the woodcut is painted out. A brimmed hat and an old man with turban and book are out: they could look like mocked Jews. An AI critic also warned of large nose, gold and ring eyes together; that is the Fool's design; version 3 softens the nose where he is possessed and near.
- The bent nose first kept its own grain: squeezed, it looked like hatching. Now the paint is bent without grain and fresh grain from his forehead goes on top. A first tip with a corner at the lower right looked like a snout; it had to be round. A nose that is only bent and squeezed is a blob, and a blind critic preferred the old hook: it needed the bridge drawn again as one straight line, a nostril and a shadow.
- `setup` loads pictures that are never drawn (low, floor, petal, rope, disc, hole, dtower2, crown): they must exist.

## Weak points
- From 18.0 to 23.7 the king's short nose and the longer nose of the old Fool stand side by side. Meant so (the order: only the possessed face), but a sharp eye sees two noses. One word cures it: `soft_nose(S,S.old,always=True)`.
- In the small and middle shots of s05 to s07 and s09 he still has the long nose.
- 0.4 to 1.0 the city is seen whole for half a second only.
- 4.4 to 6.1 the bowing crowd and the man in blue are small; one easily misses that he does not bow.
- 6.1 to 8.0 the great eye is cut by the upper edge.
- 21.375 the arm is there from one pose to the next; before that he keeps it under the robe (no sleeve is seen from 13.75 to 21.25).
- 21.4 to 25.4 the red of the sleeve is a little lighter than the robe, and it covers the upper end of his gold horn.
- 15.5 to 26 the pale paper rim round his head is strong against the dark room.
- 15 to 23 a faint grey spot in the picture between his nose and mouth: it stands still on the screen while he moves, so it belongs to the paper texture laid over every scene, not to the face.
- 14.9 to 15.9 a pale slit in the king's robe at the lower right.
- 22.1 to 23.7 his fist hides the lower left of the face in the glass.
- That the man in the glass is his own past is clear only to one who remembers the motley.
- The Marotte sees it all and is afraid; nothing follows from it.
