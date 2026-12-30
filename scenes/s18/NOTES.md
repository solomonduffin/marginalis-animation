# s18 The mending. 36 s, 864 frames

The small ones climb out to him, the great ones go home. He sews the hole shut with a thin red wool yarn out of the seam of his own jacket, the world gets well, he steps out of the picture to his friends in the margin, and one stroke of his brush carries us to the snail and the last hole. 2D. Times are scene seconds. All moments have names in `timing.py`; use the names. Version 4 (after the third critique, "speed up the end"): 36 s instead of 57.5. The order is new, things overlap, the gestures are as slow as they were. The version before: `out/versions/s18_v4_before/`.

## What happens
**Out and home, in one picture.** 0 the last picture of s17. 0.125 to 2.25 four small ones climb out over his open hand, half a second apart: hare, gong monk, cat, the worried one; dog and cock on the other side. Then they sit at the left and stay in the picture.
- 1.25 meanwhile the hellmouth comes from the right with the queue; 1.75 it shuts its jaws, lowers its head and looks at him; 2.5 he waves; 2.5 to 3.375 in.
- 3.125 the learned hand of the Reader. **3.75 to 4.75 palm on palm.** The print shines; 5.0 the hand comes apart into leaves; the front leaf stands beside his raised hand and nods; gone 7.125.
- 4.25 behind it, smaller and deep in the hole, the white Geometer; its eye looks at him, 5.875 the lid closes; gone 6.5. With one nod he answers both.
- 6.25 the little angel, 7.375 to 8.125 hand in hand, then she goes behind him and stays at his shoulder.
**The child.** 8.125 it looks over the edge, grey (to 9.25, all grey gone 10.4); 8.875 it takes his hand, which goes straight on from the angel to it; 9.25 the red runs in; 10.5 it smiles.
**Thread.** 11.375 the child lets go and points to his breast. 12.0 to 12.75 near view of the open seam. 12.75 he looks down (`o`), 13.25 has the end, draws it out. The paper devil stands there after the near view. 14.0 cut wide: he gets up while the end goes from hand to hand; first prick 15.25, then every 0.75 s; last pull 18.75 to 19.75.
- **One breath, 19.75 to 20.75.** 21.625 the daisy in the seam. 21.875 goodbye: they wave; one after the other they go down over the edge, the child last (gone 23.0).
**Healing**, no cut. 23.0 the page changes, 23.125 the pen, 23.625 he walks into it. **24.25 to 25.625 colour runs out of the seam and nothing else happens.** First wave 25.625: trees, brook, eyes in the walls. Second 26.25: house, hats, poet blue (26.75). One slow camera movement over the land to the poet; no trip to the castle. 27.5 he holds out the daisy, 28.375 the Fool has it, his face with it until 30.125.
**The step.** 30.125 cut, two steps to the lower edge, beside the poet; the child's hand is up already. 31.0 he sees it, 31.375 takes it, sits on the gold bar, 32.25 feet on the shell, on the last note of her tune.
**One stroke.** 33.0 cut, near: he sits on the vine, the child's hand on his sleeve, brush lifted. 33.5 the brush touches the red thread that lies there; a green shoot, rolled up like a fern, grows out from under it, under the snail, up before her head and on to the last hole. Leaves and flowers open behind it. The camera follows the tip (from 33.625) and does not stop at the cut to s19. 35.6 the snail sets off.
- To find in the land and the border: as before (sun on its nail, goose, head, lantern, sow). The border is only seen whole in s19 now.

