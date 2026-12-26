# s03 The dark wood. 14.5 s, 348 frames

A blue-green wood at night in 18 depths, cut from old paintings. 2D. The Fool and the Marotte, no snail, no crown, no Compass. Times are scene seconds (film time = + 77 s).

## What happens
- 0.0 to 0.6 the big trunk of s02 slides off, to 1.4 more trunks part.
- 1.0 he comes out from behind a dark trunk at the left, a careful step every 0.75 s (`worry`).
- 1.25, 1.625, 2.0, 2.375, 2.625, 2.875, 3.125 seven pairs of eyes open. 3.2 to 4.0 the camera goes in. 3.375 his foot stops.
- 4.375 to 4.625 he lifts his head. 4.5 all eyes half shut, 4.625 shut. Dead still to 5.6.
- 5.625 a light begins at the right and only grows. 5.75 to 6.125 the cock's head on his cap turns to it. 5.55 to 6.2 the camera goes to the two heads and stands there to 11.55.
- 6.375 `wonder`. Gold creeps over the dark grass.
- 8.25 the Marotte turns to him, 8.75 to 9.875 shakes her head twice: no.
- 9.875 to 11.0 he looks down at her and smiles (`curious`). 11.0 back to the light (`wonder`); she sinks under his chin. 11.4 his hand goes out.
- 11.75 he goes up the hill, 13.25 stands on the brow, black against the light.
- 13.0 to 14.1 we fly after him and past him (he is gone at 13.75). 14.1 to 14.5 one gold spark on near-black.

## First and last frame
First: the bark that ends s02, same place (`assets/cut/s03/in_trunk.png`). Last: the glint, centre (0,-40), about 36 px wide, the first frame of s04 (`out/handover/s03_last.png`). Both joins were checked by eye: they match.

## Sound events
0.0 to 0.6 the big trunk slides off, fast | 0.2 to 1.4 trunks part, low creaks | from 1.0 insects, a held low note | 1.125, 1.875, 2.625, 3.375 steps on grass; the last one stops dead | 1.25, 1.625, 2.0, 2.375, 2.625, 2.875, 3.125 a tiny click for each pair of eyes | 4.375 small rustle, he looks up | 4.5 to 4.625 all eyes shut: one click, then everything is silent, insects too, to 5.625 | 5.625 the light: one soft tone that only swells, to 13.8 | 5.75 to 6.125 three tiny clicks, the cock's head turns | 6.375 a small gasp, then only the light, to 8.25 | 8.25 two small bells, the Marotte turns | 8.75, 9.125, 9.5, 9.875 a bell on each shake | 9.875 small rustle, he looks down | 11.0 to 11.4 sleeve, arm goes out, her bells once, muffled | 11.75 he goes; feet at 12.0, 12.5, 13.0, 13.5, soft | 13.1 to 14.0 rushing air, past him at 13.7 | 13.8 the tone is loudest, then all sinks | 14.5 near silence

## Sound now
`audio/cues/s03.json` (32 cues). Wind from 1.5 s before the cut, two creaks, crickets, a low G. All of it stops with the shutting eyes; silence 4.64 to 5.625. Then one tone, G and D: the closed ring of the Compass, heard from far away. It swells to 13.8 and a thread of it runs 0.8 s into s04. For a composer: fear, silence, wanting. No pulse, no closing chord; it sinks into the glint.

## How it is built
- All in `scene.py`. Camera: `_cx`, `_cy`, `_cz`, `cam()`. Events as pose numbers, 8 a second: STOP, UP, SHUT, LIGHT, COCK, OPEN, NO, DOWN, BACK, GO, BROW. Held poses: ACT. Her head: SHAKE. Eyes: EYES (place, size, opening time). Light: `gold()`; gold on the grass: ROAD; light on figures and trees: LIT, BACKSH, CAST.
- Pictures `assets/cut/s03`: wood by `bake.py` (job lists cuts.json, cuts2.json), then `bake_r4` (grass, ivy; needs `bake_fox.py` for its helpers), `r5` (pin), `r6` (hose, shoe), `r7` (bark, slope), `r8` (body, palm, turf, light masks `k_*`), `r9` (cap, Marotte's head in five turns), `c2` (far arm). r8 imports r4 and r6, r7 imports r4.
- The Fool is the shared puppet `assets/cut/fool/motley` with this scene's own parts put in by `newparts()`.
- Other scenes use pictures of this one: the palm `p_palm8.png` (s08, s15), the trees (bakes of s02).
- Tools without the graphics card: `posecheck.py` (poses), `dry.py` (runs every frame to catch errors), `fit_in.py` (fits the first frame).
- Loaded but not drawn: stump, lamp berries, mushrooms, birch, twigs.

## Learned the hard way
- Owl, fox, stag, snail, hops, a second joke with the eyes: all taken out. One joke, once.
- The Marotte's "no" as a mirrored head could not be read. It needs a head drawn in five turns.
- The lids must close in two poses with the same outline, on the very pose his eyes arrive up there.
- Pale paper rims shine like a halo against the light: `bake_r9` removes them.
- `limbs()` turns arms as seen from outside into joint angles. `lock()` keeps the standing foot in place. After the brow he is painted before the hill, so that it hides his feet.
- In the flight 20 part-pictures make one frame; all must share one pose, and layers must be given back at once or memory runs out.
- `bake_r7` and `bake_r8` read `assets/cut/s03/before_r6` and `before_r8`.
- If the last frame of s02 changes: `render.py s03 --at 0`, then `fit_in.py` once or twice, then the final.

## Weak points
- The shut lids are pale almond shapes and can look like blank eyes (4.6 to 5.6).
- In the wide view (1.0 to 3.3) his face is small; only his posture says that he is afraid.
- The far right pair of eyes touches the edge of the picture (4.0 to 5.6; in EYES x 872, about 845 would clear it).
- Gold on the grass behind his open hand (8.5 to 11.5) can look as if his hand sets fire to it.
- The flight past him is short (13.5 to 13.75) and the hills in it are plain strips.
- His body is another drawing here (belted coat, ink lines) than in s02 and s04.
- As a black figure the Marotte is hard to recognise.
