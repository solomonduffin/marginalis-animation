# s14 THE BUILDERS OF THE IMPOSSIBLE, VERSION 2 (24 December, after the first critique): 25.5 s
**Only this part holds. Everything below the line "OLDER" is history.** The version Solomon saw is in out/versions/critique1_before/.
The tower falls, a giant holds out a hand to save him, he is afraid of the hand; and then it is too late.
His faces: `shock` 0-10.0 | `worry` 10.0-20.25 (eyes down 12.5-13.5) | `shock` 20.25-22.5. `tools/acting.py s14`: PASS.

| s | what is on screen |
|---|---|
| 0-5.5 | Wide, as before: out of the sun, the builders, roads up and down, the town set on nothing; slow push to his tower. New: the tower has two great bites out of its shaft and stands on a thin waist of stone (`broken.py`). He is tiny on it, on his knees, both arms round the Compass. 4.6-5.5 the giant's eyes open and find him. |
| 5.5-7.875 | Near. 6.0 the tower drops a jerk, the wall behind right breaks off and falls (6.0-6.75). 6.875 second jerk, the turret in front of it breaks off. He clings: `shock`. |
| 7.875-11.5 | THE SECOND HAND. 8.1-9.6 the palm comes in from the right, palm up, and stops level with his floor, where the wall is gone. The giant's face above it smiles a little. The palm stands still from 9.6 to 15.6. 10.0 he turns to it, `worry`; his left hand comes off the Compass, open. |
| 11.5-16.875 | Near, he and the fingertips. He looks at the palm. 12.5 he looks down at the Compass. 13.5-14.1 he backs away on his knees and puts both arms round it. 14.5, 15.0, 15.5 three slow turns of the head: no. 15.6-16.5 the palm comes a little nearer. 16.1 he turns his shoulder to it, looks back over it, holds. |
| 16.875-19.75 | Wide again. 17.0-17.9 the giant's eyes sink half shut, its smile goes. 17.45-18.8 the hand closes. 18.3-19.3 it goes out to the right; the face begins to go too. He does not move. |
| 19.75-22.5 | He is alone, before the sun. 20.25 the tower cracks: `shock`. 20.5-20.75 he throws out his open hand to the right, holds it 0.6 s. 21.375 the tower goes down, stones fall, he sinks with it into the clouds, the open hand is the last we see (until 22.45). |
| 22.5-25.5 | Wide: dust round the stump, the giant has turned away. The colours go out (22.6-24.6), the pale ball rises (from 23.1). Last frame as before. |

## Sound events (seconds of the scene; they replace every older list)
0.0 cut on the sun, wind, low note, birds until 4 | 4.1 the town is set on nothing (deep soft thud) | 4.6 the giant's stone eyelids open |
5.5 cut near: high wind | **6.0 first jerk** (crack, groan, bells), wall breaks off, gone 6.75 | **6.875 second jerk**, louder, turret breaks off, gone 7.4 |
8.1-9.6 the great hand comes (stone sliding, slowing down) | **9.6 it stands still: near silence**, a warm low hum until 17.0 | 10.0 he turns (soft bells) |
12.5 he looks down (one thin gold ping) | 13.5-14.1 he shuffles back (cloth, bells) | 14.5, 15.0, 15.5 head shake (bells, three times) | 15.6-16.5 the hand comes nearer (stone) | 16.1 he turns away (cloth, bells) |
17.0-17.9 eyelids sink (stone) | 17.45-18.8 the hand closes (many small stone joints) | 18.3-19.3 it goes | 19.3-20.25 SILENCE, wind |
**20.25 the tower cracks** | 20.5 his arm (bells) | 20.75-21.375 creaking, breath held | **21.375 it falls**: long rumble, stones, bells going down until 22.45 |
22.5 dust, last small stones until 23.2 | 22.6-24.6 all colour drains into one high cold tone | 23.1 the pale ball rises, goes on through the cut

