# s08 THE CITY OF EYES (17.0 s, round 2)

## What happens
- 0.00-0.62 The Marotte goes on tumbling from the last frame of s07 (27th pose, same turning, same red-brown streaks at y=327-1760 t). No dissolve of daylight any more: that belongs to s07. The city rises behind; the camera closes in on the heap.
- 0.625 It lands, close. Ring, dust, **the stick breaks**, the lower half flies off. Half a second for the Marotte alone: dazed, shakes its head, looks up.
- 1.25 One eye opens. 1.5-2.2 all windows wake in a wave while the camera draws back. 2.375 every eye snaps to the right: the parade.
- 1.5-6.0 Trumpeters, and the gilded colossus of the Fool-king (big head, grin, cap, Compass) on a litter carried on two poles by people who hold them. 3.5-4.1 a bearer stumbles, the whole thing tips, is caught, and hurries on.
- 4.875 The man in blue stops: he has passed a daisy. 5.125 he turns round, against the stream. 5.25-6.0 he goes down to it.
- 6.0 CUT close, same pose. 6.125 grips, 6.375 tugs (the stem stretches), 6.625 free, 6.875-7.375 breathes it in with his eyes shut. The march goes on behind him.
- 7.375 the city blinks, 7.5 stares at him; the camera has drawn back; the march stops (two people late). 7.625 his smile drops, he looks up.
- 7.75 The ring lights up in the great eye behind him, its light falls on his shoes. 8.0-9.125 gold climbs from the shoes: he looks down, pulls at feet that will not move (8.25-8.6), turns and shields the daisy (8.625-8.875), gold waits at the hand, takes the face. 9.25 the eyes last.
- 9.25-10.0 Nothing moves but the daisy (nods) and one petal (9.375-10.0). 9.625 the march goes on.
- 10.0 The palace window, cut into the city's own hatched walls. In through the arch until 11.7. The Fool preens; in the glass he HAS a face.
- 11.625 leans in, 12.0 hand to his own face; 12.125-12.375 the face in the glass goes out. 12.5-13.25 shock, held. 13.25 smiles, gold eyes; 13.5 lifts the Compass and turns to it; the ring lights where the face was.
- 14.0-16.7 push into the ring; it blinks once (15.35-15.84). 16.7-17.0 gold ring, centre, radius 300, on black = first frame of s09.

## How people are made now
bake_folk.py makes every pose of every person into one finished drawing (assets/cut/s08/bk): old paper edges off the joints, parts laid on each other with a small shadow, one thin vellum edge outside. Standing foot flat and planted. The man in blue has five painted faces (down, shut, look, dread, last) and a reaching arm. The king has real sleeves (cloth of his own robe) and the shared open hand. Gold (`gold()`) has planned values: hollow, shade, gold, light, from the folds, not from noise. Contact sheet: look_bk.py.
bake_r2.py: the roof as a fool's cap (the gold dome could be taken for a real holy place), red lower roof, palace wall and arch, arched mirror, shut lids.

## Sources (all "use":"film")
| name | used for | licence |
|---|---|---|
| city_schedel_jerusalem_ring | the city, far and near, the palace wall; its hatching for the heap | Public Domain Mark 1.0 |
| city_getty_ms51_walled | the sky and its gold flecks, the near tower, brick and street | CC0 |
| border_isabella_4v_green, border_isabella_276v_strip | the daisy; its stem and leaves | CC0 |
| binding_jewelled_ivory_a | the mirror frame, bent into an arch | CC0 |
| mantle_cope_red_gold | the hanging, the litter cloth, the banners | CC0 |
| gold_worn_luke | the gold leaf wall, the leaf on the statues | CC0 |
| palace_getty_samson | the red columns | CC0 |

Also: shared cast and Fool puppets, and s02's cut beam, easel, book, pot and hats (read only). Drawn by script: the eyes, rope, chequer floor, window tracery, the fool's-cap roof, the stones of the arch.

## Decisions nobody could be asked about
- All lettering of the woodcut is painted out: no words in the film.
- The colossus lost its four screw discs and the ropes from the chin. It holds the Compass.
- The man in blue faces right from 5.125 on, so that the cut at 6.0 keeps his direction.
- The daisy is not gilded, so s18 can let him finish smelling it. He ends bent over it, his far arm across his chest: pose 'end' (assets/cut/s08/bk/poet_end.png, gold: poet_end_g.png), daisy in his raised fist, below his chin.

## Sound, exact times (everything from 6 s on is 1.0 s earlier than in round 1)
0.00-0.60 falling air, bells of the Marotte · 0.625 thud, bell, stick snaps · 1.0 small rattle (it shakes its head) · 1.25 one wet click (first eye) · 1.5-2.2 a rush of small clicks · 2.375 one hard "tock" (all eyes) · from about 1.5 trumpets and drum coming nearer, 3 steps a second · 3.5 stumble: wood creaks, a gasp, the beat misses · 4.1 it catches again · 4.875 the feet of one man stop · 6.0 close: feet, breath · 6.375 stem stretches · 6.625 small pop · 7.0-7.4 breath in · 7.375 blink · 7.5 one hard "tock", and march, drum and trumpets **stop dead: silence** · 7.75 the ring's note, very low · 8.0-9.125 thin rising shimmer (leaf) · 8.25-8.6 two dull knocks (metal shoe) · 9.25 small clink (the eyes) · 9.25-9.62 **silence**; the petal has no sound · 9.625 march again · 10.0 wind, the march far below · 11.7 the hall: no room tone · 12.125 the note begins · 12.5 bells shiver · 13.5 the ring: note full · 15.35-15.84 the note drops out for the blink · 16.7-17.0 the note alone, into s09

## Files
scene.py · bake_folk.py, bake_r2.py, look_bk.py (round 2) · eyes_table.py, win_auto.json, win_small.json (where the eyes are) · crop.py, bake_city.py, bake_rest.py (scans to parts, round 1; window, frame, eye_shut and city are replaced by bake_r2)
