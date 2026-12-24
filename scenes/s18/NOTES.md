# s18 THE MENDING (30.0 s since the new direction of 21:51; the 28 s version is kept as out/preview/s18_28s_final.mp4)

## Files
`scene.py` (time table, camera, acting, the sewing, the paint-in) - `layout.py` (where everything lives on the page; path of the vine) - `pagecast.py` (31 small people and props of the finished border, arrivals and 4 second life loops) - `skin.py` (s17's vellum inside the whole sheet, a hole that can be pulled shut) - `val18.py` (scene 02's valley as one picture, through its own `draw_valley`) - `handover.py` (page_full, page_full_clean, page_alive for s19) - `mini.py`, `props.py`, `goldie.py`, `cut1/cut2.json` (bakes, run once) - `batch.py` (several checks in one turn of the queue) - `times18.py` (prints every exact time) - `cpu18.py`, `cpus.py`, `cpuval.py`, `lookplan.py` (pictures without the GPU queue).

## Two coordinate systems
Page units (kit/page.py: 0,0 = middle of the picture frame) and s17's units (0,0 = middle of the hole). page = (370,772) + w. The hole's lowest corner is therefore s19's last pinhole at (385,979).

## Two clocks
Times below are film time. Inside `draw` the vine, the arrivals and everything after them run on `warp(t)`: the inner clock nearly stands still while the Fool chooses (12.2-15), slows down twice in the race (18.7-19.3 where the winged heads settle, 21.9-22.4 where the ring closes) and runs exactly 2 s behind from 22.95 to the end. Constants from RUN on (END, FLESH, SNIFF, OUT, REST) are inner time. `times18.py` prints everything in film time.

## Timing
| s | what |
|---|---|
| 0.0-0.6 | s17's last picture, thread taut |
| 0.625-2.9 | his open hand goes out to everybody who climbs out, one every eighth or quarter of a second; the polyhedron without any fuss at 1.55-3.2 |
| 3.0-5.875 | the Marotte is the needle and laces the hole like a shoe, 20 pricks; the Fool's tongue is out |
| 4.125 | last of all the daisy from scene 8 pops out at the edge of the hole; the needle sews it in, it stays in the seam for good |
| 5.875 / 6.25 / 6.625 | heave, heave, HEAVE; 6.75 it snaps shut, they fall over |
| 7.75-9.25 | done. Everybody stands about. 8.375 the cat looks at us, 8.4 a rabbit does, 8.625 it blinks |
| 9.25-9.9 | the loose end lifts its head |
| 9.95 / 10.3 / 10.5 | a leaf / a second leaf / a bud |
| 10.75 | the thread runs, turns green; the Marotte rides the tip |
| 11.3-12.45 | the golden line closes round the empty middle; the Fool follows it with his eyes |
| **12.5-15.4** | **THE CHOICE.** 12.5 he jumps up, 12.625 lands inside the empty picture and fills it. Looks round. 13.25 arms wide: here I am. 13.75 nothing there; arms sink. 14.0 he looks down over the line: the snail looks up. 14.25 he smiles, 14.375 crouches, 14.5 leaps out, getting as small as the others, 14.875 lands on the snail, 15.375 sits down in the margin |
| 14.6-15.0 | the polyhedron finds its place too: the initial O opens round it |
| 15.2-22.6 | the race round the page; whoever has a place there lands just behind the tip |
| 22.85-23.85 | the Marotte hops off the tip and home to her Fool |
| 22.6-25.1 | the valley paints itself in: line, flat colour in broad strokes, finish |
| 25.0-25.9 | the gold leaves the poet from the hat down; 25.75-27.1 he sniffs the daisy, long, and is pleased |
| 27.45-29.1 | back to the whole page; 27.75-29.4 the Fool in the margin looks up at the picture; the pinhole starts to shine; hold to 30.0 |

