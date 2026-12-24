# s21 May, the river (new, 24 December). 7.5 s, 180 frames
The lower picture of the May page of the Spinola Hours, taken apart into layers and put back in the same place. Nothing is stretched; the picture is shown at .74 of its own pixels. A first final of 8.0 s (history/s21/1351_final.mp4) was tightened to the longest length of 7.5 s; the half second came out of the start and the ride, not out of the greeting.

## Second by second (poses at 8 a second; the times are constants at the top of scene.py)
- 0.0 the whole picture, still. The boat lies further left and a little further away than in the painting, its stern before the bridge; the riders stand on the crown of the bridge. Only glints on the water and leaves move.
- 0.5 the lute begins. 0.5 to 0.9 the ferryman leans on his pole, holds to 1.6, comes back by 2.9.
- 0.75 to 5.25 the boat glides to the right, eased (about 175 px), rocking slightly. Strokes open behind the stern, small curls before the bow, the steering oar swings a little. The bottle on its string swings from 1.0 (widest at 1.45) and sends out rings.
- 1.0 the lute player looks down to her strings. The flute player leans to one side and the other between 0.75 and 4.75.
- 1.5 to 1.9 the man in blue leans back and drinks, holds to 2.6; 3.0 to 3.5 lowers the jug and keeps it there.
- 2.0 to 3.9 the falconer rides on over the bridge; the second rider 2.25 to 4.25; the man on foot with two birds 2.4 to 4.4.
- 4.0 the falconer turns his head to the boat; 4.25 to 4.6 he lifts his hand, a small wave 4.75 to 5.5, held to 5.9, down by 6.25.
- 4.75 the lute stops: she lifts her head and looks up to him, and stays so to the end. This is the event.
- about 5.7 a swan comes out from behind the left pier and slides through the light under the first arch, at rest at 7.1.
- 7.1 to 7.5 rest.
Camera: one slow push with a slight drift to the right, 0.4 to 7.1; nothing else.

## Sources (all in research/sources, CC0 Getty)
spinola_may_music (everything), spinola_feb_vineyard (head and straw hat of the ferryman, instead of the orange hood with ears), city_getty_ms51_walled (the swan: assets/cut/s02/v2/swan1.png, read only, from the moat of that city).

## How it is made
bake1 (frame away, 50 px painted on all round) bake2 (boat masks) bake3 (empty picture) bake4 (ground, far parapet, trees behind the riders, repainted with the painter's own strokes) bake5 (water) bake6 (land, houses, crowns, leaf clumps, bridge, meadow, reeds) bake7 (people, boat, riders), in this order; masks.py first. Working files in out/frames/s21. cpu.py and look.py show any frame in 3 s without the GPU line.
New by hand: the raised right arm of the falconer (his own sleeve turned round, hand drawn), her eyes (down, up), the rings, the bright strokes on the water, the twigs of the boughs.

## Sound events (scene time)
- 0.0 to 7.5 place: a slow river, light wind in leaves, a few birds
- 0.5, 1.5, 2.5, 3.5, 4.5 lute, one chord each (down and up, 0.125 apart); 1.0, 2.0, 3.0, 4.0 a single string; nothing after 4.75 (she stops)
- 0.75 to 4.75 flute, quiet, long notes; ends with the lute
- 0.5 to 0.9 the pole takes the weight, wood creaks; 0.75 water at the hull, swells to 1.5, fades to 5.25
- 1.45, 2.35, 3.25 the bottle swings out: a soft knock at most
- 1.9 to 2.6 a swallow or two; 3.5 the jug is down
- 2.0 to 4.4 hooves on stone, walking, two horses, one step about every 0.7 s
- 4.25 small bell and ruffle of the falcon as the arm goes up
- 5.7 to 7.1 swan: a soft wash, almost nothing

## Weak spots
- What was hidden behind the riders, under the boat and at the right-hand piers is not the painter's: it is filled with strokes taken from his own picture.
- The greeting is small in the frame (the raised hand is about 25 px). Its arm is his own sleeve turned round, the hand is drawn new.
- Her eyes looking down and up are repainted. The falconer's head turns by being mirrored.
- The horses' legs are hidden by the parapet, so the ride is a glide with bobbing.
- The third man in the boat (black cap) and the stork do not move.

## Handover
out/handover/s21_first.png is frame 0 (the page of the book in s01 can be painted from it), s21_last.png the last frame.
