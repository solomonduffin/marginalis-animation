# s08 THE CITY OF EYES, version 2, repair round 2 (27.0 s, 648 frames, 24 December 14:50; the director's longest length)
**In one line:** nobody may look at anything but him; and in the mirror he wipes out who he was. First and last frame as before. The version of round 1 (32.1 s) is in out/versions/s08_c1r2/.

## What happens (these times replace everything below)
- **A, 0-6.125.** 0.00-0.6 the Marotte falls (frame 0 unchanged). 0.4-1.0 the whole city under its fool's cap, all eyes shut. 1.375 she lands, close, `shock` (hold); 2.25 `worry`, she looks at the city, not at us. 2.125 one eye opens (hold), 2.5-3.1 all the others. 3.0 the first trumpeter walks in at the right; 3.375 every eye turns from her to the procession; 3.375-4.275 the camera draws back; the Marotte now stands whole at the left. 4.625 the statue stops, **4.875 the bearers set the litter down on its four feet.** **5.0-5.125 everybody bows, the light stays on the man in blue.** 5.375 he turns round, 5.5 he bends to the daisy.
- **B, 6.125-11.5.** Cut to twice the size: THE SAME PLACE (same street, same neighbours, same palace, its great eye at the upper left, looking at the statue). 6.5 he takes the daisy, 6.875 it breaks off, 7.25 to his nose, 7.375-9.125 eyes shut (hold). 8.0-8.5 the camera draws back; he does not notice. **8.75 the great eye turns from the statue and finds him**, 9.0 the ring lights in it and the other eyes follow. 9.125 `look`, afraid. 9.5 the beam on his shoes. **9.625-9.75 all heads come up, frightened, and stay (hold to 10.5).** 9.75 he looks at his feet, the gold begins. 10.5 they turn their backs, 10.75 they creep away. 10.875 he holds the daisy away from the gold.
- **B2, 11.5-13.75, close, in the same pose.** 11.875 the gold waits under his collar. **12.125-12.75 he looks at the daisy (hold)**, 12.75-13.125 the gold goes over his face, 13.25 his eyes go last. The daisy stays white.
- **C, 13.75-16.5. ONE picture first: the king in his window, below him the golden man with the daisy, the palace, its great eye and the tuft of grass from before (hold).** 14.375-15.125 the camera goes up to the king. 15.0-15.4 one slow smile (hold). 16.125 he turns his head to the mirror in his room, still smiling.
- **D, 16.5-27.0, the mirror.** In the glass the king himself, crown and robe, smiling; 16.875-17.25 both lean in, one movement. 17.625-18.125 robe, crown and golden eyes go out of the glass: the Fool as he was, Marotte, own eyes, `sad`. **18.0-18.375 the king's smile dies, he draws back (hold): his answer to the reflection.** 19.5-19.875 the open palm on the glass, `worry` (hold). **20.375-20.625 the king bends his head and looks at the hand (hold); 21.25-21.5 his head goes up again: no.** 21.375-21.875 his fist sets the Compass in the middle of that face. **22.125-23.75 he draws the circle; his hand never leaves the Compass.** 23.75-23.875 the face goes out. **24.0-25.0 the palm sinks slowly down the glass and leaves its tracks, nothing else moves.** 25.125 the king: `mad` (hold), the Compass sinks. 26.125-26.875 into the ring; to 27.0 gold ring, centre (0,0), radius 300, on black.

