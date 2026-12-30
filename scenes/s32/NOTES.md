# s32 The brake (version 4, 17.25 s)

## What happens
Film time. The code uses an inner clock (see `now()` in scene.py): film 0 to 0.875 = inner the same; 0.875 to 2.375 = inner minus 0.5; 2.375 to 12.5 = inner minus 1.25; 12.5 to 17.25 = inner minus 0.75.

| time | what |
|---|---|
| 0 to 0.875 | everything has stopped in the last pose of s31. The flames of the hole burn down to a stop (0 to 0.6), all but him and the hole goes dark by 0.3. ONE thing still moves: a large gold star falls from the top, close past him, to the lower right (in the picture from about 0.08, down at 0.42) before the one with the broom (430 high, comes in from the right 0.0 to 0.25); he looks at it and at once sweeps it under the edge of the page (0.5 to 0.875) |
| 0.875 | cut, near: he stands on their heads, arms up, the open Compass in his fist; three rows look up at him and grin (one, front row at the left, has the smile that hangs down) |
| 1.625 | all at once: fear, every pair of eyes goes up; golden rays come down from above, BEHIND the rows and him. 1.875 he looks up too. From 2.0 the rows tremble |
| 2.375 | cut **on the first clap**, straight to him in the rays, closer than the page of the beginning: page and runners are dark, the garlands of border and frame are gone, snippets fly up from below the picture. The great garland before the tower stands open for two poses; the heads under him jerk, he goes on looking up into the rays |
| 2.625 to 3.0 | the great garland folds to the middle: **clap 3.0**; the shut fan stands for two poses, tips over, is gone (3.5). From 2.625 he looks down at it |
| 3.125 to 3.5 | the five who carry him fold together under his feet, he sways: **clap 3.5**, one is left. He drops, 3.625 lands on spread legs, looks up into the light (from 3.875) |
| 3.5 to 4.5 | the last devil, the smile hangs down; 3.75 he sees it too, 3.875 fists at his cheeks, 4.0 runs, 4.25 is behind the gown and trembles. Small, at the edges: the goose walks through it all (from 2.5, lower right), an egg cracks on the ledge of the picture and a horned chick looks out (3.0 to 4.0, left), the queue turns round, the door is put down |
| 4.5 to 5.125 | **no dissolve: we are pulled back from him.** The page with him and the hole shrinks to the small tower in the great land, his feet stay on his feet |
| 4.75 to 7.875 | wide, smooth. He stands black before the hole; the hole leaves him and floats up to the right (4.75 to 6.2). The thousands sit down row after row. From 5.25 a blue wheel with gold rays rises, in it the many-headed one, dark at first; about 6.75 he stands whole; 6.77 to 7.62 all arms open, three rings deep, two of three far hands hold something. He is alone on his tower |
| 7.875 to 8.875 | near him. He comes up from behind his Compass, afraid (sad brows, trembling mouth). 8.25 his hands sink. 8.625 the gown begins to give |
| 8.875 to 9.625 | **the robe:** it hangs in deep folds from arm to arm, sleeves pushed together, one side still at the shoulder (8.875, 9.0), then the other side too (9.125), from 9.25 all of it falls by itself over his hands, gone 9.625. He looks at it, mouth open |
| 9.625 to 10.875 | **the quiet look at himself, 1.25 s:** thin, in his own old clothes, lids low, mouth shut, sad brows; one hand opens (still from 9.875). Nothing else moves |
| 10.875 to 12.5 | he looks up again: `wonder`, quiet mouth, brows up; 10.875 to 11.25 the open hand goes up to the great one, a loose red end hangs out of the cuff. **11.5 to 12.02 ALL faces shut their eyes, row after row from the top down**, and stay shut until the cut |
| 12.5 to 17.25 | on the tower, the robe lies beside him, nothing is broken yet. The red thread runs out of his sleeve up to the hole (there at 13.0). **13.125 the first crack**, to 13.375 from the back edge past his feet through the wall; he looks down, `shock`; 13.5 the piece sags; 13.75 it breaks, 14.0 the right third of the tower goes down and he with it; speck about 16.05; **the hole leaves the picture while he falls:** from 14.0 it slides up, faster and faster, still open and nearly as large as before (radius 192 to about 155), half out at about 15.4, wholly gone at 15.95; his hand and the thread aim at it; 15.95 to 16.2 he is a point of light, a star. **16.2 to 17.11 the star flies one wide round through the night** (left, down, up, over the top, back to the middle) and leaves fifteen small stars that go out one after the other; the thread has left him before that: at 15.89, as the hole goes out of the picture, it slips from him and runs up after it (gone at 16.18, before he is a star); the star flies through a pure star sky; 17.11 he is in his place, one among the others |

**First frame** = `LP.last` of scenes/s31/lastpage.py, loaded live, the clock of the flames AND the clock of the stage (S.T) set to the end of s31 (its DUR is read from its scene.py). None of the small ones is in the picture at 0.0. If s31 changes its last page, render s32 again. **Last frame** = the star field of out/handover/s12_last.png WITHOUT the hole = first frame of s13.

