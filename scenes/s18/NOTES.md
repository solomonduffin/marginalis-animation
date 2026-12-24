# s18 THE MENDING (30.0 s since the new direction of 21:51; the 28 s version is kept as out/preview/s18_28s_final.mp4)

## Files
`scene.py` (time table, camera, acting, the sewing, the paint-in) - `layout.py` (where everything lives on the page; path of the vine) - `pagecast.py` (31 small people and props of the finished border, arrivals and 4 second life loops) - `skin.py` (s17's vellum inside the whole sheet, a hole that can be pulled shut) - `val18.py` (scene 02's valley as one picture, through its own `draw_valley`) - `handover.py` (page_full, page_full_clean, page_alive for s19) - `mini.py`, `props.py`, `goldie.py`, `cut1/cut2.json` (bakes, run once) - `batch.py` (several checks in one turn of the queue) - `times18.py` (prints every exact time) - `pen.py` (the under-drawing of the valley: `shot`, then `line`; bakes assets/cut/s18/pen.png) - `cpu18.py`, `cpus.py`, `cpuval.py`, `lookplan.py` (pictures without the GPU queue) - `acts18.py` (the arrivals that are acted, pose by pose, and how the vine sinks under them) - `heal.py` (bakes assets/plates/s18/vellum_healed.png: the whole skin after the mending, no hole, no needle holes) - `unwrite.py` (paints readable signs out of two small puppets, run once after mini.py).

## Two coordinate systems
Page units (kit/page.py: 0,0 = middle of the picture frame) and s17's units (0,0 = middle of the hole). page = (370,772) + w. The hole's lowest corner is therefore s19's last pinhole at (385,979).

## Two clocks
Times below are film time. Inside `draw` the vine, the arrivals and everything after them run on `warp(t)`: the inner clock nearly stands still while the Fool chooses (12.2-16), slows down twice in the race (19.25-19.8 where the winged heads settle, 21.95-22.4 where the ring closes) and runs exactly 2 s behind from 22.95 to the end. Constants from RUN on (END, FLESH, SNIFF, OUT, REST) are inner time. `times18.py` prints everything in film time.

