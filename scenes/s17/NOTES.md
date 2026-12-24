# s17 THE BLANK PAGE, Version 2 (24 December, after Solomon's first critique). 33.25 s
Everything below the line "OLD" is the history of version 1 (sources, how the drawings were made). Its code: `scene_v1.py`; its film: `out/versions/s17_v1/`.

**What is new.** The black egg hole is gone. The page is `page_after()` of kit/tear.py: the page of s09 without its picture, with the one tear of the film, embers in it. The camera comes out of the tear and stops in exactly the framing of film 2:28. He has five faces, each held: sad, shock, happy, cry that smiles, calm. No going back and forth.
**Files.** `scene.py` (timing, acting, camera, light, the small ones), `fig17.py` (the Fool's rigs, taken out of the old scene unchanged), `poses.py`, `look.sh` (stills in one job), `bake_border.py` (the border without leaves where the Marotte hops in; `border()` in scene.py mixes it back to the common one between 28.25 and 29.1). `world.py`, `plate.py`, `tears.py` belong to version 1 only.
**Units.** Inside scene.py the old s17 units: page units = these + (-170, +160). The small ones along the edge are in page units.

## What happens when
| s | |
|---|---|
| 0 to 3.6 | near black; out past the last flames, past the torn edge; the whole page |
| 3.6 to 4.6 | the page stands still in the picture of 2:28: rags of the border, broken frame, gold circle, tear, he small beside it |
| 4.6 to 6.2 | closer: he and the tear, his back to us, crown on his head |
| 7.0 to 8.75 | the daisy rises out of the dark and comes down at his knee; the camera goes along to him |
| 9.25 | he turns to it. `sad`, held until 18.75 |
| 10.75 to 13.0 | hand to the crown (on it 11.0), off (11.375), before him (11.75), he looks at it |
| 13.0 to 14.9 | he holds it out over the torn edge (13.375), opens the hand (13.875), it falls and gets small in the dark; the empty hand stays |
| 14.75 to 17.75 | the hand sinks. Nothing. One sigh (15.75). The light in the tear gets lower. The camera draws back |
| 17.75 | one bell: the cock on his cap lifts its head |
| 18.75 | the bell again, nearer: `shock`, small; he turns round (19.25) and stays like that |
| 19.75 to 22.4 | the Marotte hops in over the broken frame, in colour: lands 20.25, lands 21.0, falls 21.125 to 21.5, lies, gets up 22.0 to 22.4 |
| 22.5 | `happy`: he opens his arms, holds them open |
| 23.375 / 23.875 | she jumps / he has her |
| 23.875 to 26.8 | the colour soaks into him from where he holds her |
| 24.375 to 31.25 | `cry` that is a smile. The squeeze, a breath, once more; one tear runs (27.0) |
| 28.1 to 29.25 | the camera draws back |
| 29.5 | behind them paws and claws come over the torn edge |
| 30.25 | six small faces behind them, from the left: hare, cat, worrier, gong monk, dog, cock |
| 31.25 | he and she turn their heads and see them: `calm`. The small ones duck a little (31.6). Held to the end |

## Sound events (seconds in the scene)
| t | what is heard |
|---|---|
| 0.0 | almost nothing: embers, deep, inside |
| 0.3 to 3.6 | air widens as we come out; at about 2.0 the torn edge passes: a dry breath of skin |
| 3.6 to 7.0 | the empty page: only the low embers |
| 7.0 / 8.75 | the daisy rises, one breath of air / it lands at his knee, the softest touch |
| 9.25 | dry paper: he turns to it |
| 10.75 / 11.0 | his sleeve / his fist closes on the crown, small tick |
| 11.375 | the crown comes off his cap |
| 13.0 | sleeve: he holds it out |
| 13.875 | the hand opens. 14.1 a corner of the crown brushes the torn edge (tick). Then nothing: no sound of landing |
| 14.75 to 15.1 | the hand sinks to his knee |
| 15.75 | one sigh, the shoulders go down |
| 14.25 to 17.0 | the embers sink; from 17.0 silence |
| 17.75 | ONE small bell, far away. 17.9 to 18.25 the cock on his cap creaks up |
| 18.75 | the bell, nearer |
| 19.25 | cloth: he turns round |
| 20.25 / 21.0 | the Marotte lands: wood on skin, with bell |
| 21.5 | she falls flat: wood, jangle |
| 22.0 to 22.4 | she scrabbles up |
| 22.5 | sleeves: he opens his arms |
| 23.375 / 23.875 | she jumps / he catches her, a hand closes on wood |
| 23.875 to 26.8 | the colour soaks in: a warm chord that opens |
| 24.4 / 26.4 / 27.3 | squeeze, breath, squeeze |
| 25.7, 27.1 | his thumb strokes her, twice: almost nothing |
| 29.5, 29.625 | claws and paws grip the torn skin, small dry scratches, all together |
| 30.25 to 30.75 | six small ones come up: a soft shuffle, one held breath |
| 31.25 | his head turns, one little bell |
| 31.6 | they duck: tiny gasp. Silence to the end |

---- OLD ----
# s17 THE BLANK PAGE (29.0 s)

Files: `scene.py` (acting, camera, light, timing), `world.py` (the skin, the hole, fibres, dust, shadows; importable), `poses.py` (rest poses, the bending cock's crest), `plate.py` (builds the skin plate), `build_fool.py` (builds the seated Fool as ink and as pigment, the crown, the muddy Marotte, the ones at the edge), `look_fool.py` (pose check on the CPU, no queue), `mont.py`, `round.sh`. Round 2 added `build_turn.py` (the special drawings for the turn, the crown and the embrace; the clean pen for head, ears and tassels), `look_turn.py` (stills of those drawings) and `cpu_poses.py` (flick book of the real acting on the CPU: use this before waiting for the GPU).

Round 3 (24 Dec, direction of 21:51, 23:33 and 23:41) added `build_hug.py` (new pen, new cloth, the embrace, shoes, crest, the busts at the edge; targets `emb sit crest bust back`) and `tears.py` (the torn lines and the worn gold circle, baked into `assets/plates/s17/vellum.png`; the plate without them is `vellum_plain.png`). `assets/cut/s17/_motley0` is a copy of the older card-coloured Fool, so that the arms equal those of the last second. The state before round 3 is in `out/versions/s17_dir2`.

**State, 24 Dec 05:00 (the last round).** Round 5 had been finished in code but never rendered as a whole; this final holds round 5 and the last round. Before the last round: `out/versions/s17_last0` (code, parts, and the video of 00:39, which has neither); older: `s17_dir4`, `s17_dir3`. For the cuts to s16 and s18 see `out/handover/s17_NOTE.txt`.
**After a rebuild with `build_hug.py emb` or `sit` always run `build_arms.py`**: it puts the real arms into `emb_*`, `sit_*` and `turn_line`.

## The critic's round of 05:18 (24 Dec)
Before it: `out/versions/s17_r1_0518` (code, rigs, video). New file `build_dome.py` (targets `dome gap front`); after a rebuild of `turn_line` with `build_arms.py`/`build_turn.py` run `build_dome.py front` again.
- **The embrace** (21.25 to 25.9) is a new pose: his back bends in an arc over the little one (`curl()`, `bend()` in `scene.py`: the finished picture of the two is bent above the waist, whole), cheek on cheek, the loose flap behind its head; the near arm goes right round it and the OPEN shared hand lies behind its neck; only the lower hand is a fist. Inside the hold: squeeze (22.25), breath (22.875), rock (23.25, 23.5), head up (24.25), laughter. By 26.125 everything is as it was, so the last pictures are the old ones.
- **Camera**: wider and lower (1.64 to 1.71 instead of 1.78 to 1.86), feet and hole whole; it stays close until 24.9 (was 24.5), and is back at 25.75 as before.
- **The leap** (20.625 to 21.0): a tilt, a higher arc, his hands come to meet it. Same times.
- **The turn** (direction of 04:55): from 16.625 he has the body of the later views, narrow first, then broad. The turned views (8.0 to 12.75) have its open collar, front and two buttons (`torso_c.png`, the round collar is hidden). The hold with his back to us is untouched.
- **The hood** has a round crown when the crown is off (`others/dome.png`).
- **The gold circle** no longer touches his hat: `vellum_gap.png` until 24.95, then it fades to `vellum.png` during the camera move (25.7). The last frame still has the whole circle, for s18.
- The crown rocks on the edge of the hole (11.875 to 12.125) instead of hanging still.
- MOVED: nothing. Every event is at its old time; first and last frame as before.

## The last round (24 Dec, 04:35): his real forearms
- `build_arms.py` (new) puts the shared arms (pins, fitted sleeves, gold cuffs, closed and open hands, `rig.json` v3) into this scene's three rigs: seated `emb`, `sit`, and the turned view `turn`. In colour they are the shared pictures untouched. In bare ink they are the same shapes, drawn with this scene's own pen, because the shared outline is blotchy beside his face. All private arms, sleeves and fists (`aL_* aR_* armF armN armG armH`) are out of the rigs.
- One new piece, `foreRh`: the ochre sleeve and cuff of his open right hand, without the hand, with pressed folds at the elbow. It is the near arm of the hug: a slim forearm bent at the elbow, a gold cuff, the shared fist round the stick. The large ochre triangle is gone; the blue jacket shows.
- `Fool.reach()` turns shoulder and elbow so that a hand lies on a point. So the fists stay on the stick while he laughs, the hands stay on his knees while he leans, and the same arms go through every pose: no change of arms at 27.25 any more.
- The crown (10.0 to 11.4): the open hand goes up, the fist takes the crown by the front of its rim, he holds it before him and looks at it, draws back, throws, the hand stays open. The face is free the whole time.
- 27.25 to 27.75: the fist lifts the stick out of his lap, sets it down, opens behind it, and it hops away; at 27.875 the hand is closed on the thread.
- The thread runs through his closed fists (`fists()` in `scene.py` paints them once more over it).
- The side of the jacket behind the arm (`flank`) is now in `sit_*` too: no torn edge when he lifts the arm.

## Sources on screen (names as in research/sources)
- `hole_zhl_27r_foot`, `hole_zhl_27r_side` (s17): the real sewn-up hole in the skin of Luzern, ZHB, P 33 4o, f. 27r, about 1200 (e-codices, CC BY-NC 4.0). Hole, needle pricks, skin and ruling. Four small rips were added.
- The Fool, his crown and the Marotte: the shared puppets in `assets/cut/fool`, Cloisters Playing Cards, about 1475-80 (Met, CC0). The back view, the crossed legs and the raised arm are drawn new in the same ink and pigments.
- At the edge: cat paw and head `w102_f078v_cat_cymbal`, cock head and claw `w102_f077v_cock_censer`, rabbit after `w102_f081r_rabbit_belltower` (Walters W.102, CC BY-SA); dog `w102_f075v_dog_bagpipe` (same book). The wing over the edge is the cock's. The Ethiopian angel (W.835) is no longer in this scene: a holy figure must not be one of the monsters.
- The daisy: scene 8's flower, `border_isabella_4v_green` and `border_isabella_276v_strip` (CC0), copied from `assets/cut/s18/daisy.png`.
- Cloth, sleeves and fists of the embrace, and the flake of gold leaf: `deck_knave_nooses` (Cloisters card, CC0), the same scan as his face and jacket (the gold is his belt).

## Decisions
- The outline Fool is his own ink: lines lifted from the card by a black-hat filter, laid on bare skin. Line, pigment and arrival time are three rigs with the same joints, so the colour can soak from the lap outwards at any pose.
- Colour arrives twice: a red wash first, the true pigments a moment behind it. The face blushes instead of turning red (full red looked like a devil); the eyes are last of all.
- The page is darkest during the hold, so that the uncoloured Fool is the palest thing on it. The warmth returns with the Marotte.
- The crown catches on the edge of the hole, hesitates, then goes.
- The camera rests close on the hole, right of centre, so that moving back uncovers the Fool.
- The first frame corrects for the house grade: the page measures (231,219,192) around the dot, 2 levels under #E9DDC0; the corners carry the house vignette (.35), as s16 sets for its own ending.
- Figures: 8 poses a second. Camera, wind, fibres, dust, light and the soaking colour: smooth.

- Round 2: the turn, the open arms, the catch and the embrace are drawn poses, not bent pieces. Rigs `turn` (three quarters from behind, also mirrored for the crown) and `emb` (front, with drawn arms: rest, open, hug). `sit_*` and `crest_col` are untouched because s18 starts from them.
- The bare ink of the head, ears and tassels is drawn with the same pen as the body; the ink lifted from the card was blotchy.
- The camera moves in on him from 15.9 s, so the fall, the fainting and the faces are readable, and has settled again (25.75 s) before the paw arrives.
- In the close shot the paper shadow is thinner and falls down and to the right (`near()`).

- Round 3, the story: he looks left, nobody (6.1). The daisy comes up out of the hole (7.25), he follows it down to his knee (9.1) and looks at it for seven poses. Only then he takes the crown off, looks at it, and throws it in. The hold after it is shorter by the same time; the scene is still 29.0 s and the bell still comes at 15.0.
- Round 3, the embrace: legs, skirt and sleeves in the card's own cloth with a thin, uneven, broken brown line; shoes, tassels and crest with tighter scissors.
- Direction of 00:24: The camera goes closer from 6.9 s (zoom 1.56 at 8.75), stays with him until the crown has gone (12.6), and draws back during the silence (15.25). The page gets a little darker from 6.7 s, so that the daisy, white from its first pose, is the brightest small thing on it.
- Round 5, **the flake:** torn gold leaf seen from four sides (`others/leaf_0..3.png`, glint `star.png`), about twice as large. It rises after the flower, stays on the black until 9.4, slips over the lower lip where the page is dark, never crosses the yellow light, and lies down at 9.875. His hand goes to the gold crown at 10.0, on its last glint.
- Round 5, **the first second:** the page starts as exactly the page of s16's last frame (the house's paper tile at .30, now fixed to the page: `veins` in `world.py`) and turns into this scene's page as we fall. `World.page()` has it off by default, so s16 and s18 are not touched.
- Round 5, **the daisy:** white from its first pose; in the dark hold it is a little whiter, the Fool's paper a little darker (10 percent), and the tassel of his right shoe lies towards us, so that nothing of his clothes touches the flower.
- He no longer pats the Marotte on the back; he shakes with laughter, because both fists are closed.
- Before the thread he and the ones in the hole look at each other: his head turns to them (26.0) and he holds out an open hand (26.125 to 26.75).
- The first colour is gold where he holds the stick, not red all over (it read as blood).
- The page has its skin from frame 0. The house paper tile (`paper`) is off until 1.6 s, because on an empty page it showed as a grid.

## Weak spots
- The crossed legs and the back view are plainer than the parts cut from the card.
- The creatures now have necks and shoulders that sink into the dark, but those are plain; the cat's head lies sideways, as in the manuscript.
- The crossed legs under the hug are plainer than the arms.
- The back view keeps the older, heavier pen, its pleated skirt and its own full sleeves; at 8.0, 12.75 and 16.625 they change with the turn. The turned view still has the pleated skirt.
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
| 8.5, 9.25 | the flake of gold turns in the dark: a tiny glint each time |
| 9.875 | the flake lands beside the flower |
| 10.0 | its last, clearest glint: one tiny high note, as his hand starts for the crown |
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
| 27.25 | sleeve: he lifts the Marotte out of his lap |
| 27.5 | he sets it down: wood on skin, one bell |
| 27.75 / 28.125 | it hops off by itself / lands |
| 28.4 | the thread snaps taut: one clear plucked note, ringing into s18 |

## The hug, last repair (24 December, 06:15)
- 21.125 to 26.125 s: both arms are drawn new for the embrace (`build_peak.py`: `hugR` + thumb `hugT`, `hugL` + hand `hugF`; the far arm stays until 26.875): one bent sleeve each, four separate fingers over the neck of the stick and round its far edge, a closed hand with a thumb below, gold bands without a zigzag. They hang on the chest, so the stick keeps one place in his arms (`HUGS`); the thumb strokes the little one twice (22.4 to 23.6). `look_peak.py` shows the hug in the pixels of `torso.png`.
- The camera goes further left in the hug (22.7 to 24.9 s: x -526 to -532, zoom 1.66 to 1.74), so that the two faces are in the middle and the black hole is cut by the edge of the picture. From 25.75 s the camera is as before. No event moved; first frame identical, last frame the same picture (only compression noise differs).
- The white sliver at the right lower edge of his jacket is toned down in `emb_col/torso.png` only (old one: `torso_0.png`), so it comes back, very small, at 27.875 s when the view `sit` takes over. Not touched: the crossed legs (they must match the last second and s18), and the older arms before 21.125 and after 26.875. Backup: out/versions/s17_peak. After build_arms.py run build_peak.py again.