## First and last frame
First = last picture of s17 (this scene draws it with s17's own live code). **Last = a close view in motion**, camera about (45, 895, 1.66), `margin.slide(1.5)`: s19 goes on in the same movement, one frame later, with the same functions (`fullpage()`, `margin.py`, `child18.home`, `grow18.py`). s19 draws the page from a kept copy of this scene. **After any change here or in s02 or s13: `python scenes/s19/keep18.py`, render s19, `python scenes/s19/join.py`.** No 3D frames are needed for that.

## Sound events
0.125, 0.625, 1.125, 1.625 paws; on his palm 0.75, 1.25, 1.75, 2.25 | 1.25 fire comes, 1.75 jaws, fire out, 2.125 breath, to 3.375 small feet | 3.75 palm on palm, 4.75 print, 5.0 comes apart, 6.3 the row runs home | 4.875 the eye stands, 5.875 lid | 6.25 wings, 7.375 hands touch, 8.125 wings | 8.875 a small hand, 9.25 to 10.4 red, 10.5 smile | 11.375 lets go | 12.75 he sees it, 13.375 thread slides | 14.375 to 14.875 hand to hand, 15.0 tight | pricks 15.25, 16.0, 16.75, 17.5, 18.25; pulls half a second later; last pull 18.75 to 19.75 | 19.75 to 20.75 nothing | 20.9 small steps, 21.625 daisy | 22.0 to 22.9 steps going down | 23.125 pen, 23.6 steps | 24.25 colour | 25.75 brook, 26.125 lids, 26.25 house, 26.875 hats, 26.75 blue | 28.375 daisy, 28.5 sniff | 30.125 two steps, 31.6 hands, 32.25 feet on the shell | 33.5 to 35.75 the branch grows

## Sound now
Temporary (`audio/cues/s18.json`, 67 lines), laid anew on 29 December for the 36 s. Nobody has heard it and it is not mixed yet. As before, with these changes: the lute plays the tune of home ONCE, whole (24.25, 25.28, 26.31, 27.34, 28.375: G A B A G, the last G is the daisy in his hand). Her tune begins at 29.0, on his face, u 0.27 instead of 0.3, last note 32.25. The band starts after the cut (33.27); its last D falls 0.875 s into s19. The vine sound follows the shoot. True silence 19.95 to 20.85.

## How it is built
- `scene.py` (camera, seated Fool of s17, page, `fullpage()` for s19), `timing.py`, `great18.py` (leaves, great ones, angel), `sew18.py` (child, sleeve, thread, stitches), `heal18.py` (land, colour front), `step18.py` (flower, step; `ik()`), `jokes18.py` (every running joke; its times stand at the top of each part; `front()` is called by `child18.home()`, `page()` by `pagecast.py`, so s19 gets them too).
- The Reader: `bl_hand18.py` and `bl_reader18.py` run the Blender files of s33 with other movement (`rd18.py` = the leaves), then `bake_reader.py`. Commands stand at the head of each. The print on its palm is drawn live (`great18.reader`) and flies over into the front leaf (`great18.readerleaves`: the same dots, two linear maps); the nod is played at half the speed of the pictures. `bake_hand5.py`: his free arm with a five-fingered hand (`fore5_wave`, `fore5_lie`, put into the rig in `scene.seated()` only while he waves and touches) and `reader/tail.png`. The sleeve narrows to the wrist and has a dark side.
- `child18.over()`: a figure drawn once more inside a small circle: that is how fingers lie over a hand (child and Fool, twice).
- **The light on the figures:** `great18.model()`, a shader over a kept group: form from the outline (and up to two ellipses), warm with thin gold strokes from the upper left, dark violet hatching away from it. On the seated Fool, the Marotte and the pullers (0.25 to 34.5), on the hellmouth. Its strength is 0 in the first picture, so the join to s17 holds.
- `gripfist()` paints his closed hand once more over what it holds (the child's hand, the thread). `sew18.fool()` sets both feet on the ground with `step18.ik()`. From 34.5 to 35.25 `heal18.fool()` draws the puller of `sew18` in his last pose: he does not leave the picture while the page changes. `scene_v1.py` = first version, **still live** (vine, crowd, last seconds; `oldtime(t)`), with `layout.py`, `pagecast.py` (31 small people), `acts18.py`, `val18.py` (valley through s02's code), `child18.py`, `helper18.py`, `mini.py`, `skin.py`.
- **The yarn:** `bake_yarn.py` makes `yarn.png` (two strands, fibres) and `yarn3.png` (three yarns together). `sew18.yarn(S,points,width,three)`; from the jacket 2.9 units, for the sewing 8 to 13 units of three yarns; `sewn` stands in for `KP.thread` while kit/tear.py sews.
- **The seam in the jacket:** `bake_seam.py` paints `seam_open.png` (near view, drawn on the torso of the seated Fool by `sew18.thread`, the hanging end is live) and `torso_seam.png` (the standing Fool, put into his rig in `scene.setup`).
- **The new branch:** `grow18.py`. `tip(m)` how far it has come (m: clock of the margin, `timing.margin_`), `vines(S,V,k,x)` draws the border but the stretch between him and the hole only as far as x, `shoot()` the curl. `margin.slide()` is the camera, for both scenes.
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
- Umbrella behind the snail: only its tip was seen. It stands on the snail's tail now.
- Goose at the lower end of the brook: the sheep drink there on the last page.
- Paper devil as tall as in the opening on the last page: the Marotte's stick stood between him and the child.
- The step as a deep crouch over the bar (rounds 1 and 2 of version 3): a knot of arm, thigh and hanging foot, the hands could not be seen. Sitting on the bar reads at once.
- Daisy of the seam at the height of the poet's hand: nobody knew which one was given. His own hand must stay clear of it, too (38 to 47), or he seems to pick it.
- The poet with a second daisy on the last page: the gift was undone.
- The Marotte riding the tip of the vine from 51.25 to 55.75: nobody saw her, and she was missing beside him.
- Paper devil at the moment of the child's smile (19.5): two things at once.

## Weak points
- 0 to 3.4 is full: climbers left, hellmouth right, at the same time. The official is hardly seen.
- 6.25 to 7: the angel comes while the last leaves and the Geometer are still going.
- Hellmouth: the shut jaws still show a gap with teeth; it grins more than it bows.
- 8.9 to 11.9: of the small ones only the heads are in the picture, at the lower left.
- 25.9 to 26.6 eyes, house and hats lie close together; who looks at the house misses the lids.
- 33.5: the first bit of the shoot comes out behind his leg; one sees it well from 33.8 on.
- The turning jewel in the initial draws the eye beside the shoot.
- His shoes point down: when he stands and pulls he stands on his toes. His hand at the angel and at the hare is still the shared mitten.
- Goose, bucket, sitter and door are small; seen only by those who look for them.
