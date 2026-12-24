NEW DIRECTION, 21:51, after three fresh critics watched the whole film. First read "THE SPINE" at the end of docs/DIRECTION.md. Points marked MUST decide whether the film works.
1. STORY, MUST. LENGTH 18.0 s. For 40 seconds of film there is no character: here the audience gets lost. The Fool (crown, Compass, long shadow) stands small on the plain when the camera comes down; the painted valley unrolls to his feet; he knows it: it is HOME. He could step on it. Instead he sets the Compass on it to measure it (closer shot, a third of the frame high, 2 s), and at that touch the first fold lifts. It folds away from him, he runs onto it to hold it, and he rides it, small and clinging, into the ball. The last frame stays as it is (you may let a tiny coloured edge of him show).
2. The empty plain is the cheapest picture in the film: 1.5 s at most. Painted ground with visible brushwork, a horizon with one or two real forms, shadows that belong to something, and the hanging wedges turned so that we see two faces from the start.
3. The moon keeps rising through the cut from s14; it does not park.
If 3D time is short, composite the Fool as a 2D puppet over the finished frames; keep the folding you have.
TOOL FOR THIS (21:58): the Fool now has a real open hand, show=('openL',) or ('openR',), see the end of docs/cast/FOOL.md. Use it here for his free hand reaching after the valley as it folds away.

FROM THE DIRECTOR, 23:41. Three strangers have just watched the whole film (last complete version); these points are new or matter most. Where your newest work already solves one, good.
1. It must be HIS fault: his one line with the Compass becomes the first fold. It repeats what he did in scene 6. He cannot stop it, and he is left on the last scrap: that is the scrap he stands on in scene 16.
2. Everything on the plain has the same stain texture (sky, ground, objects) and looks like a default 3D picture: painted sky with brush marks, engraved or painted paper on the forms, visible edges and hatching.
3. The ball at the end hangs 1.2 s too long.

FROM THE DIRECTOR, 04:35.
MUST: the Fool with his real forearms in every shot (docs/cast/FOOL.md, last section). Remove every private arm, sleeve or fist of this scene that looks different, unless it is plainly better drawn than the shared one, and check what his hands touch or hold. Length and event times are locked.

FROM THE DIRECTOR, 04:55. Three strangers have just watched the whole film. They follow the story now and the ending moves them. These points come before all older ones that are still open. Scene length stays the same unless it says otherwise. Moving events INSIDE the scene is allowed for these points only: write every moved event as a last line in NOTES.md (MOVED: old -> new, what), the sound follows it.
MUST: they call the ground the only thing that looks like stock 3D. The folding land is superb. In the composite, without new 3D frames: (a) a sharp engraved or parchment line texture over the plain, laid in correct perspective, same size everywhere, no smear towards the camera; (b) the moon keeps the ink outline and the hatching it has in the first frame, all through the scene; (c) a dark ink edge and hatching on the hanging stones and the far rocks; (d) the small people 30 percent stronger in colour, half the pale rim.
2. The Marotte on top of the finished ball, twice as large, in the light, looking up at him as his little island leaves (15.8 to 16.8 s). He does not look back. This is the loss that scene 16 answers.
3. The island does not fade out in mid air: it keeps its light and drifts out of the picture at the top right.

FROM THE DIRECTOR, 05:25, new for every scene with him.
NEW HANDS. The blind critics call his oval fist with the wormy lines the weakest drawing of the lead. There is a new closed hand now: four fingers and a thumb round the shaft, in his own skin and ink. After loading a puppet: `from kit.hands import fists` and `S.fool=fists(S,Puppet(S,...))` (outline puppet: `fists(S,P,'outline')`). What he holds stays in the middle of the fist. Points in the pixels of the old picture, such as (78,106), are now `P.parts['handR']['pivot']`. Use it in every shot where his fist is larger than about 40 pixels; look at one full frame of each such shot before the final. An arm or fist of your own that is better stays.

FROM THE DIRECTOR, 05:42, after watching your newest final.
Superb: the engraved ground, the inked moon and stones, the folded land. Protect it. Only what the blind critic names as worst, and only if it is quick and certain to be better; the last frame stays as it is (scene 16 begins on it).

FROM THE DIRECTOR, 05:57: the black scribble right of the king at 10.25-11.25 s was his own shadow added up over many facets (pshadow). I have fixed it in scene.py (one strength for the whole shadow, gone when he lies down) and render the final myself. Keep that fix.

FROM THE DIRECTOR, 06:00.
My shadow repair is in and its final is rendering. The change at 14.96 to 15.00 s: let the summit that is cut off be the same castle with the same two people as the moment before. If the old picture cannot be found again in ten minutes, hide the change inside the flash of the cut.
"Protect it" means: lose nothing of it. The ONE worst point of the newest critic you may still fix, if you can do it by 06:35. Your final must be in the render line by 06:37 (I moved the picture lock to 06:45); what is not in by then stays as it is. First and last frame, length and event times stay. A half-finished fix is worse than none: then leave the good final alone and say so.

