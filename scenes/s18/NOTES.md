# s18 THE MENDING (28.0 s)

## Files
`scene.py` (time table, camera, acting, the sewing, the paint-in) - `layout.py` (where everything lives on the page; path of the vine) - `pagecast.py` (31 small people and props of the finished border, arrivals and 4 second life loops) - `skin.py` (s17's vellum inside the whole sheet, a hole that can be pulled shut) - `val18.py` (scene 02's valley as one picture, through its own `draw_valley`) - `handover.py` (page_full, page_full_clean, page_alive for s19) - `mini.py`, `props.py`, `cut1/cut2.json` (bakes, run once) - `cpu18.py`, `cpus.py`, `cpuval.py`, `lookplan.py` (pictures without the GPU queue).

## Two coordinate systems
Page units (kit/page.py: 0,0 = middle of the picture frame) and s17's units (0,0 = middle of the hole). page = (370,772) + w. The hole's lowest corner is therefore s19's last pinhole at (385,979).

## Timing
| s | what |
|---|---|
| 0.0-0.6 | s17's last picture, thread taut |
| 0.75-2.9 | out they come, one after the other: rabbit, cat, oni, cock, rabbit, angel (glides), two demons ..., the polyhedron without any fuss at 1.55 |
| 3.0-5.5 | the Marotte is the needle and laces the hole like a shoe; the Fool's tongue is out |
| 5.875 / 6.25 / 6.625 | heave, heave, HEAVE; 6.75 it snaps shut, they fall over |
| 7.75-9.25 | done. Everybody stands about. 8.4 the rabbit looks at us, 8.625 blinks |
| 9.25-9.9 | the loose end lifts its head |
| 9.95 / 10.3 / 10.5 | a leaf / a second leaf / a bud |
| 10.75-20.6 | it runs: round the whole page, the Marotte riding the tip; whoever has a place there arrives half a second after it |
| 12.4-16.5 | the gold frame is drawn |
| 21.1-23.7 | the valley paints itself in: line, wash, colour |
| 23.75-24.0 | the gilded poet is flesh again; 24.4 he sniffs the flower he was reaching for in s08 |
| 25.1-27.1 | back to the whole page; hold to 28.0 |

## Sources on screen
Everything in the cast sheets docs/cast/*.md (credits there: Bodleian Douce 134 and Ormesby Psalter CC BY-NC; Walters W.102, W.90 CC BY-SA, W.659 CC BY-NC-SA; Getty, Met, Cleveland CC0). New here: Hours of Charles the Noble f. 24r and 123r (Cleveland, CC0: the birds), Jamnitzer, Perspectiva Corporum Regularium 1568 (Getty, public domain: the fruit), Cloisters Playing Cards (Met, CC0: the rabbits' hands of cards), plus the plates of s02, s08 (flower), s17 and scenes/s19/margin.py.

## Decisions
- The final page was composed first. Creatures sit INSIDE the scrolls (inhabited vine), so the border stays dense and they can still be read.
- The foot of the page is s19's own Margin module, so the cut is the same picture by construction.
- The living-religion figures only fly, sleep or look on; nobody makes a joke of them.
