# s17 THE BLANK PAGE, version 4 (24 December, round 2 of repairs). 33.25 s
Below the line "OLD" is the history. Version 3 (what the second stranger saw): `out/versions/s17_c1r2/` (code, video, rig files, border17.png). Longest length allowed: 33.25 s; nothing was made longer, the flower at the beginning went out and paid for the holds.

**What the second stranger did not understand, and what is done now**
- *"The world is being lost now."* The picture no longer crumbles while we look. When we come out it is GONE: bare skin and a few rags of old paint that stand still (a gold face, a strip of the wheel, roofs: `rags.png`, `build_r2.py rags`). They are taken away at 8.25, when the close view does not show them; s18 never sees them.
- *Out of the hole too fast.* The torn edge passes at 1.0, the page arrives at 3.25 (was 2.4). Then in to him by 5.0, and his back is alone and still for 1.5 s.
- *The daisy: who sent it, what for?* It does not come at the beginning any more. The HARE brings it: he comes up over the edge with it before his mouth, lays it down at the Fool's knee, and his paw goes back to the edge. So the small ones want something: to be friends. It ends where it always lay; s18 needs no change.
- *The crown.* Camera close (2.12): face, hand and edge, nothing else. He takes it at the BACK of the rim (the face stays free, the elbow goes out), brings it down before his chest, bows his head and looks at it (new eyes `dl` in turn_line: down and to the side, at the crown, 1.4 s), looks up at the hole, holds it out, lets go. Three looks of `sad`: at the hole, at the crown, and with half-shut lids when it is over.
- *The empty hold.* From 14.0 to 16.0 nothing moves and the camera stands.
- *He hears it before we see it.* The first bell is only heard: the cock on his cap lifts its head, alone in the picture (16.125), then his face (16.625). Only with the second bell (17.0) her red head leans in.
- *Bow or fall.* Her foot slips away under her and she goes over BACKWARDS, away from him, flat on her back. He leans over and puts out his hand to her (so he is not frozen for four seconds), she scrambles up.
- *The catch.* The open hand comes down to meet her and closes round the stick: straight arm, the other arm still wide open. No tangle. Then he draws her in.
- *His eyes.* New eyes `dl` (down and to the side): he looks at the hare and her flower, his open hand goes down beside it, he smiles; only in the last 0.6 s he lifts his look to all of them (that is the picture s18 starts from).
- *The director, 15:10, after the first viewing.* (1) The white heart of the tear still burns when we come out through the hole (it wells up 0.3 to 0.75) and goes out before our eyes, 1.05 to 1.55 (`heat()`); the flames run on without a jump, s18 is not touched. (2) The view of the whole page is 0.75 s shorter (it stands 3.25 to 3.75). (3) From behind he has his real arms (`build_r2.py back`): one hand on the ground, the other on the torn edge; no more vase. (4) The tear reaches his cheek at about 25.7 and the camera leaves at 27.25: he stays with us 1.5 s after it (was 0.4).
- *Embers.* The tear burns low from the first moment (.17 to .10 to .03); it lights the small ones violet from below and is back at .25 only with them.
**Broken pictures repaired:** the forearm with the fist has its full length (`foreLh`, `handLh`, in turn_line and emb_line); the arm goes down to his knee with the elbow on one side; nobody shows through the long crack below the hare; the soft leaves in the left margin are gone and the margin is narrower; the leaves of the common border no longer fade in inside the picture (they are switched at 28.125, out of view); the one tear on his cheek is larger, starts at 25.125 and is over before the camera draws back.

**Files.** `scene.py`, `fig17.py`, `poses.py`, `cpu2.py` (flick book on the CPU, no queue: `python scenes/s17/cpu2.py out.jpg 6 22.0:23.5,30.0`), `build_r2.py` (NEW: targets arm eyes border rags; run `arm` again after build_hug / build_arms / build_turn), `place_folk.py`, `build_down.py`, `lost_pic.py`. `bake_border.py` is replaced by `build_r2.py border`.
**Units.** Inside scene.py the old s17 units: page units = these + (-170, +160). The small ones along the edge are in page units.

