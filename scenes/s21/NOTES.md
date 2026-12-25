# s21 May, the river. 8.5 s, 204 frames (critique 1, round 2; before it: out/versions/s21_c1r2, and 7.5 s long: s21_c1r1)
The lower picture of the May page of the Spinola Hours, taken apart into layers and put back in the same place. Nothing is stretched; the picture is shown at .74 of its own pixels.

## Second by second (poses at 8 a second; the times are constants at the top of scene.py)
- 0.0 the whole picture, still. **Frame 0 is exactly the frame that s01 dives into** (director, 14:46): it is drawn by scene0.py, the scene as it was before critique 1. From frame 1 on the ferryman's pole is whole. Its bright dashes on the water fade out by 0.5. 0 to 2.0 the repaired water (silver green, the boat's reflection), the bower behind the musicians and the edge of the big tree come up slowly over the old ones, while the boat begins to move.
- 0.5 to 3.9 the boat glides to the right, eased (about 175 px), rocking. The painter's own bow wave before the bow 0.75 to about 5, a soft fan behind the stern.
- 0.5 to 4.75 the lute: one chord every second. The flute player sways 0.75 to 3.75. The ferryman leans on his pole once, 0.6 to 2.5.
- 1.0 to 2.9 the man in blue takes one long pull: head, jug and arm go back together, a few degrees. The jug stays at his lips to the end, as painted.
- 0.75 the bottle on its string begins to swing (fades out).
- 1.5 to 3.6 the falconer rides on over the bridge, 1.6 to 3.75 the second rider close behind him, 1.75 to 3.6 the man on foot. They keep the painter's distances and end where he painted them. The horses nod, go up and down, the fore hoof lifts.
- 3.75 to 4.1 the falconer tilts his head to the boat.
- 4.25 to 4.9 his rein hand leaves the reins, passes before his chest and goes up; the falcon flaps. One small wave 5.1 to 5.6. The hand stays up to 6.4, back on the reins at 6.9.
- 4.75 the lute stops. 4.875 to 5.4 she lifts her head to him, 5.125 to 5.75 her hand leaves the strings and goes up: the answer. Held to 6.5, back on the lute at 6.9. **5.75 to 6.4 both hands are up and nothing else happens: this is the event.**
- 6.5 to 8.05 a swan comes out from behind the left pier (seen from about 6.9) and slides through the light under the first arch.
- 8.05 to 8.5 rest.
Camera: one slow push with a slight drift to the right, 0.4 to 8.0; nothing else.

## Round 2: what was changed and why
The director had accepted the scene (19:50) unless something was visibly broken. One thing was: the hind part of the white horse, a pale invented block with a straight back edge, stood uncovered beside the greeting from 2 s to the end. Only that was repaired:
- The brown horse walks as far as the white one (170 px of the painting, before 48) and covers the hind part, as painted. The man on foot walks on to 34 px from his painted place (before 74), so that he hides the end of the bridge's roadway.
- bake9.py makes horse1c: the little that still shows of the added part has no dashes and no step, the belly goes into shade behind the wall.
- The falconer's first two arm poses are steeper, so that his hand does not touch his neighbour.
- vec() draws once per pose and converts only the part with strokes (same picture to the last value, tested on seven poses).
Left as accepted, although the viewer named them: the lady's striped sleeve and quick hand, the look that does not turn, the jug at his lips, the swan, the bow wave, the soft foot of the barn 0 to 3 s, colour and grain.

## Sources (all in research/sources, CC0 Getty)
spinola_may_music (everything), spinola_feb_vineyard (straw hat and cloth of the ferryman), city_getty_ms51_walled (the swan: assets/cut/s02/v2/swan1.png, read only).

## How it is made
masks.py, bake1 to bake7 as before (frame away, empty picture, layers). **bake8.py + bake8b.py** (python scenes/s21/bake8.py [ferry lady blue riders hedge water reeds bridge swan crown]) make everything of this round out of E.png and those pieces; the old pieces stay. Working files in out/frames/s21. cpu.py, look.py, zoom.py, mag.py show frames and pieces without the GPU line (cpu.py now draws vector strokes in the right strength).
Not the painter's: the two raised hands and her raised sleeve (drawn, with his paint grain), the hind part of the white horse (his fur strokes), the lower coat of the man on foot, the bower behind the musicians (his handfuls of leaves laid again), the reflection of the boat.
**Made and taken out again** (director, 15:42: less; no exchanged, mirrored or bent heads): turned heads of the falconer and the lute player, a smile and a lowered jug for the man in blue, the ferryman's own face, flags and rushes on the bank, a swan that bends its neck. The pieces are still in assets/cut/s21 (r1_h1 to h4, lady_t1 t2, blue_smile, bm_head, flagA ...), nothing uses them.