## Sound cues (exact, film time)
- **Pops out of the hole** (cork, small to large): .75 rabbit, 1.0 cat, 1.25 oni (deep), 1.375 cock, 1.5 rabbit, 1.625 winged head (wings, no pop), 1.875, 2.0, 2.125, 2.25, 2.375 demons, 2.5 giant (deepest), 2.625 winged head (wings, no pop), 2.75, 2.875 dog. Each lands .25 to .75 later with a hop on vellum. 1.55-3.2 the polyhedron: one clean sine, no attack.
- **Needle** (leather prick and thread zip): 3.0, 3.25, 3.5, 3.75, 4.0, then every .125 up to 5.875. The zips rise in pitch. **Daisy** 4.125: one small bright pluck.
- **Heave** (rope creak and three groans): 5.875, 6.25, 6.625. **Snap** 6.75 (drum, thread twang). 7.0 bodies on vellum, 7.13-7.4 the loose end drops.
- **Silence** 7.75-9.25. One cough about 8.1; the blink at 8.625 may click. Nothing else.
- **Thread** 9.375 small creak, 9.625-10.0 rising stretch. **Leaf** 9.95 pop, **leaf** 10.3 pop, **bud** 10.5 smaller pop. **RUN 10.75**: the music starts, softly. 11.3-12.45 pen and burnisher along the golden line, closing with a small click.
- **THE CHOICE**: 12.5 jump, 12.625 feet land with an echo (an empty room). 13.25 a tiny fanfare on nothing, 13.5-14.0 its echo dies. 14.0 silence; 14.125 the snail, one soft wet sound. 14.5 leap (whoosh going up in pitch as he gets smaller), 14.875 a plop on the shell, 15.375 he sits. HERE the music opens up.
- **Race** 15.2-22.6: growing vine (rustle, bells per bezant), breathing out at 18.7-19.3 and 21.9-22.4. Landings: nurikabe 15.8 (heavy), rabbits 15.9 and 16.1, cards 16.4 (riffle), demons 16.0, 16.0, 16.1 (laundry, line flaps 16.3), angel 16.3 (asleep at once, a sigh), cock 16.6, oni 16.7 (heavy), codex god 17.3 (water from his jar), simurgh 17.4, birdhouses 17.44 (three knocks), birds 15.9, 16.4, 17.7, 17.8, 20.05, 20.8, 21.0, 23.1, cloak ghost 17.9, winged heads 18.5 and 19.5, sun 18.6 (gong, soft), tengu 19.85, fruit 19.87 (five glassy notes), elephants 19.95 and 20.15, lantern 20.5, long neck 20.5, cat 20.9, pig 21.0 and dog 21.1 (bagpipes, one bar), snail knight 21.2, spear rabbit 21.4, sulker 21.5, hellmouth as flowerpot 21.6 (belch) and its plant 22.4, last demons 22.05 and 22.4.
- **The ring closes 22.6**: chord. 22.85-23.85 three small hops of the Marotte.
- **Paint** 22.6-25.1: a scratching pen, then from 23.0 ten broad wet strokes from the top down, alternately left to right and back, about .2 apart.
- **Flesh** 25.0-25.9 gold flakes (thin foil). **Sniff** 25.75 draws back, 25.9-26.15 the sniff, 27.0 breath out.
- 27.45-29.1 camera goes back, room tone of the wood desk returns; from 27.7 the pinhole's very high thin tone fades in (s19 has it from its first frame).

## Sources on screen
The little gold angel is scene 13's puppet (assets/cut/s13/little_gold) with a closed eye painted on; credit as in scenes/s13/NOTES.md. Everything in the cast sheets docs/cast/*.md (credits there: Bodleian Douce 134 and Ormesby Psalter CC BY-NC; Walters W.102, W.90 CC BY-SA, W.659 CC BY-NC-SA; Getty, Met, Cleveland CC0). New here: Hours of Charles the Noble f. 24r and 123r (Cleveland, CC0: the birds), Jamnitzer, Perspectiva Corporum Regularium 1568 (Getty, public domain: the fruit), Cloisters Playing Cards (Met, CC0: the rabbits' hands of cards), plus the plates of s02, s08 (flower), s17 and scenes/s19/margin.py.

## Decisions
- The final page was composed first. Creatures sit INSIDE the scrolls (inhabited vine), so the border stays dense and they can still be read.
- The foot of the page is s19's own Margin module, so the cut is the same picture by construction.
- The living-religion figures only fly, sleep or look on; nobody makes a joke of them.

## Weak spots
- At full page the small acting is only a shimmer; it is there for scene 19's closer camera.
- The Fool leaves the sitting puppet of s17 for the standing one of the kit on the jump at 12.5; the drawing of the sleeves is not quite the same.
- The valley comes live from scenes/s02: if s02 changes its planes or its people, look at 23-27 again.
