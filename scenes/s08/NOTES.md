# s08 THE CITY OF EYES (17.0 s, round 3)

## What happens
- 0.00-0.62 The Marotte falls on from the last frame of s07: frame 0 has the same angle (-126 deg) and place, the red-brown streaks go on at y=327-1760 t. The city comes up through them from 0.1 on and is clear at 0.34. No second dissolve.
- 0.625 It lands, close. A few engraved strokes and dust (no circle any more), **the stick breaks**. Half a second for the Marotte alone.
- 1.25 One eye opens. 1.5-2.2 all windows wake while the camera draws back. 2.25 every eye snaps to the right: the parade.
- 1.7-5.0 Trumpeters and the gilded colossus on its litter. All citizens wear the king's own fool's cap with bells. 2.5-3.1 a bearer stumbles, the colossus tips over his people, is caught, goes on.
- 3.9 The man in blue stops: he has passed a daisy. 4.125 turns round, against the stream. 4.25-5.0 goes down to it.
- 5.0 CUT close. 5.125 grips, 5.375 tugs, 5.625 free, 5.875-6.375 breathes it in with his eyes shut.
- 6.375 the city blinks, 6.5 stares; the march stops. 6.625 he looks up, afraid.
- 6.75 The ring lights up in the great eye behind him; the other eyes grow dim. 6.875 gold rays reach his shoes.
- **7.0-9.125 the gold climbs, 2.1 s, and the rays climb with it: the eye paints him.** He looks at his feet (7.0), crouches and heaves twice (7.25-8.0), gives up on himself and lifts the daisy away from the gold (8.0-8.5), looks at it. The gold waits at the heart (8.4-8.7) and under the chin (8.9-9.1); one last slow blink (8.875). 9.375 his eyes go last.
- 7.125-7.6 the people near him start back, turn and stare, arms up: he stands alone in a clear gap. From 8.875 they look at the ground.
- 9.25-9.875 one petal falls. 9.625 the march goes on round him.
- 10.0 CUT, the palace window from outside: the Fool waves to his people. 10.25 he looks down: the golden man with his living daisy, among people who all look the other way. **10.5-11.0 his smile drops**, hand on his heart. 11.0 he turns AWAY, and walks in; the camera follows through the arch (11.0-11.75).
- 11.75 leans to the mirror: there he still has a face. 12.0 hand to his own face; 12.125-12.375 the face in the glass goes out. 12.5-13.125 shock, held. 13.125 the hand sinks, 13.25 he looks again, 13.5 begins to smile, 13.625 gold ring eyes. 14.0 he turns to the raised Compass, and the ring lights up where the face was.
- 14.3-16.7 push into the ring; it blinks once (15.35-15.84). 16.7-17.0 gold ring, centre, radius 300, on black = first frame of s09.

## How people are made
bake_folk.py makes every pose of every person into one finished drawing (assets/cut/s08/bk) with a thin old edge. The man in blue has painted faces (down, shut, look, dread, last, lift). The king has sleeves of his own robe. Gold (`gold()`) keeps the brush strokes. Contact sheet: look_bk.py. bake_r2.py: roof, palace wall and arch, mirror, lids. bake_r3.py: banner without the gap that looked like a crescent, the near tower with cut stones and hatching, the pale line taken off the citizens' feet (run it again after `bake_folk.py crowd`).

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

Also: shared cast and Fool puppets, and s02's cut beam, easel, book, pot and hats (read only). Drawn by script: the eyes, rope, chequer floor, the fool's-cap roof, the stones of the arch.

## Decisions nobody could be asked about
- All lettering of the woodcut is painted out: no words in the film.
- The brimmed hat with a knob is gone from the crowd (it could be read as a Jewish hat). Everybody wears a two-horned fool's cap now.
- "Nobody turns" of the script is changed: the near ones do see it, start back, then look away. That is worse.
- The mirror is dark while the Fool stands at the window.
- The daisy is not gilded, so s18 can let him finish smelling it. **New end pose:** upright, daisy held out to the right at arm's length: bk/poet_hold.png, gold bk/poet_hold_g.png (copy with the daisy: out/handover/s08_poet_gold.png).

## Sound, exact times (everything from 2.25 s on is new)
0.00-0.60 falling air, bells of the Marotte · 0.625 thud, bell, stick snaps · 1.0 small rattle (it shakes its head) · 1.25 one wet click (first eye) · 1.5-2.2 a rush of small clicks · 2.25 one hard "tock" (all eyes) · from about 1.6 trumpets and drum coming nearer, 3 steps a second · 2.5 stumble: wood creaks, a gasp, the beat misses · 3.1 it catches again · 3.875 the feet of one man stop · 5.0 close: feet, breath · 5.375 stem stretches · 5.625 small pop · 6.0-6.4 breath in · 6.375 blink · 6.5 one hard "tock", and march, drum and trumpets **stop dead: silence** · 6.75 the ring's note, very low · 6.875 the rays: a thin high string · 7.0-9.125 rising shimmer (leaf), it waits 8.4-8.7 and 8.9-9.1 · 7.125-7.6 the crowd starts back: gasp, bells, feet · 7.375 and 7.875 two dull knocks (metal shoe) · 9.375 small clink (the eyes) · 9.375-9.62 **silence**; the petal has no sound · 9.625 march again · 10.0 cut outside the window: wind, the march far below · 10.5 the march thins out, one low held note (he sees) · 11.0 cloth, he turns away; soft steps to 11.7 · 11.75 the hall: no room tone · 12.125 the note begins · 12.5 bells shiver · 14.0 the ring: note full · 15.35-15.84 the note drops out for the blink · 16.7-17.0 the note alone, into s09

## Files
scene.py · bake_folk.py, bake_r2.py, bake_r3.py, look_bk.py · eyes_table.py, win_auto.json, win_small.json (where the eyes are) · crop.py, bake_city.py, bake_rest.py (scans to parts, round 1; window, frame, eye_shut, city, banner and dtower are replaced by bake_r2 and bake_r3)
