# s02 The good valley. 26.875 s, 645 frames

One long travelling shot to the right through a painted spring valley. 2D. Version 4 (29 December 2026): the Fool has a new story, THE PAGE BROUGHT BACK. Times are scene seconds.

## What happens
- 0.0 wide valley, plough team, sower. 0.125 a red butterfly, 0.625 a dog after it; the camera sinks and runs along. 1.5 to 4 a boat with musicians. 2.9 to 3.5 the dog runs through the sheep.
- 3.75 the butterfly sits on the easel of a woman painter, the dog stops. Camera near and still 4.0 to 4.5. 4.375 on.
- 5.0 the butterfly sits on the loose page in the poet's hand. 5.875 the dog bites the page, 6.125 pulls, 6.375 has it. 6.5 the poet: oh! 6.875 his empty hand, still.
- 7.25 the dog bolts, the camera goes with it and rests from 8.1 on lad, man in red and house. 8.0 the lad jumps over the dog. 8.875 the dog stops beyond the pig, the page in its mouth, and looks back; it stands there until 11.6.
- 8.75 the plank hits the cap, 9.125 it flies, 10.0 it sits on the pig, 10.125 the man pats his bald head, 10.5 the lad laughs, 10.75 goes on.
- 10.0 the poet comes in from the left behind the lad, STILL LOOKING FOR HIS PAGE, the empty hand before him.
- 10.6 to 11.0 camera nearer and up to the roof. 10.75 to 11.5 the bundle goes from boy to thatcher and lies on the rafters. 11.5 it startles the sparrows and the dog.
- 11.625 the dog runs on with the page, the camera with it. 11.875 **the Fool kneels on the path before it**, his open hand out: give it to me? Still from 12.25.
- 12.75 he holds the Marotte before its nose: a stick (he `smug`, she `worry`). Its nose goes up. 13.5 up with her, the dog hops. 13.75 down, it crouches.
- 14.125 he stands and draws back his arm, held 14.375 to 14.6. 14.625 THROWN: his empty hand flies out to the right, she is behind his back. 14.75 the dog runs past him to the wood, the page falls (15.0).
- 15.125 she peeps out, 15.25 to 15.75 the two look at each other (`delight`, she `laugh`). 15.75 he bends for the page, 16.0 has it and looks to the house. The camera goes there 16.0 to 17.0.
- 16.375 one leap. 16.875 **he lays the page into the poet's empty hand**; both hold it to 17.5. 17.5 the poet holds it up, glad; 17.875 it is in his book.
- 17.625 the Fool stands and waits, his open hand on his breast (`happy`, brows up), to 19.4. 18.25 the poet lifts his eyes and looks at him, held; 18.875 his red book goes up, 19.25 it is before his face and stays there.
- 19.375 the camera goes in, 19.875 stands. He still smiles. 20.375 his face falls (`sad`). 21.5 one look to the Marotte, she is sad too. 22.375 the camera goes out.
- 22.75 he turns: the snail has come after him and looks up. 23.25 he bows to it (`happy`). 23.875 he straightens up, the Marotte in his arm, 24.125 walks upright into the wood (seen from the side, not from behind). 25.7 to 26.0 only her head still looks out from behind the trunk. 26.7 the trunk fills the picture.

## First and last frame
First: the wide valley, after a hard cut from the blue winter evening of s24. It need not match anything (the pale rims and the dark hedge at the lower left, left over from the old join with s01, are gone). Last: dark green bark, the first frame of s03 (`out/handover/s02_last.png`). If it changes, run `scenes/s03/fit_in.py`.

## Sound now
`audio/cues/s02.json` (57 cues, made for version 4 of the picture; the table before it is `out/versions/s02_v4_before/cues_s02.json`). Temporary. Nobody has heard it.
- Bed: one spring wind, plough and harness to 3.6, a lark. Drone of the song without its tune 2.0 to 11.0.
- **The tune still comes twice and its last note is missing both times.** 11.02 the merry band runs off with the dog to him, cut at 14.4; the last note would fall on 14.64: there he throws, and his hand is empty. 15.525 one gut string, only for the gift, cut at 19.1; its last note would fall on 19.125: there the book covers the poet's mouth. For a composer: the tune may not return after that.
- The first sound of the Marotte's voice (bell) is at 15.25, when she comes out from behind his back; the second, small, at 21.875.
- The spade: blade in at a quarter (17.25, 18.25, 20.25 ...), earth flies on the half second.

