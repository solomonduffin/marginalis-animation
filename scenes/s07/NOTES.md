# s07 The tower (19.0 s)
Files: `scene.py` (everything on screen), `lib.py`, `bake_wall.py`, `bake_wood.py`, `bake_top.py`, `bake_veil.py`, `bake_birds.py` (plates and cut-outs), `cpu.py` (layout preview without the GPU: `cpu.py out.jpg 3.25,9 2`).

## What happens
- 0.00 the gold line of s06 at x=0, the rest dark. 0.50 first stones jump out of the line; the light comes up; the tower builds itself outward and upward.
- 1.00 the camera leaves the ground: mortar man, three carriers, tub. 1.45 a load of stone comes down on a rope. 1.87 the snail is on the right edge of the tower. It is there again on every storey.
- 2.0 platform 1 claps on, 2.12-2.6 its people stand up like figures in a pop-up book. 3.25 **the slap**: mortar on the bricklayer's hat, a man at the window has come to watch and laughs. Ladder man, hoist, a lover going up in a basket.
- 4.3-5.9 storey 2: a man runs in the treadwheel (it is what pulls the basket), four carry a fifth who has had enough, two birds.
- 5.8-7.6 storey 3: carriers with the hat of Order, in lockstep, round and round the tower; the overseer beats time in the doorway. The sky turns from blue to crimson.
- 8.25 storey 4: four trumpeters blow, six birds go up. The hem of the robe hangs down to here.
- 9.2-10.4 a man holds up a very small moon and moves it aside for us.
- 10.25-11.7 we go through a gold cloud; its upper edge uncovers the Fool.
- 12.10 the camera stops. 12.62 the cock's head on the cap turns first. 12.87 the gold eyes become human. 13.00 the halo stops.
- 13.62 he reaches, 14.00 he holds the Marotte, 14.37-15.12 tenderness, eyes shut from 14.62, the camera goes in to 1.78.
- 15.25 the gold comes back into the eyes and the halo starts with a clunk. 15.50 the hand opens. 15.75 the Marotte drops.
- 15.86-19.0 the fall, past everything again in reverse, faster and faster. From 18.42 the streak plate of s08 comes up under ours, on the clock of s08.

## Handover
- IN: line at x=0, full height, everything else at about a tenth of its light.
- **OUT (for s08, 21:55; this is now the only dissolve of the fall).** From 18.76 s to the cut the picture is nothing but the red-brown streaks of `assets/cut/s08/streak.png` at full opacity, with the Marotte in front. s08 must not show blue or daylight again.
  - Marotte on the last pose (k=25, t 18.875 to 19.0): centre **(0,0)** of the screen, **300 tall**, turning point .52 from the foot, `rot` **-126 degrees** (= 234; the head points down to the left, the stick up to the right), face `shock`.
  - Spin: **anticlockwise, 48 degrees a pose** (8 poses a second), formula `rot = -6 - 48*k`, `k = (p-15.75)*8`. The first frame of s08 is the next pose: **k=26, rot -174**.
  - Head, crest and ears: `dict(head=16*sin(k*1.7), crest=24*sin(k*2.1), earL=26*sin(k*1.3), earR=-26*sin(k*1.9), thread=40*sin(k*1.1))`, seed 9, shadow .5 off (10,16) blur 18, rim .5.
  - Streaks: `S.sprite(S.streak,0,y,w=1940,sy=1.35,screen=True)`; on my last frame (18.9583) y=400, and they move up 1760 a second, so s08 goes on with **y = 327 - 1760*t**. The sprite covers the screen while y > -688, so until t = .57; the city can come up through them from the first frame.
  - Grade on the last frame: vig .44, vcol (.32,.17,.18), sat 1.03, expo 1.06, bloom .55, gain 1.
  - Picture: `out/handover/s07_last.png`.

## Sources (names in research/sources)
babel_getty_ms33 (stone, mortar, windows, doors, masons, hoist, wood), weltchronik_ark_carpenters, weltchronik_golden_image, alexandre_tomb_builders, manesse_basket_hoist (basket), manesse_poet_among_birds_flowers (birds), miracles_three_moons (moon), getty_ms101_rebel_angels_gold (cloud bands), throne_frondenberg_coronation (throne), gold_worn_luke (gold ground). Shared: villagers, trumpeters, snail, Fool, Marotte, valley planes of s02. Streak plate: assets/cut/s08/streak.png (read only).

## Decisions
- The walls are painted anew from washes, mortar strokes and openings taken from the Getty leaf, because no scan has a tower of 5000 units. Platforms, wheel, ladder and halo are drawn.
- The Marotte is 640 units at the throne (not 300), so that the tenderness can be read.

## Weak spots
- The ladder man carries a block with both hands and so climbs without holding on.
- The four men with the stretcher are one picture: they rock, their legs do not walk.
- The bricklayer is one picture too; he reacts by squash and tilt only.
- The wood is drawn, not scanned, and looks a little cleaner than the figures.

## Sound cues
0.50-2.40 stones clicking into place, faster and faster, low to high | 2.00 wooden clap (platform), 2.12 2.25 2.37 small pops | 3.25 wet slap, 3.37 a laugh inside the wall | 2.4-6.0 pulleys, rope | 4.3-6.0 wooden wheel, running feet, eight steps a second | 5.8-8.0 feet in lockstep, four poses a step, a stick beating time | 8.25 trumpets, wings | 9.4 small creak (moon) | 10.25-11.7 soft rush of cloud, choir opens | 12.0-13.0 halo ratchet, eight clicks a second | 13.00 ratchet stops, silence | 14.00 tiny bell (Marotte held) | 14.37-15.12 one warm held note | 15.25 clunk, ratchet starts again | 15.50 hand opens, no sound | 15.75 bell | 15.86-19.0 wind rising, all the storeys backwards and too fast: trumpets 17.4, feet 18.0, wheel 18.4, slap 18.8 | 19.0 cut
