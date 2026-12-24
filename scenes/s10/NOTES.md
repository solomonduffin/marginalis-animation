# s10 THE FLOOD, Version 2 (24 December, after the first critique). 30.5 s, 732 frames
Chaos comes in, and he can do nothing about it. One feeling at a time. Everything under "version of 24 Dec, 04:55" further down is version 1 (code: `v1/scene.py`).

## CONTRACT WITH s11, unchanged in the picture, only the clock moved: THE SHELL NEVER STOPS
s10: spiral centre `x = 1400*(30.5-t)`, y=0, rot 0, w=3600, moving left 1400 px/s, no easing. s11: `x = -1400*t`. Last frame of s10 (t=30.458) x=+58. Grade at the cut: vig 0, bloom .42, paper .45, sat 1.05, contrast 1.02.

## What happens
| time | what | his face |
|---|---|---|
| 0-0.5 | the violet white runs back into the heart of the tear | shock |
| 0.75-3.0 | seven great dark shapes rush out of the light and past us: horned one, wing, long arm, pyramid, giant, fan of arms, scorpion tail; their shadows run over him; 1.125 he throws himself down, both hands over his head | shock |
| 3.125-4.0 | he is up, sees the flap, runs, jumps, 4.0 has it in both fists | effort |
| 4.0-6.75 | he hauls it across the light step by step; 6.0 a clawed arm comes round the edge and takes hold of it | effort |
| 6.875-8.0 | the flap springs open, he is flung on his back (7.25), his hand falls on the Compass | shock |
| 8.0-10.375 | he stands up with the Compass, draws the gold circle round the tear (8.875-9.75), it pulls the tear shut (9.875-10.375) | concentrate |
| 10.75-12.25 | shut; one second quite still; 11.625 the gold line breaks, 11.875 the page rips open twice as wide while he is still smiling | happy |
| 12.25-13.375 | he sees it | shock |
| 13.375-14.875 | both hands on his head, large in the picture | worry |
| 14.875-19.625 | `hell.py`: the hellmouth pushes its jaws through (15.375 stops, 15.5 again), opens (15.875-16.1): fire. Wave 1, 16.375: the black devil with the hook, he comes up to the glass and goes off left at 18.4. Wave 2, 16.875: the green one with the fork; 17.5-18.125 he tears a strip off the border of the page. Wave 3, 18.125: a face rises to the glass, 18.625 it grins, one second | |
| 19.625-22.75 | the band and the bull; the horn blows the stars off the sky (20.95) | |
| 22.75-25.125 | five gold angels rise out of the light, calm, and leave upwards. Nothing else moves | |
| 25.125-28.9 | the Marotte sees him far off on his tower, hands on his head; three hops towards him against the stream | hers: worry, the whole time |
| 28.1-30.5 | the giant snail comes between, its shell fills the picture | |

Gone: the riders on the lip, the rabbit, the tug of war, the singer, the half-boiled bird, the elephant's knock. `band()` still runs on the clock of version 1; `old(u)` turns the new time into the old.

## Sound events (new times, s)
0.0 white runs back. 0.75 the first dark shape starts; each takes .75 s and passes the lens at: 1.4 horned one (left, up), 1.65 wing (right), 1.9 long arm (left), 2.15 giant (up), 2.4 pyramid (right, down), 2.65 fan of arms (left), 2.9 scorpion tail (right). 1.375 he hits the floor, the Compass falls beside him. 3.5 runs, 3.875 jumps, **4.0 catches the flap**. Tugs 4.5, 5.0, 5.5, 6.0. 6.25 the claw takes hold. **6.875 the flap springs open**, 7.25 he lands on his back. 8.0 takes the Compass. 8.875-9.75 the gold line is drawn. **9.875-10.375 the tear is pulled shut**. 10.75-11.625 silence. **11.625 the line snaps, 11.875 the page rips, 12.125 fully open**. 13.375 hands on his head.
14.875 jaws push in, 15.5 second push, **15.875 they open: fire**. 16.375-17.125 running steps of the black devil. 17.5 the green one takes the border, 17.625-18.125 the strip tears. 18.125 a face rises, 18.5 at the glass, 18.625 grin, 19.125 claw on the glass.
19.625 the band. 20.125 the bull stops and breathes in, **20.95 the horn**, 21.975 the stars lie on the road. 22.75 angels, quite calm. 25.125 the Marotte; hops leave / land 26.625 / 26.875, 27.5 / 27.75, 28.5 / 28.75. The snail: heavy at 28.0, 28.5, 29.0; the shell covers everything from 29.6 and goes on into s11.

