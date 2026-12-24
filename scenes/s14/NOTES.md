# s14 THE BUILDERS OF THE IMPOSSIBLE (21.0 s)

Files: `scene.py` (camera, staging, the two acting gods, eclipse, moon), `gods.py` (builds and poses the gods, blocks, roads, hanging towers, the sphere with the stair), `ink3d.py` (draws them as an inked plate), `sky.glsl`, `paper.py` (vellum strip, crowd, Fool and tower, birds), `atlas.py` and `clouds.py` (cut the ornament and the clouds from the scans, run them only to rebuild `assets/cut/s14`), `cpu.py` (staging sheet without the GPU: `python scenes/s14/cpu.py out.jpg 0,5,12.6 3`). `god.glsl` and `look.py` are the director's first look and are not used.

## Sources on screen (names as in research/sources, all public domain or CC0)
- Walls, panels, friezes, medallions of the gods: `pir_a`, `pir_bearers`, `pir_steps`, `pir_threes`, `pir_griffins`, `pir_trophies`, `pir_key`, `pir_mummy`, `pir_caffe` (Piranesi, Diverse maniere, 1769); `ald_tendrils`, `ald_emperor`, `ald_fish`, `ald_centaur`, `ald_sphinx`, `aldegrever_bat` (Aldegrever); `durer_knot1`, `durer_knot2`, `durer_knot5` (the discs on the chests).
- Clouds: `durer_rev3`, `durer_rev6`, `durer_horsemen_cma` (Durer, Apocalypse).
- The Fool's proud tower: `babel_weltchronik_tall`, porter painted out, foot straightened.
- Vellum strip `assets/cut/page/vellum.png`; turf, birds and bare earth from `assets/plates/s02`; crowd `assets/cut/cast`; Fool with the Compass `assets/cut/fool/motley`.
- Two pretended captions and a date were painted out of the ornament: no words in this film.

## Decisions
- The gods are solid models (blocks, ledges, spires) drawn with flat inks, contours and engraved hatching that lives on the walls, so nothing crawls when they move.
- Four designs: the Lifter (tower crown, pale stone), the Looker (fan of obelisks), a seated one with four arms and a wheel halo in front of the sun, a horned one in the haze.
- All great roads run to the sun, each with its own up and down.
- Pilgrims with lanterns walk on all three roads: upright on the lower one, sideways on the left one, head down on the upper one. They glide, they are not paper.
- The giants get a half-open shutter (a frame is blended from up to 10 moments when they move fast, from 1 when they rest), so the dense line-work does not flicker. The paper people never blur.
- The hands of the Looker are solved so that the real fingertip touches the real tower (`chk.py` prints the distance).
- In the joke the background loses its inks (haze closes in), so that the face, the finger and the tower are alone.
- The far gods look at the little tower too.
- The world drains to blue and dissolves behind the pale sphere; the last frame holds the sphere and an empty blue sky only. From 18.8 that sky settles into the colours scene 15 opens with (measured on its preview of 20:37; `calm` in `sky.glsl`). If the opening sky of s15 changes, change k0-k4 there.

## Sound cues (seconds in the scene)
- 0.00 cut on the sun (held still until 0.7), then the view draws back 0.5-5.2: one endless low note, wind from below.
- 1.6-4.8 the sphere with the stair is lowered into place (creak of a huge hinge), the hand lets go and sinks into the clouds 4.7-8.1 (fastest at 6.4).
- 1.6-6.2 the Lifter raises a town: grinding stone, loudest at 3.9. Tiny bells of the town shaken now and then.
- 7.75 (7.4-8.1) the town is set on nothing: a deep, soft thud where there is no floor. Nothing else moves much here. The Lifter's hands come away 7.9-11.6.
- Towers growing down from the sky, one course at a time, each a dull stone knock: 2.0, 4.2, 6.4, 8.6, 10.8, 13.0, 15.2, 17.4 (left) and 2.5, 4.7, 6.9, 9.1, 11.3, 13.5, 15.7 (right).
- 8.2-8.6 the Looker's eyes slide to the little tower. 8.5-8.8 stone eyelids open.
- 8.75-11.25 it leans down: the lowest sound of the film, swelling. 9.0-10.1 birds leave the shoulder towns. 9.3-10.6 the crowd cries out and ducks. 9.6 a hat blows off, lands 11.6.
- 11.25-13.0 the long look: near silence, one held breath. 11.65-11.92 a slow blink (two stone clicks). 11.6-12.5 the head tilts.
- 11.5-13.05 the finger comes in, slowly, and stops. 13.05-13.35 pause, silence.
- 13.55-14.15 the push: a small dry scrape of the paper tower. 13.5-14.45 the Fool's bells, frantic.
- 14.35-14.85 a satisfied blink. 14.3-15.0 the head tilts the other way. 14.2-15.1 the finger leaves and sinks out of sight.
- 15.1-17.4 it rises again, wind. 15.2-17.3 murmur of the crowd.
- 17.1-20.35 the pale sphere rises, 17.2-20.3 all colour turns blue: everything fades to one high, cold tone. 20.35 it stops in the centre. Silence until 21.0.

## Weak spots
- From 0 to 1.5 s little moves apart from the great arm; it is meant as a held picture after the cut.
- At 9.5-10 and 15-16.5 the great arm of the Looker still travels fast for something so heavy.
- The faces of the crowd are only about 12 pixels high in the wide view.
