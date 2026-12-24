# CONTRACT WITH s11 (checked in the finished video, 22:20): THE SHELL NEVER STOPS
Spiral centre moves in a straight line to the LEFT at a constant **1400 px per second**, `y=0`, `rot=0`, `w=3600`, no easing.
s10: `x = 1400*(18.0-t)`. s11 (its own clock): `x = -1400*t`. So the first frame of s11 has the spiral centre at exactly (0,0), and the last frame of s10 (t=17.958) has it at x=+58.
Same grade in both at the cut: vig 0, paper .45, sat 1.05, contrast 1.02. No shadow on the first frames.

# s10 THE FLOOD (18.0 s)

One painted page (lapis with gold stars) is torn open by the outside light. The Fool stands on what is left of his tower and sees what he did. Nobody looks at him. Then the drolleries pour out, wave by wave, and the Marotte tries to get to him against the stream.

Files: `scene.py` (staging), `world.py` (light, torn edge, ground shadows), `bake.py` + `bake2.py` (plates), `bake3.py` (music scroll, broken tower, the cat's cymbal), `roads.json`, `cpu.py` (layout previews without the GPU: `python scenes/s10/cpu.py -nNAME 1.5 6` or `strip T0 N`; `CK=1` for full size).
Rebuild plates in this order: `bake.py sky bar roads`, `bake2.py` (it needs `_blue.npy` from `sky`), `bake3.py scroll tower drum` LAST (bake2 still writes the old scroll with letters over `scroll.png`).

## Shots
- 0.0-6.5 `lip`. 0-0.5 out of the violet-white. 0.5-1.75 the Fool on the broken top of the round tower, crown and Compass, thrown back, horror. One flat dark group (two snail knights, the horn blower) stands in the light, blurred, and sharpens. 1.75-2.25 he looks at the Compass. 1.125 ears behind him, 1.75 the rabbit is on the tower, walks past in front of him to 2.6, jumps off. 2.875 he holds a hand out after it. 3.625 the hand sinks, sad. 3.5-4.25 the rabbit looks at US. 4.25 the lance, then the snail cavalry; the Fool stays in the picture to the end of the shot.
- 6.5-9.25 `band`: the musicians, in front of the light; the bull (now warm brown) blows the gold stars off the sky.
- 9.25-11.5 `quarrel`: angels and demons tumble out on one long band of square notes. The tower stands small at the edge of the hole. The Marotte comes in at the bottom right.
- 11.5-13.0 `against`: the Marotte large, hopping left towards the small far tower with the Fool on it; the pilgrim elephant knocks it aside (12.0 contact); it is angry; it hops on.
- 13.0-18.0 `border`: the hellmouth eats the border vine; the giant snail slides past, 15.8 to the cut, and never stops.
- The cuts at 6.5, 9.25, 11.5 and 13.0 are plain cuts now. The only big thing that passes close to the lens is the giant snail.

## Sources (names in research/sources, all "use":"film")
- Sky, stars, flowered frame bar: `getty_bonnes_meurs_rebel_angels`. The lapis is quilted from that page; the stars are cut from it one by one.
- The tower: `assets/cut/s09/crown.png`, `shaft.png`, `d_floor.png` (s09's own cuts, Schedel 1493 and the wheel by Apian 1540), bent round a cylinder and broken by `bake3.py`. Only the inner rings of the wheel are used: the outer ring has letters.
- The square notes and red staff are drawn by script on the shared vellum; not from a scan.
- Rabbits `w102_f081r_rabbit_belltower`; bull `w102_f074r_bull_horn`; dog and pig `w102_f075v_dog_bagpipe` (pig's head `w102_f080v_boar_digging`); cat `w102_f078v_cat_cymbal` (the strap on its cymbal looked like a letter and is painted out, here only); sheep `w102_f073r_sheep_bells`; wolf `w102_f078r_wolf_bishop`; elephant `w102_f073v_elephant_pilgrim`; cock `w102_f077v_cock_censer`; boar `w102_f080v_boar_digging`; centaur `w102_f082v_centaur_archer`
- Snails `throng_ormesby_38r`, repainted by us; snail knight `w90_f134r_snail_spearman`; neck creature `w90_f155r_joust`; snail man `throng_ormesby_131r`
- Hellmouth `getty_barlaam_hellmouth`
- Demons `v67_demons`, `v82_demons`, `v86_demons`, `v98_left`, `v98_centre`; angels `cloisters_vial_angels`, `beatus_met_seventh_angel`, `montepulciano_angel_musicians`
- Ivy vine and vellum: shared page kit (docs/cast/page.md). The Fool, the short Marotte: shared fool cast (docs/cast/FOOL.md).

## Decisions
- The tear is in a painted sky, not in bare vellum, so the violet light has dark blue and gold to shine against.
- White only in the centre; deep violet, cyan and magenta outside, as at the end of s09. The cyan is steered behind the Fool so that his red robe stands out.
- The rabbit passes him ON the tower, close enough to touch, not on the road below.
- The tower is on the LEFT and everything runs to the right, away from him. So the Marotte, going left, is always going his way.
- The short Marotte is used, because its stick breaks in s08.
- The light is drawn behind the hole only. Figures get a violet or cyan rim on the side facing it; their cut edge is darkened so it reads as vellum, not as a sticker.
- Bull, cat, centaur, elephant are tinted warm, in this scene only, so they do not sink into the blue.

## Sound cues (seconds)
- 0.0 light roar carried over from s09, thinning by 1.0; robe flapping
- 1.125 ears pop up behind him; 1.75 the rabbit lands on the wheel; 1.875-2.6 six soft steps; 1.75 a small metal tick of the Compass
- 2.75 it jumps; 3.0 lands on the skin; 3.5 turns to us (small silence, 3.5-4.2); 3.875 blink; 3.625 the Fool's hand sinks (one low note, or nothing)
- 4.25 the lance pokes in; 4.375 the rabbit's shock; 4.75 it flees; 4.95, 5.45, 5.95, 6.45 snail thuds
- 6.5-9.0 the band, beat 2 per second (bagpipes, cymbal, bells); 7.375 the bull stops and the band bumps up behind him; until 7.875 he breathes in
- 7.95 THE BLAST; the stars come off; 8.5-8.9 they land and ring on the skin like coins; 8.875 the bull looks at us
- 9.25-11.5 quarrelling voices, wings; the band under them carries music notes: a choir may sing here; 9.4 angel tugs the demon's foot; 10.6 a demon is tipped head over heels; 10.5, 11.0 Marotte ticks (wood), small
- 11.5-13.0 marching feet of the stream, close; wooden hops land at 11.625, 12.0; 12.0-12.125 THE KNOCK (elephant's staff on wood, one big step); 12.375 a cross little rattle; 12.75 hop, 12.875 lands
- 13.25, 13.75, 14.25, 14.75 bites (crunch, leaves); 14.8 gulp; 15.25 it looks at us; 15.5 blink; 15.75 shock
- 15.0, 15.5, 16.0, 16.5 giant snail thuds, coming nearer; from 15.8 a heavy wet slide at one steady level that runs through the cut into s11; no hold at the end

## Known weak spots
- The far figures on the scroll and the road are small and only read as a crowd.
- In the wide shot of the cavalry (5-6.5) his face is small; the acting there is in the body.
- The snail knights stand still between their pulls (that is their joke), so 5.25-5.6 is quiet.
- The rabbit's `front` face at 3.5 is one size smaller than in the version before, because the Fool now shares the shot.

## Kit problem
- docs/cast/drolleries.md says to cut from the live snail to `shell_fill` with `w = height*2.03`. The right ratio is `w = height*1574/1540` (about 1.02), see `HF` in scene.py. With 2.03 the shell jumps to double size.
