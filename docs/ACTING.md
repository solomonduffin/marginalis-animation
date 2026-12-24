# Acting rules (24 December, 12:30, after Solomon's first critique). These outrank every older rule about poses and faces.

Solomon: "It changes too quickly to get a read on him. I like the general motion, low frame rate, all of that, but it just moves too fast to follow. We need longer beats and slower expressions. We need clearer motivations. Don't dumb it down."

**Measured on the film he saw:** the Fool changes his face 426 times in 240 seconds; most faces last a quarter of a second.

1. **One shot, one feeling.** Your DIRECTOR.md names his faces for the scene. No others, no extra looks "for life".
2. **A face stays at least 1.0 s.** A shock that is followed by something else: at least 0.75 s. One blink every few seconds is allowed.
3. **Move, arrive, hold.** A gesture takes 2 to 5 poses, then he STANDS STILL for at least 5. In a hold only tassels, cap, hem and cloth swing. Keep 8 poses a second: never smooth him.
4. **One thing at a time.** The next event begins when the last one has been seen for half a second. While he acts, nobody else does. While somebody else acts, he holds.
5. **The camera does not move while a face changes.** No cut within 0.4 s of a change of face.
6. **Shots of at least 2 s**, close views of a face at least 2.5 s. A face that carries the story is at least a quarter of the frame high.
7. **Cause touches effect**: we see the hand on the thing, one held pose, then what it does.
8. **Steps you can count**: walk(p, rate=1.0) or slower, skip(p, rate=.9). Fewer, larger gestures. Falls and tumbles turn slowly.
9. Side figures get the same: one feeling each, held. Crowds do ONE thing together. New figures arrive at most every 1.2 s and need a clear gap round them.
10. Longer is fine. Solomon does not hold us to a length. Do not fill the new time with new business: give it to the holds.

11. **Clear is not slow** (13:40). The repairs had begun to stretch scenes by a third: the film would lose its drive. Every scene has a longest length now (below, and in its DIRECTOR.md). Spend the time on the two or three faces and pictures that carry the story; everything between them is brisk: a walk, a turn, a camera move, a second look, a gag that has landed. If something new is needed for clearness, something else goes out. Never cure "not understood" by adding seconds everywhere.
   s02 31 | s03 14.5 | s04 26 | s05 22.5 | s06 22.5 | s07 22 | s08 27 | s09 31.5 | s10 30 | s11 21 | s12 28.5 | s13 27 | s14 26 | s15 25 | s16 34.5 | s17 33.25 | s18 49 | s19 16 | s21 7.5 | s22 7 | s23 7 | s24 11 | s25 19 (seconds)

**Tools.** `from kit.acting import beats` does move-arrive-hold for you (read its docstring). `python tools/acting.py sNN` measures the scene: it must say PASS, or you say in your report why a line is right as it is. A PASS is not the goal: a stranger who can say what he feels and what he wants is.

## His eyes tell the story
- **His own eyes** (white, dark pupil): he is himself. s02, s03, s04 until the ring closes, s05 until the crown.
- **Gold ring eyes**: the Compass has him. From the crown on. In s06 his own eyes come back ONCE, for the falling petal. From the throne of s07 to the bursting of the page in s09 they are gold in every frame, wide and crazed: faces `mad`, `power`, `cruel`, `blank` only.
- **The moment the light breaks through (s09) the gold goes out**, and never comes back in the film. After it: afraid, desperate, sorry, tender. Never proud, smug or grinning until the Marotte is in his lap.

## What he wants after the tear: TO CLOSE IT
He is the sorcerer's apprentice. In act 2 the Compass is used for one purpose only: to shut the hole or mend what came of it, and each time it makes things worse. He clings to it because he thinks it is the only thing that can help. No measuring, no tricks, no other use of it.
| | he tries | what happens |
|---|---|---|
| s10 | to pull the page shut with his hands; then draws his circle round the tear | it holds for one breath, then tears twice as wide |
| s11 | to stop the hole with the sun | the light turns red, night falls |
| s12 | to make the crowd of strangers go away | they all turn to blank paper; he is horrified |
| s15 | to close the crack that runs through his own valley | the valley folds up |
| s18 | with thread, his hands and his friends | it closes |

## The open hand, staged the same way three times
A hand comes in from the RIGHT, palm up, and waits: at least 1.5 s of stillness, close enough to fill a third of the frame. He looks at the hand. He looks at the Compass. To take the hand he would have to let go of the Compass.
- s13, the little angel: he almost does. The Compass slips; he snatches it back and hugs it with both arms. Her hand stays open and empty, then closes.
- s14, the giant: the tower is falling, the palm is his rescue. He is afraid of it and hugs the Compass. The hand closes and goes. When the tower falls he stretches his own hand after it, too late.
- s16, the Geometer: he lays the Compass into the hand, and his own hand is open and empty.
- s18: now HE holds out his open hand, from the left, palm up, the same picture turned round.

## The tear
One tear in the whole film, `kit/tear.py`, docs/TEAR.md: same outline, same thick torn vellum edge, same engraved purple and blue flames, the broken gold circle round it. Big in s09, s10, s17, s18; small in the sky (s11, s12), a crack in the valley (s15). New creatures come out of IT.
