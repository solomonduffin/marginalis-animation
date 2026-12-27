# s28 Threshing day and the night parade (version 3, new, 14.0 s)
Read DIRECTOR.md first. The one picture: 6.75 to 7.5, the giant head stands in the threshing floor and the small man in red hits it on the nose.

| time | what |
|---|---|
| 0 to 3.5 (3a) | the yard of s23, its own colours, still camera. Red beats .5, blue 1.25, red 2.0. In the dark of the barn one pair of eyes; after each blow two more (7 pairs). One pig lies with its ear on the ground. **2.5** a thud from below: the camera gives way for a moment, the straw in the ring jumps by itself, the pigs lift their heads. 2.75 red looks at blue, 2.875 blue turns round, they look at each other |
| 3.5 to 5.25 (3b) | nearer. Blue beats once more, very politely (4.25). 4.5 / 4.625 / 4.75 / 4.875 the floor rises, sinks, rises and cracks, glowing. **5.0 HIT**: the head breaks out, both men are thrown aside; 5.25 slabs of the floor cover the lens: under them the cut |
| 5.25 to 9.25 (3c) | the yard burns, three arms of demons fly up from behind the head. Red on a board beside its nose beats it at 6.125, 7.0, 7.625: it squints, it looks at him. 6.25 the woman comes with her basket and feeds it (7.5) as she feeds the pigs every day; 7.875 the mouth shuts, it chews to the right and to the left, 8.875 swallows, 9.0 opens again: more. Blue goes on threshing on the heap |
| 9.25 to 12 (3d) | the barn door flies open (behind it a winter night, snow, one lit window) and the night parade comes out towards us and off to the left: umbrella first (feels for rain 10.4 to 11, the others push it on), frog with a lamp, drummer with the gong, drum fish, flag goblin, lantern ... green cloth. 9.625 to 10.0 rake, shovel, basket, sheaf of the yard get up and hop after them. 9.5 a black arm, 9.75 the black div has blue by the belt, 10.125 he is in the air and goes on threshing over the hats of the parade. 11.5 the drum fish passes close to the lens |
| 12 to 14 (3e) | the sow runs straight at us, on her back a red devil who sits the wrong way round (we see his back). 13.375 only the snout, 13.875 two nostrils |

**First frame** = first picture of s23, only the pig in front lies down. **Last frame** = her snout fills the frame. Both exported to out/handover.

## Hidden events built
Y1 pig with its ear on the ground; Y2 eyes; Y3 horned pigeon in the row on the dovecote (0 to 2.5 sits, then looks); Y4 straw jumps; Y5 bats, and one white pigeon on the pearls; Y6 feeding; Y9 tools; Y10 umbrella; Y12 green cloth last; Y14 goose chases two devils against the current; Y15 queue at the mouth with the official and an empty pair of shoes (3e); Y16 snow and window. New: three with a rope pull at a tooth (3c to 3e); an owl lives in his right ear, a horn blower in his left; an axe man on top of the ear.
Not built: Y8 (the tail on the flax board), Y13 (shadows that go on beating). Y11 (bird on eggs) is drawn but lies behind the crowd most of the time.

## Sound
0.5 blow (red); 1.25 blow (blue); 2.0 blow (red); 2.5 one deep thud from below, straw rustles; 2.75 to 3.5 silence; 4.25 one very soft blow; 4.5, 4.625 creak of boards; 4.875 the floor cracks; **5.0 HIT**; 5.0 to 6.4 slabs and planks fall; from 5.25 fire, screams, wings; 6.125, 7.0, 7.625 flail on a nose (soft, wet); 6.875 and then every second blue's flail on straw; 7.5 slops fall into the mouth; 7.875 mouth shuts; 8.25, 8.5, 8.75 chewing; 8.875 swallows; 9.0 mouth opens; **9.25 barn door bursts open**, gong and drum of the parade; 9.625, 9.75, 9.875, 10.0 tools jump up; 9.75 the fist closes; 10.0 he is lifted; 11.5 to 11.9 great drum passes; 12.0 the sow squeals, hoofs, louder; 12.0 to 13.0 goose; 13.75 snout, one breath.

## How it is built
`scene.py` time and shots. `set28.py` the things: yard with a burning sky (uses scenes/s23/yard.py, read only), crater, head, the men and the woman of s23 anywhere (`man`), tools, div with one long arm, the road of the parade (`PATH`, `way`). `OFF[0]` moves head and crater 380 px to the left in 3d and 3e, because the barn door stands behind the head in 3c.
Pictures: `paint.py` (brush and pen), `bake_head.py` (head of Herri met de Bles, painted over 4 times as large, 11 states of the face), `bake_set.py` (sky, glow, heap, slabs), `bake_fig.py` (tools, sow's head, arm), `bake_front.py` (sow from in front, rider from behind), `bake_clean.py` (oni and lantern without their writing).
The look of the crowd is scenes/s26/tune.py. Every arm has a crew of its own (`setup`).

## Tried and thrown out
Sow in three quarter view (sow_0..3.png, still in assets): large she was a brown cushion, and the change to the front view jumped. Same crew in several arms: 56 % twins side by side; now 3 %. Writing on the lantern and on the robe of the drummer. Large dark figures in the middle of the lower edge: they covered the chewing mouth.

## Weak points
The black div is small and grey; his arm is clearer than he is. The parade walks out in the right half and hides the woman. In 3c the picture hardly moves as a whole for four seconds: the life is in the face, the arms and the near figures. The wall on the right in 3d and 3e is plain.