## Weak, honestly
- The tower part (3-10.4) is one fixed wide shot: his face is small there, the body has to tell it.
- The five angels are one drawing.
- The band is version 1 almost unchanged.
- The blue flap: kit/tear.py changed while this was built and shows the painted side of the page now, so against the sky it reads a little less clearly than the pink back did.

## Files of version 2
`act1.py` 0-14.875, `hell.py` 14.875-19.625, `scene.py` the rest. `bake_hell.py` cuts the hellmouth and the black devil, `bake_sil.py` the dark shapes, the smoke and the two faces of the devil at the glass. `look.py`, `strip.py`: stills through the queue. The tear is kit/tear.py; the old `tear()` in `world.py` is untouched because s11 imports it.
While the tear is shut (9.875-12.125) the page is drawn from further away and enlarged: the kit can only pull skin that is in the picture, close up it smeared the edge of the frame.

## New sources
- Hellmouth, black devil, hook: `research/raw/heavenhell/vigne_050v_trumpets.jpg`, Livre de la Vigne nostre Seigneur, Bodleian Library MS. Douce 134 fol. 50v, CC BY-NC 4.0 (needs its credit line). The neck beyond the frame of the miniature, a tusk and his orange eyes are ours.
- Devil at the glass: the cast's `sitter`, eyes of one of his heads, mouth of another. Green devil: `stocking`. "violet" in the director's list of devils is an angel in the cast; not used.
- Smoke: clouds of the Nuremberg Chronicle as cut by s14, inked in soot and fire. Fork, pyramid and scorpion tail: drawn by us.

---
# s10 THE FLOOD (18.0 s), version of 24 Dec, 04:55

## Blind critic round 1 (24 Dec, 05:20-05:45). Length 432 frames, first and last picture untouched
- **The tug of war (9.0-10.75) is a big two-shot now.** She leans back on the left, he digs his heels in on the right, both about two thirds of the frame high, the scroll thin and straight from hand to hand before the light. Nobody else is in the frame. 10.0 both hands open, 10.0-10.125 he slips and hangs in the air, 10.25 he lands flat and the end of the scroll strikes his friend, 10.375 he bounces, 10.625 he lies still. 10.75-11.25 the one pull back to the whole page. The light behind them is the same tear: during the pull back it goes from `HD_` to `HW` (scene.py), so on the screen it only gets smaller.
- The wide view: the light is a quarter larger, the parade 1.28 times larger and out of the two-shot, the stars darker. 11.5-12.75 all three sway to the song, the sulking friend gives in (12.0 looks up, 12.375 smiles).
- The end of the scroll that struck him has lost its notes (`scroll_bare.png`); nine ink notes fly instead of six.
- HALT (director, 04:55): 1.625-2.75 the arm straight out, the open palm upright and half as large again; the hare walks past under it. The palm is `foreL_halt.png`: the shared sleeve and cuff, the hand drawn again with five spread fingers, because the shared one reads as a mitten at this size (same joint, same pivot; used wherever he opens this hand in this scene). 2.375 he looks down at it.
- The trumpeter (director, 04:55): stops at 7.0, blows at 7.6 and holds it to 8.5, 0.4 s longer; gold leaves fly out of the horn; the stars lie on the road for half a second before the cut and he looks at us over the lowered horn. The second row stands further back and smaller, the two pipers are no longer neighbours. The dark vines in the lower corners are gone.
- `bake6.py` (new, run last): the devils' legs without pale rims and slivers, a foot for the green devil's second leg, the flowered bar without its mirror seam (`bar2.png`), the bare scroll, the elephant's body without the sliver and its staff with an iron point, the horn blower and the cat without the paper rim that turned orange.
- The Marotte (12.75-14.75) has three faces, each held at least half a second: worry, shock at the knock, anger. In the far row the rabbit with the horn stands where the cock with the censer was.
- `tear(..., neat=True)` in world.py: no thin cracks running on over the blue, a crisper paper shadow. s11 calls the same function without `neat` and is not changed.
- The first snail climbs over the torn edge nose up (4.75-5.0) instead of changing layers at once.

