# Acting rules. Made by the director from Solomon's first critique; the numbers are the director's. They outrank every other rule about poses, faces and timing, except Solomon's own words.

Solomon: "It sort of changes too quickly and adhd to get a read on him." "I like the general motion, low frame rate, all of that, but it just moves too fast to follow." "We need longer beats and slower expressions. We need clearer motivations. Don't dumb it down, find a good balance." Solomon also said: "Not all the scenes need to "make sense" in this movie". He may be confused; the viewer should not be confused about him.

**Measured on version 1, the film they saw:** the Fool changed his face 426 times in 240 seconds; most faces lasted a quarter of a second.

1. **One shot, one feeling.** The scene's DIRECTOR.md or NOTES.md names his faces. No others, no extra looks "for life".
2. **A face stays at least 1.0 s.** A shock that is followed by something else: at least 0.75 s. One blink every few seconds is allowed.
3. **Move, arrive, hold.** A gesture takes 2 to 5 poses, then he STANDS STILL for at least 5. In a hold only tassels, cap, hem and cloth swing. Keep 8 poses a second: never smooth him.
4. **One thing at a time.** The next event begins when the last one has been seen for half a second. While he acts, nobody else does. While somebody else acts, he holds.
5. **The camera does not move while a face changes.** No cut within 0.4 s of a change of face.
6. **Shots of at least 2 s**, close views of a face at least 2.5 s. A face that carries the story is at least a quarter of the frame high.
7. **Cause touches effect**: we see the hand on the thing, one held pose, then what it does.
8. **Steps you can count**: walk(p, rate=1.0) or slower, skip(p, rate=.9). Fewer, larger gestures. Falls and tumbles turn slowly.
9. Side figures get the same: one feeling each, held. Crowds do ONE thing together. New figures arrive at most every 1.2 s and need a clear gap round them.
10. Longer is allowed (Solomon: the first limit is "not something I need to stick to"), but the length is agreed before you build. Do not fill the new time with new business: give it to the holds.

11. **Clear is not slow.** Repairs like to stretch a scene by a third, and the film loses its drive. So every scene has a longest length: the last "longest length" in its DIRECTOR.md. render.py refuses a longer final. Spend the time on the two or three faces and pictures that carry the story; everything between them is brisk: a walk, a turn, a camera move, a second look, a gag that has landed. If something new is needed for clearness, something else goes out. Never cure "not understood" by adding seconds everywhere.
   The lengths of version 2 in seconds, in the order of the film (what the scenes measure, not limits given by Solomon): s01 8.5 | s21 8.5 | s22 8.5 | s23 8.5 | s24 11 | s02 32 | s03 14.5 | s04 26 | s05 22.5 | s06 25 | s07 23 | s08 27 | s09 29.5 | s10 31.5 | s25 23 | s11 21 | s12 31 | s13 26 | s14 21 | s15 25 | s16 29 | s17 33.25 | s18 56.75 | s19 16

**Tools.** `from kit.acting import beats` does move-arrive-hold for you (read its docstring). `python tools/acting.py sNN` measures the scene: it must say PASS, or you say in your report why a line is right as it is. A PASS is not the goal: a stranger who can say what he feels and what he wants is.

## His eyes tell the story
- **His own eyes** (white, dark pupil): he is himself. s02, s03, s04 until the ring closes, s05 from 2.6 until the crown.
- **Gold ring eyes**: the Compass has him. A first flare when the ring closes (s04 from 20.25 to s05 at 2.6), then for good from the crown on (s05 at 19.0). In s06 his own eyes come back ONCE, for the falling petal. From the throne of s07 until light comes out of the page in s09 they are gold in every frame, wide and crazed: faces `mad`, `power`, `cruel`, `blank` only.
- **The moment the light breaks through (s09) the gold goes out**, and never comes back in the film. After it: afraid, desperate, sorry, tender. Never proud, smug or grinning until the Marotte is in his lap. The exceptions: a breath of hope (`happy`) when he believes the hole is shut or he is home (s10, s11, s15), and when a hand is held out to him (s13, s14).

## What he wants after the tear: TO CLOSE IT
He is the sorcerer's apprentice. In act 2 the Compass is used for one purpose only: to shut the hole or mend what came of it, and each time it makes things worse. He clings to it because he thinks it is the only thing that can help. No measuring, no tricks, no other use of it.
| | he tries | what happens |
|---|---|---|
| s10 | to draw his circle round the tear and pull it shut | it holds for one breath, then tears twice as wide |
| s11 | to stop the hole with the sun | the light turns red, night falls |
| s12 | to make the crowd of strangers go away | they all turn to blank paper; he is horrified |
| s15 | to have his home again: he draws the valley with the Compass, the hole opens in it, he folds the land over the hole | it tears open again, and the whole land folds up into a ball |
| s18 | with thread, his hands and his friends | it closes |

## The open hand, staged the same way three times
The director's idea. Solomon: "I think it could be cool, it needs to make sense". If it still does not read, it may go.
A hand comes in from the RIGHT, palm up, and waits: at least 1.5 s of stillness, close enough to fill a third of the frame. He looks at the hand. He looks at the Compass. To take the hand he would have to let go of the Compass.
- s13, the little angel: he almost does. The Compass slips; he snatches it back and hugs it with both arms. Her hand stays open and empty, then closes.
- s14, the giant: the tower breaks under him while the palm waits. He looks at the palm, he looks at the Compass, he presses the Compass to his breast. The hand closes and goes. He stretches his own hand after it, too late.
- s16, the Geometer: he lays the Compass into the hand, and his own hand is open and empty.
- s18: the little angel holds out her hand once more and now he takes it. After that his own open hand stays out for the small strangers and the painted child of s04.

## The tear
One tear in the whole film, `kit/tear.py`, docs/TEAR.md: same outline, same thick torn vellum edge, same engraved purple and blue flames, the broken gold circle round it. Big in s26, s27, s29 to s31, s17 and s18; in s32 it gets small, floats up and leaves the picture over the top edge; not in the heaven of s13 (Solomon: "Bring the portal out of view during the angel sequence."); in the ground of the valley in s15. (s10, s11, s12, s14 and s25 left the film with version 3.) New creatures come out of IT.
