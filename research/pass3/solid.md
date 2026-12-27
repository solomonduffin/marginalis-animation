# From the page into the round: five scenes made better

Third pass, design tests. No scene of the film was changed. All pictures are in `img/`; the programs and the rig are in `out/check/solid/` (not in git, because it holds large files).

## 1. The solid Fool: `solid_fool_front.jpg`, `solid_fool_back.jpg`, `solid_fool_faces.jpg`, `solid_fool_test.mp4`, `solid_walk_test.mp4`

He is now a painted lay figure, as a workshop of about 1480 could have carved him.

- **It is him.** Every part is carved out of his own drawing: the outline is his, the paint is his, and the eyes, brows and mouths are his own drawn ones, laid on a carved head with a nose, cheeks, lips and a mouth that is really cut in.
- **He is a puppet.** Wooden balls at shoulders, elbows, waist and knees, sitting in hollowed sockets. When an arm bends, one sees how it is made.
- **He has a back.** Flat, unpainted, hollowed out against cracking, with the marks of the gouge, worm holes and one long drying crack. Paint stops a little way round the side, as it does on figures that stood against a wall. This is what the museum photographs of real backs taught.
- **The surface** is egg paint on white ground on lime wood, with fine cracks, and chipped down to the ground and then to the wood where a hand would rub it. The crown is gold leaf over red earth, with stones.
- **He acts** with changing heads, not with a moving face. Eleven are carved: calm, shock, delight, sad, wonder, happy, worry, curious, laugh, look, blink. Four kinds of hand, also exchanged. Swapping is right for wood, and it is how puppet films do it.
- **He walks** at eight poses a second, four poses to a step.
- **The change** from line to paper to wood takes 1.7 s: a line turns, it is a paper figure seen from the edge; it stands flat; then it swells like bread, a little too thick at first, and settles.

Still weak: the painted eyes look flat when the head turns far to the side. The hands are good at half length and a little smooth in a full close-up. The thighs are simple. He cannot sit without a new cut at the hip.

## 2. All his days: `days_2.jpg`, `days_test.mp4`

- One period of his walk was stacked in time, 416 moments deep, and carved as one solid. It joins to itself without a seam, so the dragon can be of any length. Here it is eleven periods, about 60 of his own heights.
- Each eighth of a second is a slat with a dark joint, so the film's own rhythm of poses can be seen and counted in its body.
- The page rises in the distance, so that every bend is seen, and dragon and page dissolve together into the starry sky. There is no end to be cut off.
- His earlier selves step out of the flank, each with a face and a gesture of one day: with the crown, and further back without it. They keep moving in their own moment.
- The flight runs against time, from him towards the past, close along the flank.

Still weak: in the middle of the flight the right half of the picture is empty page; the camera should turn with the bend, or something should lie there. The joints between slats make a net that is a little too regular. Far back the earlier selves should be younger; so far only the crown is gone. It is the slowest of the five to render.

## 3. The rose window: `rose_2.jpg`, `rose_test.mp4`

- **The path is planned, not found.** The figure of 120 rooms contains rings of ten rooms, each opening into the next by a five-sided door. The turn goes along such a ring and the lens stands on its axis. So it always passes through the middle of a door, never through a wall. One room passes for each 36 degrees.
- **The red room** is on that ring. It is a small red spot in the middle of the window; it grows, comes through the others, opens around us, and its glass is the whole sky. The painted blue sky turns ruby at the same moment, and its stars stay gold.
- **The glass** is cut from photographs of real panels of about 1200 to 1440, recomposed as five-sided panes with lead lines. No figure and no letter remains.
- **The gold** has bumps, collars and worn places where the red ground shows.
- Beams and panes that come near the lens or go through infinity get thin and vanish before they can fill the picture. That is what crowded the first proof.

Still weak: at the start the window is dense, and its smallest panes are too fine for half size and will shimmer there. The final needs full size and motion blur.

## 4. The hand through the page: `suns_2.jpg`

- New hand with real proportions, painted, not wax: flesh in two tones, brown drawn creases at every joint, nails, hatching that follows the round of the finger on the shadow side, an ink outline where the form turns away, fine cracks.
- It is seen from the back of the hand, so the nails face us. From the palm side fingertips without nails were hard to read as fingers.
- The holes are computed from the true section of these fingers with the page. The people of the village run from the nearest one. The thumb comes up inside the locked house.

Still weak: the village on the page is still small flat cut-outs, and the wrist is simple. In motion the holes must be computed again for each pose of the hand (about 2 minutes on the processor for the hand, seconds for the page).

## 5. Two doors: `doors_1.jpg`

**Yes, seven of him can be beautiful**, on three conditions the still keeps:

1. The light is the subject, not the copies. Rings of gold, engraved like waves on copper, spread over a floor of ground lapis from both doors. Where they strengthen each other there is a bright road; between two roads it is dark. The places of the seven are computed from the distance of the doors, not chosen.
2. Each of the seven does something else. The middle one is astonished, his neighbours look at him, the outer ones bow.
3. The picture is strictly symmetrical, so it reads as an altarpiece and not as a crowd.

Still weak: from the front the floor near the wall gets too fine and has to be softened. Single rings are hard to see at the edges; the scene should begin with one door, so that one sees plain rings first. The doors themselves are plain. It is the least surprising of the five, and the most dependent on its movement: rings that run, and seven who are one again when a door closes.

## 6. Time and how to make the finals

Measured rendering time for one picture at 1920 x 1080:

| Scene | Samples | Seconds | 10 s of film |
|---|---|---|---|
| The solid Fool | 128 | 6 to 8 | 80 poses, about 10 minutes |
| All his days | 144 | 19 with a new pose, less when only the camera moves | 240 frames, 45 to 75 minutes |
| Rose window | 160 | 13 | 240 frames, about 55 minutes |
| Hand through the page | 144 | 3 | 240 frames, about 15 minutes, and the hand for each pose |
| Two doors | 160 | 9 | 240 frames, about 40 minutes |


- Each scene is one Blender script, started through the project's queue. Moving scenes keep their finished frames and go on where they stopped. For finals change size and samples at the top of the script; nothing else depends on them. The hand and the doors have only a still so far.
- The middle of the rose's turn is fast; in the final give it 7 to 8 s instead of 5, and motion blur.
- Order of building: `tex.py`, `build_fool.py`, `build_head.py`, `prep_days.py`, `prep_glass.py`, `prep_suns.py go`; then the `r_*.py` scripts. The older `out/check/dim/` folder must still be there: it gives the sky, the 120 rooms and the village.
- The Fool moves at 8 poses a second, the camera and mathematical things at 24.
- `out/check/solid/README.md` tells how to use the rig in a new scene.

## 7. Sources

All photographs are CC0 from the Cleveland Museum of Art, records in `research/sources/solid3.jsonl`. For the wood: Saint Lawrence and Saint Stephen by Tilman Riemenschneider (1959.42, 1959.43), a second Saint Lawrence (1990.5), a lute-playing angel (1959.340), Saint John (1919.210), Virgin and Child (1962.207), Adam (1946.429.1), Jesse (2023.156), a panel (1916.787), the crown of Saint Elizabeth (1971.274). For the glass: 1919.591, 1919.592, 1921.105, 1977.89, 2024.171. For the gold: 1936.496, 1929.920, 1951.453. The ball joints are our own construction, not taken from a photograph.