## The last round (24 Dec, 04:35-05:10). No event moved, length 432 frames
- Checked again in the finished video: first frame identical; last frame the same picture (0.00 px shift, differences are only encoding noise); the step to the first frame of s11 is still -58.3 px.
- The Fool has the shared real forearms in all three shots (lip, wide view, against). This scene has no private arms (since round 1 only the open hand, see above). Because the fist now sits further out, the hinge of the Compass ran into the tassel of his cap: all poses with a raised Compass are set anew, so that it hangs free, point down, beside his face (1.0-1.75 he holds it away from himself and looks at it; 1.75, 3.5, 4.375, 5.25 likewise; the small Fool on the far tower too).
- The blow (10.25): six ink notes instead of eight. They start in the bare sky and fly up and to the right; nothing covers the end of the scroll or the head it lands on, and none crosses the singer.
- Witnesses: the first four of the parade stop at 10.25 with wide eyes, the rabbit lets its horn sink; they walk on at 11.0.
- The sung notes are large at once, so they are seen to leave her mouth.
- Shadows no longer end in a straight line a few pixels from the left edge of the frame (`SHIFT` in world.py).
- Of the points in CRITIC.md (collected 04:33), these were already solved in the 01:20 video and only checked now: dark riders from the first pose; the singer's open mouth and bare sky; the wide view rests 1.5 s.

One painted page (lapis with gold stars) is torn open by the outside light. The Fool stands on what is left of his tower and sees what he did. Nobody looks at him. Then the drolleries pour out, wave by wave; an angel and a devil fight over a scroll of music until the angel opens its hands; the Marotte tries to get to him against the stream.

