# s18 THE MENDING (28.0 s)

## Files
`scene.py` (time table, camera, acting, the sewing, the paint-in) - `layout.py` (where everything lives on the page; path of the vine) - `pagecast.py` (31 small people and props of the finished border, arrivals and 4 second life loops) - `skin.py` (s17's vellum inside the whole sheet, a hole that can be pulled shut) - `val18.py` (scene 02's valley as one picture, through its own `draw_valley`) - `handover.py` (page_full, page_full_clean, page_alive for s19) - `mini.py`, `props.py`, `goldie.py`, `cut1/cut2.json` (bakes, run once) - `batch.py` (several checks in one turn of the queue) - `times18.py` (prints every exact time) - `cpu18.py`, `cpus.py`, `cpuval.py`, `lookplan.py` (pictures without the GPU queue).

## Two coordinate systems
Page units (kit/page.py: 0,0 = middle of the picture frame) and s17's units (0,0 = middle of the hole). page = (370,772) + w. The hole's lowest corner is therefore s19's last pinhole at (385,979).

## Timing
| s | what |
|---|---|
| 0.0-0.6 | s17's last picture, thread taut |
| 0.75-2.9 | out they come, one every eighth or quarter of a second (list below); the polyhedron without any fuss at 1.55-3.2 |
| 3.0-5.875 | the Marotte is the needle and laces the hole like a shoe, 20 pricks; the Fool's tongue is out |
| 4.125 | last of all the daisy from scene 8 pops out at the edge of the hole; the needle sews it in, it stays in the seam for good |
| 5.875 / 6.25 / 6.625 | heave, heave, HEAVE; 6.75 it snaps shut, they fall over |
| 7.75-9.25 | done. Everybody stands about. 8.375 the cat looks at us, 8.4 a rabbit does, 8.625 it blinks |
| 9.25-9.9 | the loose end lifts its head |
| 9.95 / 10.3 / 10.5 | a leaf / a second leaf / a bud |
| 10.75-20.6 | it runs: round the whole page, the Marotte riding the tip; whoever has a place there lands just behind it |
| 12.4-16.5 | the gold frame is drawn |
| 20.85-21.85 | the Marotte hops off the tip and home to her Fool |
| 20.7-23.7 | the valley paints itself in: line, flat colour in broad strokes, finish |
| 23.6-24.5 | the gold leaves the poet from the hat down; 24.4-25.7 he sniffs the flower he was reaching for in s08 |
| 25.05-26.9 | back to the whole page; hold to 28.0 |

## Sound cues (exact)
- **Pops out of the hole** (cork, small to large): .75 rabbit, 1.0 cat, 1.25 oni (deep), 1.375 cock, 1.5 rabbit, 1.625 angel (wings, no pop), 1.875, 2.0, 2.125, 2.25, 2.375 demons, 2.5 giant (deepest), 2.625 halo (wings, no pop), 2.75, 2.875 dog. Each lands .25 to .75 later with a hop on vellum. 1.55-3.2 the polyhedron: one clean sine, no attack.
- **Needle** (leather prick and thread zip): 3.0, 3.25, 3.5, 3.75, 4.0, then every .125 up to 5.875. The zips rise in pitch.
- **Daisy** 4.125: one small bright pluck.
- **Heave** (rope creak and three groans): 5.875, 6.25, 6.625. **Snap** 6.75 (drum, thread twang). 7.0 bodies on vellum, 7.13-7.4 the loose end drops.
- **Silence** 7.75-9.25. One cough about 8.1; the blink at 8.625 may click. Nothing else.
- **Thread** 9.375 small creak, 9.625-10.0 rising stretch. **Leaf** 9.95 pop, **leaf** 10.3 pop, **bud** 10.5 smaller pop.
- **RUN 10.75**: the music starts here. Growing vine (rustle, bells per bezant) to 20.6. 12.4-16.5 pen and burnisher along the frame.
- **Landings on the vine**: nurikabe 13.25 (heavy), rabbits 13.375 and 13.625, cards 14.0 (riffle), demons 13.5, 13.5, 13.625 (laundry, line flaps 13.875), cock 14.25, oni 14.375 (heavy), angel 13.75 (settles, asleep at once, a sigh), codex god 15.125 (water from his jar), simurgh 15.25, birdhouses 15.31 (three knocks) with birds 13.4, 14.0, 15.6, 15.75, 18.0, 18.9, 19.1, 21.1, cloak ghost 15.875, wings 16.625 and 17.375, sun 16.75 (gong, soft), elephants 17.875 and 18.125, tengu 17.75, fruit 17.8 (five glassy notes), lantern 18.5, long neck 18.5, cat 19.0, pig 19.125 and dog 19.25 (bagpipes, one bar), snail knight 19.375, spear rabbit 19.625, sulker 19.75, hellmouth as flowerpot 19.875 (belch) and its plant 20.375, last demons 20.25 and 20.375.
- **END 20.6** the vine closes the ring: chord. 20.85-21.85 three small hops of the Marotte.
- **Paint** 20.7-23.7: ten broad wet strokes from the top down, alternately left to right and back, about .2 apart, from 21.2. Before it, from 20.7, a scratching pen.
- **Flesh** 23.6-24.5 gold flakes (thin foil). **Sniff** 24.375 draws back, 24.5-24.75 the sniff, 25.4 breath out.
- 25.05-26.9 camera goes back, room tone of the wood desk returns. 27-28 hold, birds only.

## Sources on screen
The little gold angel is scene 13's puppet (assets/cut/s13/little_gold) with a closed eye painted on; credit as in scenes/s13/NOTES.md. Everything in the cast sheets docs/cast/*.md (credits there: Bodleian Douce 134 and Ormesby Psalter CC BY-NC; Walters W.102, W.90 CC BY-SA, W.659 CC BY-NC-SA; Getty, Met, Cleveland CC0). New here: Hours of Charles the Noble f. 24r and 123r (Cleveland, CC0: the birds), Jamnitzer, Perspectiva Corporum Regularium 1568 (Getty, public domain: the fruit), Cloisters Playing Cards (Met, CC0: the rabbits' hands of cards), plus the plates of s02, s08 (flower), s17 and scenes/s19/margin.py.

## Decisions
- The final page was composed first. Creatures sit INSIDE the scrolls (inhabited vine), so the border stays dense and they can still be read.
- The foot of the page is s19's own Margin module, so the cut is the same picture by construction.
- The living-religion figures only fly, sleep or look on; nobody makes a joke of them.

## Weak spots
- Right after the ring closes (20.6-20.9) the middle of the page is still empty for a moment.
- At full page the small acting is only a shimmer; it is there for scene 19's closer camera.
