# s14 THE BUILDERS OF THE IMPOSSIBLE (21.0 s)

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
- **The second open hand** (8.625-14.5), a cut to the tower top: he stands before the sun, 43 percent of the frame high. The giant opens its palm and waits; its fingerprints are knots by Durer. He gives his empty hand, almost; remembers the Compass; turns, and the Compass goes where the hand was going. He sets it against the finger: it does not open wide enough. He tries again with all his strength: it is still too small, and snaps shut. He falls back and crouches behind it. The giant looks, sighs, takes the hand away. The Compass that opens is `assets/cut/s14/divider` (a copy of the parts made for scene 13); `close.TRY` holds the openings, `close.fit` turns his arm until the fist is on the leg.
- **The print** (after three strangers saw the film): paper grain as in the painted scenes, colours a little faded, contours thinner and dark brown, a rim of cut paper and a dropped shadow round clouds, heads and buildings (`cut`, `ink` in `ink3d.py`; `FADE`, `BROWN` in `scene.py`). All of it fades out with the colours before the last picture, so the join to scene 15 is as it was.
- **The slow push** (`creep` in `clock.py`): from 2.7, while the view still draws back, to the cut it never stops; his tower keeps its place in the picture and only grows (a fifth larger by 6.1), then the push flows into the giant's lean.
- The Fool's tower is 1.55 times as high as before in the wide views and stands before one calm cloud that is always there.
- The hand in the close shot is smaller against the Fool than the finger in the wide shots (about 1 to 4 instead of 4 to 5). A true one would not fit the picture.
- After the cut the giant straightens his tower and turns its head away from him: he has no answer to that.
- All great roads run to the sun, each with its own up and down.
- Pilgrims with lanterns walk on all three roads: upright on the lower one, sideways on the left one, head down on the upper one. They glide, they are not paper.
- The giants get a half-open shutter (a frame is blended from up to 10 moments when they move fast, from 1 when they rest), so the dense line-work does not flicker. The paper people never blur.
- The hands of the Looker are solved so that the real fingertip touches the real tower (`chk.py` prints the distance).
- In the joke the background loses its inks (haze closes in), so that the face, the finger and the tower are alone.
- The far gods look at the little tower too.
- The world drains to blue and dissolves behind the pale sphere; the last frame holds the sphere and an empty blue sky only. Scene 15 opens on a copy of this sky (`SKY14` in its `scene.py`) and dissolves it itself, so do not change the last sky here (`calm` in `sky.glsl` stays 0).

## Sound cues (seconds in the scene; NEW TIMES, 00:26)
- 0.00 cut on the sun, and everything already moves: the view draws back 0.0-3.6: one endless low note, wind from below. 0.0-4.2 a few paper birds cross the sun (tiny wing beats).
- 0.0-3.0 the sphere with the stair is lowered into place (creak of a huge hinge), the hand lets go and sinks into the clouds 3.2-5.6 (fastest at 4.5).
- 0.5-4.4 the Lifter raises a town: grinding stone, loudest at 2.5. Tiny bells of the town.
- 5.35 (5.1-5.6) the town is set on nothing: a deep, soft thud where there is no floor.
- Towers growing down from the sky, each course a dull stone knock: 0.9, 2.8, 4.5, 6.0, 7.6 (left) and 1.1, 3.0, 4.7, 6.2, 7.8 (right).
- 2.7-8.6 a slow push towards his tower: one soft line rising out of the low note, no accent.
- 5.7-6.0 the Looker's eyes slide to the little tower. 5.9-6.15 stone eyelids open.
- 6.1-8.0 it leans down: the lowest sound of the film, swelling. 6.3-7.1 birds leave the shoulder towns. 6.5-7.5 the crowd cries out and ducks. 6.75 a hat blows off, lands 8.2.
- 8.0-8.6 the look, near silence. 8.3 the stone eyelids shut (click); the cut comes on the shut eyes.
- **8.625 CUT to the tower top.** High wind, close; one cap bell. 8.6-10.1 the giant hand comes up and turns its palm: stone on stone, many small joints, slowing down. 10.1 it stops. Near silence, a warm low hum.
- 9.55-9.95 the giant blinks (two soft stone clicks). 10.25-11.0 its fingers beckon once: five small stone knocks, gentle.
- 10.5 and 10.75 his two steps (soft leather, bells). 11.0-11.6 his open hand stops a finger's width away: silence, hold the breath.
- 11.625 his eyes go to the Compass: one thin gold ping. 12.0 he turns (bells, cloth).
- 12.25 the Compass is set on the tip of the finger: tick, metal on stone. 12.5 and 12.625 it opens wider, two small ratchet clicks: not wide enough.
- 12.875 he tries again with all his strength: a long creak of brass, 12.875-13.2 it trembles.
- 13.25 it snaps shut: a dry clack, and a small gasp. 13.5 stumbles back, 13.625 drops into a crouch: all bells, then they tremble until 14.5.
- 13.3-13.8 the giant breathes in, 13.8-14.45 it sighs: a very low, long breath; the clouds and his tassels move with it from 13.85.
- 13.5-13.74 the giant shuts its eyes, 14.08-14.42 opens them, sad. 13.7-15.1 (cut at 14.5) the hand folds and sinks away: stone joints.
- **14.5 CUT back to the wide view.** 14.5-14.85 the finger waits beside the tower. Pause, silence.
- 14.9-15.45 the push: a small dry scrape of the paper tower. 14.8-15.8 the Fool's bells, frantic.
- 15.7-16.2 a satisfied blink. 16.4-17.8 the head turns away from him (one slow stone hinge). 15.6-16.6 the finger leaves and sinks out of sight.
- 16.5-18.7 it rises again, wind. 16.6-17.6 murmur of the crowd.
- 16.625-17.75 the Marotte hops from right to left along the green strip, towards his tower: small bell and a tap of wood on the ground at 16.625, 17.125, 17.625.
- 17.1-21.0 the pale sphere rises, 17.2-20.3 all colour turns blue: everything fades to one high, cold tone. It does not stop: at 21.0 it still rises, very slowly, through the cut.

## For the neighbours
- First picture (scene 13 ends into it): sun, centre (0,0), radius 300, as before. `out/handover/s14_first.png`.
- Last picture: pale sphere, centre (0, +0.6), radius 300, moving up 14 px a second, so it is exactly in the centre on the first frame of scene 15. `out/handover/s14_last.png`.

## Weak spots
- From 3.7 to 5.6 little happens in the wide view except the slow push towards his tower.
- 6.1-8.0 and 16.5-18.7: the giant moves fast for something so heavy.
- The faces of the crowd are only about 15 pixels high in the wide view (there are a quarter fewer people now, a fifth larger). The Marotte is about 200 pixels high there and larger than the people, but she has only 1.1 seconds beside a face that fills the sky.
- In the close shot the Fool is drawn in soft paint and the giant in hard ink. It is meant (paper against another world), but the lines have different weights.