## What happens when
| s | |
|---|---|
| 0 to 3.25 | near black; the white heart of the tear burns (0.3 to 1.05), we pass the torn edge (1.0), the heart goes out (1.05 to 1.55); the whole page: the tear, the broken gold circle, the frame, bare skin with a few rags of paint; he sits beside it, his back to us, one hand on the torn edge |
| 3.75 to 5.0 | in to him and the tear |
| 5.0 to 6.625 | his back, his hand on the edge. Nothing moves |
| 6.625 / 7.0 to 7.375 | he looks over his shoulder into the tear, `sad` / he turns to it |
| 7.5 to 8.25 | the camera goes close |
| 8.25 / 8.5 / 8.75 | the hand goes up / is on the crown, held / it comes off |
| 9.125 to 10.5 | he holds it before him and looks at it |
| 10.5 to 11.5 | he holds it out over the tear |
| 11.5 to 13.0 | the hand opens; the crown drops, turns, gets small in the dark. The empty hand stays |
| 12.625 to 14.0 | the hand sinks; one sigh (13.0), lids half shut; the light goes almost out; the camera draws back |
| 14.0 to 16.0 | nothing |
| 16.125 | (bell, not seen) the cock on his cap springs up |
| 16.625 | `shock`, small |
| 17.0 | her red head leans in at the left edge and shakes its bells |
| 17.125 to 17.75 | his head, then he turns round to her |
| 17.875 to 19.125 | she hops in, twice (lands 18.5, 19.125); the light begins to come back |
| 19.25 to 19.625 | her foot slips; over backwards; flat. She lies to 20.5 |
| 19.875 | he leans over and puts out his hand to her |
| 20.5 to 20.875 | she gets up |
| 21.0 | `happy`: he opens his arms, holds them open |
| 21.875 / 22.5 / 23.0 / 23.25 | she jumps / his hand closes round her / draws her in / cheek to cheek |
| 23.25 to 25.25 | the colour soaks into him from where he holds her |
| 23.75 to 30.125 | `cry` that is a smile; the squeeze, a breath, once more; one tear runs (25.125 to 27.2) |
| 27.25 to 28.125 | the camera draws back until the lower edge of the tear is in the picture |
| 28.125 / 28.375 | behind them two paws come over the edge / the hare, with the flower |
| 28.875 to 29.375 | he lays it down at the Fool's knee |
| 29.625 | the others, all together: cat, worrier, gong monk, dog, cock |
| 30.125 | he turns his head and sees the hare and the flower: `calm`, still without a smile |
| 30.5 | they duck; the flower stays |
| 31.0 / 31.125 | his open hand goes down beside it / he smiles |
| 31.5 to 32.0 | they come up again. 31.625 to 32.5 the camera draws back to the last picture |
| 32.625 | he lifts his look to all of them. Held |

## Sound events (seconds in the scene)
| t | what is heard |
|---|---|
| 0.0 | almost nothing: deep, inside |
| 0.3 to 1.05 | the fire of the tear, as in scenes 9 and 10, muffled, coming up |
| 1.05 to 1.55 | it goes out: the roar falls into a low ember hum |
| 1.0 to 3.25 | air widens as we come out; at 1.0 the torn edge passes: a dry breath of skin |
| 3.25 to 6.6 | the empty page: only the low embers. (NO crumbling any more. NO daisy here any more) |
| 6.625 / 7.0 | dry paper: his head / he turns to the tear |
| 8.25 / 8.5 | his sleeve / his fist closes on the crown, small tick |
| 8.75 | the crown comes off his cap |
| 10.5 | sleeve: he holds it out |
| 11.5 | the hand opens. 11.75 a corner of the crown brushes the torn edge (tick). Then nothing: no sound of landing |
| 12.625 | the hand sinks to his knee |
| 13.0 | one sigh, the shoulders go down |
| 12.0 to 14.0 | the embers sink; from 14.0 to 16.0 silence |
| 16.0 | the BELL, small, from the left, out of the picture |
| 16.125 to 16.5 | the cock on his cap creaks up |
| 17.0 | the bell again (five quick shakes to 17.5), now we see her |
| 17.375 | cloth: he turns round |
| 17.875 / 18.5 | she jumps / lands: wood on skin, with bell |
| 18.5 / 19.125 | jumps / lands |
| 19.25 | the foot slips: a short scrape |
| 19.625 | she falls flat on her back: wood, jangle, a few crumbs (small bounce 19.75) |
| 19.875 | sleeve: his hand goes out |
| 20.5 to 20.875 | she scrabbles up |
| 21.0 | sleeves: he opens his arms |
| 21.875 / 22.5 | she jumps / his hand closes on wood |
| 23.0 / 23.25 | he draws her in / they touch |
| 23.25 to 25.25 | the colour soaks in: a warm chord that opens (the last wet shine is gone at 26.1) |
| 23.75 / 25.75 / 26.6 | squeeze, breath, squeeze |
| 25.0, 26.4 | his thumb strokes her, twice: almost nothing |
| 28.125, 28.25 | two paws grip the torn skin, small dry scratches |
| 28.375 | the hare comes up: one soft shuffle |
| 29.375 | the flower is laid down: the softest touch |
| 29.5 to 30.125 | the others' paws, then the others: a soft shuffle, one held breath |
| 30.125 | his head turns, one little bell |
| 30.5 | they duck: tiny gasp, all together |
| 31.0 | sleeve: his hand goes down |
| 31.5 | they come up again, very softly. Silence to the end |

