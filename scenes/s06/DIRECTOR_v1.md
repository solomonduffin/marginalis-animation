# From the director, 20:22
The beat of this scene is **0.625 s** (15 frames, exactly 5 poses), not 0.615. The marching sound is already cut to it, first snap at the time given in audio/cues/s06.json. Put every snap on a multiple of 0.625 s so that picture and sound lock.

From the director, 21:08, after watching the preview. The march of order, the hats, the wall of portraits and the poppy are superb. One change:
1. From 1.6 to 10.8 s the Fool keeps the same T pose while only the compass moves. Give one clear new pose per command, held hard on the beat: point with the whole body, lean back to judge, stamp a foot, hand on hip, chest out, a small smug nod to the Marotte. Never both arms straight out to the sides (it reads as a cross). Each pose a little stiffer and prouder than the last: the Fool turns into a ruler while we watch.

NEW DIRECTION, 21:51, after three fresh critics watched the whole film. First read "THE SPINE" at the end of docs/DIRECTION.md. Points marked MUST decide whether the film works.
2. LENGTH 19.375 s (31 beats). The ruling of the land gets faster as it goes: river 1.5 s, trees 1 s, grid 0.75 s, houses and castle 0.75 s. The PAINTER forced to paint only him is the heart of the scene and lasts 0.63 s: give her close-up 1.7 s. The squashed house 0.5 s longer before the man climbs out.
3. The Compass stays in his right hand (first frame from s05).
4. The city is one panel repeated with bare vertical cut edges against the sky: finish each edge with a wall, tower or tree, and make the castle a clean symmetrical front.

ANSWER TO YOUR QUESTION, 22:03: 19.375 s HOLDS (31 beats of 0.625 s). These notes replace your brief where they differ: please retime the scene now.
- Do not touch audio/cues/s06.json, the sound editor re-cuts it. Write the new timing into scenes/s06/NOTES.md as a plain list "second: what is heard". Every snap on a multiple of 0.625 s.
- Copy the present 20 s final to out/versions/s06_20s.mp4 before you overwrite it.
- New in the shared kit: the Fool has real shoulders with brass pins, the robe lies over the arms, and an open hand exists (end of docs/cast/FOOL.md). Stills now go to the front of the GPU queue: check with --at often.

FROM THE DIRECTOR, 23:41. Three strangers have just watched the whole film (last complete version); these points are new or matter most. Where your newest work already solves one, good.
1. MUST. JOIN 05 to 06: critics call it a wrong version cut in: sun, sky grade and the Marotte's place jump on the cut. For the first 0.75 s use the real last frame of scene 05 (out/scenes/s05.mp4 last frame, or out/handover/s05_last.png if newer) as the painted backdrop that is lifted away. The bar starts moving on frame 1.
2. The painter forced to paint his portrait: 0.6 s is too short for the human cost of the scene. 1.5 s, close, with one small action (she looks up, or the brush hesitates). Pay for it with one compass gesture fewer between 2 and 8 s.
3. The far city is one print pasted side by side, cut straight against the sky: give each block its own cut-out outline with clear gaps, so that the sameness looks intended.

FROM THE DIRECTOR, 00:19, after watching your newest final.
Superb: the join is invisible now, the poppy secretly painted into the portrait and the painted-on smile over the tear are the best idea of the scene. MUST: at full size the smile and the tear are clean digital shapes (even black line, blue drop with a black contour) on a hand-painted face. Paint the smile as two or three thin brown-red brush strokes with uneven edges, the tear as a touch of white lead with a thin grey shadow, as the old painter would. Same for anything else you drew over a scan. The canvas shows a white corner of paper at the bottom (x 1240, y 1030 at 14.1 s): close it.

FROM THE DIRECTOR, 04:55. Three strangers have just watched the whole film. They follow the story now and the ending moves them. These points come before all older ones that are still open. Scene length stays the same unless it says otherwise. Moving events INSIDE the scene is allowed for these points only: write every moved event as a last line in NOTES.md (MOVED: old -> new, what), the sound follows it.
The painter covers the poppy in the portrait too fast (14.3 to 14.8 s): her brush stands 0.6 s over the red flower before she covers it; the orange patch is the last thing we see. Before the cut to the stage hoist at the start, 0.3 s more on the wide view.

FROM THE DIRECTOR, 05:25, new for every scene with him.
NEW HANDS. The blind critics call his oval fist with the wormy lines the weakest drawing of the lead. There is a new closed hand now: four fingers and a thumb round the shaft, in his own skin and ink. After loading a puppet: `from kit.hands import fists` and `S.fool=fists(S,Puppet(S,...))` (outline puppet: `fists(S,P,'outline')`). What he holds stays in the middle of the fist. Points in the pixels of the old picture, such as (78,106), are now `P.parts['handR']['pivot']`. Use it in every shot where his fist is larger than about 40 pixels; look at one full frame of each such shot before the final. An arm or fist of your own that is better stays.

FROM THE DIRECTOR, 05:28, after watching your newest final.
The poppy in his fingertips, his face before and after, the empty field in the dark: this is what the scene is about and it is there. Protect it; only what the blind critic names as worst.

FROM THE DIRECTOR, 06:00.
"Protect it" means: lose nothing of it. The ONE worst point of the newest critic you may still fix, if you can do it by 06:35. Your final must be in the render line by 06:37 (I moved the picture lock to 06:45); what is not in by then stays as it is. First and last frame, length and event times stay. A half-finished fix is worse than none: then leave the good final alone and say so.

FROM THE DIRECTOR, 06:23, after three fresh critics watched the whole film.
For the builder at work now, only if your final is not rendered yet: (1) THE WORST JOINT OF THE FILM is in your poppy close-up (scene 14.3 to 17.3): the blue forearm ends in a round paddle with a button and hangs before his chest, attached to nothing. Put the blue upper arm behind it from the elbow button to his shoulder, with the same buff cut edge and softer grain as his body (s05 and s11 do this joint right), or slide the elbow out of the frame at the lower right. (2) Two sheep stand ON the river at the lower centre until the river is straightened (up to scene 0.5 s before the rule passes): put them on the grass. Your final must be in the line by 06:42.