## Timing (as in the final of 00:34)
| s | what |
|---|---|
| 0.0-0.125 | s17's last picture, thread taut. The first move comes at 0.125 (no more than .7 s of stillness across the cut) |
| 0.25-1.25 | **first help.** His OPEN hand goes into the hole; the rabbit takes it (.5), is pulled up and over the edge (.75-1.0), set down (1.125), hops off behind him. The other faces wait in the hole; each stays until its owner comes out (cat 1.0, cock 1.375, dog 1.5) |
| 1.0-2.75 | the others climb out past his open hand, one every eighth or quarter of a second; the polyhedron without any fuss at 1.55-3.2 |
| 2.375-3.5 | **second help.** One is left, small, at the bottom: "who, me?" He holds out his hand (2.5-2.875), it takes it (3.0), up, out, set down 3.375 |
| 3.0-3.5 | the Marotte, who waited beside him, runs across in front, picks up the daisy at his knee (3.375) and is the needle |
| 3.5-5.875 | she laces the hole like a shoe, 20 pricks, one every eighth; the Fool's tongue is out. 5.375 the daisy goes into the seam |
| 5.875 / 6.25 / 6.625 | heave, heave, HEAVE; 6.75 it snaps shut, they fall over. The torn lines and the gold trace of his circle heal between 6.75 and 10.5 |
| **7.5-8.25** | **THEY ARE SAFE.** His open hand lies on the closed seam (7.625); everybody looks at it and nobody moves for five poses |
| 8.25-9.25 | awkward. 8.375 the cat looks at us, 8.4 a rabbit does, 8.625 it blinks |
| 9.25-9.9 | the loose end lifts its head |
| 9.95 / 10.3 / 10.5 | a leaf / a second leaf / a bud, over his open hand |
| 10.75 | the thread runs, turns green; the Marotte rides the tip |
| 10.9-11.9 | the golden line closes round the empty middle; the Fool follows it with his eyes |
| 11.3-13.6 | the snail comes crawling along the branch from the left, behind the others, and stops |
| **12.0-16.5** | **THE CHOICE.** 12.0 he gets up, 12.25 one leg high over the line, 12.375 the foot stands on it, 12.5 up, 12.625 he lands inside the empty picture, 12.875 looks out to the left under his hand, 13.5 to the right. 14.125 opens his hands: nobody. 14.5 looks down over the line at the others; the snail looks up. 15.0 he smiles and holds his hand down to it. 15.375 crouches, looks at US and laughs (four poses, to 15.875), 15.625 leaps, getting as small as the others, 15.875 laughs down at the snail, 16.0 lands on the snail, 16.5 sits down in the margin |
| 13.5-14.4 | the polyhedron finds its place in the margin: the initial O opens round it |
| **16.5-18.5** | **close shot 1, lower left corner.** The green one climbs the big leaf hand over hand (16.375-16.75). The dark rabbit crouches (16.75-17.0), leaps (17.125), lands on the stem (17.625): it sinks, throws him up again (17.75), he looks at us (17.875), is pleased (18.125). The golden rabbit ducks as he flies over him |
| **18.5-20.0** | **close shot 2, along the top.** The gold sun opens like a flower as the tip goes by (18.625-19.0); the winged head with the halo comes up from below, spreads its wings (19.375), alights (19.5, the scroll gives way), folds them (19.75) |
| **20.0-21.4** | **close shot 3, right side.** The cat crouches (20.125-20.25), jumps (20.375), hangs from the blue leaf and swings (20.5-20.875), climbs up (21.0-21.125), stands (21.25) and looks at us |
| **21.45-22.9** | down to the seam: the giant takes a run (21.875-22.125), sits down in the scroll (22.375), the whole vine sinks, the two small ones beside him fly up (22.5) and land (22.75) |
| 23-27.4 | everybody else sits down while we look at the picture: we find them when the camera goes back |
| 22.85-23.85 | the Marotte hops off the tip and home to her Fool |
| 22.6-25.1 | the valley paints itself in: pen, flat colour in broad strokes, finish |
| 25.0-25.9 | the gold leaves the poet from the hat down and his robe is BLUE again, as in scene 8 (puppet assets/cut/cast/poet_rig); 25.75-27.1 he sniffs the daisy, long, and is pleased |
| 27.45-29.1 | back to the whole page; 27.75-29.75 the Fool in the margin puts his head back and looks up at the picture; the pinhole starts to shine; hold to 30.0 |

