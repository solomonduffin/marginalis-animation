From the director, 21:37. Three things that tie you to your neighbours:
1. If a little angel appears, use the one from scene 13 (assets/cut/s13/little_gold, a Puppet with parts armL armR foreL foreR handL handR head halo skirt), not the cast's ink one: the viewer has met her there. Render it once first, nobody has tested that rig alone.
2. Your first frame is out/handover/s17_last.png (made by the finished scene 17). Match its page colour: the grade in the engine turns bright vellum slightly olive; scenes/s17/scene.py corrects it by multiplying the page by (1.182,1.078,1.004).
3. The daisy that the poet smelled in scene 8 was not turned to gold. If you have a moment for it, let it be here: small, white, sewn into the seam.

NEW DIRECTION, 21:51, after three fresh critics watched the whole film. First read "THE SPINE" at the end of docs/DIRECTION.md. Points marked MUST decide whether the film works.
4. STORY, MUST. LENGTH 30.0 s. The meaning of the ending happens off screen: at 14 s he sits large in the middle, at 19 s he is suddenly small in the margin. We must SEE him choose. When the frame line has drawn itself round the empty middle, he stands before it: the best place on the page, he could sit there again. He looks at it. He looks at the snail. He steps out over the line onto the vine and climbs onto the snail, his place. Then the camera follows the border. About 3 s.
5. The race round the page has one even speed: slow down twice for half a second, at the top where the winged heads settle and at the lower right where the vine meets the red seam.
6. The poet turning from gold to blue: hold 1 s longer and let him finish smelling the daisy. In the last wide shot the Fool in the margin looks up at the picture.
7. In the repainted valley a grove and a stone gable grow out of the roof beams of the unfinished house: move or remove them (this picture is held).
8. When creatures climb out at the start, the Fool holds out his open HAND to each: the same gesture the angel made to him.
TOOL FOR THIS (21:58): the Fool now has a real open hand, show=('openL',) or ('openR',), see the end of docs/cast/FOOL.md. Use it here for helping each creature out: the same gesture the angel made.

FROM THE DIRECTOR, 23:33, after watching your newest final.
The choice is on screen now, and the border growing round the page is glorious. Remaining:
a. In the empty frame (13 to 14.5 s) he hangs in a V with straight legs together: a leap needs bent knees, one forward one back, the head turned; and before the leap he needs his moment: he stands INSIDE the frame, the best place on the page, looks round at the emptiness, looks down at the snail waiting in the margin (4 to 6 poses each). Then he goes.
b. 10.5 s: he sits with closed fists. When the creatures come out he helps them with the OPEN hand (show 'openR' or your own open hand), clearly visible at least twice.
c. The first seconds after the last stitch: hold the whole company looking at the closed seam for half a second. They are safe.

FROM THE DIRECTOR, 23:41. Three strangers have just watched the whole film (last complete version); these points are new or matter most. Where your newest work already solves one, good.
1. The climb: at 12.4 s he sits in the margin and one pose later he stands in the frame and a snail has popped on. Show him getting up and stepping over the frame line (0.5 s), the snail crawls in. Alone in the empty centre 1 s longer: left, right, then down at the others. Then the jump.
2. The faces in the hole vanish in one pose at the start: each stays until it is pulled out.
3. The thread he holds at the end of 17 and the start of 18: no more than 0.7 s of stillness across the cut.

FROM THE DIRECTOR, 00:15, after watching your newest final.
Standing alone in the frame, the leap, the hand in the hole, the daisy in the seam: all there. Remaining: in the leap (15.5 s) he looks at US or at the snail, and he laughs.

FROM THE DIRECTOR, 04:35.
MUST: the Fool with his real forearms in every shot (docs/cast/FOOL.md, last section). Remove every private arm, sleeve or fist of this scene that looks different, unless it is plainly better drawn than the shared one, and check what his hands touch or hold. Length and event times are locked.

FROM THE DIRECTOR, 04:49.
MUST, before anything else: in the final of 01:26 the hole stays OPEN and black behind the stitches (11.5 s, and still at 28.5 s on the finished page). The sewing must CLOSE it, as in the version of 00:34 (history/s18, 7.5 s to 9 s): the thread pulls the two edges together until only a puckered seam with the red zigzag and the daisy is left, no black at all from about 7.5 s to the end of the scene. This is what the ending means: the wound is mended and stays visible as a seam. Probably the hole now comes live from scene 17; take your own closing back. The seam on your last page must be the one scene 19 shows.

FROM THE DIRECTOR, 04:55. Three strangers have just watched the whole film. They follow the story now and the ending moves them. These points come before all older ones that are still open. Scene length stays the same unless it says otherwise. Moving events INSIDE the scene is allowed for these points only: write every moved event as a last line in NOTES.md (MOVED: old -> new, what), the sound follows it.
MUST 1: the hole (see the note above this one). All three stopped at the black hole that fades back in after the last stitch; one calls it the only thing that breaks the film. CLOSED at the last stitch, and it stays closed.
MUST 2: the rescue is rushed (1 to 3 s). The first three come out one at a time, each recognisable, each held for two poses (hare, gong spirit, angel, about 0.6 s each), then the others tumble out. Take up to 1.5 s from the border race: drop the station with the blue cat at the right corner.
3. Before he jumps: he looks DOWN, the hares and the Marotte look UP at him (0.8 s), then the leap. Take it from the growing border.
4. The top zigzags of the seam cross the gold frame and lie on the grass of the finished miniature: keep the seam below the frame.
5. The last 1.5 s: behind the page lies already the same table, left page and clasps as in scene 19 (use its plates), so the camera simply pulls back over one table.

FROM THE DIRECTOR, 05:03, after watching your newest final.
Scene 17 has a new last frame since 05:02 (his real forearms, the thread taut between them): your first frame must be exactly that.

FROM THE DIRECTOR, 05:08, after watching your newest final.
The closed seam, the vine filling the frame, the gold man who becomes blue again: this is the ending I wanted. Protect it. Remaining: the first three creatures one at a time; his look down and theirs up before the leap; the seam does not cross the gold frame; the station with the blue cat (20 to 21.3 s) out, its time to the others.

FROM THE DIRECTOR, 05:25, new for every scene with him.
NEW HANDS. The blind critics call his oval fist with the wormy lines the weakest drawing of the lead. There is a new closed hand now: four fingers and a thumb round the shaft, in his own skin and ink. After loading a puppet: `from kit.hands import fists` and `S.fool=fists(S,Puppet(S,...))` (outline puppet: `fists(S,P,'outline')`). What he holds stays in the middle of the fist. Points in the pixels of the old picture, such as (78,106), are now `P.parts['handR']['pivot']`. Use it in every shot where his fist is larger than about 40 pixels; look at one full frame of each such shot before the final. An arm or fist of your own that is better stays.

FROM THE DIRECTOR, 05:55, after watching your newest final.
One by one, then all of them: exactly right, and the seam ends below the golden line. Finished for me; protect it. Any further final of this scene means scene 19 must render again right after it: say so in your report, and do not touch the last frame. (I am rendering scene 19 now.)

FROM THE DIRECTOR, 06:00.
"Protect it" means: lose nothing of it. The ONE worst point of the newest critic you may still fix, if you can do it by 06:35. Your final must be in the render line by 06:37 (I moved the picture lock to 06:45); what is not in by then stays as it is. First and last frame, length and event times stay. A half-finished fix is worse than none: then leave the good final alone and say so.