## Sound events
**Temporary, made without hearing it, only measured; the table `audio/cues/s32.json` is the truth.** Compared with the finished picture on 29 December. One place (the draught of the hole, only a trace, it goes to the right with it), one bed (a low G, then the hum with closed mouths), then the hits.
- 0 to 0.6 the draught of s31 burns down. **0.42 the star lands**, the small gong of golden things; 0.55 the broom, two strokes. 1.1 to 1.55 nearly nothing.
- **1.625 sixty gasp at once**, and one low G begins and grows to 6.7: he is coming long before we see him.
- **2.375, 3.0, 3.5 CLAP**, each smaller, a fan runs shut before the second and the third. 3.625 he lands on his feet, 3.77 a small gasp, 4.0 three paper steps.
- 4.45 to 5.25 one long breath in: we are pulled back. Cloth, far away: thousands sit down. From 5.2 the hum of the many-headed one (as in s12), enormous and calm, on G; **6.875 all arms open**: one soft gong and eight soft folds, no blow.
- 8.6 the robe gives, **9.2 it falls**, 9.625 it lies. **10.0 to 10.85 nearly silence** (below -30 dB): he looks down at himself. Put nothing here. 10.9 a breath in, the hum comes back.
- **11.5, 11.625, 11.75, 11.875** four soft low tones, G D B G, going down: the eyes shut.
- 12.5 the thread; **13.125, 13.25, 13.375 cracks**, 13.5 it sags, **13.75 it breaks**, 13.95 stones, 14.0 to 16.0 his fall; the hum only goes away from him.
- **16.2 he is a star**, small glass notes go round with him (15.89, before it, the thread slips away), **17.11** a last high ting. The wind from 14.0 on is the same recording at the same seconds as in s13 and lies over the cut. The draught of the hole goes up and away with it (gone at 16.2). s13 has its own rush from 0.2 and its glass notes from 2.42: nothing doubles.

No joke near him: goose, egg, chick and the door have no sound, on purpose. Not laid either: 2.0 paper trembles, 3.25 the shut fan falls over, 4.25 it trembles behind him, 8.25 the Compass sinks.

## How it is built
(Times in this section are the inner clock.) `scene.py` divides the time, `now()` turns film time into the inner clock; `MIX` is the pull back: old and new picture lie on each other, his feet on his feet (F0_, F1_ = their places, GR = how much smaller he is in the wide one).
`stop.py`: `still` (`small7a` = star and broom), `faces`, `folds` (background from `LP.scene`; the chains are drawn here: `SHUT` the fold pose by pose, `ph(p,c)` how far the chain of clap c is). In `folds` the dark (`hush`), the calmer flames beside him (`quiet`) and the rays (`gold`, painted rays of sun1.png, only some of them, fading outwards) are laid down in `behind=`, that is under the chains, the tower and him. `king` holds the Compass through all of 7b. Two faces are added to the paper devil in the memory of this scene only: `awe`, `leer`.
`deep.py`: `rise`, `awe`, `edge`, `fall_`: the Form and the fall of scenes/s12, loaded and partly replaced: `heads` (breath, eyes shut), `part`/`arm_at` (the layer deco.png over the stars, gone by 15.5), `halo`, `crown_of_hands`, `far_arm` (the far arms), `gown` + `sleeves` while it is on (the breast between the two armholes lies once more over the sleeves, then the horn), `slipped` once it is off the shoulders (slip.png hung on a mesh; GL = how far each side has slid), `broken`/`PIECE`/`CRACK_`, `thread`, `flight` (WAY = the round of the star, GO, HOME), `spark`; `_hole` replaces `FA.hole` (HGONE = when it is wholly out, clock of s12), `_draw` replaces `FA.draw` (no second star flashing in the middle).
Pictures, in this order: `bake.py` parapet.png; `bake_slip.py` slip.png and horn.png (the king's own gown, its painted stripes laid along hanging folds); `bake_form.py` the weapons (aged pewter, dark line, one engraved line), the smooth breast, the two faces of the paper devil (its lid_*.png are no longer used); `bake_deco.py` hair2d/hair3d.png (flowing hair in lighter blue and gold along the painter's own strokes: directions measured in the scan) and deco.png (the small faces, the moon, the bow drawn whole); `bake_lids.py` half_* and shut_* for all heads. All in assets/cut/s32/form/; assets/cut/s12 is untouched.

## Tried and thrown out
- The page from far a second time, with border and frame folding like a fan (old 2.875 to 3.625): said the same as the beginning. The code for it is still in `folds` and only its last clap is seen.
- The mouth open in the quiet look at himself: a shock, not quiet.
- A dissolve into the wide view: two of him and two holes; nobody understood that it is the same place.
- Goose, egg, star and broom all in the first second: only the star is left there, the others moved into the claps.
- Rays in front of the paper devils: mud.
- The change of faces in the wide view: nobody sees it.
- Fewer devils from pose to pose (`open=`) for the claps: they are simply missing. Now the paper folds.
- He turns his back to us in 7b: looked as if his face had been taken away.
- A small piece of floor that breaks: seen too late.
- The gown taken off sleeve by sleeve: it jumps. Upper sleeves behind the gown: the lower ones float like bottles.
- `smile` for the wonder: he grins at a holy being. The crowned red face on the breast: right behind his head in the wide view.
- The green cloth that sinks in the wide view (K10), the falling card (K4).

- A gown that slides as one flat sheet with a straight line across it: a red box. Sleeves rolled up in single rolls: sausages.
- The grey child beside him (wide and near): nobody knew why it was there.

## Weak
- 0.42 to 0.7 s: the star lies only two poses before it is swept away; quick, but the only thing that moves.
- 4.6 to 4.7 s: for two or three frames the upper edge of the old picture lies across the larger hole.
- 6.45 to 7.85 s: the lower third is dark; single creatures only in the first row.
- 9.25 to 9.5 s: the falling gown passes behind his hands although his arms were in its sleeves.
- 15.55 to 16.35 s: the strands of the breast, much enlarged, are broad blue and gold streaks beside the small falling man; they are gone only at about 16.75, so the star flies over the last of them.
- 14.55 s: his shoes come near the giant fingers, which do not react.
- The wide figure is still the one of s12 (version 2); his gown lies behind it as a flat heap.