## Sound cues (exact, film time)
- **First help**: .125 the thread goes slack, .25 cloth, .5 a small hand in a hand (soft clap), .75-1.0 one strain upwards, 1.125 two feet on vellum, a breath.
- **Pops out of the hole** (cork, small to large): 1.0 cat, 1.25 oni (deep), 1.375 cock, 1.5 dog, 1.625 rabbit, 1.75, 1.875, 2.0 demons, 2.125 giant (deepest), 2.125, 2.25 two winged heads (wings, no pop). Each lands .25 to .75 later with a hop on vellum. 1.55-3.2 the polyhedron: one clean sine, no attack.
- **Second help**: 2.375-2.875 quiet, one tiny questioning sound at 2.5; 3.0 the hand; 3.125-3.25 strain; 3.375 feet, relief. 3.375 one more pop (the grey demon who helps to pull).
- **Marotte** runs 3.125, 3.25, 3.375 (three taps); 3.375 the daisy is picked up: one small bright pluck.
- **Needle** (leather prick and thread zip): every .125 from 3.5 to 5.875. The zips rise in pitch. **Daisy sewn in** 5.375: the same bright pluck.
- **Heave** (rope creak and three groans): 5.875, 6.25, 6.625. **Snap** 6.75 (drum, thread twang). 7.0 bodies on vellum, 7.13-7.4 the loose end drops.
- **They are safe** 7.625: a palm laid on skin, very soft. 7.625-8.25 one long breath of the whole company, warm, nothing else.
- **Silence** 8.25-9.25. One cough about 8.3; the blink at 8.625 may click.
- **Thread** 9.375 small creak, 9.625-10.0 rising stretch. **Leaf** 9.95 pop, **leaf** 10.3 pop, **bud** 10.5 smaller pop. **RUN 10.75**: the music starts, softly. 10.9-11.9 pen and burnisher along the golden line, closing with a small click.
- **THE CHOICE**: 12.0 cloth and a knee, 12.375 one foot on the line, 12.625 both feet land with an echo (an empty room). 12.875-14.0 the empty room; 13.5 he turns (sleeve). 14.125 a tiny fanfare on nothing, its echo dies by 14.5. 14.5 silence; 14.625 the snail, one soft wet sound. 15.0 warm. 15.375 he laughs, short and bright, with no voice (bells of his cap). 15.625 leap (whoosh going up in pitch as he gets smaller), 16.0 a plop on the shell, 16.5 he sits. HERE the music opens up.
- **Snail** crawling 11.3-13.6: soft, slow, under the pen.
- **Race** 16.2-22.6: growing vine (rustle, bells per bezant), breathing out at 19.4-20.0 and 21.4-22.0. Rabbits hop 15.875-16.5. **Green one** in the leaves 16.625, 16.75. **Rabbit**: leap 17.125, lands 17.625 (stem creaks, springs back 17.75, settles 18.0). Cut 18.5. **Sun** 18.625-19.0 (gong, soft). **Winged head**: wings 18.9-19.375, alights 19.5 (soft creak), wings folded 19.75. Cut 20.0. **Cat**: jump 20.375, claws in the leaf 20.5 (tear of cloth), swings 20.625, 20.75, 20.875, up 21.0, stands 21.25. **Giant**: three heavy steps 21.875, 22.0, 22.125, jump 22.25, SITS 22.375 (deep, the whole vine groans), the two small ones: squeak 22.5, land 22.75. Nobody else lands on screen any more.
- **The ring closes 22.6**: chord. 22.85-23.85 three small hops of the Marotte.
- **Paint** 22.6-25.1: a scratching pen, then from 23.0 ten broad wet strokes from the top down, alternately left to right and back, about .2 apart.
- **Flesh** 25.0-25.9 gold flakes (thin foil). **Sniff** 25.75 draws back, 25.9-26.15 the sniff, 27.0 breath out.
- 27.45-29.1 camera goes back, room tone of the wood desk returns; from 27.7 the pinhole's very high thin tone fades in (s19 has it from its first frame).

## Sources on screen
The little gold angel is scene 13's puppet (assets/cut/s13/little_gold) with a closed eye painted on; credit as in scenes/s13/NOTES.md. Everything in the cast sheets docs/cast/*.md (credits there: Bodleian Douce 134 and Ormesby Psalter CC BY-NC; Walters W.102, W.90 CC BY-SA, W.659 CC BY-NC-SA; Getty, Met, Cleveland CC0). New here: Hours of Charles the Noble f. 24r and 123r (Cleveland, CC0: the birds), Jamnitzer, Perspectiva Corporum Regularium 1568 (Getty, public domain: the fruit), Cloisters Playing Cards (Met, CC0: the rabbits' hands of cards), plus the plates of s02, s08 (flower), s17 and scenes/s19/margin.py.

## Decisions
- The open hand: `handto(p)` says where his palm is, `handik()` turns shoulder and elbow to it; who is helped hangs on `S.palm` (`helped()`), so the grip is always exact.
- The faces in the hole are s17's own (`others()`), drawn through `Few`, which leaves out those who are out already. The daisy at his knee is s17's `daisy()` until 3.375.
- The choice is a list of poses, `ACT`: one line per pose.
- The rock tower behind the poet (s02's plane `patmos`) is left out here, it read as a big brown lump in the middle of a held picture. The cloud of s02 (`back`) is switched off, so the sheep are cream.
- The final page was composed first. Creatures sit INSIDE the scrolls (inhabited vine), so the border stays dense and they can still be read.
- The foot of the page is s19's own Margin module, so the cut is the same picture by construction.
- The living-religion figures only fly, stand or look on; nobody makes a joke of them. The little angel stands upright in the leaves; the two winged elephants are gone (a sheep and a bull of the same family sit there).
- His arms are the shared ones everywhere: `realarms()` puts the fitted sleeves, cuffs and hands of the kit's Fool on the seated one of s17 (in memory, s17's files are not touched).
- `REACT`: what the company does with its faces at the first leaf, the golden line, the step into the picture, the leap; `start()`: the small jump at the first leaf and the throw when he lands on the snail (16.0).

