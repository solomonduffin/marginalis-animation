# CONTRACT WITH s11 (written 21:58, final): THE SHELL NEVER STOPS
Spiral centre moves in a straight line to the LEFT at a constant **1400 px per second**, `y=0`, `rot=0`, `w=3600`, no easing.
s10: `x = 1400*(18.0-t)`. s11 (its own clock): `x = -1400*t`. So the first frame of s11 has the spiral centre at exactly (0,0), and the last frame of s10 (t=17.958) has it at x=+58.
Same grade in both at the cut: vig 0, paper .45, sat 1.05, contrast 1.02. No shadow on the first frames.

# s10 THE FLOOD (18.0 s)

One painted page (lapis with gold stars) is torn open by the outside light. Drolleries pour out over a road of bare skin, wave by wave.

Files: `scene.py` (staging), `world.py` (light, torn edge, ground shadows), `bake.py` + `bake2.py` (plates), `roads.json`, `cpu.py` (layout previews without the GPU: `python scenes/s10/cpu.py -nNAME 1.5 6` or `strip T0 N`).
Rebuild plates in this order: `bake.py sky bar roads`, then `bake2.py` (it needs `_blue.npy` from `sky`).

## Shots
- 0.0-6.0 `lip`: white-violet opens, shapes swell in the light, the rabbit, the snail cavalry.
- 6.0-9.25 `band`: the musicians; the bull blows the gold stars off the sky.
- 9.25-13.0 `quarrel`: opens close on an angel pulling a demon by the foot, pulls back (10.0-11.0) to show the whole speech scroll of angels and demons, then moves in on the Marotte hopping the other way.
- 13.0-17.5 `border`: the hellmouth eats the border vine; the giant snail.
- 17.5-18.0: the shell, `shell_fill(3600)`, spiral centre at (0,0), rotation 0. s11 starts from exactly this.
- Cuts at 6.0, 9.25 and 13.0 are hidden behind something huge near the lens (blue shell, boar, violet wing).

## Sources (names in research/sources, all "use":"film")
- Sky, stars, flowered frame bar, speech scroll and its script: `getty_bonnes_meurs_rebel_angels`. The lapis is quilted from that page; the stars are cut from it one by one.
- Rabbits `w102_f081r_rabbit_belltower`; bull `w102_f074r_bull_horn`; dog and pig `w102_f075v_dog_bagpipe` (pig's head `w102_f080v_boar_digging`); cat `w102_f078v_cat_cymbal`; sheep `w102_f073r_sheep_bells`; wolf `w102_f078r_wolf_bishop`; elephant `w102_f073v_elephant_pilgrim`; cock `w102_f077v_cock_censer`; boar `w102_f080v_boar_digging`; centaur `w102_f082v_centaur_archer`
- Snails `throng_ormesby_38r`, repainted by us; snail knight `w90_f134r_snail_spearman`; neck creature `w90_f155r_joust`; snail man `throng_ormesby_131r`
- Hellmouth `getty_barlaam_hellmouth`
- Demons `v67_demons`, `v82_demons`, `v86_demons`, `v98_left`, `v98_centre`; angels `cloisters_vial_angels`, `beatus_met_seventh_angel`, `montepulciano_angel_musicians`
- Ivy vine and vellum: shared page kit (docs/cast/page.md). Marotte: shared fool cast (docs/cast/FOOL.md).

## Decisions
- The tear is in a painted sky, not in bare vellum, so the violet light has dark blue and gold to shine against.
- The light is drawn behind the hole only. Figures get a violet or cyan rim on the side facing it and warm dark on the other side; their cut edge is darkened so it reads as vellum, not as a sticker.
- The Marotte hops along the frame bar in front of the road, not on it, so it never gets lost in the parade.
- The scroll carries the page's own words about pride. It is texture, not a caption.

## Sound cues (seconds)
- 0.0 light roar carried over from s09, thinning by 1.9
- 0.9 ears pop up; 1.75 the rabbit jumps over the lip; 2.0 lands; 2.6 turns to us (small silence); 3.0 blink
- 3.6 the lance pokes in, rabbit's shock; 4.0 it flees; 4.2, 4.7, 5.2, 5.7 snail thuds
- 5.55-6.45 huge shell passes the lens (low whoosh), centre 6.0
- 6.0-9.0 the band, beat 2 per second (bagpipes, cymbal, bells); 7.375 the bull stops and the band bumps up behind him; until 7.875 he breathes in
- 7.95 THE BLAST; the stars come off; 8.5-8.9 they land and ring on the skin like coins; 8.875 the bull looks at us
- 8.95-9.57 boar gallops past the lens, centre 9.25
- 9.4 angel tugs the demon's foot; 9.25-12.9 quarrelling voices, wings, paper scroll; 10.6 a demon is tipped head over heels; 10.75-13.0 Marotte hops, wooden tick 2 per second, moving right to left
- 12.5-13.4 violet wing sweeps the lens, centre 13.0
- 13.25, 13.75, 14.25, 14.75 bites (crunch, leaves); 14.8 gulp; 15.125 it looks at us; 15.375 shock
- 15.0, 15.6, 16.3 giant snail thuds; 16.1-17.5 push into the spiral; 17.5 hold

## Known weak spots
- The far figures on the scroll and the road are small and only read as a crowd.
- The Marotte is small against the busy sky; the camera moves in on it to help.
- The nose of the boar in the wipe at 9.1 is a low-resolution puppet blown up; it is dark, soft and on screen for a few frames.

## Kit problem
- docs/cast/drolleries.md says to cut from the live snail to `shell_fill` with `w = height*2.03`. The right ratio is `w = height*1574/1540` (about 1.02), see `HF` in scene.py. With 2.03 the shell jumps to double size.