## Sound, exact times
0.00-0.6 falling air, bells - 1.375 thud, bell - 2.125 one wet click (first eye) - 2.25 small rattle (she looks) - 2.5-3.1 small clicks, one after the other - from 2.9 trumpets and drum, two steps a second - 3.375 one hard "tock" (all eyes to the right) - 4.625 march and drum stop - 4.875 wood set down on stone, heavy - 5.0 a hundred bells and cloth: the bow - 5.25-8.75 silence, wind - 6.875 small pop of the stem, a little earth - 7.3-8.2 breath in - 8.75 one wet click, large (the great eye turns) - 9.0 the ring's note, very low; soft clicks of the other eyes - 9.5 the beam: a thin high string - 9.625 bells, short: all heads come up - 9.75-13.125 rising shimmer (leaf), it waits 11.875-12.75 - 10.5-11.5 bells and feet, they creep away - 13.25 small clink (the eyes); after it silence - 13.75 the empty street: wind - 14.375-15.125 the wind grows thinner, going up - 15.0 one low held note (the smile) - 16.125 cloth, he turns - 16.5 the room: no room tone - 16.875 cloth (both lean in) - 17.625-18.125 a breath off a glass (robe and crown go) - 18.0 the held note breaks off (his smile dies) - 19.875 a palm touches glass, very soft - 21.375 cloth, the arm - 21.875 a metal point set on glass: tick - 22.125-23.75 a point scratching slowly round on glass, thirteen small steps, the ring's note grows out of it - 23.75 the note full, a lamp blown out - 24.0-25.0 skin sliding down glass, alone - 25.125 bells shiver once (he grins) - 26.125-27.0 the note alone, into s09

## New in this round
- compass() in scene.py: the hinge leans out towards us over his fist; both legs foreshorten; hand, arm and drawing point go round together (13 poses).
- palm(): placed by its WRIST (299,26 in palm_c1.png), which sits in the cuff; the forearm comes up from the elbow of his own blue upper arm (S.elb), which is now seen.
- GREAT: the great eye of the palace, raw city pixels. It stands in A, B and C at the same place of the same palace.
- bake_c2.py: `city` (cityR.png, the ring city at the size of the scan, for the close pictures; `low.png` is no longer used), then `roof` (the red roof into it, once), `legs` (hold/legA_c2.png, the leg without its loose bow).
- bake_folk.py poet: the flower sleeve ends at the wrist (it went on past the hand), brown cloth instead of black behind the ruff.
- effigy(legs=): the litter has four feet.

## Decisions
- The king smiles from 15.4 to 18.0 without a change: at the golden man, then at himself. So his face has something to lose when the old Fool appears.
- His answer to the palm is a look at the hand and a raised head. No headshake: with this puppet it would be a jerk.
- The fist hides the lower left of the old Fool's cheek while he draws. Eyes and mouth stay free.

## Weak spots
- At 0.4-1.0 the city is still seen for little more than half a second.
- What the Marotte does here (1.4-3.4) is only: she is seen, and she is afraid. Nothing follows from it in this scene.
- That the reflection is his own PAST depends on the viewer knowing him from the scenes before.
- In 6.1-8.0 the great eye is cut by the upper edge; it is seen whole only when the camera has drawn back.

---
# Everything below is older: repair round 1 (32.1 s) and version 1. Times below no longer hold.

# s08 THE CITY OF EYES, version 2, repair round 1 (32.125 s, 771 frames, 24 December 13:00, after the first stranger)
**In one line:** nobody may look at anything but him; and in the mirror he wipes out who he was. First and last frame as before. Longer than the brief (22 to 23.5 s): all of the new time is in holds and in three missing links (the picking, the wall up to the window, his own reflection). If it must be shorter, cut in the holds named below as (hold).

