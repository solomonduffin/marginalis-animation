# s17 THE BLANK PAGE (29.0 s)

Files: `scene.py` (acting, camera, light, timing), `world.py` (the skin, the hole, fibres, dust, shadows; importable), `poses.py` (rest poses, the bending cock's crest), `plate.py` (builds the skin plate), `build_fool.py` (builds the seated Fool as ink and as pigment, the crown, the muddy Marotte, the ones at the edge), `look_fool.py` (pose check on the CPU, no queue), `mont.py`, `round.sh`. Round 2 added `build_turn.py` (the special drawings for the turn, the crown and the embrace; the clean pen for head, ears and tassels), `look_turn.py` (stills of those drawings) and `cpu_poses.py` (flick book of the real acting on the CPU: use this before waiting for the GPU).

Round 3 (24 Dec, direction of 21:51, 23:33 and 23:41) added `build_hug.py` (new pen, new cloth, the embrace, shoes, crest, the busts at the edge; targets `emb sit crest bust back`) and `tears.py` (the torn lines and the worn gold circle, baked into `assets/plates/s17/vellum.png`; the plate without them is `vellum_plain.png`). `assets/cut/s17/_motley0` is a copy of the older card-coloured Fool, so that the arms equal those of the last second. The state before round 3 is in `out/versions/s17_dir2`.

**State, 24 Dec 00:40:** finished. `out/scenes/s17.mp4` rendered 00:39, 696 frames, 29.0 s. Version before the direction of 00:24: `out/versions/s17_dir3`. For the cuts to s16 and s18 see `out/handover/s17_NOTE.txt`; both cuts were compared with s16's video of 00:30 and s18's of 00:34. `build_hug.py sit` writes `sit2_*`; copy it over `sit_*` by hand after a rebuild, because s18 reads `sit_*`.

**Pause, 24 Dec 00:46 (round 5):**
- Done: nothing changed yet; code and video are the finished state of 00:39.
- Half done: nothing.
- Next: gold flake larger, with a glint and a path away from the yellow light; near sleeve of the hug with cloth and folds, smaller fists; the change of arms at 27.0-27.5; parchment at frame 0 as in s16's last frame; daisy white from its first pose and clear of his costume 12.75-16.6.

## Sources on screen (names as in research/sources)
- `hole_zhl_27r_foot`, `hole_zhl_27r_side` (s17): the real sewn-up hole in the skin of Luzern, ZHB, P 33 4o, f. 27r, about 1200 (e-codices, CC BY-NC 4.0). Hole, needle pricks, skin and ruling. Four small rips were added.
- The Fool, his crown and the Marotte: the shared puppets in `assets/cut/fool`, Cloisters Playing Cards, about 1475-80 (Met, CC0). The back view, the crossed legs and the raised arm are drawn new in the same ink and pigments.
- At the edge: cat paw and head `w102_f078v_cat_cymbal`, cock head and claw `w102_f077v_cock_censer`, rabbit after `w102_f081r_rabbit_belltower` (Walters W.102, CC BY-SA); dog `w102_f075v_dog_bagpipe` (same book). The wing over the edge is the cock's. The Ethiopian angel (W.835) is no longer in this scene: a holy figure must not be one of the monsters.
- The daisy: scene 8's flower, `border_isabella_4v_green` and `border_isabella_276v_strip` (CC0), copied from `assets/cut/s18/daisy.png`.
- Cloth and fists of the embrace: `deck_knave_nooses` (Cloisters card, CC0), the same scan as his face and jacket.

## Decisions
- The outline Fool is his own ink: lines lifted from the card by a black-hat filter, laid on bare skin. Line, pigment and arrival time are three rigs with the same joints, so the colour can soak from the lap outwards at any pose.
- Colour arrives twice: a red wash first, the true pigments a moment behind it. The face blushes instead of turning red (full red looked like a devil); the eyes are last of all.
- The page is darkest during the hold, so that the uncoloured Fool is the palest thing on it. The warmth returns with the Marotte.
- The crown catches on the edge of the hole, hesitates, then goes.
- The camera rests close on the hole, right of centre, so that moving back uncovers the Fool.
- The first frame corrects for the house grade: the page measures (231,219,192) around the dot, 2 levels under #E9DDC0; the corners carry the house vignette (.35), as s16 sets for its own ending.
- Figures: 8 poses a second. Camera, wind, fibres, dust, light and the soaking colour: smooth.

- Round 2: the turn, the open arms, the catch and the embrace are drawn poses, not bent pieces. Rigs `turn` (three quarters from behind, also mirrored for the crown) and `emb` (front, with drawn arms: rest, open, hug). `sit_*` and `crest_col` are untouched because s18 starts from them. The card's own arms return at 27.25, when he takes the thread, so the last second is unchanged.
- The bare ink of the head, ears and tassels is drawn with the same pen as the body; the ink lifted from the card was blotchy.
- The camera moves in on him from 15.9 s, so the fall, the fainting and the faces are readable, and has settled again (25.75 s) before the paw arrives.
- In the close shot the paper shadow is thinner and falls down and to the right (`near()`).

- Round 3, the story: he looks left, nobody (6.1). The daisy comes up out of the hole (7.25), he follows it down to his knee (9.1) and looks at it for seven poses. Only then he takes the crown off, looks at it, and throws it in. The hold after it is shorter by the same time; the scene is still 29.0 s and the bell still comes at 15.0.
- Round 3, the embrace: near arm bent round the stick, both fists cut from the card and closed round the wood; legs, skirt and sleeves in the card's own cloth with a thin, uneven, broken brown line; shoes, tassels and crest with tighter scissors. `sit_*` has the same joints as before but the new legs and skirt, so nothing changes at 27.25 except the arms he moves.
- Direction of 00:24: the near sleeve is a bent forearm with a fold at the elbow and a blue cuff before the fist, about half the old area. The camera goes closer from 6.9 s (zoom 1.56 at 8.75), stays with him until the crown has gone (12.6), and draws back during the silence (15.25). The page gets a little darker from 6.7 s, so that the daisy, white from its first pose, is the brightest small thing on it.
- He no longer pats the Marotte on the back; he shakes with laughter, because both fists are closed.
- Before the thread he and the ones in the hole look at each other: his head turns to them (26.0) and he holds out an open hand (26.125 to 26.75).
- The first colour is gold where he holds the stick, not red all over (it read as blood).
- The page has its skin from frame 0. The house paper tile (`paper`) is off until 1.6 s, because on an empty page it showed as a grid.

## Weak spots
- The crossed legs and the back view are plainer than the parts cut from the card.
- The creatures now have necks and shoulders that sink into the dark, but those are plain; the cat's head lies sideways, as in the manuscript.
- At 27.25 s the arms still change from the drawn to the card's own sleeves; cloth and colour now agree and the hand lies open under the stick first.
- The back view keeps the older, heavier pen.
- While he lifts the crown (10.0 to 10.4) the sleeve covers part of his face.
- The left hand is one fixed cut from the card: it rests on the thread, it does not close round it.
- The look over the shoulder uses the card's three-quarter face, so the head turns less than a real one would.
- The four rips added to the hole are a little regular.

## For s18 (same set)
`sys.path.insert(0,'scenes/s17'); from world import World,GY`; `W=World(S)`; `S.camera(-292,16,0,1)`; `W.page(t,group,**L)` with L = `{'night': 1.0, 'dark': (0.46, 0.32, 0.165), 'warm': (1.26, 1.0, 0.85), 'pool': (-380.0, -60, 990.0, 620.0), 'glow': (-480, 20, 430, 0.55)}`; `W.fibres(t)`; `W.dust(t)`. Hole centre is world (0,0), the ruled line is y=212, the Fool sits at x=-470 (450 tall), the Marotte stands at x=-1010 (358 tall). The last frame is `out/handover/s17_last.png`.

## Sound cues (seconds in the scene)
| t | cue |
|---|---|
| 0.0-0.3 | nothing at all |
| 0.3-3.3 | air, rising slowly, low; the draught through the hole |
| 6.1 | dry paper: he looks left, nobody |
| 7.25 | the daisy rises in the hole: almost nothing, one breath of air |
| 7.6, 8.0 | dry paper: his head turns, then he turns to it |
| 9.125 | the daisy lands at his knee, the softest touch |
| 9.9 | the flake of gold lands: one tiny high glint |
| 10.0-10.4 | his hand goes to the crown / it is lifted off, a small dry tick at 10.375 |
| 11.375 | he throws the crown |
| 11.875 | it catches on the edge (tick) |
| 12.25-12.6 | it slips in; no sound of landing, ever |
| 12.75-15.0 | the hold: only wind, thinner and thinner; he sighs 13.5-14.5 |
| 15.0 | one small bell |
| 16.0 | the bell again, nearer |
| 17.1, 17.75 | the Marotte lands: wood on skin, with bell |
| 18.4 | it falls flat, bell jangle; small bounce 18.5 |
| 19.0-19.25 | scrabble, up |
| 20.0 | lands, stops |
| 20.25 | sleeves: he opens his arms |
| 20.6 / 21.1 | leaps / he catches it, a hand closes on the wood |
| 21.1-23.9 | the colour soaks in: a warm chord that opens |
| 23.6 | he closes his eyes; opens them 23.9 |
| 24.4-25.8 | he laughs or cries, shaking (the pats on the back are gone) |
| 25.75 | a paw slaps over the edge |
| 26.125 | sleeve: he holds out an open hand to them |
| 26.25 | wing-tip, rustle |
| 26.75 | claw, scratch |
| 26.625, 27.0 | it shakes the silk loose / his hand takes the end |
| 27.25 / 27.75 | the Marotte hops off / lands |
| 28.4 | the thread snaps taut: one clear plucked note, ringing into s18 |
