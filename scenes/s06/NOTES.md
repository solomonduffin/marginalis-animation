# s06 ORDER: 25.0 s, 600 frames

All times are scene seconds, checked on the final.

**Version 3 (27 December 2026): only the king's nose is new**, the softer nose of s08 (`scenes/s08/nose.py`, `soft_nose(..., always=True)`, so it does not jump when his own eyes come back). He has it from 1.125 (first pose in the air of the jump) to the end, and in every painted portrait, smiling and angry. Before 1.125 he keeps the old nose, because the first frame is the last of s05. Times, poses, light, sounds, first and last frame are those of version 2. Before: `out/versions/s06_v3_before/`. Checked again after the first stranger had seen it: the nose sits in every face, live and painted, no seam, no jump; nothing had to be changed, so `out/versions/s06_v3r1/` is the same film as the present final.

**Comparing with the old final:** the old one is supersampled, the present one is a draft. Every edge therefore differs a little, and from 17.5 to 19.125, where the camera is close to the painter, the brown paper edge round her and the easel is about twice as wide. That comes from the kit, not from this scene (read from the code, not rendered both ways): `edge` in `kit/engine.py` is limited to 13 render pixels, and a draft pixel is twice as large. It goes back to the old width with full settings.

## What happens
- **0 to 1.875.** The last picture of s05 stands still. 0.25 a rope jerks: it is a painted cloth. By 1.0 it is pulled up, and behind it lies a crooked green valley (the country of s02). The Fool and the Marotte stay. He jumps towards us, lands 1.375. The camera looks over the valley.
- **1.875 to 7.75, three strokes on the hill.** Each time he raises the Compass, strikes, and the land obeys; then quiet. The times of the strikes here are the first pose of the swing (half way down); the blow arrives one pose later: 2.375, 4.25, 6.25.
  - **2.25 strike one.** A gold line runs to the horizon; 2.375, 2.625, 2.875 the river snaps straight.
  - **4.125 strike two.** 4.375 to 5.125 one wave of square fields and equal trees.
  - **6.125 strike three.** 6.375 to 6.75 houses straighten. 6.625 he lifts the Compass to the horizon, the old skyline sinks, towns stand up (all the same print). **7.25 the gate comes down: the strongest.**
- **7.75 cut, the house.** Close: tongue out, `concentrate`, gold eyes. A crooked house between the legs of the Compass. 8.125 to 8.875 it is squeezed, held to 9.125, falls over, **9.375 lies flat**. 10.375 a hatch opens, a man looks out. 11.125 a hat lands on him. 11.375 he smiles.
- **11.875 cut, the hats.** Four people talk a little. 12.25 they look up. **12.625 all hats land.** 12.875 all wear the same smile.
- **13.6 to 15.0, the portraits.** 13.875, 14.0, 14.125 framed portraits of the crowned Fool clap in; a wall of them.
- **15.0 cut, the painter.** Alone and glad: she has painted a poppy on her portrait of him (done 15.375). **16.0 all portraits turn angry.** 16.25 her eye opens. 17.0, 17.125, 17.25 three strokes: she paints the flower out. 17.25 to 17.75 camera to her face; a tear from 17.5, held to 19.125 over the painted smile.
- **19.125 cut, the flower.** Dusk, one crooked poppy. He comes in from the right, `angry`, gold eyes. 19.875 his hand closes on the stem. 20.125 to 20.5 he pulls it straight. **20.75 it breaks.** 21.0 to 21.625 a petal falls. **21.25 his OWN eyes, `sad`**; nothing moves until 23.0. 23.0 the crown glows; 23.125 to 23.375 gold runs down over his eyes: `blank`. 23.625 the fingers open, 24.125 the flower lies. 24.42 a gold line shoots up out of the cut stem; 24.56 to 24.88 dark.

## First and last frame
- **First:** the last frame of s05, as a cloth (`assets/plates/s06/cloth.png`, `cloth_cap.png`), with the living Fool before it in the same pose. The two pictures are nearly equal; the paper of the film moves a little.
- **Last:** a vertical gold line at x = 0 on black, the same drawing (`goldline()`) with which s07 begins. Practically equal.

## Sound events
0.25 rope jerks | 0.35 cloth up | 1.375 lands | 1.875, 3.75, 5.75 he raises the Compass | **2.375, 4.25, 6.25 the blows arrive** | 2.375, 2.625, 2.875 river | 4.375 to 5.125 fields | 6.375 to 6.75 houses | 6.75 line, towns, rumble | **7.25 the gate** | 8.125 to 8.875 the house groans, then nothing | **9.375 flat**, straw | 10.375 hatch | 11.125 one hat | 11.875 talk, 12.25 silence | **12.625 all hats, one sound** | 12.875 smiles | 13.875, 14.0, 14.125 portraits | 15.375 one warm note | **16.0 ANGRY, one hard sound** | 17.0, 17.125, 17.25 brush | 17.625 tear | 19.875 hand on the stem | 20.125 to 20.5 creak | **20.75 it breaks** | 21.25 to 23.0 only air | 23.0 thin high note | **23.125 the gold runs down** | 23.625 fingers | 24.125 flower down | 24.42 the line.