## What happens (these times replace everything below)
- **A, 0-8.5.** 0.00-0.6 the Marotte falls (frame 0 unchanged). 0.6-0.9 the whole city under its fool's cap. 1.25 she lands, close, `shock` (hold); 2.125 she lifts her face, `worry`. 2.5 one large eye opens in front of her (hold); 3.0-4.0 all the others, slowly. 4.375 every eye turns to the right. 4.375-5.4 the camera draws back: the procession. The man in blue walks behind the statue. 6.125 the statue stops, he too. 6.25 all turn to it. **6.5-6.625 everybody bows; the light goes off them and stays on him: he alone is upright.** 7.1-7.75 the camera goes to him. 7.75 he turns his back on the statue, 8.0 he bends to the daisy.
- **B, 8.5-15.125.** Same place, nearer: the end of the litter, its pole and a dim piece of the golden hem still stand at the left. The daisy still grows. **8.875 he takes it, 9.375 it breaks off.** 9.875 to his nose, 10.0-11.125 eyes shut (hold). 11.0 the city blinks, 11.125 all eyes are on him. 11.375 `look`, afraid (hold). 11.875-12.5 the camera draws back; 12.3 the other eyes grow dim; the great eye still looks at the statue. **12.75 it turns and finds him.** 13.125 the ring lights in it (hold). 13.5 the beam stands on his shoes. 13.75 he looks at his feet, the gold begins. **14.0-15.1 the others turn their backs and creep away, bent** (at the cut two are still at the edges of the picture; in the close view nobody is left).
- **B2, 15.125-17.5, close.** His frightened face (hold), 15.875 the gold waits under his collar, 16.0 he looks at the daisy, 16.0-16.625 the gold goes over his face, 16.875 his eyes go last. The daisy stays white.
- **C, 17.5-21.625, one upright picture.** The golden man alone in the empty street under the wall. **18.125-19.5 the camera climbs from him, up the wall, over the sill with its red cloth, to the king in his window.** Mouth shut, golden eyes down (hold). 19.75-20.1 one slow smile (hold). **20.875 he turns his head to the other side: there stands the mirror, in his room.**
- **D, 21.625-32.125, the mirror.** The cut comes on his look, he stands as before. **In the glass is the king himself, crown and robe; 22.0-22.4 both lean in, one movement.** 22.75-23.25 robe, crown and golden eyes go out of the glass: the Fool as he was, Marotte, own eyes, `sad`. 23.375-24.875 both faces (hold). 24.875-25.25 his open palm on the glass, `worry`; the glass clouds round it. The king does not move until 26.125 (hold). 26.125-26.625 his arm comes out from under the robe and sets the Compass in the middle of that face (hold). **27.0 he opens his hand and the Compass walks round by itself, one stiff thing, a pose at a time, 27.125-29.0. 29.125 it comes back into his hand, he closes it, and the face goes out.** 29.375-30.1 the palm slides down and leaves its tracks. 30.0 the king: `mad`, the Compass sinks. 31.125-31.875 into the ring; to 32.125 gold ring, centre (0,0), radius 300, on black.

## Sound, exact times
0.00-0.6 falling air, bells - 1.25 thud, bell - 2.125 small rattle (she looks up) - 2.5 one wet click (first eye) - 3.0-4.0 small clicks, one after the other - 4.375 one hard "tock" (all eyes to the right) - from 4.3 trumpets and drum, two steps a second - 6.125 march and drum stop - 6.5 a hundred bells and cloth: the bow - 6.75-8.5 silence, wind - 9.375 small pop of the stem, a little earth - 9.9-10.8 breath in - 11.0 blink - 11.125 hard "tock" (all eyes on him) - 12.75 one wet click, large (the great eye turns) - 13.125 the ring's note, very low - 13.5 the beam: a thin high string - 13.75-16.625 rising shimmer (leaf), it waits 15.875-16.0 - 14.0-15.1 bells and feet, they creep away - 16.875 small clink (the eyes); after it silence - 17.5 the street: wind - 18.125-19.5 the wind grows thinner, going up - 19.75 one low held note (the smile) - 20.875 cloth, he turns - 21.625 the room: no room tone - 22.0 cloth (both lean in) - 22.75-23.25 a breath off a glass (robe and crown go) - 25.25 a palm touches glass, very soft - 26.125 cloth, the arm - 26.625 a metal point set on glass: tick - 27.125-29.0 a point scratching slowly round on glass, sixteen small steps, the ring's note grows out of it - 29.125 the hand closes, the note full, a lamp blown out - 29.375-30.1 skin sliding down glass - 30.0 bells shiver once (he grins) - 31.125-32.125 the note alone, into s09

