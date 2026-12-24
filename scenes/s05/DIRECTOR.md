From the director, 21:08, after watching the preview. The scene tells its story and the bread rain is a joy. Two changes:
1. MOST IMPORTANT. From 0.0 to 5 s the Fool hangs before the sun with arms straight out and legs together: it reads as a crucifixion, which is not our story. Make an X, not a T: arms up in a V, legs apart, one knee bent, weight on one foot, Marotte or compass in one hand. A delighted show-off, never the same arm height left and right. The X also rhymes with the Geometer's measuring of the Fool in s16. Same rule for every later pose in this scene.
2. The Fool is often lost against sun and crowd (blue sleeve on blue sky, 8 to 11 s). Keep a clear gap around the figure, and let the face, not the profile of the cap, be what we see at 4.5 s and 14 s.
3. (21:13) For the lifted Fool use the shared pose `FLOAT` from kit.motion (it comes with `from kit import *`). Picture: out/frames/t_pose_0.50.png, far right. YOUR FIRST FRAME is FLOAT with no sway (sway fades in over the first half second): s04 ends on exactly that pose. If out/handover/s04_last.png still shows the old pose, trust FLOAT, not the picture.

NEW DIRECTION, 21:51, after three fresh critics watched the whole film. First read "THE SPINE" at the end of docs/DIRECTION.md. Points marked MUST decide whether the film works.
4. The crown slips over his eyes: that is the joke and the warning, and it is gone in half a second. Hold it 0.7 s longer (take it from the falling bread). Total stays 16 s.
5. The Compass jumps to the left hand at 15.6 s and back at the cut to s06. Keep it in the right hand to the last frame.
6. The Marotte: one clear second near the barrel in open space, looking up at him, ignored. Now it is lost at the left edge.
7. The sun face is the largest thing here and the softest. Use a sharper painted or engraved sun, with a leaf-gold ring like the throne in s07. Less speckle in the sky.
8. At 11.2 s he teleports from the house to the barrel: put the cut on the flash of a compass ring.

FROM THE DIRECTOR, 23:38, newest section.
Strangers understood the crowd, the bread and the wish. Still not on screen: (4b) the crown slipping over his eyes and being pushed back, big in the frame; (6b) the Marotte looking up at him, ignored: he once looked at it, now he does not. Also the pale halos (aged edge in single sprites, edge=.85). The house and the ground at 7.5 to 9.8 s are softer and flatter than the people: sharper ground, a real shadow under the house. The sun with the red face behind him is wonderful: at 15 s his head should be exactly in its centre, because this is the first time he wears it like a halo.

FROM THE DIRECTOR, 23:41. Three strangers have just watched the whole film (last complete version); these points are new or matter most. Where your newest work already solves one, good.
1. The join to scene 06 is broken: there the sun, sky and Marotte's place are different pictures. Export your true last frame to out/handover/s05_last.png with every final; the builder of 06 uses it as the picture that is lifted away.
2. The finished house gets 0.7 s of rest with the builder's reaction (it is the first thing that will be destroyed in scene 06).
3. The Marotte hops up for a hug; he reaches past it for the crown (0.7 s, big enough to read). This is the friendship that the end mends.
4. White bands round everybody are twice as thick here as in the valley: half as thick, cream, not white; none round the thin legs of the Compass.
5. He looks see-through against the disc in the first second: make him solid. Match his first pose to the end of scene 04.

FROM THE DIRECTOR, 00:15, after watching your newest final.
The Marotte beside him, laughing, then worried, never looked at: exactly right. In the first 1.5 s he is still transparent on the disc: make him solid, darker than the face behind him.

FROM THE DIRECTOR, 04:35.
MUST: the Fool with his real forearms in every shot (docs/cast/FOOL.md, last section). Remove every private arm, sleeve or fist of this scene that looks different, unless it is plainly better drawn than the shared one, and check what his hands touch or hold. Length and event times are locked.

FROM THE DIRECTOR, 04:55. Three strangers have just watched the whole film. They follow the story now and the ending moves them. These points come before all older ones that are still open. Scene length stays the same unless it says otherwise. Moving events INSIDE the scene is allowed for these points only: write every moved event as a last line in NOTES.md (MOVED: old -> new, what), the sound follows it.
He looks like a sticker: a thick cream rim with a second line inside, and paler than in the neighbouring scenes. Rim as in scene 13 (half), middle tones 10 to 15 percent darker, the white cloud behind him slightly greyer.

FROM THE DIRECTOR, 05:01, after watching your newest final.
MUST: from 0 to 12 s he is now far too dark: his ochre has become chocolate brown and he looks like another man than in the close-up at 13.5 s (which is right). His colours are those of the shared puppet: ochre stays ochre, blue stays blue, skin stays skin. At most 8 percent darker middle tones; separate him from the cloud with the thin ink edge and a slightly greyer cloud instead. The same colours in every shot of the scene.

FROM THE DIRECTOR, 05:11, after watching your newest final.
STILL OPEN AND NOW THE FIRST POINT: the russet puppet `fool_sun` (S.solid, bake_solid.py) is retired as a colour. From 0 to 12 s he wears the colours of the shared puppet: sand ochre, not russet brown. Keep the solid body and the thin ink edge, change only its colour (take the ochre, skin and blue values straight from assets/cut/fool/motley). If he is hard to see before the sleeping gold face, darken the FACE behind him a little, not him. Then render the final again.

FROM THE DIRECTOR, 05:25, new for every scene with him.
NEW HANDS. The blind critics call his oval fist with the wormy lines the weakest drawing of the lead. There is a new closed hand now: four fingers and a thumb round the shaft, in his own skin and ink. After loading a puppet: `from kit.hands import fists` and `S.fool=fists(S,Puppet(S,...))` (outline puppet: `fists(S,P,'outline')`). What he holds stays in the middle of the fist. Points in the pixels of the old picture, such as (78,106), are now `P.parts['handR']['pivot']`. Use it in every shot where his fist is larger than about 40 pixels; look at one full frame of each such shot before the final. An arm or fist of your own that is better stays.

FROM THE DIRECTOR, 05:48, after watching your newest final.
Right colours, right hands, a wonderful sequence of small miracles. Finished for me; protect it.

FROM THE DIRECTOR, 06:00.
The blue arm in the close-up must begin at the shoulder, not on the chest: move its root outwards and up under the edge of the jacket, and give it the same softer line as the body.
"Protect it" means: lose nothing of it. The ONE worst point of the newest critic you may still fix, if you can do it by 06:35. Your final must be in the render line by 06:37 (I moved the picture lock to 06:45); what is not in by then stays as it is. First and last frame, length and event times stay. A half-finished fix is worse than none: then leave the good final alone and say so.