## Files
`palm.py` (all shots from 5.5 to 22.5: cuts, tower, stones, giant, hand, the Fool's beats), `fool14.py` (the Fool on his knees; the Compass lies between his body and his forearms, so that his arms go round it), `broken.py` (cuts the broken tower, the two pieces of wall and the stump out of `tower_dial.png`), `clock.py` (only the two wide views), `close.py` (now only the model of the hand), `scene.py`, `paper.py`, `gods.py`, `ink3d.py` as before. `cpu.py` stages any moment without the GPU.
Gone: ring, nail, measuring, straightening, the finger, the hopping Marotte, the fleeing people and the flying hat. The crowd only looks up.
No new scans: everything is cut from art that was already in the scene.

## Still weak
- In the near shot (11.5-16.9) only the ends of the giant's fingers are in the frame; it needs the shot before to be read as a hand.
- When the hand closes and goes (17.9-18.9) it moves fast for its size and is blurred by the shutter.
- The opening pull-back (0.5-2.0) is as fast as before.

## For the neighbours
First and last frame as before (sun, centre (0,0), radius 300; pale ball, centre (0,+0.6), radius 300, rising 14 px a second). The Fool leaves the scene with the Compass and the crown.

---
# OLDER
# s14 THE BUILDERS OF THE IMPOSSIBLE (18.0 s)

## ROUND 1 OF THE GAUNTLET (24 December, 06:00). This holds where the older text below differs. The version before is in out/versions/s14_r1.
- **The nail** is horn now (`HORN`), engraved with fine lines, with a pale moon; the finger is a third larger (`HBIG`), its dark side is hatched.
- **He measures** (10.0-10.5): the Compass, open as wide as it goes, covers a third of the nail. It snaps shut. **He draws** (10.75-11.5): the point is planted (`PLANT`), the other leg walks round in six poses, and a strip of gold leaf on red bole comes out exactly under it (`ringmodel`, `swing`): a coin on that nail. No light, no blur: the ring is part of the giant's model, so it moves, blurs and hides with the finger. It is at the tip that touches the tower.
- His fist is put on the Compass by bending the arm (`fit`); his feet stay where they are. Between the snap and the crouch: he ducks (11.62) and is in the air (11.75).
- The floor of the tower is crooked in the close shot too (`ROT`), and has no numerals: `dial.py` makes `assets/cut/s14/tower_dial.png` (suns, stars, dots), the tuft of grass and the hole at the tower's foot.
- Walls with Egyptian signs or rows of letters wear leaves and dancers (`atlas.atlas`; the shapes of the models are the same).
- **2.5-5.0: the tower creaks, sinks over, he slides, holds on to the wall, climbs back and waves.** This is what the finger puts right later. Behind him one pale cloud.
- People near the tower throw up their hands when it stands straight. Fewer copies of the same person.
- Still weak: his costume changes sides when he turns (9.75 and 11.75); the ending 16-18 s is unchanged (contract with scene 15); the hopping Marotte (14.6-15.8) falls together with the giant leaving; people cheer, but small.
- The picture at the cut (12.5) was wrong for a frame because of a rounding error in `clock.old`: repaired.

Files: `scene.py` (camera, staging, the two acting gods, eclipse, moon), `gods.py` (builds and poses the gods, blocks, roads, hanging towers, the sphere with the stair), `ink3d.py` (draws them as an inked plate), `sky.glsl`, `paper.py` (vellum strip, crowd, Fool and tower, birds), `close.py` (the shot on the tower top: the offered palm, its own hand model, the Fool's poses), `clock.py` (`tau(t)`: the wide shots are keyed in an older timing, this turns film seconds into it), `geo.py` (prints where fist, Compass points, open hand and fingertip are, without drawing), `atlas.py` and `clouds.py` (cut the ornament and the clouds from the scans, run them only to rebuild `assets/cut/s14`), `cpu.py` (staging sheet without the GPU: `python scenes/s14/cpu.py out.jpg 0,5,12.6 3`). `god.glsl` and `look.py` are the director's first look and are not used.

## Sources on screen (names as in research/sources, all public domain or CC0)
- Walls, panels, friezes, medallions of the gods: `pir_a`, `pir_bearers`, `pir_steps`, `pir_threes`, `pir_griffins`, `pir_trophies`, `pir_key`, `pir_mummy`, `pir_caffe` (Piranesi, Diverse maniere, 1769); `ald_tendrils`, `ald_emperor`, `ald_fish`, `ald_centaur`, `ald_sphinx`, `aldegrever_bat` (Aldegrever); `durer_knot1`, `durer_knot2`, `durer_knot5` (the discs on the chests).
- Clouds: `durer_rev3`, `durer_rev6`, `durer_horsemen_cma` (Durer, Apocalypse).
- The Fool's tower: the round printed tower of scene 09, `assets/cut/s09/tower.png` (sources: see scene 09). The old one, `babel_weltchronik_tall`, is no longer on screen.
- Vellum strip `assets/cut/page/vellum.png`; turf, birds and bare earth from `assets/plates/s02`; crowd `assets/cut/cast`; Fool with Compass and crown `assets/cut/fool/motley`; the Marotte `assets/cut/fool/marotte_short`.
- Two pretended captions and a date were painted out of the ornament: no words in this film.

## Decisions
- The gods are solid models (blocks, ledges, spires) drawn with flat inks, contours and engraved hatching that lives on the walls, so nothing crawls when they move.
- Four designs: the Lifter (tower crown, pale stone), the Looker (fan of obelisks), a seated one with four arms and a wheel halo in front of the sun, a horned one in the haze.
- **The second open hand** (8.625-14.5), a cut to the tower top: he stands before the sun, 44 percent of the frame high. The giant opens its palm and waits; its fingerprints are knots by Durer. He gives his empty hand, almost; remembers the Compass; turns. The giant sees it, turns its hand over and patiently holds out ONE finger: a round fingertip with a long gold nail and a pale moon at its root (`plate`, `nailform` in `close.py`), as large as he is. He sets the Compass on the nail (12.0): opened as far as it goes it covers a third of it and scratches a small arc: so far, no further. It snaps shut (12.5). He tries again with all his strength (12.875-13.6): a second arc, still less than half of the nail. It snaps shut, he falls back and crouches behind it. The giant shuts its eyes, sighs, takes the hand away, with the two scratches on the nail.
- `close.HBIG` is the size of the one finger, `close.TRY` holds the openings and where his fist sits on the leg, `close.fit` turns his arm until the fist is on the leg, `close.scratch` makes the arcs (measured from the Compass itself at the first picture). The Compass that opens is `assets/cut/s14/divider`; its legs are drawn a third broader and darker, so that it reads from afar. His fist is painted again over the leg: it closes round it.
- The pointing finger of the wide shots wears the same nail (`close.widenail`, laid over the Looker's finger, bone 20; `gods.py` is untouched), and after the cut it still has the two scratches.
- **His arms** are the shared ones everywhere (real forearms, closed hand, the shared open hand). The scene has no private arm; the fist is found with `parts['handR']['at']`.
- **The print** (after three strangers saw the film): paper grain as in the painted scenes, colours a little faded, contours thinner and dark brown, a rim of cut paper and a dropped shadow round clouds, heads and buildings (`cut`, `ink` in `ink3d.py`; `FADE`, `BROWN` in `scene.py`). All of it fades out with the colours before the last picture, so the join to scene 15 is as it was.
- **The slow push** (`push_in`, `near` in `clock.py`): the view has drawn back by 2.6; from 2.3 to the cut the lens goes to his tower in one even speed. The tower doubles, comes nearer to the middle and stands before one calm red cloud, which comes into the picture together with it; the gods grow slowly. The town and the left arm of the Looker are at rest before the giant wakes (6.5), so nothing else leads the eye away.
- His tower stands crooked (6.5 degrees) from the first moment. After the cut the finger travels in from the right, touches it, sets it straight with one long push, the giant puts its head on one side to see whether it hangs straight, and gives it one small tap.
- The Fool's tower is 1.55 times as high as before in the wide views and stands before one calm cloud that is always there.
- After the cut the giant straightens his tower and turns its head away from him: he has no answer to that.
- All great roads run to the sun, each with its own up and down.
- Pilgrims with lanterns walk on all three roads: upright on the lower one, sideways on the left one, head down on the upper one. They glide, they are not paper.
- The giants get a half-open shutter (a frame is blended from up to 10 moments when they move fast, from 1 when they rest), so the dense line-work does not flicker. The paper people never blur.
- The hands of the Looker are solved so that the real fingertip touches the real tower (`chk.py` prints the distance).
- In the joke the background loses its inks (haze closes in), so that the face, the finger and the tower are alone.
- The far gods look at the little tower too.
- The world drains to blue and dissolves behind the pale sphere; the last frame holds the sphere and an empty blue sky only. Scene 15 opens on a copy of this sky (`SKY14` in its `scene.py`) and dissolves it itself, so do not change the last sky here (`calm` in `sky.glsl` stays 0).

## Sound cues (seconds in the scene; NEW TIMES, 04:45. The first 8.6 seconds are a little earlier than before, 12.0-14.0 is new)
- 0.00 cut on the sun, and everything already moves: the view draws back 0.0-2.6: one endless low note, wind from below. 0.0-4.2 a few paper birds cross the sun (tiny wing beats).
- 0.0-2.2 the sphere with the stair is lowered into place (creak of a huge hinge), the hand lets go and sinks into the clouds 0.8-2.9.
- 0.4-4.1 the Lifter raises a town: grinding stone, loudest at 1.8. Tiny bells of the town.
- 5.8 (5.4-6.2) the town is set on nothing: a deep, soft thud where there is no floor.
- Towers growing down from the sky, each course a dull stone knock: 0.7, 2.0, 4.3, 6.6, 8.0 (left) and 0.8, 2.2, 4.7, 6.8, 8.2 (right).
- 2.3-8.6 the slow push towards his tower: one soft line rising out of the low note, no accent.
- 6.3-6.6 the Looker's eyes slide to the little tower. 6.5-6.8 stone eyelids open.
- 6.7-8.5 it leans down: the lowest sound of the film, swelling. 6.9-7.6 birds leave the shoulder towns. 7.1-8.0 the crowd cries out and ducks. 7.35 a hat blows off, lands 8.5.
- 8.4-8.6 the look, near silence.
- **8.625 CUT to the tower top.** High wind, close; one cap bell. 8.6-10.1 the giant hand comes up and turns its palm: stone on stone, many small joints, slowing down. 10.1 it stops. Near silence, a warm low hum.
- 9.55-9.95 the giant blinks (two soft stone clicks). 10.25-11.0 its fingers beckon once: five small stone knocks, gentle.
- 10.5 and 10.75 his two steps (soft leather, bells). 11.0-11.35 his open hand stops a finger's width away: silence, hold the breath.
- 11.375 his eyes go to the Compass: one thin gold ping. 11.36-11.98 the giant turns its hand over and holds out one finger: heavy stone, coming nearer. 11.75 he turns (bells, cloth).
- **12.0 the Compass is set on the gold nail**: tick, metal on metal. 12.125 and 12.25 it opens wider, two small ratchet clicks, and a tiny scratch on the nail at 12.25: not wide enough.
- **12.5 it snaps shut**: a dry clack. 12.52-12.84 the giant half shuts its eyes. 12.625 he looks at the Compass: silence.
- **12.875 he tries again** with all his strength: 13.0 and 13.125 a long creak of brass, a second tiny scratch at 13.125, 13.125-13.6 it trembles.
- **13.625 it snaps shut again**: a louder clack, and a small gasp. 13.75 stumbles back, 13.875 drops into a crouch: all bells, then they tremble until 14.5.
- 13.7-14.05 the giant breathes in, 14.05-14.5 it sighs: a very low, long breath; the clouds and his tassels move with it from 14.1.
- 13.86-14.0 the giant shuts its eyes, 14.24-14.45 opens them half. 13.95-15.2 (cut at 14.5) the hand sinks away: stone joints.
- **14.5 CUT back to the wide view.** 14.5-15.05 the finger travels in from the right to the tower: stone sliding, slowing down.
- **15.08 it touches the tower: a small tock. 15.08-15.68 the push**: a dry scrape of the paper tower. 15.0-15.6 the Fool's bells, frantic. 14.95-15.15 the giant's eyes open wide.
- 15.7-16.1 the giant puts its head on one side and looks: silence.
- **16.12 one small tap**: tock. His bells once. 16.6-17.0 the finger leaves quickly and sinks out of sight.
- 16.4-16.8 a satisfied blink. 16.4-17.8 the head turns away from him (one slow stone hinge).
- 16.5-18.7 it rises again, wind. 16.6-17.6 murmur of the crowd.
- 16.625-17.75 the Marotte hops from right to left along the green strip, towards his tower: small bell and a tap of wood on the ground at 16.625, 17.125, 17.625.
- 18.3-21.0 the pale sphere rises from below the picture, 17.2-20.3 all colour turns blue: everything fades to one high, cold tone. It does not stop: at 21.0 it still rises, very slowly, through the cut.

## For the neighbours
- First picture (scene 13 ends into it): sun, centre (0,0), radius 300, as before. `out/handover/s14_first.png`.
- Last picture: pale sphere, centre (0, +0.6), radius 300, moving up 14 px a second, so it is exactly in the centre on the first frame of scene 15. `out/handover/s14_last.png`.

## Weak spots
- 11.5-11.9: the hand turns over and comes nearer in half a second. It is fast for stone; the shutter blurs it.
- 6.7-8.5 and 16.5-18.7: the giant moves fast for something so heavy.
- The faces of the crowd are only about 15 pixels high in the wide view. The Marotte is about 200 pixels high there, but she has only 1.1 seconds beside a face that fills the sky.
- In the close shot the Fool is drawn in soft paint and the giant in hard ink. It is meant (paper against another world), but the lines have different weights.
- The floor of the shared tower carries small old numerals (a calendar wheel). They are no words, but in the close shot single figures can be made out.

## THE SCENE IS 18 s LONG (the director, 24 December, 05:36)
The code keeps its old seconds; `clock.old()` turns film seconds into them (`draw` is the wrapper, `draw_old` the scene). Gone: 2 s between 2.4 and 4.6, 1 s between 15.0 and 17.6. The scratches on the nail gave way to a RING OF LIGHT (`close.ring`), which stays on the finger until it leaves. The 21 s version is in out/versions/s14_21s.

All events in the seconds of the film (for the sound; they replace every older list):
MOVED: -> 4.08, the town is set on nothing
MOVED: -> 4.36, the giant's eyes slide to the tower
MOVED: -> 4.70, it leans down (until 6.50)
MOVED: -> 4.90, birds
MOVED: -> 5.10, the crowd
MOVED: -> 5.35, the hat
MOVED: -> 6.63, CUT to the tower top, the open hand
MOVED: -> 7.35, the tower shakes a little
MOVED: -> 9.38, his eyes go to the Compass
MOVED: -> 9.75, he turns
MOVED: -> 10.00, the Compass is set on the nail, the first arc of light is drawn
MOVED: -> 10.50, it snaps shut, the arc dims
MOVED: -> 10.88, second try: the light runs on
MOVED: -> 11.50, THE RING CLOSES: a flash, one clear high tone that stays
MOVED: -> 11.62, the Compass snaps shut
MOVED: -> 11.75, he stumbles back; the ring rises a little and floats, humming
MOVED: -> 11.86, the giant shuts its eyes
MOVED: -> 12.05, it sighs
MOVED: -> 12.50, CUT to the wide shot
MOVED: -> 13.08, the finger touches the tower and pushes until 13.68
MOVED: -> 14.12, one small tap
MOVED: -> 14.40, the satisfied blink
MOVED: -> 14.60, the finger leaves, with the ring
MOVED: -> 15.19, all colour begins to drain (until 17.36)
MOVED: -> 15.98, the pale sphere rises
NEW in round 1 (same clock, seconds of the film):
2.55: the tower gives way a little: a creak, his bells
3.25: it sinks over: a long creak, stone grinding; he slides (cloth, bells) until 3.55
3.55: he holds on to the wall: a small bump, silence; 4.5 he climbs back and waves (bells)
MOVED: 10.00 -> 10.00, the Compass is set on the nail to MEASURE (tick); opens 10.12, 10.25 (two ratchet clicks), trembles until 10.50. No arc of light any more
MOVED: 10.88 -> 10.75, the point is planted (tock)
MOVED: 10.88 -> 10.88, the gold line begins, six strokes: 10.88, 11.00, 11.12, 11.25, 11.38, 11.50 (scratch of metal on horn, rising)
MOVED: 11.50 -> 11.50, the ring closes. It is gold leaf, not light: a clear small ping, no hum afterwards
MOVED: 13.20 -> 13.20, the people cheer (until 14.6)

## THE TOWER FALLS, THE FINGER RIGHTS IT (24 December, 10:10; the version before is in out/versions/s14_heart)
Cause and effect in the order: the tower gives way in jerks, he slides and hangs over the wall; the finger touches it and rights it with ONE shove; he is thrown up and sits; only then the giant looks at the little ring on its nail, blinks once and smiles a little. No second tap any more, no shift of the tower: it turns on its foot, which stands in the grass (`tuft`, wider). `paper.push` (wide shots), `close.TILT` (close shot; `ROT` is set for every pose, `TIPY` went down with the floor so that the measuring and the ring fit as before), `scene.smile` (two small stones at each corner of the mouth), `stones.py` (cuts three stones out of the wall of the tower itself: `assets/cut/s14/stone0..2.png`). In the wide shots he has a dark ink edge. First and last picture are pixel for pixel the same as before (rendered stills compared).
Still weak: his fist sits up to 25 px beside the leg of the Compass while he draws (11.1-11.5), as before.

All in seconds of the film; they replace what the lists above say about the tower, the tap and the blink:
MOVED: 2.55 -> 2.50, the tower gives way only a LITTLE and holds (one creak, his bells); 3.0-5.4 he stands and is proud
MOVED: 3.25 -> 5.50, FIRST JERK of the tower (stone cracks, a deep creak, bells), until 5.62
MOVED: 3.55 -> 6.05, SECOND JERK, louder, until 6.20; he slides from 6.00 (cloth, bells) through the cut at 6.63; two small stones break off at 6.12 and 6.25
NEW: 6.88, THIRD JERK in the close shot, he hits the wall (thud), stones break off at 6.88, 7.00 and 7.25 and fall; 7.00-7.38 he looks down: hold the breath
NEW: 7.50-7.90, the tower rocks back with a groan while he climbs up the slope backwards
MOVED: 7.35 -> 7.35, "the tower shakes a little": still there, now part of the third jerk
NEW: 12.70-12.86, the tower gives way AGAIN (creak, crack, bells), he slides; two stones fall 12.75-13.15
MOVED: 13.08 -> 13.08, the finger touches the tower: a small tock, then a short silence
MOVED: 13.08-13.68 -> 13.24-13.50, THE SHOVE: one move, stone on stone; at 13.50 the tower stands (a solid thump), rocks out until 13.90
NEW: 13.50-13.75 he is in the air, 13.75 lands, 13.88 sits (thump, bells)
MOVED: 13.20 -> 13.35, the people cheer (until 14.6)
MOVED: 13.60 -> 13.60-13.98, the finger lifts and draws back: the ring is before the giant's face
MOVED: 14.12 -> none, the small second tap is gone
MOVED: 14.40 -> 14.10, the giant's ONE BLINK, at the ring (two soft stone clicks); 14.14-14.36 the corners of its mouth go up, the head tilts (a tiny warm sound)
MOVED: 14.60 -> 14.60, the finger leaves, with the ring (unchanged). Everything after that is unchanged
