# s06 ORDER, 20 s

Three shots and one closer look: the valley obeys (0 to 10.25), the crooked house and the man who lives in it (10.25 to 11.5), the parade and forty canvases (11.5 to 15.25), the last flower (15.25 to 20).

## Decisions
- The beat is 0.625 s (five poses), as DIRECTOR.md, docs/SOUND.md and audio/cues/s06.json say. The first brief said 0.615; that would drift off the eight poses a second.
- The village of scene 5 is a painted cloth on a batten. The three sheets are baked from scene 5's own draw() (`bake_flat.py`). **Run `bake_flat.py` again whenever scene 5's last frame changes.**
- Fool throws the compass from the far hand to the near hand, because scene 5 leaves it in the hand that points away from the valley.
- The canal, the flower's stem and the last gold line all stand on x = 0.
- The first hat of Order falls on the man in the flat house, so that joke and the next one are one joke.
- Smiles are one single painted smile, pasted on five different faces. Hats: one hat. Towns: one woodcut six times, as in the Nuremberg Chronicle.
- At the flower he uses finger and thumb, not the compass: a hand at a stem is understood at once.

## Exact times (all on poses)
0.25 cloth falls; 0.5 compass thrown, 0.875 caught; 1.25 valley clicks home, gold rule; 1.875 / 2.5 / 3.125 river; 3.75 to 6.25 trees, nine pops every .3125; 5.625 rule; 6.25 to 8.125 fields, twelve rows every .15625; 7.5 rule; 8.125 / 8.75 / 9.375 / 10.0 houses, towns at the first three, castle at 10.0; 9.375 to 10.625 squeeze; 10.25 cut closer; 10.625 pops flat; 10.875 hatch opens; 11.25 / 11.875 / 12.5 / 13.125 / 13.75 / 14.375 hats (lodger and ploughman, poet, builders and the whole crowd, painter, swan, lamb); smiles .3125 after each; 13.125 her canvas flips to the Fool, then canvases from the right until 15.0; 14.75 to 14.875 the one crooked canvas is put straight; 15.25 cut; 15.375 to 16.125 the flower grows; 16.25 to 16.625 he leans in; 16.75 to 17.375 straightens; 17.5 snaps; 17.75 his face falls; petals land about 18.25, 18.75 and 19.5; 18.125 gold line rises, full height about 19.5, all dark by 19.65.

## Sources (all with "use": "film" in research/sources)
- Before: scene 2's plates as they were at 20:30, frozen in assets/plates/s06/v_*.
- Forest rows, wheat and mushroom-field tiles: Gaston Phebus, Livre de la chasse, Getty Ms. 27 (phebus_field_forest).
- Towns and houses: Nuremberg Chronicle woodcut (city_schedel_116). Cottage: Bening village (village_getty_bening_church).
- Poppy: Book of Flower Studies, Metropolitan Museum (openbook_flowers_poppy). Gold ground of the portrait: gold_worn_luke.
- People, Fool, compass, hat of Order: shared cast.

## Bakes
bake_trees, bake_town, bake_misc, bake_hold, bake_ground, bake_order2, bake_close, bake_faces, bake_portrait, bake_flower, bake_flat. `cpu.py` draws the scene without the GPU for layout.
bake_extra: the Fool's arm with a straight sleeve and his fingers, tidied flower head, leaf, petal (after bake_flower).