## New in this round
bake_c1.py: `away` (vil_*_c0..7: eight steps of creeping away, bk/bk_c1.json), `frame` (mirror3.png, the frame in one piece), `hands` (hold/palm_c1, fist_c1, open_c1: grain and colour of his own cheek), `boots`, `handle` (hold/handle.png). Order after a fresh bake_v2: away, then boots, once each. In scene.py: WIN and WIR (king at the window, looking left and right), OK_ (his reflection as king, moves with KB), OB, PB, compass(), litterB(). The dark tower at the edge of the wide and of the close picture is gone (it was the hard vertical edge), also the ropes of the statue, the king's hand at the window, hall().

## Decisions
- The mirror first shows the king as he is, for 1.1 s. The brief says "not the king but the Fool as he was"; the stranger took the Fool for a prisoner or a conscience. A reflection that moves with him and then loses robe and crown can only be himself.
- He lets the Compass go while it turns. A hand that stays on it cannot follow a full circle on a flat picture without folding the legs; the open hand and the closing fist keep the deed his.
- His arm is the blue one with the gold cuff: the same blue as the man in the glass.

## Weak spots
- In the wide picture the bowing people are still a row and small.
- The people who creep away are bent and quick, but their frightened faces are too small to read beside the beam.
- In 12.2-15.1 a dim piece of the statue's golden hem stands beside the great eye at the upper left edge.
- The city behind the Marotte is enlarged about 1.5 times: thick, soft lines.
- At its top the handle of the Compass leaves the picture for a moment (27.5-27.9).
- The daisy has all petals until 17.5 and one less in the street (as in the handover picture for s17 and s18).

## Files of version 2, before this round
bake_v2.py: bows (`*_j`, `*_k`) and turned-away poses (`*_v`, `*_w`, light on their backs `*_r`) of all citizens, bk/bk_v2.json. bake_robe.py: hold/robe_open.png (the shared robe.png opened below its clasp, edged with its own ermine; the shared one is untouched). bake_window3.py: window3.png, because the camera is closer. The palm was `assets/cut/s03/p_palm8.png` (read only; palm_c1.png is made from it).

---
# Everything below is version 1 (17 s): history. How people are made, sources and licences still hold.

# s08 THE CITY OF EYES (17.0 s, last round, 24 December 04:36-05:10; hands and mirror 05:20-05:45)

