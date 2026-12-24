NEW DIRECTION, 21:51, after three fresh critics watched the whole film. First read "THE SPINE" at the end of docs/DIRECTION.md. Points marked MUST decide whether the film works.
1. MUST. The flying cape is made of copies of the robe's legs: each streaming piece ends in an ermine cuff and a black shoe, and it reads as two more people flying out of his back. Make one or two real cape pieces: red cloth, ermine edge, no split, no shoe.
2. MUST. No readable words. The calendar ring has month names (IUNIUS, OCT, NOV and others). Turn those bands into tick marks, stars or ornament. Numbers may stay.
3. Your tower is now THE tower of the film: s12 and s14 will copy it. Do not rename assets/cut/s09/crown.png, d_floor.png, shaft.png.
4. The crown stays on.

FROM THE DIRECTOR, 23:33, after watching your newest final.
The new cape, the wheels, the planted Compass, the torn page: one of the three best scenes of the film. It now goes to the blind critics. Known small things: before the flaps lift (17.1 to 18.3 s) the bright rips read as lightning: show dark torn paper thickness along them from the first frame. Behind the battlements at the back of the tower there is a gap through which the wheels show: close it with dark wall (scenes/s09/tower_card.py shows how). The letters XY on a paper tab and single letters on the wheels: cover them, numbers may stay.

FROM THE DIRECTOR, 23:38, newest section.
The light behind the page is now DRAWN: kit/riftlight.py (`rift(S,x,y,r,white,pw,side)`), an endless funnel of engraved tongues; scene 10 uses it (stills out/frames/t_rift_1.50.png and t_rift_11.00.png). A blind critic called the old blurred rays "stock tie-dye". MUST: use the same light behind your tear, so that the join from 9 to 10 is one thing. Your SKY shader in tear.py: replace its picture by the source of kit/riftlight.py (SRC; map q and r to your camera and centre) and keep your flood to white and your iris light on the paper. What breaks through should be a wonder: hold the open hole at least 1.5 s before the white.

FROM THE DIRECTOR, 23:41. Three strangers have just watched the whole film (last complete version); these points are new or matter most. Where your newest work already solves one, good.
1. WHY he does it: the first small circle is finished, he looks at it, it is not enough: he opens the Compass wider. Then again. "Nothing is big enough to fill the hole."
2. No arm growing out behind his head without a shoulder (5 to 8 s).

FROM THE DIRECTOR, 00:15, after watching your newest final.
The light behind the tear is now a wonder. Nothing more from me.

FROM THE DIRECTOR, 04:35.
MUST: the Fool with his real forearms in every shot (docs/cast/FOOL.md, last section). Remove every private arm, sleeve or fist of this scene that looks different, unless it is plainly better drawn than the shared one, and check what his hands touch or hold. Length and event times are locked.

FROM THE DIRECTOR, 04:55. Three strangers have just watched the whole film. They follow the story now and the ending moves them. These points come before all older ones that are still open. Scene length stays the same unless it says otherwise. Moving events INSIDE the scene is allowed for these points only: write every moved event as a last line in NOTES.md (MOVED: old -> new, what), the sound follows it.
When the page bursts (19.6 to 22.4 s) the parchment turns into a grey-brown embossed mass with pink and teal everywhere: half the relief, keep the parchment colour and the painted vine visible, coloured light only in a band along the torn edges.
2. At the end the Compass stands in the tower and he falls backwards; scene 10 begins with him upright and the Compass in his hand. Let him snatch it out in your last poses, before the white.

FROM THE DIRECTOR, 05:17, after watching your newest final.
The shield, the holding on with the flying cape, the small still figure before the light: exactly right, protect it. Only the parchment colour while it tears (18.4 s), if there is time.

FROM THE DIRECTOR, 05:25, new for every scene with him.
NEW HANDS. The blind critics call his oval fist with the wormy lines the weakest drawing of the lead. There is a new closed hand now: four fingers and a thumb round the shaft, in his own skin and ink. After loading a puppet: `from kit.hands import fists` and `S.fool=fists(S,Puppet(S,...))` (outline puppet: `fists(S,P,'outline')`). What he holds stays in the middle of the fist. Points in the pixels of the old picture, such as (78,106), are now `P.parts['handR']['pivot']`. Use it in every shot where his fist is larger than about 40 pixels; look at one full frame of each such shot before the final. An arm or fist of your own that is better stays.

FROM THE DIRECTOR, 05:28, after watching your newest final.
Tearing in the colour of parchment, holding on, the small figure before the light: finished for me. Only what the blind critic names as worst, and only if it is certain to be better.

FROM THE DIRECTOR, 06:00.
"Protect it" means: lose nothing of it. The ONE worst point of the newest critic you may still fix, if you can do it by 06:35. Your final must be in the render line by 06:37 (I moved the picture lock to 06:45); what is not in by then stays as it is. First and last frame, length and event times stay. A half-finished fix is worse than none: then leave the good final alone and say so.

FROM THE DIRECTOR, 06:04, after watching your final of 06:04.
The circle that leaves its picture, the point through the page, the rip: superb. Finished; nothing more here.
