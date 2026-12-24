# s08 THE CITY OF EYES (18.0 s)

## What happens
- 0.00-1.00 The Marotte goes on tumbling from s07 (same turning, 26th pose) in front of the same daylight streaks s07 ends on; by 0.45 they have turned blood-red. The city slides up. It drops on a heap of thrown-away things: old hats, a book, an easel, a basket.
- 1.00 It lands. A thin ring of light runs out, dust, the hats jump, **the stick breaks** and the lower half flies off. (From here the short Marotte is used, as in s17.)
- 1.25 One big eye opens. 1.56-2.4 all the windows open in a wave, all looking at the Marotte. It freezes.
- 2.50 Every eye snaps to the right: the procession. Trumpeters, soldiers, citizens in the hat of Order, and the gilded colossus of the Fool on a litter, with pins, poles and ropes. The eyes follow it.
- 5.75-6.5 A man in blue sees a daisy between the stones, stops and bends to it. The others march on.
- 7.0 Cut close. He smells the daisy, the march goes on behind him.
- 8.125 One big eye looks at him. 8.375 all blink. 8.50 all look at him, and the nearest window, shut until now, opens; the march stops dead, eyes front.
- 8.875-9.875 Gold leaf climbs from his shoes to his hat, fast up the coat, slow over chin, mouth, eyes. The daisy stays white and green.
- 9.875-10.6 Nothing moves but one petal (10.125-11.0). 10.625 the march goes on. Nobody has turned round.
- 11.0 A high window at night, eyes in the wall. The camera goes in through it (until 13.05).
- 12.5 The Fool walks to a jewelled mirror, 13.5 touches it. In the glass: cap, crown, robe, no face. A ring lights up where the face should be. 13.625 he starts back, 14.5 leans in again, smiling. 15.25-15.5 he tilts his head, and so does the one in the glass.
- 15.0-17.7 Push into the ring. It blinks once (16.35-16.84). 17.7-18.0 gold ring, centre, radius 300, on black = first frame of s09.

## Sources (all "use":"film")
| name | used for | licence |
|---|---|---|
| city_schedel_jerusalem_ring | the city, far and near; its hatching for the heap of earth | Public Domain Mark 1.0 |
| city_getty_ms51_walled | the sky and its gold flecks, the near tower, all brick walls and the street | CC0 |
| border_isabella_4v_green, border_isabella_276v_strip | the daisy; its stem and leaves | CC0 |
| binding_jewelled_ivory_a | the mirror frame | CC0 |
| mantle_cope_red_gold | the hanging, the litter cloth, the banners | CC0 |
| gold_worn_luke | the gold leaf wall | CC0 |
| palace_getty_samson | the red columns | CC0 |

Also: shared cast and Fool puppets, and s02's cut beam, easel, book, pot and hats (read only). Drawn by script, not from a scan: the eyes, pins, rope, chequer floor, window tracery.

## Decisions nobody could be asked about
- The first 0.4 s use a blurred copy of s07's own frame at 18.95 s (assets/cut/s08/streak0.png). If the end of s07 changes much, run `bake_rest.py SCRATCH streak0` again after putting a new out/frames/s07_18.95.png there.
- The black banners with the ring were not in the brief. The black hole in them prepares the mirror.
- The stick breaks here, because s17 has the short Marotte.
- The daisy is not gilded, so s18 can let him finish smelling it. s18 should start from: head 14, torso 5, armL 8, foreR 2; daisy in foreR.
- The Jerusalem lettering and the word on the temple are painted out: no words in the film.
- The city has 339 eyes: 153 placed by hand or found in real windows (eyes_table.py), 186 in small windows set in columns on bare tower wall (win_small.json).

## Sound, exact times
0.00-0.95 falling air, bells of the Marotte · 1.00 thud, bell, stick snaps · 1.25 one wet click (first eye) · 1.56-2.4 a rush of small clicks · 2.50 one hard "tock" (all eyes) · from about 1.0 trumpets and drum coming nearer, 3 steps a second, loudest 4-7 · 5.9 the feet of one man stop · 7.0 close: feet, breath · 8.125 single click · 8.50 one hard "tock", and march, drum and trumpets **stop dead: silence** · 8.875-9.875 thin rising shimmer (leaf), ends on a small clink · 9.875-10.62 **silence**; the petal has no sound · 10.625 march again, mid-step · 11.0 wind, the march far below · 13.0 the hall: no room tone · 13.50 finger on glass, the note of the ring begins, very low · 13.625 bells shiver · 15.375 one small bell · 16.52 the note drops out for the blink, back by 16.84 · 17.7-18.0 the note alone, into s09

## Weak spots
- The Marotte is small in the wide shot (205 px). The ring of light and the dust have to lead the eye to it at 1.0.
- Citizens repeat: nine different people in all, so a careful viewer finds the same face twice in one picture.
- The dance of light on the leaf of the colossus is grainier than on the poet, because he is drawn smaller.

## Files
scene.py (the scene) · eyes_table.py, win_auto.json, win_small.json (where the eyes are) · crop.py, bake_city.py, bake_rest.py (scans to parts) · late.py (loads scene.py when the render starts, not when it queues) · cpu.py (layout check without the GPU)