## What happens
- 0.00-0.62 The Marotte falls on from the last frame of s07: frame 0 has the same angle (-126 deg) and place, the red-brown streaks go on at y=327-1760 t. The city comes up through them from 0.1 on and is clear at 0.34. No second dissolve.
- 0.625 It lands, close. A few engraved strokes and dust; she stands stuck in the heap. No broken piece flies away any more (director, 00:15: only one Marotte). Half a second for the Marotte alone.
- 1.25 One eye opens. 1.5-2.2 all windows wake while the camera draws back. 2.25 every eye snaps to the right: the parade.
- 1.7-5.0 Trumpeters and the gilded colossus on its litter. All citizens wear the king's own fool's cap with bells. 2.5-3.1 a bearer stumbles, the colossus tips over his people, is caught, goes on.
- 3.9 The man in blue stops: he has passed a daisy. 4.125 turns round, against the stream. 4.25-5.0 goes down to it.
- 5.0 CUT close. 5.125 grips, 5.25 tugs, 5.375 crouches and pulls with his eyes shut, 5.625 it comes out of the crack, 5.75 rises, 6.0-6.5 breathes it in with his eyes shut.
- 6.375 the city blinks, 6.5 stares; the march stops. 6.625 he looks up, afraid.
- 6.75 The ring lights up in the great eye behind him; the other eyes grow dim. 6.875 gold rays reach his shoes.
- **7.0-9.125 the gold climbs, 2.1 s. The rays come down IN FRONT of him and end on the edge of the gold.** He looks at his feet (7.0), crouches and heaves (7.25-7.5), **7.625 tries to step away: the heel lifts, the shoe does not come; 7.875 he falls back**, 8.0-8.5 lifts the daisy away from the gold. It waits at the heart (8.4-8.7) and under the chin (8.9-9.1); one last slow blink (8.875). 9.375 his eyes go last.
- 8.375-8.875 he goes on straining: head back, mouth open, the daisy as far away as his arm goes; 8.75 only his head can still move; then the last blink.
- **The witnesses, 6.6-9.6: five, all different, air between them** (table WT in scene.py, poses WIT in bake_folk.py), left to right: a man in green shades his eyes; a man in a red hood starts back, palms out (not me); a woman, hand to her cheek; a fair young man stares at his own hands (is it on me too?); a soldier marks time, at 7.875 sees it and stops dead, at 9.0 is a soldier again. From 8.875-9.0 the others are sad and look down. The gold light lies on the side that faces him and grows with the gold. The dark crowd behind them runs off (7.25-8.3).
- 9.25-10.0 one petal falls, larger, and the daisy keeps the gap (also in the window shot). 9.625 the march goes on round him.
- 10.0 CUT, the palace window from outside, closer than before: the Fool waves to his people. 10.25 he looks down: the golden man with his living daisy. **10.5-11.0 his smile drops**, 10.625 hand on his heart, 10.875 shuts his eyes and leans the other way. 11.0 one narrow pose (the paper turns on its edge), 11.125 he has turned AWAY and walks in; the camera follows through the arch (11.04-11.75). His reflection walks into the glass from its edge, 11.375-11.625.
- **11.75 CUT (new), close: his head on the left, the mirror on the right.** There he still has a face. 12.0 hand up, 12.125 on his cheek; 12.125-12.375 the face in the glass goes out. 12.5 shock, recoils; 12.875-13.125 feels his own cheek: is it there? **13.25 the ring lights up in the hole; 13.375 he looks; from 13.25 its gold creeps over him; 13.5 it is in his eyes; only then, 13.75, he smiles.** **The Compass: 13.875 the open hand sinks, his golden eyes go down; 14.0 the points come up from the bottom edge, 14.125 the hinge, 14.25 the fist, too high, 14.375 it settles, 14.5 the legs spring open, 14.625 as wide as the ring in the glass (132 px): he takes its measure.** Held to the end of the shot.
- 14.4-16.7 push into the ring; it blinks once (15.35-15.84). 16.7-17.0 gold ring, centre, radius 300, on black = first frame of s09.

## How people are made
bake_folk.py makes every pose of every person into one finished drawing (assets/cut/s08/bk) with a thin old edge. The man in blue has painted faces (down, shut, look, dread, last, lift). **The king is no longer a baked drawing: he is the shared Fool puppet, live, with his real forearms** (window, hall, mirror, reflection). arms() in scene.py puts a hand or fist where it should be (measured from his face); kingAt() places him by his face. The k_* and m_* pictures in bk/ are not used any more; the golden colossus is baked from the same puppet (colossus(), new arms). cuff() lays plain gold over the zigzag of his cuffs, because at small size it looks like the letters W A V (true for the shared rig in every scene). The hole in the glass opens from the middle of the face; no dark veil over a face. Gold (`gold()`) keeps the brush strokes. Contact sheet: look_bk.py. bake_r2.py: roof, palace wall and arch, mirror, lids. bake_r3.py: banner without the gap that looked like a crescent, the near tower with cut stones and hatching, the pale line taken off the citizens' feet (run it again after `bake_folk.py crowd`). bake_r5.py: feet of the red-hooded man. bake_r4.py: the daisy with a whole stem (flower2, flower_g cut at the ground, flower_h with one petal gone; the old flower.png is untouched because s18 uses it), tuft and crack, gilded rays, the hole in the mirror face. glow() in bake_folk.py makes the gold light (`*_r.png`). clean() and trim() take the old paper off crown, crest and tassels.