## Known
- The dark wedge at the left edge: seen once, in one still of 15:24 (26.60 s, a flat triangle with the pattern of the flames in it). CAUSE NOT FOUND. The guess was: old small copies (mipmaps) of the flames in a pool layer that is used again, and `plain(g)` was put in against that. Tested at 19:45: the same 35 stills with and without `plain(g)` are the same in the left strip of the five compared, and the wedge comes back in neither. So `plain(g)` does no harm but is not proven to cure anything. The final of 16:06 was measured frame by frame in the left margin (13.9 to 27.3 s): no wedge. After any new render of s17 look at the left margin between 23.5 and 28 again.
- The kneeling and the sitting body are still two drawings; the turn between them is narrow poses, not a real rotation; the limp crest is not drawn in the side view.
- Four of the six small ones are partly hidden by the curled sill at the bottom.

---- VERSION 3 (round 1), what was said then ----
**What the stranger did not understand, and what is done now**
- *A picture is missing from this page.* When we come out of the tear the picture of scene 9 (tower, wheels of heaven, town) is still on the skin, pale; it crumbles away while we look (3.3 to 4.0). `lost_pic.py` renders it with scene 9's own code, `ghost()` draws it between the page and the tear. s18 does not see it.
- *What wakes him.* She comes in first: her red head leans in at the edge of the picture and she shakes her bells, twice; a few pen strokes stand round her head, like a scribe's drawing of a sound. We see the bell before he hears it. She stays in sight until she hops.
- *Bow, faint or fall.* She lands, sways forward, back, forward, and then falls slowly across the broken frame, the tip of her cap just touching the tassel of his shoe; crumbs of paint jump up; she lies there a good half second with a shocked face. His head follows her down and up.
- *The catch.* She flies five poses, he stands still with open arms; then he HAS her at the end of both arms (0.5 s), then he draws her in.
- *The flower.* It lands, and that is what makes him look over his shoulder and turn round; he looks at it, and then he takes the crown off.
- *The crown.* He holds it at arm's length before his eyes, clear of cheek and tassels, over the dark. The hand opens, the crown drops away UNDER it and takes 1.4 s to vanish in the middle of the black.
- *The light goes out.* The tear sinks to .05 (was .13), the page gets much darker; it comes back with her.
- *Frightened, not frightening.* Only eyes, ears and horns look over the torn edge, paws hang over it (what lies inside the opening is masked: no cut arms any more). Teeth are behind the edge. First the hare, alone; then the others, all together. He sees them, they DUCK; he smiles and lowers his hand; they come up again.
**Broken pictures repaired:** turns from back to side and from kneeling to sitting have in-between poses, and the head goes first. The limp crest (pale lump) is not drawn in the side view. The lowered arm in colour is cut from the same sleeve as the hugging arm (`build_down.py`: armR, foreRo, and the chin without white paper; old pictures in `out/versions/s17_c1r1/emb_col`; run it again after build_arms.py or build_peak.py).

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

# Temporary sound, round 1 (24 December, for the 33.25 s version)
audio/cues/s17.json, 34 lines, 25 hits. The table before: out/versions/cues_before/s17.json. Measured, not heard by a person.
**What plays.** Place: the hole breathes from -0.3 to 1.3 s past the cut, the same draught as in s11 and s13, one slow breath about every four seconds; muffled while we are inside, open from 1.5. The colours flare 0.6 to 1.1 and go out by 1.35; under them, at 1.0, the ghost of the tear of s09 (`syn:rip`, same k, very soft). He looks round 6.625; crown 8.5, 8.75; the hand opens 11.5; a tick on the torn edge 11.75; no landing; one sigh 13.0. Bell 16.0 (outside the picture), 17.0; hops 18.5, 19.125; flat 19.625; up 20.5; his arms 21.0; she jumps 21.85; his hand closes 22.5. Two paws 28.125, the hare 28.4, the flower 29.375, the others 29.625, they duck 30.5, and come up again 31.5.
**The silence.** 14.0 to 15.95: only the hole, about -50 dB. There is no music at all before 23.1.
**For a composer.** One warm chord on G from 23.1; it steps back when they look at each other (30.1 to 31.0) and warms once more with his smile. Her tune on one gut string (the one of s07) from 23.5, slow: seven notes, and the last one, which would fall on 28.12, does not come: there the two paws are on the edge. In the older plan the tune ended here for the first time; docs/SOUND_TEMP.md keeps the last note for the end. If the hug wants it after all: take `upto` and `len` out of that cue. The loudest hit is his hand closing round her, 22.5.
