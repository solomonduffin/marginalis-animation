# Direction bible

## What every frame must have
1. **One clear subject.** If you squint, you know where to look. Busy is welcome, muddled is not: keep the subject on the calmest, most contrasting ground, and push everything else back with haze, scale or tone.
2. **Real drawing.** Scans carry the image. No flat vector shapes, no plain gradients as skies, no obvious repeated stamps. If a tree appears six times, it is six different trees.
3. **Depth.** At least four planes: something near and dark at the edge, the stage, the distance, the sky. Paper shadows between them.
4. **Life at the edges.** Something small is always going on away from the subject: a dog, a bird, smoke, a snail. Quiet enough not to steal.
5. **Weight.** Feet touch ground, with a contact shadow. Scale is medieval (important means bigger) but deliberate.

## Colour script
- Act 1 opens in Limbourg colour: ultramarine sky fading to white at the horizon, spring green, vermilion, lead-white, small gold. (#2B4FA0 #8FB3DB #7E9B4A #C8412B #F1E6CB #C9992E)
- The wood and the relic: blue-green dark, one gold light. (#12262B #1F4A46 #3B6A5A #E0AE3C)
- Order and the tower: greens go sour, vermilion and gold take over, the blue leaves the sky. By scene 08 only black, gold and blood-red are left. (#120D10 #7A1F16 #D9A02B)
- The rift: the first colours that are not medieval: violet, acid cyan, hot pink, used only for things from outside.
- 13 is lapis and gold only. 14 is burning orange with teal shadow. 15 is bone, dusty blue and long shadow. 16 is almost monochrome, then spectral.
- 17 is bare vellum. The first colour back is the red of the Marotte. 18 has every colour in the film. 19 is candlelight.

## Motion
- Figures: 8 poses a second, rigid limbs, no in-betweening of faces. Hold poses. A good hold beats constant wiggle. Anticipate, act, react: leave 3 or 4 poses for the reaction.
- Camera: smooth, slow, motivated. It eases in and out, and never moves just to move. In the manuscript world it slides and pushes, as over a page. In the cosmos it may fly.
- Outsiders: 24 frames, continuous, weightless, no jitter. The contrast is the point: put paper and cosmos in the same frame whenever you can.

## Continuity
- The Fool and the Marotte always come from `assets/cut/fool/`. Nobody redesigns them.
- The valley of scene 02 returns in 06 (ruled), 15 (folded) and 18 (reborn). Same castle, same river, same crooked house.
- The Fool's gold circle is always the same thin, perfect ring of light. Eyes go gold with a ring pupil.
- Act 1 margins and borders hold only leaves.
- Each scene starts and ends on the hand-over described in docs/SCRIPT.md. Those frames are contracts.

## Tone
Affectionate, deadpan, a little mad. Python-ish comedy of stiff paper people having enormous feelings. Violence is slapstick: no blood, no gore. Nothing sexual. Holy figures of living religions are awe, never jokes or monsters. No readable words are needed.

## What fails
Collage soup. Halos of old background around cut-outs. Figures floating. Mixed resolution (one soft thing beside sharp things). Everything moving at once. Generic sci-fi glow. Default 3D look. A cut that jumps for no reason.

## Cut edges
Never a white sticker outline. The paper rim is warm vellum (#D8C6A0 or darker), 2 to 3 px on screen, slightly uneven. The shadow does the lifting. Small or distant figures get almost no rim.

## Scale
A big world with small busy people in it. In wide shots people are 25 to 40 percent of the frame height. Go close only for a face or a joke.

## The beings from outside (designs by the director; build on them, do not replace them)
- **Scene 14, the builder-gods:** `scenes/s14/god.glsl`, seen in `python render.py s14look --scene scenes/s14/look.py --at 2`. Robed figures made of architecture, four flat inks (dark teal, teal, burnt orange, gold), ink contour, hatching in the shadows, a posterised orange sky with ink cloud lines. It must look drawn, never like default 3D.
- **Scene 16, the Geometer:** `scenes/s16/geometer.py`, seen in `out/frames/s16_geo0.png`. A six-winged seraph made of 19th-century plaster mathematical models (Dini, Kuen, Enneper, pseudospheres) with engraved curvature lines, one perfect ring-lit eye, black room, one hard light from the upper left. It is what medieval painters were trying to draw when they drew seraphim.
- **Scene 15:** Kay Sage stillness. Bone, dusty blue, long shadows, matt surfaces. Tetrahedral ships, no lights, no glow.
- **The outsider** (`kit/outsider.py`): the small iridescent star solid that foreshadows them all in 04 and survives in 17, 18 and 19.
- **Scene 13, the blue heaven:** `scenes/s13/heaven.glsl`, seen in `python render.py s13look --scene scenes/s13/look.py --at 4,18`. A sky of painted strokes that follow slow currents, lapis with threads of gold. Still wanted: gold stars that drift with the current, more paint and less satin, the rings of angels.
- **Scene 15, the folding:** `scenes/s15/fold.py` and `look.py`, seen in `out/frames/s15_look.png`. The land is the painting itself, folded by Miura-ori, a rigid origami tiling, so the folding is exact and calm.

## Rules added after watching the first previews (21:08)
- **The Fool never stands with both arms straight out and legs together.** It reads as a crucifixion. Use an X, a V, one arm up and one down, a lean, a bent knee.
- **No legible words or letters anywhere**, not even Latin on a ribbon, a book page or a banner. Use music notes, ornament, ruled lines or scribble too small to read. Numbers on instruments are fine.
- **Big foreground shapes must be recognisable** within half a second, or go.