**bake_hold.py (05:20): his hands in the close shot are the card painter's own.** The fist that closes round the handle: King of Tethers; gathered sleeve and gold cuff: Knave of Tethers; gilt knob: King of Horns; open hand: the shared cut from s13. It also writes the Compass without the steps in its arc, golden eyes that look down, eyes, brows and mouths with the grain and the wavering line of the painted skin (hold/face), and the forearm he has in the window and the hall (hold/foreLo.png). kingAt() places them; the elbows are always below the picture, so nothing is pinned to his chest any more. Keys in CL: L, Lr (open hand), hold (Compass). bake_r2.py window(): the wall beside the arch is the woodcut at its own size (0.84, was 1.42); the old picture is out/versions/s08_r1_0520/window2.png. Run single parts as `bake_r2.py window`.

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
| cloisters_king_tethers, cloisters_knave_tethers, cloisters_king_horns | his fist, sleeves, cuffs, the knob of the Compass | CC0 |

Also: shared cast and Fool puppets, and s02's cut beam, easel, book, pot and hats (read only). Drawn by script: the eyes, rope, chequer floor, the fool's-cap roof, the stones of the arch.

## Decisions nobody could be asked about
- All lettering of the woodcut is painted out: no words in the film.
- The brimmed hat with a knob is gone from the crowd (it could be read as a Jewish hat). Most wear a two-horned fool's cap, fitted to each skull and worn like the heads; helmets and hoods wear none.
- "Nobody turns" of the script is changed: the near ones do see it, start back, then look away. That is worse.
- The old man with turban and open book is out of this scene (he could be read as a scholar with scripture, mocked).
- The Compass hangs in the hall (upright with wide legs it looked like a capital A). From 14.0 he holds it up by a short gold handle, points up, like a sceptre. The handle exists only in this shot.
- Five bearers in front instead of eight, five different men with air between them; calm dark air behind the head of the colossus.
- From 3.0 s about half of the windows close again, so that the man in blue can be found.
- The mirror is dark while the Fool stands at the window.
- The daisy is not gilded, so s18 can let him finish smelling it. **New end pose:** upright, daisy held out to the right at arm's length: bk/poet_hold.png, gold bk/poet_hold_g.png (copy with the daisy: out/handover/s08_poet_gold.png).

## Sound, exact times (everything from 2.25 s on is new)
0.00-0.60 falling air, bells of the Marotte · 0.625 thud, bell (no snap any more) · 1.0 small rattle (it shakes its head) · 1.25 one wet click (first eye) · 1.5-2.2 a rush of small clicks · 2.25 one hard "tock" (all eyes) · from about 1.6 trumpets and drum coming nearer, 3 steps a second · 2.5 stumble: wood creaks, a gasp, the beat misses · 3.1 it catches again · 3.875 the feet of one man stop · 5.0 close: feet, breath · 5.25-5.6 stem stretches, a grunt · 5.625 small pop, a little earth · 6.0-6.4 breath in · 6.375 blink · 6.5 one hard "tock", and march, drum and trumpets **stop dead: silence** · 6.75 the ring's note, very low · 6.875 the rays: a thin high string · 7.0-9.125 rising shimmer (leaf), it waits 8.4-8.7 and 8.9-9.1 · 7.125-7.6 the crowd starts back: gasp, bells, feet · 7.375 a dull knock, 7.625 metal scrapes (the heel), 7.875 one heavy knock (it falls back) · 6.5-7.875 one soldier's boots go on, alone, a step every half second; **they stop dead 7.875-9.0 (new: he sees it)**; 9.0-9.6 they go on · 9.375 small clink (the eyes) · 9.375-9.62 **silence**; the petal has no sound · 9.625 march again · 10.0 cut outside the window: wind, the march far below · 10.5 the march thins out, one low held note (he sees) · 11.0 cloth, he turns away; soft steps to 11.7 · 11.75 the hall: no room tone · 12.125 the note begins · 12.5 bells shiver · 13.25 the ring: note full · 13.75 he smiles, bells very soft · 15.35-15.84 the note drops out for the blink · 16.7-17.0 the note alone, into s09

