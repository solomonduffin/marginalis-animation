# CONTRACT WITH s11 (checked in the finished video, 24 Dec 00:28: the picture moves -58.3 px from the last frame of s10 to the first of s11): THE SHELL NEVER STOPS
Spiral centre moves in a straight line to the LEFT at a constant **1400 px per second**, `y=0`, `rot=0`, `w=3600`, no easing.
s10: `x = 1400*(18.0-t)`. s11 (its own clock): `x = -1400*t`. So the first frame of s11 has the spiral centre at exactly (0,0), and the last frame of s10 (t=17.958) has it at x=+58.
Same grade in both at the cut: vig 0, paper .45, sat 1.05, contrast 1.02. No shadow on the first frames.

# s10 THE FLOOD (18.0 s), version of 24 Dec, 00:41

One painted page (lapis with gold stars) is torn open by the outside light. The Fool stands on what is left of his tower and sees what he did. Nobody looks at him. Then the drolleries pour out, wave by wave; an angel and a devil fight over a scroll of music until the angel opens its hands; the Marotte tries to get to him against the stream.

Files: `scene.py` (staging), `world.py` (light, torn edge, ground shadows), `bake.py` + `bake2.py` (plates), `bake3.py` (music scroll, broken tower, the cat's cymbal), `bake_shell.py` (the painted shell), `bake_skin.py` (the giant snail's body), `roads.json`, `cpu.py` (old layout preview, not kept up to date). `bake4.py` (a painted light with gold rays) is unfinished work of an earlier fix and is NOT used: kit/riftlight.py took its place.
Rebuild plates in this order: `bake.py sky bar roads`, `bake2.py` (it needs `_blue.npy` from `sky`), `bake3.py scroll tower drum` LAST (bake2 still writes the old scroll with letters over `scroll.png`), then `bake_shell.py`, `bake_skin.py`.

## Shots
- 0.0-6.5 `lip`. 0-0.85 the white runs back into its heart and the engraved light stands there. To 1.0 the Fool, thrown back, an open hand against the light. 1.0-1.75 he looks at the Compass: what have I done. 1.0-4.3 the three riders grow out of the white as sharp dark cut paper, come down, and march in behind the lip. 1.125 ears behind him; 1.75-2.6 the rabbit walks past along the front rim while he stands quite still; 2.75 it jumps off, he holds the open hand out after it; 3.5 the hand sinks, sad. 3.5-4.25 the rabbit looks at US (only its eye turns). 4.25 the lance, then the cavalry: a knight on the blue snail, one on a red snail, a hare with a boar spear on a brown one.
- 6.5-9.0 `band`: the musicians; the bull blows the gold stars off the sky.
- 9.0-12.25 `quarrel`. WHO PULLS: green devil on the road (right), white angel in the air (left). 9.0 devil, 9.375 angel, 9.875 devil with all his weight. 10.125 the angel opens its hands. WHO SINGS: the choir along the scroll, gold notes from the big one, through everything. WHO IS HIT: 10.375 the end of the scroll lands on the head of the devil's own friend, the devil falls flat. 10.5-11.1 pull back. 11.1-12.25 the wide view rests: the angel has come down, gives the devil its hands and helps him up; the friend is left sulking; the Marotte hops left along the border.
- 12.25-14.25 `against`: the Marotte large, hopping left towards the small far tower with the Fool on it; the pilgrim elephant knocks it aside (12.875 contact); 13.25-14.0 it is angry; 14.0 it hops on.
- 14.25-18.0 `border`: the hellmouth eats the border vine (two bites), is pleased, sees something; the giant snail slides past, 15.8 to the cut, and never stops.

