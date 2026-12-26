# Direction: what this film is and how it must look

Solomon's own words (docs/SOLOMON.md, docs/PROMPT.md) outrank this file. docs/ACTING.md outranks it for poses, faces and timing. Everything here was decided by the director (the main agent) unless it says otherwise.

## The story in five steps
1. **He wants to be seen** (s02). That is why the light tempts him.
2. **The Compass gives him that, and takes him** (s04 to s08). Gold eyes mean: it has him. In the mirror he wipes out who he was.
3. **He breaks the page** (s09), wakes up, and spends the middle of the film trying to shut what he opened. Every try makes it worse.
4. **Three times a hand is held out to him** (s13 angel, s14 giant, s16 Geometer). To take it he must let go of the Compass. Twice he cannot. The third time he does.
5. **What magic could not close, a thread, a friend and many hands do** (s17, s18). The great ones go home through the hole, the small ones stay in the margin (Solomon agreed to that). The scar stays visible. He steps out of the picture into the margin.

It is also an answer to an old question: why are the margins of medieval books full of snails, rabbit knights and impossible beasts?

## What every frame must have
1. **One clear subject.** If you squint, you know where to look. Busy is welcome, muddled is not: keep the subject on the calmest, most contrasting ground, and push everything else back with haze, scale or tone.
2. **Real drawing.** Scans carry the image. No flat vector shapes, no plain gradients as skies, no obvious repeated stamps. If a tree appears six times, it is six different trees.
3. **Depth.** At least four planes: something near and dark at the edge, the stage, the distance, the sky. Paper shadows between them.
4. **Life at the edges.** Something small goes on away from the subject: a dog, a bird, smoke, a snail. Quiet enough not to steal.
5. **Weight.** Feet touch ground, with a contact shadow. Scale is medieval (important means bigger) but deliberate.

## Colour script
- The year and the valley (s21 to s02) are in the colours of the old books: ultramarine sky fading to white at the horizon, spring green, vermilion, lead white, small gold. (#2B4FA0 #8FB3DB #7E9B4A #C8412B #F1E6CB #C9992E)
- The wood and the relic: blue-green dark, one gold light. (#12262B #1F4A46 #3B6A5A #E0AE3C)
- Order and the tower: greens go sour, vermilion and gold take over, the blue leaves the sky. By s08 only black, gold and blood red are left. (#120D10 #7A1F16 #D9A02B)
- The tear: the first colours that are not medieval: violet, acid cyan, hot pink, used only for things from outside. Solomon loves the look of the purple portal.
- s13 is lapis and gold only. s14 is burning orange with teal shadow. s15 is bone, dusty blue and long shadow. s16 is almost monochrome.
- s17 is bare vellum. The first colour back is the red of the Marotte. s18 has every colour of the film. s19 is candlelight.

## Motion
- Figures: 8 poses a second, rigid limbs, no in-betweening of faces (Solomon asked for it and likes it). A good hold beats constant wiggle.
- Camera: smooth, slow, motivated. It eases in and out, and never moves just to move. In the manuscript world it slides and pushes, as over a page. In the cosmos it may fly.
- Outsiders (light, stone, folded space, mathematics): 24 frames a second, continuous, weightless, no jitter. The contrast is the point: put paper and cosmos in the same frame whenever you can.

## Continuity
- The Fool and the Marotte (his puppet on a stick) always come from `assets/cut/fool/`. Nobody redesigns them. docs/cast/FOOL.md.
- **One tear** in the whole film: `kit/tear.py`, docs/TEAR.md. Same outline, same torn edge, same engraved flames. New creatures come out of IT.
- The valley of s02 returns in s06 (ruled), s15 (folded) and s18 (healed). Same castle, same river, same crooked house. People and things of the four pictures of the year are seen again in the healed page.
- One tower from s09 on: round, printed, the red wheel on top (`assets/cut/s09/tower.png`). It only gets smaller.
- His gold circle is always the same thin, perfect ring of light. Gold eyes have a ring pupil. When they are gold and when they are his own: docs/ACTING.md.
- The crown stays on his cap from s05 until he throws it into the hole in s17. The red robe falls in s12. His colour goes in s16 and comes back in s17.
- Before the tear, borders and margins hold only leaves. The creatures of the margins exist because of what he did.
- Each scene begins and ends on frames that its neighbours match. They are described at the top of each `scenes/sNN/NOTES.md` and kept as pictures in `out/handover/`.

## Tone
Affectionate, deadpan, a little mad: stiff paper people having enormous feelings. Violence is slapstick: no blood, no gore. Nothing sexual. **Holy figures of living religions are awe, never jokes or monsters.** After the tear it may be intense and a little scary (Solomon asked for traditional European demonic chaos first, then neutral and beautiful things as well), but never cruel.

## No words
Solomon: "No words at all". No readable words or letters anywhere, not even Latin on a ribbon, a book page or a banner. Use music notes, ornament, ruled lines or scribble too small to read. Two borderline cases are still waiting for Solomon's decision: docs/HANDOFF.md.

## What fails
Collage soup. Halos of old background round cut-outs. Figures floating. Mixed resolution (one soft thing beside sharp things). Everything moving at once. Generic science-fiction glow. The default 3D look. A cut that jumps for no reason. Big foreground shapes that nobody recognises within half a second. **The Fool standing with both arms straight out and legs together:** it reads as a crucifixion; use an X, a V, one arm up and one down, a lean, a bent knee.

## Cut edges
Never a white sticker outline. The paper rim is warm vellum (#D8C6A0 or darker), 2 to 3 px on screen, slightly uneven. The shadow does the lifting. Small or distant figures get almost no rim.

## Scale
A big world with small busy people in it. In wide shots people are 25 to 40 percent of the frame height. But a face that carries the story is at least a quarter of the frame high (docs/ACTING.md): when he decides something, go close.

## The beings from outside (build on these designs, do not replace them)
- **s13, the blue heaven:** a sky of painted strokes that follow slow currents, lapis with threads of gold; rings of gold angels. `scenes/s13/sky.py`. Solomon: "I love the angel sequence, it's beautiful and what I was envisioning."
- **s14, the builder-gods:** robed figures made of architecture, four flat inks (dark teal, teal, burnt orange, gold), ink contour, hatching in the shadows, a posterised orange sky with ink cloud lines. It must look drawn, never like default 3D. `scenes/s14/ink3d.py`, `gods.py`.
- **s15, the folding:** the stillness of Kay Sage: bone, dusty blue, long shadows, matt surfaces. The land is the painting itself, folded by Miura-ori, a rigid origami tiling, so the folding is exact and calm. `scenes/s15/sim.py`.
- **s16, the Geometer:** a six-winged seraph made of 19th-century plaster models of mathematical surfaces with engraved curvature lines, one perfect ring-lit eye, a black room, one hard light from the upper left. It is what medieval painters were trying to draw when they drew seraphim. `scenes/s16/render3d.py`, `tools/mathforms.py`.
- **The outsider** (`kit/outsider.py`): the small iridescent star solid that foreshadows them all.