## Files
scene.py · bake_folk.py, bake_r2.py, bake_r3.py, look_bk.py · eyes_table.py, win_auto.json, win_small.json (where the eyes are) · crop.py, bake_city.py, bake_rest.py (scans to parts, round 1; window, frame, eye_shut, city, banner and dtower are replaced by bake_r2 and bake_r3)

## Known weak spots (last round)
- The man in green touches the tower's edge at 7.4-8.8 (the camera moves in less than before, so all five stay in the picture). At 6.9-7.3 the rays pass over the hands of the man in the red hood.
- His right foot slides about 30 px in the failed step (7.625).
- The king walks in with a rocking robe, not with steps (1 s, his feet leave the frame at the bottom).
- In the window (10.0-11.0) the fist that holds the Compass is still the small shared one.
- His nose and beard are the shared face of the whole film; a critic warned that nose, beard and gold together can recall an old hostile caricature. That can only be changed for all scenes at once.
- The gold man is still a recoloured drawing. The wide shot (2-5 s) is the old staging; eyes repeat.
- City lines are still thicker and softer than the figures in the close shots.

One new picture cut at 11.75, on the old sound cue "the hall: no room tone". New for the sound: the soldier's boots pause 7.875-9.0; 14.5 one small metal click (the Compass opens).

MOVED: 14.125 -> 14.25, the Compass is up (new: 14.5 it springs open)

**Last touch, 24 December 09:35 (the king at the window).** He stands 36 units further right from 10.0 to 11.0 (about 45 px on the screen, Compass and shadow with him; the fist with the Compass a little closer to the body), so his raised arm no longer ends in a straight cut at the left door post. The turn on the paper's edge lasts ONE frame (11.0), was three; at 11.04 he already stands turned away. His first three steps (11.04-11.33) lie further right (XK in scene.py), so fist and Compass, which the post cut off before at 11.125, stay whole. From 11.375 on he is where he was, except for the last few units of the walk. With this final the scene also picks up the shared robe.png of 06:28: red shoes and blue stocking (11.25-11.75) instead of dark shoes and purple, as in s10 (docs/STATE.md, point 5). Compared frame by frame with the old final: 0.0-9.67 and 11.75-17.0 are identical, first and last frame too. The state before: out/versions/s08_touch.

MOVED: 11.125 -> 11.04, he has turned away (the turn still begins at 11.0, so the sound of the cloth at 11.0 stays)

# Temporary sound, round 1 (24 December, for the 27.0 s version)
audio/cues/s08.json, 44 lines, about 27 events. The table before: out/versions/cues_before/s08.json. Measured, not heard by a person.
**What plays.** Place: night wind, thinner at his window, almost nothing in his room, gone at 22. Music only as the procession (drum, feet, two horns, two beats a second, 2.625 to its stop at 4.625) and as ONE low note, the ring's: in the great eye 9.0 to 13.25, at his smile 15.0 to 18.1, and the closed ring from 23.75 into s09. Hits: landing 1.375, first eye 2.125, the others 2.5, all turn 3.375, litter down 4.875, bow 5.0, daisy 6.875, great eye 8.75, beam 9.5, leaf 9.8 to 13.2 (waits 11.9 to 12.7), his eyes 13.25, bell in the glass 17.875, palm 19.875, point 21.875, circle 22.125 to 23.75, the face goes out 23.75 (the loudest moment), palm slides 24.0, he grins 25.25.
**For a composer.** Silences that are meant: 13.36 to 13.75 (the statue) and nearly 18.4 to 21.8 (he and his old self; only the palm). A lark sings while the poet smells the daisy and stops dead when the eye finds him. The point on the glass is the same sound as the point on the line in s07; the circle is `syn:circle`. In the picture the turn to the mirror is at 16.0 (not 16.125) and the grin at 25.25 (not 25.125).
