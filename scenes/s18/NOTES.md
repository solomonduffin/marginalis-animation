# s18 The mending. 34.1 s, 819 frames

The small ones climb out to him, the great ones go home. He sews the hole shut with a thin red wool yarn out of the seam of his own jacket, the world gets well, the man in blue gives him his daisy, he steps out of the picture to his friends in the margin, and one stroke of his brush carries us to the snail. 2D. Times are scene seconds. All moments have names in `timing.py`; use the names. Version 4 (after the third critique, "speed up the end"): 34.1 s instead of 57.5. Second round (29 December, night): before it 36 s, `out/versions/s18_v4_first/`; version 3: `out/versions/s18_v4_before/`.

## What happens
**Out and home, in one picture.** 0 the last picture of s17. The small ones first: 0.125 hare and 0.5 cat climb out over his open hand; the worried one, dog and cock jump over the edge by themselves; the gong monk stands small behind dog and cock. All in place by 2.25.
- 1.625 the hellmouth comes from the right, 2.125 stops, shuts its jaws in four poses while the fire goes down, lowers its head to him, he waves (2.375); 3.375 to 4.0 in. One movement.
- 3.3 before it is quite gone, the learned hand of the Reader. **3.875 to 4.5 palm on palm.** His hand up; the print of it shines in the other one, which sinks back into the light with it (4.625 to 5.125).
- 3.625 far behind the hand, small and violet, the white Geometer; its eye looks at him, 4.375 the lid closes, gone 5.0.
- 4.875 the little angel, 6.0 to 6.75 hand in hand, then she goes behind him and stays at his shoulder.
**The child.** 6.75 it looks over the edge, grey; 7.5 it lays its hand in his open one, under his thumb; 7.875 the red runs in; 9.125 it smiles.
**Thread.** 10.0 the child lets go and points to his breast. 10.625 to 11.375 near view of the open seam. 11.375 he looks down (`o`), 11.875 has the end. **12.0 to 12.75 he draws it out of the seam as long as his arm, 13.0 leads it over to the Marotte, 13.125 it goes round her stick: she is the needle.** 13.5 cut wide: he stands; the small ones hop up behind him while the end goes from hand to hand; first prick 14.625, then every 0.75 s; last pull 18.125 to 19.125.
- **One breath, 19.125 to 20.4.** 20.375 the daisy in the seam. 20.625 goodbye: they wave; he lets the thread go, it lies down and slides away after them; the child last (gone 21.75).
**Healing**, no cut. 21.75 the page changes, 21.875 the pen, 22.375 he walks into it. **23.0 to 24.375 colour runs out of the seam and nothing else happens.** Then in 0.75 s trees, brook, eyes, house, hats, poet blue (25.125). One slow camera movement over the land to the poet.
**The daisy.** 25.75 the man in blue looks at him, 26.25 holds it out; he has shut the red book, which he put up against the Fool in s02, and carries it at his side. 26.375 the open hand of the Fool comes; **26.75 to 27.375 both hands are on the stem**; 26.875 he smiles, bends his head; he lets go, the Fool draws it to him, 27.75 smells it, 28.375 looks up at him; 28.5 he nods.
**The step.** 29.125 cut: from the other side of the seam, past the poet, five steps to the lower edge, the flower in his hand; the child's hand is up already. 29.875 he sees it, 30.125 takes it, sits on the gold bar, 31.25 feet on the shell, on the last note of her tune.
**One stroke.** 31.625 cut, near: he sits on the vine with the daisy, the child's hand on his sleeve. 32.0 the brush touches the red thread that lies there; a green shoot, rolled up like a fern, grows out from under it, on along the thread to the snail, which crawls ahead slowly, and comes out before its nose. The camera follows (from 32.125) and does not stop at the cut to s19. 33.625 the snail stops and looks at it. There is no last hole any more: the seam goes over into the vine.
- To find in the land and the border: as before (sun on its nail, goose, head, lantern, sow). The border is only seen whole in s19 now.

