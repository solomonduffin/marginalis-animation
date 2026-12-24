# s06 ORDER, 19.375 s

19.375 s = 31 beats of .625. Five shots: the valley obeys (0 to 7.125), the crooked house and the man who lives in it (7.125 to 9.375), the parade and forty canvases (9.375 to 13.125), the painter alone among them (13.125 to 15), the last flower (15 to 19.375).

## Decisions
- The beat is 0.625 s (five poses), as DIRECTOR.md, docs/SOUND.md and audio/cues/s06.json say. The first brief said 0.615; that would drift off the eight poses a second.
- The village of scene 5 is a painted cloth on a batten. The three sheets are baked from scene 5's own draw() (`bake_flat.py`). **Run `bake_flat.py` again whenever scene 5's last frame changes.**
- The Fool throws the compass over his head from the far hand to the near hand, because scene 5 leaves it in the hand that points away from the valley (its fool_state from 15.45 on is copied for frame 0; the two must change together).
- The canal, the flower's stem and the last gold line all stand on x = 0.
- The first hat of Order falls on the man in the flat house, so that joke and the next one are one joke.
- Smiles are one single painted smile, pasted on five different faces. Hats: one hat. Towns: one woodcut six times, as in the Nuremberg Chronicle.
- At the flower he uses finger and thumb, not the compass: a hand at a stem is understood at once.

## Second: what is heard (19.375 s, new cut of 22:15; replaces every older time)
0.25: the painted cloth of the village falls, heavy wood and cloth
0.5: the compass is thrown over his head
0.875: and caught
1.25: the valley clicks home; the first gold rule starts, arrives 1.875
1.875: RIVER, first piece snaps straight
2.25: river, second piece (light)
2.5: river, third piece, straight to the horizon; second gold rule starts, arrives 3.125
3.125: TREES, nine pops, one every .125, the last at 4.125 (3.125 is the strong one; 3.875, 4.0, 4.125 are whole rows)
3.75: third gold rule, a whole net of lines, arrives 4.375
4.375: FIELDS, twelve rows flip, one every .0625, done by 5.125; two women and seven sheep are hopped on to their tiles 4.5 to 5.0; a thin gold line runs along the horizon, arrives 5.0
5.0: HOUSES, first row, and the first two towns
5.25: second row, two more towns
5.5: third row, the last two towns
5.625: fourth row; the CASTLE clicks into the middle; his heels come together
5.625 to 6.25: everything is finished. One beat of still air; 6.0 a small smug nod
6.25: two gold lines close on the crooked house, it creaks and is squeezed, wobbling, until 7.375 (cut closer at 7.125)
7.5: THE HOUSE POPS FLAT; straw and dust until 8.1
7.625 to 8.375: silence, nothing moves
8.375: a hatch opens
8.75: a hat lands on the man in the hatch
9.375: cut to the people; hat on the ploughman (this and each later hat: a painted smile .3125 after)
10.0: hat, poet
10.625: hats, both builders and the whole crowd; from 10.875 they march, all the same foot, heads tick on every beat
11.25: hat, painter; her canvas flips to the Fool; then forty canvases from the right, faster and faster, done by 12.875
11.875: hat, swan
12.5: hat, lamb
12.75 to 12.875: the one crooked canvas is put straight (tock at 12.875)
13.125: cut to her. Everything stops
13.375: a tear
13.75: all the painted eyes turn to her (one soft eyeturn); she looks up
14.25: she bows her head; brush strokes at 14.375 and 14.625
15.0: cut; one flower grows crooked, until 15.5
15.5 to 16.0: the Fool leans in, very large
16.25 to 16.8: straightens it, small creaks
16.875: IT SNAPS (beat 27). Nothing for half a second after
17.125: his face falls; 17.625 one blink
17.6, 18.1, 18.9: three petals land
17.5: one last gold line goes straight up, full height about 18.85
19.0: all dark but the line
19.375: end

## The Fool's poses in the wide shot (one for each command)
0.5 throws, 0.875 catches; 1.25 points with his whole body; 1.875 stamps; 2.125 leans back and judges; 2.5 the fencer; 3.125 conducts the trees; 3.75 deep, down at the fields; 4.375 compass on the shoulder, chest out; 4.875 arm straight up, 5.0 a signpost; 5.625 heels together, a glance back at the Marotte and at 6.0 a small smug nod; 6.25 both arms up, narrower and straighter with the house. The table is ACT in scene.py. The Marotte stands in the grass behind him and does not nod back.

## Joins
Frame 0 uses scene 5's last pose (compass in his right, tan-sleeved hand), its light and its grade, which blends into this scene's by 1.6; it is matched to the final of 22:15. The compass is then thrown to his left hand in plain sight. The last frame uses scene 7's own line sprite.
clock() in scene.py turns film seconds into the seconds the later shots were first timed in.

## Weak spots
- The front five keep their own arms (each rig is one drawn gesture), so 'same pose' is same step, same nod, same hat, same smile.
- The Fool is small in the wide shot, about half the frame high: his poses carry it, not his face.
- The straightened stem passes in front of his sleeve, held by two fingers drawn over it; look closely and it is paper.

## Sources (all with "use": "film" in research/sources)
- Before: scene 2's plates as they were at 20:30, frozen in assets/plates/s06/v_*.
- Forest rows, wheat and mushroom-field tiles: Gaston Phebus, Livre de la chasse, Getty Ms. 27 (phebus_field_forest).
- Towns and houses: Nuremberg Chronicle woodcut (city_schedel_116). Cottage: Bening village (village_getty_bening_church).
- Poppy: Book of Flower Studies, Metropolitan Museum (openbook_flowers_poppy). Gold ground of the portrait: gold_worn_luke.
- People, Fool, compass, hat of Order: shared cast.

## Bakes
bake_trees, bake_town, bake_misc, bake_hold, bake_ground, bake_order2, bake_close, bake_faces, bake_portrait, bake_flower, bake_flat. `cpu.py` draws the scene without the GPU for layout.
bake_extra: the Fool's arm with a straight sleeve and his fingers, tidied flower head, leaf, petal (after bake_flower).
easel.png: scene 2's easel_4 with a smoothed cut edge; tear.png: painted by hand; portl/portr: the portrait looking aside.
bake_shoulder.py: run once after bake_extra.py; gives the big sleeve (arm.png) a rounded shoulder.
Order when scene 5 changes: bake_flat.py, then bake_match.py PATH_OF_CPU_STILL (after scene 5's new final exists), then the final render.
bake_city.py (after bake_town.py): town2.png, the city panel with a wall tower on each joint; castle.png, the town's own gate mirrored between its two bell towers. Same woodcut, no new source. keep.png is no longer used.
bake_maytree.py: scene 2's tree_may_r with its sliced side rebuilt.
bake_match.py also takes a still of scene 5 as reference: render.py s05 --at 15.95, render.py s06 --at 0, then bake_match.py out/frames/s06_0.00.png gpu out/frames/s05_15.95.png.

The 20 s version is kept as out/versions/s06_20s.mp4. The length 19.375 was confirmed by the director at 22:03.