## How it is built
- `scene.py`: camera, far planes, plough team, sheep, painter, boat, drawing order. `act2.py`: all events, times as constants at the top. `zonec.py`: house, wood, builders, pig; `fd()` draws the Fool. `dog.py`: dog, butterfly. `valley.py`: the painted set in planes. The wood is drawn by `act2.wood`, no longer by zonec: from the meadow it is greyer and softer (`shade`), and turns into the dark wood of s03 between 30.5 and 31.5. The poet with the raised book: `book_arms` turns both forearms at the elbow until the hands hold the book. The roof, the straw, the sparrows and the flying earth of version 3 are `roof()`, `sparrows()`, `earth()` in act2.py, so that s06, s07 and s18 do not change.
- **Other scenes load this code.** s06 and s07: valley.py. s18 (`val18.py`, `heal18.py`): valley.py, zonec.py and, from scene.py, setup, flock, painter, river_acts, ramp, back. s05 bakes: bakelib.py, bake_rim.py. s11/bake_heart.py reads the text of bake9.py. s18, s23, s24: cpu.py.
- Look without the graphics card: `python scenes/s02/cpu.py out.jpg 9.0,9.5 [columns] [width]`.
- Pictures: `assets/plates/s02`; `assets/cut/s02`, above all cast6 (poet, builder1), cast4, dog4, fool2, fool_back, v2.
- Order of the bakes: 1, 2, 3, cast, patch4, 4, patch5, 5, 6, horse, rim, patch6, cut6, cut7, 7, 8, dog, rig1 to rig4, strokes, 9, fool2, r2 to r8, touch, c1, c2, c3. Version 3: `cut_roof.json` (cut server), then `bake_roof.py`: thatcher and boy are the two reapers of `people/spinola_reaping.jpg` (Getty, CC0; the same book as the other builders), vest and apron repainted; the straw is the sheaf of the same picture. `thatch0.png` and `thatch2.png` lie in the pixels of `house_half4.png` and can be drawn over the house in any scene (`act2.roof`, first lines). Then `bake_r9.py` (round 1 of repairs): timber, beam, cap, sparrows and the laughing face without their even black outline and pale rim, the poet's head with open eyes, the far towns sinking into mist, the strokes of grass on the lawn; new files `*_v3.png` only. Then `bake_r10.py` (round 2): the poet's sleeves, forearms with hands, and his robe without the white point of the cape (upL, upR, lowL, lowR, torso_book). Run it again after bake_c3, which rebuilds the old arms (`armBR`, `armBL`, no longer shown). (cut*, patch*, rig*.json are job lists for the cutting tools.)

## Learned the hard way
- Two clocks. act2.py is in story time: same as scene time to 4.0, stands until 4.5, then scene time - .5; the dog and the butterfly have a third one until 4.5 (scene.py: runclock). zonec.py, dog.py and the sheep keep an older clock because s18 plays them. Do not change them.
- bake_c1 builds cast6/poet anew: run c2 and c3 after it. bake9 starts from copies in `assets/plates/s02/_before9`: delete the matching copy after an earlier bake. bake_r5 starts from `assets/cut/_inputs/s02`.
- The wood stands at x 4210 and moves to 3898 while his face fills the picture.
- The page in the mouth of the dog is drawn by `dog2`, after its release by `page2`, in the hands by the points S.fhand and S.phand: village() must be drawn before fool(), and both before page2().
- The man in blue is mirrored from the moment he looks for the page until it is in his book, so that his empty hand is on the side of the Fool. He turns in one pose at 17.875.
- The Marotte behind his back: the Fool is drawn twice, the second time without her and without the arm that holds her.
- An empty hand flung out with the stick still visible is no throw; a straight arm with a fist is "look there"; a hand at the belt is no breast.
- In the close view he is drawn at depth -800 and the camera moves in; `near()` keeps his place.
- The figures of s07 (hammer, blueman) proposed for the roof have thick black outlines and did not suit this painter. Straw tied with one long rod read as a yellow crate, narrow sheaves as bottles: it must be a mat with a ragged edge. A mallet that swings near the boy looks as if it hits him: he stands a rung lower while the man hammers.
- The sparrows were to leave a hedge; there is none here. They sit on the ridge and the bundle startles them: a cause one sees.
- A figure must not be left in one place and found again in another: the poet stood gaping in the meadow and then smiling at the house, and a stranger took him for another man. He is now seen walking there.
- A camera that goes along with a walking man at his own speed makes him tread on the spot. It stands, or goes slower than he.
- Sleeves that end before the shoulder look like loose props. One part per joint, and the upper one stays on the body.
- The glance of the man in red (22.125) was taken out: it was missed, and that nobody stops is the stronger snub.
- The dog BETWEEN the lad's legs was a dark tangle with a shoe on its back. A cause must have air round it: he jumps, the dog is under him.
- The poet at the far left edge, turned away, with a book that was suddenly up: nobody saw an answer to the Fool. He must stand beside him, look first, and the book needs its way up.
- Between two views of one place nobody may change places: the man in red had crossed the ladder.
- `red()` in `builders()` binds pose and face as defaults: the lad's pose is made after it.
- A mirrored figure bends the other way: angles change sign.
- AI viewers misread: a white butterfly on the white page, a closed book as a brown box, the back of a bald head as a helmet, two men turning away at once. A somersault was a knot of limbs. An exit of half a second was not seen; it needs three.

## Weak points
- The dog cannot turn its head: "she is a stick" is told with nose up, hop and crouch.
- While it crouches the page lies close to its paws. When it runs it passes between his legs.
- The man in blue turns round in one pose (17.875), and his small book becomes the large red one in one pose (18.875).
- The Fool is small in the wide pictures; his face is large only from 19.875 to 22.4.
- The wood stands farther right before the close view than after it.
- The boy on the ladder is seen from behind and has the straw across his back. The end of the lad's plank at the left edge (16.5 to 19.9) is only half explained.
- The musicians in the boat and the woman painter move little.
