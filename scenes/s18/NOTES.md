# s18 THE MENDING (30.0 s since the new direction of 21:51; the 28 s version is kept as out/preview/s18_28s_final.mp4)

## Files
`scene.py` (time table, camera, acting, the sewing, the paint-in) - `layout.py` (where everything lives on the page; path of the vine) - `pagecast.py` (31 small people and props of the finished border, arrivals and 4 second life loops) - `skin.py` (s17's vellum inside the whole sheet, a hole that can be pulled shut) - `val18.py` (scene 02's valley as one picture, through its own `draw_valley`) - `handover.py` (page_full, page_full_clean, page_alive for s19) - `mini.py`, `props.py`, `goldie.py`, `cut1/cut2.json` (bakes, run once) - `batch.py` (several checks in one turn of the queue) - `times18.py` (prints every exact time) - `pen.py` (the under-drawing of the valley: `shot`, then `line`; bakes assets/cut/s18/pen.png) - `cpu18.py`, `cpus.py`, `cpuval.py`, `lookplan.py` (pictures without the GPU queue).

## Two coordinate systems
Page units (kit/page.py: 0,0 = middle of the picture frame) and s17's units (0,0 = middle of the hole). page = (370,772) + w. The hole's lowest corner is therefore s19's last pinhole at (385,979).

## Two clocks
Times below are film time. Inside `draw` the vine, the arrivals and everything after them run on `warp(t)`: the inner clock nearly stands still while the Fool chooses (12.2-16), slows down twice in the race (19.25-19.8 where the winged heads settle, 21.95-22.4 where the ring closes) and runs exactly 2 s behind from 22.95 to the end. Constants from RUN on (END, FLESH, SNIFF, OUT, REST) are inner time. `times18.py` prints everything in film time.

## Timing (changed 23:58: the opening, the hold, the choice)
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
| 16.2-22.6 | the race round the page; whoever has a place there lands just behind the tip; it breathes out at 19.25-19.8 and 21.95-22.4 |
| 22.85-23.85 | the Marotte hops off the tip and home to her Fool |
| 22.6-25.1 | the valley paints itself in: pen, flat colour in broad strokes, finish |
| 25.0-25.9 | the gold leaves the poet from the hat down; 25.75-27.1 he sniffs the daisy, long, and is pleased |
| 27.45-29.1 | back to the whole page; 27.75-29.4 the Fool in the margin looks up at the picture; the pinhole starts to shine; hold to 30.0 |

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
- **Race** 16.2-22.6: growing vine (rustle, bells per bezant), breathing out at 19.25-19.8 and 21.95-22.4. Landings: nurikabe 16.7 (heavy), rabbits 16.8 and 17.0, demons 16.9, 16.9, 17.0 (laundry, line flaps 17.2), angel 17.2 (asleep at once, a sigh), cards 17.3 (riffle), cock 17.4, oni 17.5 (heavy), codex god 18.0 (water from his jar), simurgh 18.1, birdhouses 18.2 (three knocks), birds 16.8, 17.3, 18.4, 18.5, 20.4, 21.0, 21.2, 23.1, cloak ghost 18.55, winged heads 19.1 and 20.0, sun 19.15 (gong, soft), tengu 20.25, fruit 20.3 (five glassy notes), elephants 20.35 and 20.5, lantern 20.8, long neck 20.8, cat 21.1, pig 21.2 and dog 21.3 (bagpipes, one bar), snail knight 21.4, spear rabbit 21.55, sulker 21.6, hellmouth as flowerpot 21.7 (belch) and its plant 22.4, last demons 22.1 and 22.4.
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
- The living-religion figures only fly, sleep or look on; nobody makes a joke of them.

## Weak spots
- At full page the small acting is only a shimmer; it is there for scene 19's closer camera.
- The Fool leaves the sitting puppet of s17 for the standing one of the kit when he gets up at 12.0; the drawing of the sleeves is not quite the same.
- When he turns to look the other way (13.5) the whole puppet is mirrored, so blue and ochre change sides.
- The two who are helped are small beside him; the hand covers part of the rabbit's paw.
- pen.png is one still of the valley: people who have moved a few pixels since do not sit exactly on their lines. If s02 changes the valley, run pen.py again.
- The valley comes live from scenes/s02: if s02 changes its planes or its people, look at 23-27 again.