## First and last frame
First = last picture of s17 (this scene draws it with s17's own live code). **Last = a close view in motion**, `margin.slide(3.875)`: s19 goes on in the same movement, one frame later, with the same functions (`fullpage()`, `margin.py`, `child18.home`, `grow18.py`). s19 draws the page from a kept copy of this scene. **After any change here or in s02 or s13: `python scenes/s19/keep18.py`, render s19, `python scenes/s19/join.py`.** No 3D frames are needed for that.

## Sound events
0.125, 0.5 paws; on his palm 0.75, 1.125 | 1.625 fire comes, 2.25 to 2.6 jaws, fire out, 2.75 breath, to 3.9 | 3.875 palm on palm, 4.5 print | 4.1 the eye stands, 4.5 lid | 4.875 wings, 6.0 hands touch, 6.75 wings | 7.5 a small hand, 7.875 to 9.0 red, 9.125 smile | 10.0 lets go | 11.375 he sees it, 12.0 to 13.1 thread slides, 13.125 round the stick | 13.875 to 14.25 hand to hand, 14.375 tight | pricks 14.625, 15.375, 16.125, 16.875, 17.625; pulls half a second later; last pull 18.125 to 19.125 | 19.3 to 20.2 nothing | 20.375 daisy | 20.75 to 21.7 steps going down | 21.875 pen, 22.375 steps | 23.0 colour | 24.5 brook, 24.5 lids, 24.75 house, 24.875 hats, 25.125 blue | 26.75 both hands on the stem, 27.375 it is his, 27.75 sniff | 29.125 steps, 30.375 hands, 31.25 feet on the shell | 32.0 to 34.1 the branch grows

## Sound now
Temporary (`audio/cues/s18.json`, 66 lines), moved with the picture on 29 December, night. Nobody has heard it and it is not mixed yet. The lute plays the tune of home ONCE, whole (23.0, 24.09, 25.19, 26.28, 27.375: G A B A G, the last G is the daisy in his hand). Her tune begins at 28.0, on his face, last note 31.25. The band starts after the cut (31.875); its last D falls on the join with s19. True silence 19.3 to 20.2.

## How it is built
- `scene.py` (camera, seated Fool of s17, page, `fullpage()` for s19), `timing.py`, `great18.py` (leaves, great ones, angel), `sew18.py` (child, sleeve, thread, stitches), `heal18.py` (land, colour front), `step18.py` (flower, step; `ik()`), `jokes18.py` (every running joke; its times stand at the top of each part; `front()` is called by `child18.home()`, `page()` by `pagecast.py`, so s19 gets them too).
- The Reader: `bl_hand18.py` and `bl_reader18.py` run the Blender files of s33 with other movement (`rd18.py` = the leaves, no longer used), then `bake_reader.py`. Commands stand at the head of each. The print on its palm is drawn live (`great18.reader`). `bake_hand5.py`: his free arm with a five-fingered hand (`fore5_wave`, `fore5_lie`, put into the rig in `scene.seated()` only while he waves and touches) and `reader/tail.png`. The sleeve narrows to the wrist and has a dark side.
- **Hands:** `bake_open.py` makes the five-fingered open hands of the standing Fool (`open5_L`, `open5_R`), the hand that holds the child's (`fore5_grip`) and its thumb alone (`grip_thumb`), which is laid over the child's hand. `child18.over()`: a figure drawn once more inside a small circle, for fingers over a hand (the step).
- **The man in blue with the daisy:** `bake_smile.py` makes from his three drawings of s08 `assets/cut/s18/poet/*`: `_b` with the shut red book, `_s` with a smile (only mouth and brows are drawn anew), `_t` head bent to the Fool, `_n` he nods. `heal18.poet()` says which when; `step18.takes()` is the Fool's half.
- **The light on the figures:** `great18.model()`, a shader over a kept group: form from the outline (and up to two ellipses), warm with thin gold strokes from the upper left, dark violet hatching away from it. On the seated Fool, the Marotte and the pullers (0.25 to 21.75), on the hellmouth. Its strength is 0 in the first picture, so the join to s17 holds.
- `gripfist()` paints his closed hand once more over what it holds (the thread; for the child's hand only the thumb). `sew18.fool()` sets both feet on the ground with `step18.ik()`. In the first 0.6 s of the healing `heal18.fool()` draws the puller of `sew18` in his last pose: he does not leave the picture while the page changes. `scene_v1.py` = first version, **still live** (vine, crowd, last seconds; `oldtime(t)`), with `layout.py`, `pagecast.py` (31 small people), `acts18.py`, `val18.py` (valley through s02's code), `child18.py`, `helper18.py`, `mini.py`, `skin.py`.
- **The yarn:** `bake_yarn.py` makes `yarn.png` (two strands, fibres) and `yarn3.png` (three yarns together). `sew18.yarn(S,points,width,three)`; from the jacket 2.9 units, for the sewing 8 to 13 units of three yarns; `sewn` stands in for `KP.thread` while kit/tear.py sews.
- **The seam in the jacket:** `bake_seam.py` paints `seam_open.png` (near view, drawn on the torso of the seated Fool by `sew18.thread`, the hanging end is live) and `torso_seam.png` (the standing Fool, put into his rig in `scene.setup`).
- **The new branch:** `grow18.py`. `tip(m)` how far it has come (m: clock of the margin, `timing.margin_`), `vines(S,V,k,x)` draws the border but the stretch between him and the snail only as far as x, `shoot()` the curl. `margin.slide()` is the camera, for both scenes.
- **The goodbye:** `sew18.SETS` who sets off when, `STEPS_` the way down, `off(p,who)`, `dropped`/`falls` the thread, his raised hand is `bye` in `sew18.fool`. Border: `jokes18.bighead`, `lantern`, `offended`.
- Borrows live: s17 `scene.py`, `scene_v1.py`, `world.py`; s19 `margin.py`, `pull19.py`, `clock19.py`; s02; s13 `angels.py`; `scenes/t_*`; cut-outs of s04 s05 s06 s08 s10; `kit/tear.py`, `hands.py`, `outsider.py`.
- Makers, once each: `bake_hand.py`, then `bake_great.py` (giant's hand, no longer used, Geometer; `bake_form.py`, the many-armed one, is no longer used either; inputs in `assets/cut/_inputs/s18/`), `bake_hide.py` (hellmouth), `wallchild.py`, `mini.py` then `unwrite.py`, `goldie.py`, `props.py`, `leafedge.py`, `pen.py`, `heal.py`, `cut1.json` and `cut2.json` (for `tools/cut.py`). Look: `look18.py` (stills), `cpu18.py page out.jpg 26 0 80 .4655 .4` (border and people of the finished page, no graphics card).

## Learned the hard way
- Flames sum their speed from second 0: `fire()` starts from s17's value. Do not touch.
- `cleanpool()` before each frame, or single frames get a violet veil.
- The skin is mirrored where it is pulled (`grab`), else it smears. The closed page in close view is an enlargement of the wider shot (`near`); at the zoom itself the pulled skin is black.
- The last seconds are counted back from DUR (`oldtime`, `margin_`), so the length can change; what loops on the page (4 s) goes on in s19 from the same moment.
- Call `fists()` once per puppet, or the hands shrink twice.
- Great ones sucked in with flashes read as "being eaten". Each stops, looks at him, goes in by itself.
- Figures of living religions only stand, fly or look. No readable signs.

## Tried and thrown out
- The stone giant's hand (version 2): the Reader has its place.
- Queue alone with the camera nearer (round 2): too long and too even, said three viewers. It goes in with the hellmouth now, as one crowd.
- The torn sleeve at his throat, a dark slit with red ends: read as a bleeding wound. Never dark, never near the neck.
- The Marotte taking the thread out of his sleeve: he does it himself now.
- The many-armed one: a holy figure of a living religion must not leave as a gag. It does not come any more.
- Open seam in torn paper with a thick curled red thread: read as guts or a worm. Thin twisted wool from a row of stitches, no loop.
- All of them gone over the edge in two pictures: read as a fault. They walk, one after the other.
- His shared open hand (a mitten) on the learned hand: read as a wave or a stop.
- The learned arm fading out in the air: a cut-off glove. It ends in leaves now.
- Camera close to the seam (2.6) while the page changes: cut the child's face off, and he seemed to come back from somewhere.
- Front leaf over his raised hand: the two hands must be side by side.
- Umbrella behind the snail: only its tip was seen. It stands on the branch now.
- Goose at the lower end of the brook: the sheep drink there on the last page.
- Paper devil as tall as in the opening on the last page: the Marotte's stick stood between him and the child.
- A fist round the child's hand, with the child's hand shining through: a pink lump. An open hand of five fingers, the small one laid in it.
- The queue of drolleries behind the hellmouth and the row of leaves the Reader's hand fell into: nobody read them, and two crowds stood side by side.
- The glowing last hole at the end of the branch: a third ending. The hole is sewn, that is enough.
- The dropped thread sinking point by point: it stood in a peak at his leg. Between the two who hold it, it hangs in one bow at once.
- The step as a deep crouch over the bar (rounds 1 and 2 of version 3): a knot of arm, thigh and hanging foot, the hands could not be seen. Sitting on the bar reads at once.
- Daisy of the seam at the height of the poet's hand: nobody knew which one was given. His own hand must stay clear of it, too (38 to 47), or he seems to pick it.
- The poet with a second daisy on the last page: the gift was undone.
- The Marotte riding the tip of the vine from 51.25 to 55.75: nobody saw her, and she was missing beside him.
- Paper devil at the moment of the child's smile (19.5): two things at once.

## Weak points
- 2.5 to 4.5: the hellmouth, the hand and the white Geometer are three great ones in two seconds; the Geometer is small and easy to miss.
- 26.9 to 27.4: the Fool's own face is wide open with surprise while the poet's softens; his fist on the stem is a closed hand, not five fingers.
- 29.2 to 29.9: he passes in front of the poet in five steps; for two poses he covers him.
- 13.5: the cut from sitting to standing is a jump, he is not seen getting up.
- 14.6 to 18.1: small ones at the left edge pull a thread that is hardly thicker than a line there.