## Sources (names in research/sources, all "use":"film")
- Sky, stars, flowered frame bar: `getty_bonnes_meurs_rebel_angels`. The lapis is quilted from that page; the stars are cut from it one by one.
- The tower: `assets/cut/s09/crown.png`, `shaft.png`, `d_floor.png` (s09's own cuts, Schedel 1493 and the wheel by Apian 1540), bent round a cylinder and broken by `bake3.py`. Only the inner rings of the wheel are used: the outer ring has letters.
- The square notes and red staff are drawn by script on the shared vellum; not from a scan.
- Rabbits `w102_f081r_rabbit_belltower`; bull `w102_f074r_bull_horn`; dog and pig `w102_f075v_dog_bagpipe` (pig's head `w102_f080v_boar_digging`); cat `w102_f078v_cat_cymbal` (the strap on its cymbal looked like a letter and is painted out, here only); sheep `w102_f073r_sheep_bells`; elephant `w102_f073v_elephant_pilgrim`; cock `w102_f077v_cock_censer`; boar `w102_f080v_boar_digging`; centaur `w102_f082v_centaur_archer`
- Snails `throng_ormesby_38r`, repainted by us; snail knight `w90_f134r_snail_spearman`; neck creature `w90_f155r_joust`; snail man `throng_ormesby_131r`
- Hellmouth `getty_barlaam_hellmouth`
- Gold leaf on the shell: `gold_worn_luke` (Met, CC0), its light and dark only. Everything else on the shell and the snail's skin is drawn by script inside the outlines of the cast snail.
- Demons `v67_demons`, `v82_demons`, `v86_demons`, `v98_left`, `v98_centre`; angels `cloisters_vial_angels`, `beatus_met_seventh_angel`, `montepulciano_angel_musicians`
- Ivy vine and vellum: shared page kit (docs/cast/page.md). The Fool, the short Marotte: shared fool cast (docs/cast/FOOL.md).

## Decisions
- The light: `world.rift()` is kit/riftlight.py with this scene's numbers (`_light()` changes five numbers in its source): small white heart, almost no white haze over the rings, cyan kept on the Fool's side. `r` = where the white has ended. s11 uses the same function through `S.w10`.
- Nothing lies over the light any more: the white veil, the two glow points and the unmasked POUR are gone; POUR falls only on the road, thin.
- `lit()`: no wash, no lilac. A thin pale edge (3 px) shows only where the opening itself is right behind that edge of the figure.
- The torn skin is ragged on every side now (the straight cuts at 2.5 s are gone), with pores and ruled lines.
- No animal in church dress: the wolf is out of the scene. The elephant stays a pilgrim with a staff.
- The angel is never hit and never hits: it lets go, and then helps. The open hand is the theme of the film.
- The tower is drawn over the riders, so they come round from behind it.
- The tower is on the LEFT and everything runs to the right, away from him. So the Marotte, going left, is always going his way.
- The beasts of W.102 are drawn in mid stride, so `bwalk()` swings the legs from closed (body up) to open (body down), and `grounded()` sets the lowest foot on the ground line in every pose.
- THE SHELL is a painted one (director, 23:41): `assets/cut/s10/shell_big.png`, same size, outline and centre as the old one. s11 must use the same file.
- "Last picture: the two flat halves" in DIRECTOR.md does not fit this scene. The last picture is the shell, as the contract with s11 says.

## Sound cues (seconds)
- 0.0 light roar carried over from s09, thinning by 0.9 as the white runs back; robe flapping; 1.0 a small metal tick of the Compass
- 1.125 ears pop up behind him; 1.75 the rabbit lands on the wheel; 1.875-2.6 six soft steps
- 2.75 it jumps; 3.0 lands on the skin; 3.5 the Fool's hand sinks (one low note, or nothing); 3.5 blink, 3.625 its eye turns to us (small silence, 3.6-4.2); 4.125 blink
- 3.9-4.375 the three dark riders drop behind the lip (low rumble); 4.25 the lance pokes in; 4.375 the rabbit's shock, ears shoot up; 4.75 it flees; 4.95, 5.45, 5.95, 6.45 snail thuds
- 6.5-9.0 the band, beat 2 per second (bagpipes, cymbal, bells); 7.375 the bull stops and the band bumps up behind him; until 7.875 he breathes in
- 7.95 THE BLAST; the stars come off; 8.5-8.9 they land and ring on the skin like coins; 8.625 the bull looks at us
- 9.0-12.25 a choir sings without a break; under it: 9.0 devil grunts and hauls, 9.375 angel hauls (wings beat fast), 9.875-10.0 the devil's big heave, the skin creaks; 10.125 LET GO (a flick, tiny silence); 10.25 the scroll whips through the air; 10.375 SMACK on the friend's head and the devil's fall, notes rattle down until 11.2; 11.25-11.625 he is helped up; 11.5 the friend sulks
- 10.75, 11.25, 11.75 Marotte hops (wood), small; they land at 11.125, 11.625, 12.125
- 12.25-14.25 marching feet of the stream, close; wooden hop lands at 12.375, 12.75; 12.875 THE KNOCK (elephant's staff on wood, one big step); 13.25 a cross little rattle; 14.0 hop, 14.2 lands
- 14.5, 15.0 bites (crunch, leaves); 15.125 gulp; 15.375 it looks at us; 15.5 blink; 15.75 shock
- 15.0, 15.5, 16.0, 16.5 giant snail thuds, coming nearer; from 15.8 a heavy wet slide at one steady level that runs through the cut into s11; no hold at the end

## Known weak spots
- In the tug of war the faces are small; it is told by the bodies.
- The wide view rests 1.125 s (11.125-12.25); before it was 0.75 s. The director asked for a whole second more: the tug of war takes the rest of that time.
- At the hit (10.375-10.75) the end of the scroll covers the friend's face and the fallen devil lies across his legs: who is hit is a little crowded.
- At 4.25 the dark riders and the first real lance are both in the picture for one pose (1/8 s).
- The elephant hides the far Fool for about three poses when it comes in (12.4-12.7).
- In the wide shot of the cavalry (5-6.5) the Fool's face is small; the acting there is in the body.
- The numerals on the tower's wheel stay (the director allows numbers).
- The knights' own snails and the hellmouth are still the old drawing; only THE snail has the new shell and skin.
- The two pipers share one body (the shared cast has only that one).

## Kit problem
- docs/cast/drolleries.md says to cut from the live snail to `shell_fill` with `w = height*2.03`. The right ratio is `w = height*1574/1540` (about 1.02), see `HF` in scene.py. With 2.03 the shell jumps to double size.

## State at the pause (24 Dec, 00:47)
- Done: scene.py and out/scenes/s10.mp4 are the 00:41 version, complete; nothing has been changed since.
- Half done: nothing.
- Next: dark first riders (0.5-1.2), the singer in the clear with an open mouth, a clean view of the friend being hit, a longer rest of the wide view.
