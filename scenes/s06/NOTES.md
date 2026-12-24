# s06 ORDER, 20 s

Five shots: the valley obeys (0 to 10.25), the crooked house and the man who lives in it (10.25 to 11.5), the parade and forty canvases (11.5 to 15), the painter alone among them (15 to 15.625), the last flower (15.625 to 20).

## Decisions
- The beat is 0.625 s (five poses), as DIRECTOR.md, docs/SOUND.md and audio/cues/s06.json say. The first brief said 0.615; that would drift off the eight poses a second.
- The village of scene 5 is a painted cloth on a batten. The three sheets are baked from scene 5's own draw() (`bake_flat.py`). **Run `bake_flat.py` again whenever scene 5's last frame changes.**
- The Fool throws the compass over his head from the far hand to the near hand, because scene 5 leaves it in the hand that points away from the valley (its fool_state from 15.45 on is copied for frame 0; the two must change together).
- The canal, the flower's stem and the last gold line all stand on x = 0.
- The first hat of Order falls on the man in the flat house, so that joke and the next one are one joke.
- Smiles are one single painted smile, pasted on five different faces. Hats: one hat. Towns: one woodcut six times, as in the Nuremberg Chronicle.
- At the flower he uses finger and thumb, not the compass: a hand at a stem is understood at once.

## Exact times (all on poses)
0.25 cloth falls; 0.5 compass thrown, 0.875 caught; 1.25 valley clicks home, gold rule; 1.875 / 2.5 / 3.125 river; 3.125 rule; 3.75 to 6.25 trees, nine pops every .3125; 5.625 rule; 6.25 to 8.125 fields, twelve rows every .15625; about 6.5 two women are hopped onto their tiles; 7.5 rule; 8.125 / 8.75 / 9.375 / 10.0 houses, towns at the first three, castle at 10.0; 9.375 to 10.625 squeeze; 10.25 cut closer; 10.625 pops flat; 10.875 hatch opens; 11.25 / 11.875 / 12.5 / 13.125 / 13.75 / 14.375 hats (lodger and ploughman, poet, builders and the whole crowd, painter, swan, lamb); smiles .3125 after each; 11.5 cut; 13.125 her canvas flips to the Fool, then forty canvases from the right until 14.75; 14.625 to 14.75 the one crooked canvas is put straight; 15.0 cut to her, everything stops, a tear; 15.25 all the painted eyes turn to her; 15.625 cut, flower grows until 16.125; 16.25 to 16.625 he leans in; 16.75 to 17.375 straightens; 17.5 snaps; 17.75 his face falls, 18.25 one blink; petals land about 18.25, 18.75 and 19.5; 18.125 gold line rises, full height about 19.5, all dark by 19.65.

## The Fool's poses in the wide shot (one for each command, after the director's note of 21:08)
0.5 throws the compass over his head, 0.875 catches it in the other hand; 1.25 points with his whole body; 1.875 stamps; 2.25 leans back and judges; 2.5 stamps; 3.125 the fencer; 3.75 to 5.0 conducts the trees; 5.625 deep, down at the fields; 6.25 compass on the shoulder, chest out; 7.25 arm straight up, 7.5 a signpost; 8.125 heels together; 8.375 to 8.625 a glance and a small smug nod back at the Marotte; 8.75 presents the compass; 9.375 to 10.25 both arms up, narrower and straighter with the house. The table is ACT in scene.py. The Marotte stands in the grass behind him (left sad on the ground in scene 5, picked up at last in scene 7) and does not nod back.

## Joins
Frame 0 uses scene 5's last pose (compass in the tan-sleeved hand), its glow (.45) and its grade, which blends into this scene's by 1.6. The last frame uses scene 7's own line sprite.

## Wishes for the sound
- 10.875 a small hatch; 15.25 one soft `eyeturn`; the canvas flips should be over by 14.75 (they now run to 15.07). The growing of the flower may begin at 15.3 over the painter's face.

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

## Open question for the director: the length
This scene is 20 s, as its brief says, and audio/cues/s06.json is cut to these times. DIRECTOR.md and docs/DIRECTION.md (21:51) ask for 19.375 s with a faster ruling, 1.7 s for the painter's close-up and half a second more on the flat house. Not done: it contradicts the brief, and picture and cues must change together. The close-up of the painter is .625 s (15.0 to 15.625).
The compass starts in his right hand, as scene 5 leaves it, and is thrown to the left at 0.5 in plain sight.
