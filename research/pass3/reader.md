# The Reader, its hand and its loom

Third pass, design tests. No scene of the film was changed. All pictures are in `research/pass3/img/`.

| | still | moving test |
|---|---|---|
| The Reader, design 1 (not chosen) | `reader_1.jpg` | |
| The Reader, design 2 (chosen) | `reader_2.jpg` | `reader_test.mp4`, 6 s |
| The hand | `reader_hand.jpg`, closed: `reader_fist.jpg` | `hand_test.mp4`, 5.9 s |
| The loom, second attempt | `loom_2.jpg` | `loom_test.mp4`, 4 s |

## 1. The Reader

**What it is.** A row of tall black leaves without end. Each leaf has the outline of a stretched skin, a gilt rim, a gold knot with a round opening, and below it a field of 15 x 20 punched holes. It has no head, no eyes, no legs, and no thread that holds the leaves together.

**Design 1, the Volvelle.** The front is a nest of six open knotted discs, like the turning paper discs in books on astronomy. Beautiful, but as a front end it reads as a horn or a trunk, and the openings do not line up, so one does not look *through* it. Not chosen. The discs could return as a detail.

**Design 2, the Quire. Chosen.** The front leaves hang open like cards held in a hand. The silhouette is clear at any size and belongs to nothing that lives.

What makes it alive:

1. **Leaves turn, the row does not wriggle.** Every leaf turns about its own long axis, a moment after the one before it. A wriggling row is a caterpillar; a turning one is a thought passing through.
2. **It nods.** It stops, and the front leaves tip toward the thing. Only then does it take it.
3. **It takes things as one picks a card.** One leaf slides *behind* the painted tree, lifts it out and turns edge-on. The tree is gone; bare vellum with the first drawing stays in its place.
4. **It has read it.** The holes open into a dot picture of the tree, and the picture runs up the row from leaf to leaf. Then the sheep.
5. **It stops.** At the end all of it turns and faces us.

**Still weak.** The tree is a small scan (332 pixels) and gets soft when it is lifted toward us: use a larger tree. The leaf that takes the sheep is quick. In the far part of the row the holes are too small to read, which is fine as long as the front leaves carry the picture.

## 2. The hand

Not a glove and not a borrowed model: a form built from bones, pads, the ball of the thumb, the mound under the little finger, tendons and a hollow palm, then cut into 117 leaves by slanting planes. The proportions come from general anatomy. Afterwards they were compared, roughly and by eye, with two drawings: palm and fingers with Camillo Procaccini's sheet of hands, the swelling of the forearm with Dürer's *Arm of Eve*. No correction was needed. It was not traced from either.

- **0.3 to 0.9 s** The leaves arrive from the right and become an arm.
- **to 1.75 s** Wrong: seven thin fingers and a thumb, spread like a fan. They can be counted.
- **to 3.15 s** Better, still wrong: five fingers and a thumb, all of one length.
- **from 3.9 s** Right. Palm up, thumb open, and then nothing moves at all.

The change runs as a wave from wrist to finger tips: each leaf turns edge-on and comes back as another cut of another hand. The stillness after it is what makes the offer clear. Keep at least two seconds of it.

**The fist** is the same form with one value changed (`close` from 0 to 1). The still shows fingers round an empty hollow. Its movement has not been tested.

**Still weak.** The palm is dark; the hollow reads through the gold lines and not through light. The Fool in this test only looks, worried, then shocked, then sad; the acting belongs to the scene.

## 3. The loom

**First attempt: failed.** A slanting view from above, with a cone of threads to a woven disc. The threads crossed in front of the disc, the leaves floated about without purpose, and the land came out as mud.

**Second attempt: works.** The land hangs in the sky and faces us like a round window. It is a small world of its own: river, fields and ploughland in a spiral, with castle, houses and trees standing outward all round its rim, and the sky woven about it. Every crossing of the weave has one colour of the painting. Sixteen leaves of the Reader stand round it as the pegs of the loom and turn over in a wave. A sheaf of threads rises from the ground to each leaf, passes through its opening and goes to the edge of the weaving. Each thread has the colour of its own spot of ground, and under the threads the land is bare vellum.

The round grows from the middle outward while we watch. It is no spinning top: it turns by a few degrees a second.

**Verdict.** It reaches the quality of the first proof of the hand (`alien_2.jpg`). Keep it. The strongest second is about half way, when the bare warp stands round a small finished land like the rays of a sun.

**Still weak.** The front of the picture is full: leaves, threads, weaving and landscape at once. In the scene the land below should be emptier, so that the eye rests on the round. The dark leaves cover the lower ground. Two of the rocks on the rim read as posts; choose other things for those places. The Fool is not in this test; small, on the ground, he would give the size.

## 4. Time

Measured alone on the graphics card at 1920 x 1080, 64 samples, without the start of the program:

| | for each picture | 1 second of film |
|---|---|---|
| Reader | 1.1 s | about 26 s |
| Hand | 1.3 s, and about 2 s on the processor for cutting the leaves (only while it changes) | about 80 s |
| Loom | 9.2 s | about 220 s |

The film engine lays the result over the scene in about 0.1 s for each picture of the moving tests. The loom is slow, and the reason has not been looked for. Even so, twelve seconds of loom are about 45 minutes.

## 5. How to build the final

1. **One material for all three.** Leaves, hand and loom use the same black with gold, the same knots and the same holes. The hand is what the Reader's leaves become, the loom is what they do together.
2. **Beings at a smooth 24 pictures a second, paper at 8 poses.** This difference does more for the strangeness than any form.
3. **Render the being alone on a transparent ground**, and lay it over the real scene in the film engine. The painted world stays the painted world, and the scene can be changed without rendering the being again.
4. **Whatever is taken** is drawn by the film engine until the leaf has it, and is a card on the leaf afterwards. Draw it in front of the being before the lift, or it jumps.
5. **Bare vellum:** every plane that can be emptied needs a second picture of the same size, with the ghost of the drawing and a cut edge.
6. **Order:** the Reader comes and reads; the valley empties; the hand; the loom gives everything back, but round. The hand closes on nothing after that.
7. The programs of these tests are in the working folder `out/check/reader/`, which is not in the repository. They have to be moved into the scene when it is built.

## 6. Material

- Gold knots: Albrecht Dürer, woodcuts after knot patterns, CC0, already in the project.
- Painted land, tree, sheep, castle, houses: the film's own cut material; its sources are listed with the film.
- Downloaded for this (`research/sources/reader3.jsonl`):
  - Albrecht Dürer, *Arm of Eve*, 1507, Cleveland Museum of Art, CC0.
  - Camillo Procaccini, *Study of Hands*, c. 1590, Cleveland Museum of Art, CC0.
  - Carletto Caliari, *Studies of Hands*, c. 1586, Cleveland Museum of Art, CC0.
  - Monogrammist SCF, blackwork print for goldsmiths, The Metropolitan Museum of Art, CC0. White figures on black: a second pattern for the leaves if the knots are not enough. Not used yet.
- Wanted and not received, because the server refused after several tries: two sheets of hands from old books on palm reading, an engraving of the muscles of the hand, a tapestry with a leopard.