## Sound events (scene time)
- 0.0 to 8.5 place: a slow river, light wind in leaves, a few birds
- 0.5, 1.5, 2.5, 3.5, 4.5 lute, one chord each (down and up, 0.125 apart); 1.0, 2.0, 3.0, 4.0 a single string; nothing after 4.75 (she stops)
- 0.75 to 4.5 flute, quiet, long notes; ends just before the lute
- 0.7 the pole takes the weight, wood creaks; 0.5 water at the hull, swells to 1.5, fades to 4.5
- 1.4 to 2.4 two or three swallows
- 1.5 to 3.75 hooves on stone, walking, two horses, one step about every 0.67 s. The brown horse sets off at 1.625, its hoof comes down at 2.5 (as before) and at 3.75, where it stands
- 4.4 small bell and ruffle of the falcon as the arm goes up
- 4.75 to 6.9 quiet: no music, only river and birds while the two greet each other
- 6.9 to 8.0 swan: a soft wash, almost nothing

## Weak spots
- The greeting on the bridge is small in the frame (the hand is about 25 px); it lives from the raised arm between the two heads and her answer in the big boat.
- The horses' legs are behind the parapet; only one hoof each is seen to step.
- The third man in the boat (black cap) and the stork do not move. The flute stays at the mouth of the player when he has stopped.
- The falconer's painted face looks to the left, away from the boat; only the tilt and the arm turn to it.
- The ferryman keeps the head from the February page (browner and sharper than the others), because it is in the first frame.

## Handover
out/handover/s21_first.png is frame 0 (the page of the book in s01), same picture as since 15:00, exported again from this final; s21_last.png the last frame.

## For the kit
S.draw2d (kit/engine.py) hands unmultiplied Skia colours to a shader that expects multiplied ones: every half-transparent stroke comes out much too bright, with hard edges (this made the "pure white one-pixel dashes"). Here vec() in scene.py works round it. Other scenes that draw pale half-transparent strokes will have the same fault.
A final of this scene takes 125 s now (before: 526); the cause was vec(), which painted and converted three full canvases on the processor for every frame.

## Checks
Final of 20:21, looked at as single frames and as strips of all poses from 1.5 to 7.25, not in motion. Frame 0 differs from the picture s01 was made from by 0.21 of 255 on average (video compression; the final before: 0.22). Outside the riders' part of the bridge the film is the same as before. tools/acting.py finds no figure to measure here.

MOVED: length 7.5 -> 8.5; drink 1.5 -> 1.4 (the jug does not come down any more); riders 2.0-4.4 -> 1.5-3.6; hand up 4.6 -> 4.9; lute stops 4.75 (same); her hand answers 5.1-5.75 (new); swan 5.7-7.1 -> 6.9-8.05

## Temporary sound, round 1
31 cues in audio/cues/s21.json (the old list was empty). Place: river and light wind in leaves, taken over from s01 without a hole; both are gone 1.1 s into s22. Water at the hull 0.4 to 4.7, the pole creaks at 0.75.
**The lute** (gut strings, G and D): one chord a second at 0.5, 1.5, 2.5, 3.5, 4.5 with the tune G A B A G on top, one single D between at 1.0, 2.0, 3.0, 4.0. The last chord dies away by itself while the two greet each other; no music from 4.75 to 7.0. When her hand is back on the strings the same three strings as at the end of s01 come again, 7.0 G, 7.5 D, 8.0 G, and the last one rings about 1.5 s into s22.
Hooves on stone, single steps cut from a real horse: the falconer 1.5, 2.125, 2.75, 3.375, the second horse 1.875, 2.5, 3.25. The falcon beats its wings twice, 4.5 and 4.75. One bird at 5.8, while both hands are up. A soft wash for the swan at 6.9.
Left out of the list above: the flute (no recording and no recipe for one here; the player is seen to sway from 0.75 to 3.75), the swallows (they are not in the finished picture), the bell of the falcon (the only small bell in this film is the Marotte).
For a composer: beat 0.5 s, s22 begins on the beat, so its lute can go on at its 0.5. The quiet from 4.75 to 7.0 is the event of the scene: leave it free of music. A real flute over the lute would belong at 0.75 to 4.5. At 7.0 to 8.0 her hand lies on the strings but does not pluck in the picture. Checked with meters and against frames; nobody has listened to it.
MOVED (round 2): second horse sets off 1.875 -> 1.625, stands 3.25 -> 3.75; man on foot 2.25-3.4 -> 1.75-3.6. Nothing else.