Files: `scene.py` (staging), `world.py` (light, torn edge, ground shadows), `bake.py` + `bake2.py` (plates), `bake3.py` (music scroll, broken tower, the cat's cymbal), `bake_shell.py` (the painted shell), `bake_skin.py` (the giant snail's body), `roads.json`, `cpu.py` (quick layout check without the GPU line: positions only, no light; works for all shots). `bake5.py` (the singer's three heads, the sky with a bare part round her, the square notes). `bake4.py` (a painted light with gold rays) is unfinished work of an earlier fix and is NOT used: kit/riftlight.py took its place.
Rebuild plates in this order: `bake.py sky bar roads`, `bake2.py` (it needs `_blue.npy` from `sky`), `bake3.py scroll tower drum` LAST (bake2 still writes the old scroll with letters over `scroll.png`), then `bake_shell.py`, `bake_skin.py`, `bake5.py heads sky3 notes` (sky3 needs `sky.jpg` and `_blue.npy`).

## Shots
- 0.0-6.5 `lip`. 0-0.85 the white runs back into its heart and the engraved light stands there. To 1.0 the Fool, thrown back, an open hand against the light. 1.0-1.75 he looks at the Compass: what have I done. 0.5-4.3 the three riders: dark and sharp from their first pose, tiny in the white heart, they grow by size only, come down, and march in behind the lip. 1.125 ears behind him; 1.75-2.6 the rabbit walks past along the front rim while he stands quite still; 2.75 it jumps off, he holds the open hand out after it; 3.5 the hand sinks, sad. 3.5-4.25 the rabbit looks at US (only its eye turns). 4.25 the lance, then the cavalry: a knight on the blue snail, one on a red snail, a hare with a boar spear on a brown one.
- 6.5-9.0 `band`: the musicians; the bull blows the gold stars off the sky.
- 9.0-12.75 `quarrel`. WHO PULLS: green devil (right), white angel (left), both on the road. 9.0 devil, 9.375 angel, 9.75 devil with all his weight. 10.0 the angel opens its hands. WHO SINGS: one big angel alone in a part of the sky without stars, mouth wide open, red notes out of it. WHO IS HIT: the devil's friend, alone on the right: 10.125 he looks up, 10.25 the end of the scroll lands flat on his head, he goes down under it, the singer stops for four poses. The camera moves a little closer before the blow and holds it until 10.75. 10.75-11.25 pull back, while the angel comes down and gives the devil its hands. 11.25-12.75 THE WIDE VIEW RESTS (1.5 s): she sings, the lute plays, the friend sulks, the Marotte hops left along the border.
- 12.75-14.75 `against`: the Marotte large, hopping left towards the small far tower with the Fool on it; the pilgrim elephant knocks it aside (13.375 contact); 13.75-14.5 it is angry; 14.5 it hops on.
- 14.75-18.0 `border` (half a second shorter: that time went to the wide view): the hellmouth eats the border vine (one bite, 15.0), is pleased, sees something; the giant snail slides past, 15.8 to the cut, and never stops.

## Sources (names in research/sources, all "use":"film")
- Sky, stars, flowered frame bar: `getty_bonnes_meurs_rebel_angels`. The lapis is quilted from that page; the stars are cut from it one by one.
- The tower: `assets/cut/s09/crown.png`, `shaft.png`, `d_floor.png` (s09's own cuts, Schedel 1493 and the wheel by Apian 1540), bent round a cylinder and broken by `bake3.py`. Only the inner rings of the wheel are used: the outer ring has letters.
- The square notes and red staff are drawn by script on the shared vellum; not from a scan.
- Rabbits `w102_f081r_rabbit_belltower`; bull `w102_f074r_bull_horn`; dog and pig `w102_f075v_dog_bagpipe` (pig's head `w102_f080v_boar_digging`); cat `w102_f078v_cat_cymbal` (the strap on its cymbal looked like a letter and is painted out, here only); sheep `w102_f073r_sheep_bells`; elephant `w102_f073v_elephant_pilgrim`; cock `w102_f077v_cock_censer`; boar `w102_f080v_boar_digging`; centaur `w102_f082v_centaur_archer`
- Snails `throng_ormesby_38r`, repainted by us; snail knight `w90_f134r_snail_spearman`; neck creature `w90_f155r_joust`; snail man `throng_ormesby_131r`
- Hellmouth `getty_barlaam_hellmouth`
- Gold leaf on the shell: `gold_worn_luke` (Met, CC0), its light and dark only. Everything else on the shell and the snail's skin is drawn by script inside the outlines of the cast snail.
- The singer: the cast's `golden` (`beatus_met_seventh_angel`), head 1.5 times larger, its jaw pulled down and an open mouth drawn in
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

## Sound cues (seconds). NEW TIMES from 9.0 to 15.0 (24 Dec, 01:15)
- 0.0 light roar carried over from s09, thinning by 0.9 as the white runs back; robe flapping; 1.0 a small metal tick of the Compass
- 1.125 ears pop up behind him; 1.75 the rabbit lands on the wheel; 1.875-2.6 six soft steps
- 2.75 it jumps; 3.0 lands on the skin; 3.5 the Fool's hand sinks (one low note, or nothing); 3.5 blink, 3.625 its eye turns to us (small silence, 3.6-4.2); 4.125 blink
- 3.9-4.375 the three dark riders drop behind the lip (low rumble); 4.25 the lance pokes in; 4.375 the rabbit's shock, ears shoot up; 4.75 it flees; 4.95, 5.45, 5.95, 6.45 snail thuds
- 6.5-9.0 the band, beat 2 per second (bagpipes, cymbal, bells); 7.0 the bull stops and the band bumps up behind him; until 7.5 he breathes in
- 7.575 THE BLAST, held until 8.5; the stars come off; 8.1-8.6 they land and ring on the skin like coins; 8.625 the bull looks at us
- 9.0-12.75 ONE clear voice sings (lute under it), and it STOPS from 10.25 to 10.75. Under it: 9.0 devil grunts and hauls, 9.375 angel hauls (wings beat fast), 9.75-9.875 the devil's big heave, the skin creaks; 10.0 LET GO (a flick, tiny silence); 10.125 the scroll whips through the air; 10.25 SMACK on the friend's head, and the devil lands flat on his back (his fall 10.0-10.25; a small second bump at 10.5); notes rattle down until 11.1; 10.75 she sings on as if nothing had happened; 10.875-11.375 he is helped up; 11.25 the friend sulks
- Marotte hops (wood), small: up at 10.875 (from below the frame), 11.25, 11.75, 12.25; they land at 11.125, 11.625, 12.125, 12.625
- 12.75-14.75 marching feet of the stream, close; wooden hop lands at 12.875, 13.25; 13.375 THE KNOCK (elephant's staff on wood, one big step); 13.75 a cross little rattle; 14.5 hop, 14.7 lands
- 15.0 one bite (crunch, leaves); 15.125 gulp; 15.375 it looks at us; 15.5 blink; 15.75 shock
- 15.0, 15.5, 16.0, 16.5 giant snail thuds, coming nearer; from 15.8 a heavy wet slide at one steady level that runs through the cut into s11; no hold at the end

## Known weak spots
- At the blow itself (one pose, 10.25) the friend's face is pressed low under the scroll; from 10.375 it is quite free.
- From 1.5 to 4.2 the dark riders are large and hang in the air before the light, without ground, until they drop behind the lip.
- The egg creature has only one bite left before it sees the snail.
- At 4.25 the dark riders and the first real lance are both in the picture for one pose (1/8 s).
- The elephant hides the far Fool for about three poses when it comes in (12.9-13.2).
- In the wide shot of the cavalry (5-6.5) the Fool's face is small; the acting there is in the body.
- The numerals on the tower's wheel stay (the director allows numbers).
- The knights' own snails and the hellmouth are still the old drawing; only THE snail has the new shell and skin.
- The two pipers share one body (the shared cast has only that one).

## Kit problem
- docs/cast/drolleries.md says to cut from the live snail to `shell_fill` with `w = height*2.03`. The right ratio is `w = height*1574/1540` (about 1.02), see `HF` in scene.py. With 2.03 the shell jumps to double size.

MOVED: 7.375 -> 7.0, the bull stops and the band bumps up behind him (director's point 2, 04:55)
MOVED: 7.95 -> 7.575, THE BLAST (held until 8.5 as before)
MOVED: 8.5-8.9 -> 8.1-8.6, the stars land
MOVED: 1.75 -> 1.625, the open palm goes up: HALT (it stays up until 2.75)

## Repair of the tug of war, 24 Dec, 06:22 (old version: out/versions/s10_peak). Event times unchanged
- 9.0-9.99: both HOLD the strip: two closed fists each, one ahead of the other, thumb or palm behind it, fingers in front, the paper gathered in folds in the grip; bent arms on the one who is winning, straight arms on the one being pulled. New parts: `bake7.py` -> assets/cut/s10/tug_*.png (own drawing on paint sampled from v82_demons and cloisters_vial_angels), placed by `grips()`, `limb()`, `tugarms()` in scene.py. The angel has a chest, a neckline and clean head edges instead of the grey patch.
- 10.0 the angel's hands spring open; the devil still has the end in his fists and swings it over himself as he falls (10.0, 10.125); 10.25 it lies on his friend's head and his hands are open and empty until 11.0; then the old arms come back (small, during the pull back).
- Paper shadows now also fall on the road and on the devil's body (`S.hr`): the loose grey scraps beside his tail were shadows cut off by the mask of the hole. Still weak: the angel's face is cut close under the chin; the blow is still only one pose after the swing.