## Sound now
Temporary, measured, never heard by anybody. Looked through on 29 December 2026: the picture of version 3 has exactly the times of version 2 (compared frame by frame), so the table of 24 December stayed, except the three strikes. They sounded on the pose half way down and now sound where the blow arrives. The three dance beats of the third stroke are the blow (6.25), the towns (6.75) and the gate (7.25). Table before: `out/versions/cues_before_v3b/s06.json`.

One place: air over the valley, smaller each time something is taken away. The dance of s05 comes back only as a few clipped beats at each stroke. From 16.02 to 19.1 the ring very low and beating: fear. Under his own eyes only air. The low chord of the crown (23.125) rings 0.75 s into the dark of s07; a gong played backwards ends on the cut. The rests are meant: do not fill them.

## How it is built
- `scene.py`: flat cut-outs, no 3D. **Its constants are action seconds.** `HOLDS` and `inner(t)` add four rests, so later moments come up to 2.5 s later in the film. `acting.py` holds his poses (LAND, LEAP, RAISE, STRIKE, LIFTED are in use).
- `cpu.py 11.7,12.7 .45` shows the layout without the graphics card; some bakes use it too.
- Pictures: `assets/cut/s06/`, `assets/plates/s06/` (not in git, only the scripts can remake them). Valley and squares: `bake_hold`, `ground` with `bake_ground`, `bake_order2`, `bake_close`, `bake_trees`. Towns: `bake_town`, then `bake_city`, `bake_block`; `bake_misc`, `bake_maytree`. People and portraits: `bake_faces`, `bake_portrait`, `bake_own`, `bake_flower`, `bake_extra`, then `bake_paint` (reads `assets/cut/s06/old/`: keep that folder), `bake_r1`, `bake_r2`, and `bake_soft` last (the soft nose in the three portraits in use: `port0_soft`, `portal_soft`, `portar_soft`; the old files stay, s11 reads `port0.png`). His hand at the flower: `bake_hand`, `bake_sleeve` (they read functions out of `scenes/s07/bake_r1.py` and `lib.py`).
- **The cloth:** three steps at the top of `bake_cloth.py` (it uses `s05_empty.py`, `cloth_only.py`, and the outline from `bake_flat.py`). The time written there, 15.958, is old: use 22.458.
- `bake_faces`, `bake_flower`, `bake_portrait`, `bake_town`, `bake_city` save check sheets to a folder of an old session and stop if it is missing: change `SP` first.
- Borrowed: valley, trees, animals of s02, the cast, `scenes/t_villagers`. Others use from here: s11 (portrait, smile), s18 (tree), s25 (squares, trees, houses).

## Learned the hard way
- The same gesture three times, each with ONE answer of the land, made it clear. Stamping, nodding and other signs were unreadable.
- The land needs a cause: only when he lifts the Compass to the horizon do the towns make sense.
- No pose with both arms out: it reads as a cross.
- A clean digital smile or tear on a painted face looks pasted. `bake_paint.py` paints them with the hairs of a brush.
- White eyes are kept for himself: the portraits have gold eyes.
- A forearm that begins at a round elbow in the air was the worst joint: the upper arm must go behind the chest.
- The scene prints its own light over the cloth: correct the cloth until the PRINT equals s05, not the file.
- The equal towns need clear gaps, or the repetition looks like a mistake.
- 32 s was too slow. If time is needed, take it from the start, never from the tear or his own eyes.
- `from kit.motion import step` must stand after the import of `moves.py`, which has its own `step`.

## Weak points
These are seen and left alone on purpose: the order for version 3 is "only the nose". The cures come from reading the code; none has been tried.
- 1.4 to 7.75: the only shadow is one oval between his feet, so he seems to hang before the hill. Cure: in `fool_wide`, for `i>=3`, one `ground()` under each shoe instead of the single one.
- 20.9 to 23.6: no stem comes out below the fist, but there is a long one when he lets go. 20.75: the pale leaf jumps to the top of the stump (`leaf(P[8],..)` is drawn behind his wrist before the break and in front after it).
- 15 to 19: slits between the portraits show bits of the green crowd picture. Cure: one dark board behind `canvases`.
- 0.25 to 1.0: the cloth is not understood as a cloth. 20.75: the fist hides the break; only the petal and the stump tell it. 6.25 to 7.25: houses, towns and gate come within one second.
- 1.4 to 7.75: his face is small; only the body tells what he feels. The Marotte is a small forgotten thing at the left edge.
- 7.75: he holds the Compass in the other hand than on the hill.
- 11.375: the smile of the man in the hatch is hidden by his beard.
- 13.9 to 15.0: ring and rays make the portraits look like a saint's.
- 19.9 to 24.1: his forearm still ends in a large round elbow with a pin and hangs loosely before the chest, beside the best face of the scene.
- 24.42: the gold line out of the stem serves the next scene; nothing in the story explains it.