## Weak spots
- At full page the small acting is only a shimmer; it is there for scene 19's closer camera.
- The Fool leaves the sitting puppet of s17 for the standing one of the kit when he gets up at 12.0: same head, body and arms, but only one crouching pose lies between them.
- The light at the foot of the seam (27.7-30) belongs to scene 19 (`Margin.glow`), so do the brush and his arms in the margin after 16.5.
- When he turns to look the other way (13.5) the whole puppet is mirrored, so blue and ochre change sides.
- The two who are helped are small beside him; the hand covers part of the rabbit's paw.
- pen.png is one still of the valley: people who have moved a few pixels since do not sit exactly on their lines. If s02 changes the valley, run pen.py again.
- The valley comes live from scenes/s02: if s02 changes its planes or its people, look at 23-27 again.

## The last round (24 December, 04:35-05:20)
- Found half done from 01:24: from 8.5 s to the end a black hole stood behind the lacing (the healed skin was looked up at a place where s17's plate has a hole). Repaired with `heal.py`; the smeared vellum beside the seam is gone too.
- The clocks of the three close shots: `_cA`, `_cB`, `_cC` in scene.py; in shot 3 the vine is ahead of the cat, so that it fills the frame.
- The pinhole and its light, the brush and his arms on the branch are scene 19's. `LookUp` puts the brush into the new hand as long as scenes/s19/margin.py still holds it at the old place (292,432); when s19 corrects it, this one stops by itself.
- scenes/s17/scene.py is loaded live (pose and faces at 0-0.125 s): if s17 changes its last pose, look at the first frame here.
- LAST FRAME: camera, light and places are as before, but details in it changed (blue robe, upright angel, sheep and bull for the elephants, brush in the hand, cleaner squiggles). s19 loads this page live, so it must be rendered again after this version, otherwise these details jump at the cut.
- out/handover/page_full*.png and page_alive are older than this version (nobody loads them live).

MOVED (against the list of 00:35; only arrivals in the border, 16.2-22.6; everything before 16.2 and from 22.6 on is where it was):
MOVED: 16.8 -> 17.125 leap, 17.625 landing, the dark rabbit (stem creaks and springs back 17.75)
MOVED: 16.9 -> 16.625 and 16.75, the small green one climbs the leaf
MOVED: 19.15 -> 18.625-19.0, the gold sun opens (gong, soft)
MOVED: 19.1 and 20.0 -> 19.5, one winged head alights (the other sits there already)
MOVED: 21.1 -> 20.375 jump, 20.5 claws in the leaf, 21.0 climbs, 21.25 stands, the cat
MOVED: 22.1 and 22.4 -> 22.375 the giant sits down, 22.5 two small ones thrown up, 22.75 they land
MOVED: no landing is seen any more for nurikabe, laundry, angel, cards, cock, oni, codex god, simurgh, birdhouses, birds, cloak ghost, tengu, fruit, elephants, lantern, long neck, pig, dog, snail knight, spear rabbit, sulker, hellmouth: silent, they are found at 27.45-29.1
MOVED: picture cuts (no sound needed) at 18.5 and 20.0


## Round 2 of the gauntlet (24 December, 05:21-). Everything below holds over the tables above
**Clocks.** Up to 20.0 as before. From 20.0 the vine, the painting-in and the acted arrivals run D = 1.0 s ahead (`S.tv`), people's loops, valley and scene 19's foot of the page run on film time - 2 as before (so the cut to s19 fits).
**The border is one design now.** `layout.py`: one family of leaves (list OUT = what is no longer used: scissor edges, grey smears), 18 big curls, no pen squiggles, gold only near a stem; `vines()` paints the foliage one step quieter than the people. `pagecast.py`: only those who climbed out of the hole, one to a curl, plus the gold sun, the little angel (now top right, far from the gong spirit), the snail knight and two birds; three curls hold only a flower. The plan is kept in assets/cut/s18/vine_*.pkl.
**The seam** (`pucker`, `Pull`): when the thread is pulled tight the seam also gets shorter from the top, so it ends below the golden line. Its foot is one round loop that runs on as the vine; the green end of the vine slips under that loop.
**The pinhole** of scene 19 is not there before its light (29.47 s), so nothing black is ever seen at the seam.
**Hands**: the new closed hands (kit.hands.fists) from the first move at 0.125 on; for the three frames before it the old ones stand (`S.hands`), because scene 17's final of 05:37 still ends on them. When s17 has the new ones: use `S.hands[1]` always.
**Table**: scene 19's own (`Margin.desk`).
**Leaves**: assets/cut/s18/atlas18.png (leafedge.py) is the page kit's atlas with the straight scissor edges worn into a painted outline; only `vines()` uses it.
**Scene 19 must be rendered again after this one**: it draws this page live (border, seam, people), otherwise the page changes at the cut.

MOVED: 1.25 -> 1.25-1.875 the gong spirit, lifted out on his open hand (1.375 grip, 1.5 pull, 1.625-1.75 held up in the clear), hops over the hole 1.875, lands 2.75
MOVED: 2.125 -> 1.875-2.5 the winged head with the halo (2.0 hand under it, 2.125 up, 2.25-2.375 held, wings open 2.25), flies 2.5
MOVED: 1.0 -> 2.5 cat; 1.375 -> 2.625 cock; 1.5 -> 2.75 dog; 1.625 -> 2.625 second rabbit; 2.125 -> 2.75 giant; 1.75 -> 2.875 and 2.0 -> 2.875 two demons; 2.125 -> 3.0 and 1.875 -> 3.0 two more; 2.25 -> 2.875 second winged head: they tumble out together, one long cork-pop roll 2.5-3.1
MOVED: 2.375-3.375 -> gone, the "second help" of the small green one; he comes out by himself 3.125
MOVED: 1.55-3.2 -> 2.5-3.75 the polyhedron
MOVED: 14.5 new: the two rabbits and the Marotte lift their heads and look up at him (one soft hop), held to the leap at 15.625
MOVED: 20.375-21.25 -> gone, the cat in the leaf. Cut at 20.0 stays, now straight to the giant
MOVED: 21.875/22.0/22.125 -> 20.875/21.0/21.125 giant's steps; 22.25 -> 21.25 jump; 22.375 -> 21.375 SITS; 22.5 -> 21.5 squeak; 22.75 -> 21.75 they land
MOVED: 22.6 -> 21.6 the ring closes, chord; 22.85-23.85 -> 21.85-22.85 three hops of the Marotte
MOVED: 22.6-25.1 -> 21.6-24.1 paint (broad strokes from 22.0). The hat-and-beam joke stays at 24.0-24.75 and is now seen on the finished picture
MOVED: 25.0-25.9 -> 24.5-25.375 flesh (gold flakes); 25.75 -> 25.375 draws back; 25.9-26.15 -> 25.5-25.75 the sniff; 27.0 -> 26.75 breath out
MOVED: 27.45-29.1 -> 26.7-28.1 camera goes back; 28.1-29.4 the finished page, still; 27.7 -> 29.45 the pinhole opens as a point of gold light, full at 29.95, thin tone with it

## The last touch (24 December, 09:33-)
- **Who frees the golden poet.** `helper18.py`: the Fool's own hand (arm, sleeve and closed hand of scene 19's puppet, `S.mgfool`) with his brush, its tip blue (assets/cut/s18/brush_blue.png, the brush of scene 19), comes up from the lower edge at 24.125, touches the hem at 24.375, and from 24.5 the blue spreads from the tip: four touches (`SPOTS`: 24.5 hem, 24.75, 25.0, 25.125), each a spot that grows pose by pose; the hand follows (`ROWS`), all blue at 25.25, the brush is out of the picture at 25.625. Before, the gold fell off from the hat down by itself. `val18.poet` takes the spots from `S.blots` (nothing before 24.5; the finished page and fullpage() get none).
- **The gold circle behind the hat**: the page with the hole is now assets/plates/s17/vellum_gap.png (`N.W.plate` in setup), without the piece that ran behind the tip of the hat. First frame: only that spot has changed. Scene 17 must use the same plate. The last frame is as it was.
- The state before is in out/versions/s18_touch (code and video).

