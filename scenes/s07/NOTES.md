# s07 The tower (19.0 s)
Files: `scene.py` (everything on screen), `bake_king.py` (the emperor: robe with real sleeves, own rig in assets/cut/s07/king), `lib.py`, `bake_wall.py`, `bake_wood.py`, `bake_top.py`, `bake_veil.py`, `bake_birds.py` (plates and cut-outs), `cpu.py` (layout preview without the GPU: `cpu.py out.jpg 3.25,9 2`).

## What happens
- 0.00 the gold line of s06 at x=0, the rest dark. 0.50 first stones jump out of the line; the light comes up; the tower builds itself outward and upward.
- 1.00 the camera leaves the ground: mortar man, three carriers, tub. 1.45 a load of stone comes down on a rope. 1.87 the snail is on the right edge of the tower. It is there again on every storey.
- 2.0 platform 1 claps on, 2.12-2.6 its people stand up like figures in a pop-up book. 3.25 **the slap**: mortar on the bricklayer's hat, a man at the window has come to watch and laughs. Ladder man, hoist, a lover going up in a basket.
- 4.0-6.6 storey 2, **the climb stops with the man in the treadwheel**. He runs until 4.5, slows, stands bent and out of breath from 4.875 while the man at the window laughs; at 5.125 the wheel rolls back and carries him up its side, arms up, shocked; at 5.5 he runs for his life and the whole climb shoots off with him. (The wheel pulls the basket, and us.) The camera is slower than 110 units a second from 4.85 to 5.6, then faster and faster: 550 at 6.0, 570 at 9.0, 740 at 11.0. Four carry a fifth who has had enough, two birds.
- 6.3-8.8 storey 3: carriers with the hat of Order, in lockstep, round and round the tower; the overseer beats time in the doorway. The sky turns from blue to crimson.
- 8.6-10.4 storey 4: four trumpeters, six birds go up at 9.0. The hem of the robe hangs down to here.
- 9.6-11.0 a man holds up a very small moon and moves it aside for us (9.75-10.75).
- 10.6-11.9 we go through a gold cloud; its upper edge uncovers the Fool.
- 12.10 the camera stops. The Fool: crown, red sleeves with ermine cuffs, the Compass upright in his hand like a sceptre (screen left, the same side as in 05 and 06), gold eyes.
- 12.62 the cock's head on the cap turns first. 12.75 he blinks. **12.875 his whole head turns to the Marotte and the eyes are human; the light of the Compass goes out.** 13.00 the halo stops.
- 13.62 he reaches, 14.00 he holds the Marotte, 14.125 laughs, 14.375-15.0 tenderness, cheek to cheek, eyes shut from 14.625, the Compass sinks to the side, the camera goes in to 1.78. 15.0 his face falls.
- **15.25 the Compass springs open with a blow of gold light**, his head snaps back to the front, gold eyes, and the halo starts with a clunk. 15.375 the arm goes out, 15.50 the hand opens (open palm). 15.75 the Marotte drops.
- 15.86-19.0 the fall, past everything again in reverse, faster and faster. 18.36-18.76 the red-brown streaks take over, once; after 18.76 nothing else.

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
babel_getty_ms33 (stone, mortar, windows, doors, masons, hoist, wood), weltchronik_ark_carpenters, weltchronik_golden_image, alexandre_tomb_builders, manesse_basket_hoist (basket), manesse_poet_among_birds_flowers (birds), miracles_three_moons (moon), getty_ms101_rebel_angels_gold (cloud bands), throne_frondenberg_coronation (throne), gold_worn_luke (gold ground). king_nooses open hand (cloisters_king_nooses, CC0, the cut of scene 13) for the open palm. Shared: villagers, trumpeters, snail, Fool, Marotte, valley planes of s02. Streak plate: assets/cut/s08/streak.png (read only).

## Decisions
- The walls are painted anew from washes, mortar strokes and openings taken from the Getty leaf, because no scan has a tower of 5000 units. Platforms, wheel, ladder and halo are drawn.
- The emperor's sleeves are painted from the folds of his own robe (Cloisters card); the empty sleeves of that robe are cut away. The shared rig is not touched. If s08 or others want the same emperor: `Puppet(S,'assets/cut/s07/king')`, `show=('robe','crown')`, plus 'open' for the open palm, `hide=('handR','handL')` to draw the fists later over a prop.
- His head turns by mirroring the head part (pose `head=(deg,0,0,-1,1)`).
- The Marotte is 640 units at the throne (not 300), so that the tenderness can be read.

## Weak spots
- His head turns in one pose, as a mirrored picture: the point of the hood jumps from right to left with it. It reads as a turn because the cock's head goes first and he blinks.
- The Marotte's face is only about 130 pixels high in the tender moment.
- The Compass is held by its legs, so the brass arc stands out to the left like a hook.
- The fist is one drawing, used for both hands.
- The ladder man carries a block with both hands and so climbs without holding on.
- The four men with the stretcher are one picture: they rock, their legs do not walk.
- The bricklayer is one picture too; he reacts by squash and tilt only.
- The wood is drawn, not scanned, and looks a little cleaner than the figures.

## Sound cues (times marked * are NEW since 22:05)
0.50-2.40 stones clicking into place, faster and faster, low to high | 2.00 wooden clap (platform), 2.12 2.25 2.37 small pops | 3.25 wet slap, 3.37 a laugh inside the wall | 2.4-4.5 pulleys, rope | *3.6-4.5 wooden wheel, running feet, eight steps a second | *4.5-4.875 wheel and feet slow down and stop, the music may drag with them | *4.875-5.125 two puffs of breath, a laugh in the window | *5.125-5.5 the wheel creaks backwards | *5.5 a yelp, then feet and wheel twice as fast, and everything starts to hurry (until 6.8) | *6.3-8.8 feet in lockstep, four poses a step, a stick beating time | *9.0 trumpets, wings | *9.75 small creak (moon) | *10.6-11.9 soft rush of cloud, choir opens | 12.0-13.0 halo ratchet, eight clicks a second | *12.875 three cap bells (his head turns) | 13.00 ratchet stops, silence | 14.00 tiny bell (Marotte held) | 14.37-15.0 one warm held note | 15.25 clunk, *steel snap: the Compass springs open*, ratchet starts again | 15.50 hand opens, no sound | 15.75 bell | 15.86-18.4 wind rising, all the storeys backwards and too fast: trumpets 17.4, feet 18.0, wheel 18.4 | *18.36-19.0 only the roar, no slap | 19.0 no cut in the sound: s08 falls on
