From the director, 21:08, after watching the preview. The torn hole, the snail cavalry and the egg-hen are a delight. Three changes:
1. MUST. The ribbon at 9 to 13 s carries readable Latin letters. The film has no words at all. Replace the letters with something that is not writing: square music notes on red staff lines (best, it is a parade), or a flower chain. Check every other prop for letters too.
2. The two huge dark foreground shapes (9 to 10.5 s on the right, 12 to 13 s the round one) are unreadable blobs. Either light them so we recognise a creature walking past, or take them out.
3. Grey-blue creatures on the blue sky (6 to 9 s) sink into it: warm their colour or put the pale torn page or the rift behind them.

NEW DIRECTION, 21:51, after three fresh critics watched the whole film. First read "THE SPINE" at the end of docs/DIRECTION.md. Points marked MUST decide whether the film works.
4. STORY, MUST. We must see HIM. At about 1.5 to 3 s: the Fool on the broken top of his round tower at the edge of the tear, a third of the frame high, crown and Compass, horrified at what he did; the rabbit walks past him without a look. Then the flood. Total stays 18 s; take the time from one of the four big foreground wipes (keep only the last, the giant snail).
5. The first shadows in the light are milky lilac with overlapping transparent shapes. Make ONE flat dark silhouette group with one density that sharpens as it comes nearer, and keep the deep magenta, violet and cyan of the end of s09 at the rim; only the centre is white.
6. The Marotte against the stream: one clear shot of about 1 s, large, pushed aside, hopping on.
7. The shell at the end must never stop: it slides at one steady speed through the cut into s11.

FROM THE DIRECTOR, 23:38, newest section.
Read scenes/s10/CRITIC.md first. I have already solved its worst point: the light behind the page is now DRAWN: kit/riftlight.py, an endless funnel of engraved tongues, crisp, smooth at 24 fps. world.rift() already uses it (stills: out/frames/t_rift_1.50.png, t_rift_8.00.png). Your work:
a. MUST. Tune it into every shot: the glow layers laid over it (POUR, the white veil, wash on the figures) must not fog it again; keep the white heart small enough that the engraved rings are seen well inside; the lilac light edge on every cut-out goes away, except a thin one on figures that stand directly before the hole.
b. MUST. The snarling fox at 9.25 to 12.9 s wears a bishop's mitre and carries a crozier: take both away or use another animal. No clergy as beasts, no religion as a joke.
c. MUST. The dark shapes that come out of the light (0.4 to 4.8 s) are blurred black shadows: make them sharp cut paper with a thin light edge and visible inner lines, growing out of the white.
d. The blind critic's other points, worst first, as far as time allows. The angels and drolleries quarrel over the scroll of music: that must read at a glance (who pulls, who sings, who is hit).
e. Length stays 18.0 s; first picture (white) and last picture (the two flat halves) stay.

FROM THE DIRECTOR, 23:41. Three strangers have just watched the whole film (last complete version); these points are new or matter most. Where your newest work already solves one, good.
1. The wide view of the parade under the ribbon of music is the richest picture of the film and rests for half a second: 1 s more after it settles, 0.5 s more for the elephant with the Marotte, 1 s less for the egg creature.
2. The torn paper at the bottom centre at 2.5 s ends in a ruler-straight vertical cut: tear it.
3. The shell that fills the frame at the end looks like fur made of digital strokes: a large painted or engraved shell (growth lines, cracked paint, gold), or pass faster and nearer the edge.

FROM THE DIRECTOR, 04:35.
MUST: the Fool with his real forearms in every shot (docs/cast/FOOL.md, last section). Remove every private arm, sleeve or fist of this scene that looks different, unless it is plainly better drawn than the shared one, and check what his hands touch or hold. Length and event times are locked.

FROM THE DIRECTOR, 04:55. Three strangers have just watched the whole film. They follow the story now and the ending moves them. These points come before all older ones that are still open. Scene length stays the same unless it says otherwise. Moving events INSIDE the scene is allowed for these points only: write every moved event as a last line in NOTES.md (MOVED: old -> new, what), the sound follows it.
1. He gives one clear order at 1.6 to 3.6 s: the open palm, HALT; a hare walks straight past it. (If the hare is already there: make the palm readable.)
2. Hold the trumpeter's puff 0.4 s longer and push the second row behind him back.
3. If scene 9 ends with the Compass in his hand, keep your start.

FROM THE DIRECTOR, 05:01, after watching your newest final.
Good. Only the readable HALT palm at the start and the second row behind the trumpeter.

FROM THE DIRECTOR, 05:25, new for every scene with him.
NEW HANDS. The blind critics call his oval fist with the wormy lines the weakest drawing of the lead. There is a new closed hand now: four fingers and a thumb round the shaft, in his own skin and ink. After loading a puppet: `from kit.hands import fists` and `S.fool=fists(S,Puppet(S,...))` (outline puppet: `fists(S,P,'outline')`). What he holds stays in the middle of the fist. Points in the pixels of the old picture, such as (78,106), are now `P.parts['handR']['pivot']`. Use it in every shot where his fist is larger than about 40 pixels; look at one full frame of each such shot before the final. An arm or fist of your own that is better stays.

FROM THE DIRECTOR, 05:45, after watching your newest final.
The tug-of-war over the strip of music is a picture now. Finished for me; protect it.

FROM THE DIRECTOR, 06:00.
Both must HOLD the strip: fingers in front of it, thumb behind, on both sides. The demon keeps hold of the end as he falls.
"Protect it" means: lose nothing of it. The ONE worst point of the newest critic you may still fix, if you can do it by 06:35. Your final must be in the render line by 06:37 (I moved the picture lock to 06:45); what is not in by then stays as it is. First and last frame, length and event times stay. A half-finished fix is worse than none: then leave the good final alone and say so.