MOVED: nothing (the flesh stays 24.5-25.375, now from the hem up). NEW for the sound: 24.125 the brush comes up, 24.375 touches the hem (small wet touch), further touches 24.75, 25.0, 25.125, gone at 25.625

## The child comes home, and the scar (24 December, 10:01-)
- **The wall child of scene 4** (`child18.py`; pictures `wallchild.py` -> assets/cut/s18/wall_*.png: the paint of assets/cut/s04, on paper with a cream edge, once grey, once red, with a painted smile). It is the LAST one he lifts out: 2.75 its eyes in the dark, 3.0 it takes his hand, 3.25-3.5 it hangs on his hand in front of the black hole, 3.75 set down at his knee. Where his hand and the red thread touch it the red comes back: 3.75 hand, 3.875 head and chest, 4.0-4.125 all of it, a hop. It pulls with them, falls over with them, ducks under the first leaf, looks up at him in the empty picture, runs after him over the snail (16.25-16.75) and stands behind him on the branch, its hand on his sleeve as in the cave (`CH.home`, from 17.5, first seen at 26.7).
- **The scar** (`ends`, `fold`, `scar`): from the moment the hole is shut (7.5) the return threads are gone; ten short uneven bars, both ends in a needle hole, over one thin brown line and a few small folds. The thread leaves the last bar in one flat round loop (`loop`) and is the vine.
- **The pull** is .75 s longer: 5.875 heave, 6.375-6.5 narrower, 6.625-6.75 it slips back, 6.875-7.375 all of them pull, 7.5 SHUT. The camera stands still from 7.2 to 7.8. `oldp()`: the acting between 6.5 and 9.25 still has the numbers of the old clock; the time comes out of the quiet (they are safe: four poses instead of six, awkward: five instead of eight).
- **0.125-0.375**: his stretched arm sinks in poses, the Marotte comes over in two, and she keeps her shadow on the skin until she begins to sew.
- The last ones tumble out earlier (whome 2.75, sewer 2.625), so that the child is alone at the end.
- Scene 19 draws the child with `S.X.CH.home`; it takes this page from `out/versions/s19_s18page3`. If this scene changes again: copy its .py files there and render s19.
- The state before is in out/versions/s18_heart.

MOVED: 3.125 -> 2.75 the small green one, 3.375 -> 2.625 the grey demon pop out (all inside the one cork-pop roll 2.5-3.1)
MOVED: 6.625 -> 6.875 the third heave begins (long, all together, rope creaks up to 7.375); 6.75 -> 7.5 SNAP, it is shut (drum, thread twang); 7.0 -> 7.75 bodies on vellum; 7.13-7.4 -> 7.875-8.0 the loose end drops
MOVED: 7.625 -> 8.25 the palm on the seam; the long warm breath 7.625-8.25 -> 8.25-8.625; the silence 8.25-9.25 -> 8.625-9.25 (blink 8.625 -> 8.875)
NEW: 3.0 a very small hand in his hand; 3.125-3.25 one soft strain upwards; 3.75 two tiny feet on vellum
NEW: 3.75-4.125 the red comes back (one small warm rising tone in three steps, 3.75, 3.875, 4.0), 4.125 a tiny hop, 4.25 it lands
NEW: 6.625 the thread slips (short creak down), 6.75 a breath
NEW: 10.0 the child ducks under the leaf (nothing, or one tiny breath in); 16.25-16.75 four quick tiny steps, it runs after him
Everything from 9.25 on is where it was.
