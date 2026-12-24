# s21 May, the river. 8.5 s, 204 frames (critique 1, round 1: rebuilt greeting; before that 7.5 s, kept in out/versions/s21_c1r1)
The lower picture of the May page of the Spinola Hours, taken apart into layers and put back in the same place. Nothing is stretched; the picture is shown at .74 of its own pixels.

## Second by second (poses at 8 a second; the times are constants at the top of scene.py)
- 0.0 the whole picture, still. **Frame 0 is exactly the frame that s01 dives into** (order of the director, 14:46): it is still drawn by scene0.py, the scene as it was before critique 1. 0.04 to 0.5, before anything moves, the painted page wakes: a dissolve into the repaired picture (silver-green water with the boat in it, the bower filled, yellow flags on the bank, the whole pole, the ferryman's own face under the same straw hat). The camera and the boat stand still while this happens.
- 0.5 to 1.25 the man in blue puts his head back for the last pull; 1.375 to 2.0 the jug comes down before his chest, he shuts his mouth and is pleased (stays so).
- 0.5 to 3.9 the boat glides to the right, eased (about 175 px), rocking. The painter's own bow wave before the bow 0.75 to about 5, a soft fan behind the stern.
- 0.5 to 4.75 the lute: one chord every second (down, up), a single stroke half a second later. The flute player sways 0.75 to 4.5. The ferryman leans on his pole at 0.5 to 0.9 and again 2.5 to 3.0.
- 0.75 the bottle on its string begins to swing (fades out).
- 1.5 to 3.6 the falconer rides on over the bridge, 1.9 to 3.25 the second rider (he stops sooner, so a gap opens between them), 2.25 to 3.4 the man on foot. The horses nod, go up and down, the fore hoof lifts.
- 3.75 to 4.1 the falconer turns his head to the boat in four poses.
- 4.25 to 4.9 his hand leaves the reins, passes before his chest and goes up; the falcon flaps. Small wave 5.0 to 5.6. The hand stays up to 6.4, back on the reins at 6.9.
- 4.75 the lute stops. 4.875 to 5.25 she turns her whole face up to him. 5.125 to 5.75 her hand leaves the strings and goes up: the answer. Held to 6.75, back on the lute at 7.1. **5.75 to 6.4 both hands are up and nothing else happens: this is the event.** She keeps looking up to the end.
- 6.5 to 8.05 a swan comes out from behind the left pier (seen from about 6.9) and slides through the light under the first arch.
- 8.05 to 8.5 rest.
Camera: one slow push with a slight drift to the right, 0.5 to 8.0; nothing else.

## Sources (all in research/sources, CC0 Getty)
spinola_may_music (everything), spinola_feb_vineyard (straw hat and cloth of the ferryman), city_getty_ms51_walled (the swan: assets/cut/s02/v2/swan1.png, read only).

## How it is made
masks.py, bake1 to bake7 as before (frame away, empty picture, layers). **bake8.py + bake8b.py** (python scenes/s21/bake8.py [ferry lady blue riders hedge water reeds bridge swan crown]) make everything of this round out of E.png and those pieces; the old pieces stay. Working files in out/frames/s21. cpu.py, look.py, zoom.py, mag.py show frames and pieces without the GPU line (cpu.py now draws vector strokes in the right strength).
Not the painter's: the raised hands and her raised sleeve (drawn, with his paint grain), her turned face (his face bent round, eyes drawn), the shut mouth of the man in blue, the hind part of the white horse (his fur strokes), the lower coat of the man on foot, the hedge behind the musicians (his handfuls of leaves laid again), rushes and yellow flags on the bank (they stood there in the painting and are painted again), the reflection of the boat.

## Sound events (scene time)
- 0.0 to 8.5 place: a slow river, light wind in leaves, a few birds
- 0.5, 1.5, 2.5, 3.5, 4.5 lute, one chord each (down and up, 0.125 apart); 1.0, 2.0, 3.0, 4.0 a single string; nothing after 4.75 (she stops)
- 0.75 to 4.5 flute, quiet, long notes; ends just before the lute
- 0.5 and 2.6 the pole takes the weight, wood creaks; 0.5 water at the hull, swells to 1.5, fades to 4.5
- 0.6 to 1.2 a swallow or two; 2.0 the jug is down
- 1.5 to 3.6 hooves on stone, walking, two horses, one step about every 0.67 s
- 4.4 small bell and ruffle of the falcon as the arm goes up
- 4.9 to 6.9 quiet: only river and birds while the two greet each other
- 6.9 to 8.0 swan: a soft wash, almost nothing

## Weak spots
- The greeting on the bridge is small in the frame (the hand is about 25 px); it lives from the gap, the raised arm and her answer in the big boat.
- The horses' legs are behind the parapet; only one hoof each is seen to step.
- The third man in the boat (black cap) and the stork do not move. The flute stays at the mouth of the player when he has stopped.

## Handover
out/handover/s21_first.png is frame 0 (the page of the book in s01), unchanged since 15:00; s21_last.png the last frame.

## For the kit
S.draw2d (kit/engine.py) hands unmultiplied Skia colours to a shader that expects multiplied ones: every half-transparent stroke comes out much too bright, with hard edges (this made the "pure white one-pixel dashes"). Here vec() in scene.py works round it. Other scenes that draw pale half-transparent strokes will have the same fault.

MOVED: length 7.5 -> 8.5; drink 1.5 -> 0.5; jug down 3.5 -> 2.0; riders 2.0-4.4 -> 1.5-3.6; hand up 4.6 -> 4.9; lute stops 4.75 (same); her answer (new) 5.1-5.75; swan 5.7-7.1 -> 6.9-8.05
