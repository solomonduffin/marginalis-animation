# Direction: what this film is and how it must look

Solomon's own words (docs/SOLOMON.md, docs/PROMPT.md) outrank this file. docs/ACTING.md outranks it for poses, faces and timing. Everything here was decided by the director (the main agent) unless it says otherwise.

## The story in five steps
1. **He wants to be seen** (s02). That is why the light tempts him.
2. **The Compass gives him that, and takes him** (s04 to s08). Gold eyes mean: it has him. In the mirror he wipes out who he was.
3. **He breaks the page** (s09), wakes up, and spends the middle of the film trying to shut what he opened. Every try makes it worse.
4. **Three times a hand is held out to him** (s13 angel, s33 the Reader, s16 Geometer). To take it he must let go of the Compass. Twice he cannot. The third time he does.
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
- The valley of s02 returns in s06 (ruled), s15 (folded) and s18 (healed). Same castle, same river, same crooked house. The healed page shows the valley of s02 only; nothing of the four pictures of the year returns there (it was planned and not built).
- One tower from s09 on: round, printed, the red wheel on top (`assets/cut/s09/tower.png`). It only gets smaller.
- His gold circle is always the same thin, perfect ring of light. Gold eyes have a ring pupil. When they are gold and when they are his own: docs/ACTING.md.
- The crown stays on his cap from s05 until he throws it into the hole in s17. The red robe falls in s12. It should be one garment: a closed red gown with full red sleeves and spotted fur cuffs, as in s07, s09 and s10 (`assets/cut/s07/king3`, `assets/cut/s09/king/`, code `scenes/s10/actor10.py`). s08, s25, s11 and s12 still show the shared `robe`, out of which bare blue and ochre arms come. Whoever rebuilds one of these scenes uses the gown. His colour goes in s16 and comes back in s17.
- Before the tear, borders and margins hold only leaves. The creatures of the margins exist because of what he did.
- Each scene begins and ends on frames that its neighbours match. They are described at the top of each `scenes/sNN/NOTES.md` and kept as pictures in `out/handover/` (not for s01: its last picture is the first of s21).

## Chains that run through the film
Change one link only if you know the others.
- **The Marotte**, his friend and conscience, always follows him: in his hand s02, s03; let go s04; at the edge s05, s06; dropped s07; on the rubbish heap s08; cannot get through the crowd s10; looks up at his tower s11; folded into the ball s15; red in the Geometer's eye s16; comes back s17; pulls the thread s18; sits beside him s19.
- **The daisy:** the man in blue is turned to gold for it, but it stays white (s08); the hare brings it out of the hole (s17); it goes into the seam (s18).
- **The red thread:** spool on the table s01; coil round the Marotte's neck; loose end in his torn sleeve, then the seam s18; the scar s19. Scribes really sewed holes in parchment with coloured silk.
- **The painted child** loses its colour s04; red again s18; its hand on his sleeve s19.
- **The hats** are put on in s06 and fly off in s11, s25 and s18. Eyes in the walls s08; windows again s18.
- **The Compass** is in his right hand, unless the scene is about changing hands (wrong today at 2:27.8 and 6:54).

## Tone
Solomon: act 2 should be "kind of fun and crazy", with "beautiful scenes, bizarre scenes, scary scenes (not too scary or dark or evil)", and "it should make you think". What comes through the portal "should generally be more intense and a little scary", first "traditional old European demonic chaos", then also neutral and beautiful things.
The director adds: affectionate, deadpan, a little mad: stiff paper people having enormous feelings. Slapstick instead of blood, never cruel, nothing sexual. **Holy figures of living religions are awe, never jokes or monsters.** No figure may look like the caricature of a people: a man in a brimmed hat and an old man with turban and book were taken out of the crowd of s08 for this reason. The king's nose, gold and grin are an open question (docs/HANDOFF.md).

## No words
Solomon chose "No words at all": images, music and sound only, no lettering that needs to be read. The director made it stricter: no readable letter anywhere, not even Latin on a ribbon, a book page or a banner. Use music notes, ornament, ruled lines or scribble too small to read. Two borderline cases wait for Solomon's decision: docs/HANDOFF.md.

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
- **The outsider** (`kit/outsider.py`): the small iridescent star solid. It flashed in s04 in version 1 and was taken out, because no viewer could say what it was. Now it is only the jewel in the initial (s18, s19).
