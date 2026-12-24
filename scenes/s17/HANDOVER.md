**ROUND 2 OF REPAIRS (24 December, 15:20), what changed for s18.** Length still 33.25 s. Last frame: camera, Fool (head (3,14,2), eyes 'left', `calm`), Marotte, daisy, tear, light, the small ones: same places as before. New:
- The daisy is brought by the HARE at 28.375 to 29.375 and lies where it always lay. `daisy(S,p)` has one more argument, held=False; call it as before.
- `edge_folk`: nobody shows through the long crack below the hare any more (the "dark tail"); between 28.375 and 32.5 a violet light from below lies on them, gone in the last frame. FOLK, LIMBS and the calls are unchanged.
- He looks at the hare (eyes `dl`) until 32.625, then up to all of them: your HEADS[0] and FACES[0] fit.
- `ember`, `mood`: same values from 31 s on.

**ROUND 1 OF REPAIRS (24 December, 14:50), what changed for s18. Everything not named here is as written below.** Length still 33.25 s; camera, Fool, Marotte, daisy, tear, light of the last frame: same places.
- The small ones: same six names, same order along the edge, but larger and lower: only eyes, ears and horns over the torn edge. `FOLK` has new heights and feet. Eyes, page units: hare (-301, 218), cat (-201, 327), worrier (-107, 424), gong monk (69, 433), dog (221, 371), cock (295, 237), measured in the picture. (s18's TAKEN lets the monk spring from (-170,330) and the worrier from (-120,340): the monk would be nearer to his place from (40,400).) Format of `FOLK` and `LIMBS` unchanged; `edge_folk(S,p,T,True)` now needs `T.mask` (it hides what lies inside the opening), so always give it the Tear.
- His lowered right arm in colour (`emb_col/armR.png`, `foreRo.png`) is painted new, same joints.
- The lost picture is drawn only inside `s17.skin()` before 4.75 s; `TR.page_after()` itself is untouched.

# From s17 (version 2) to s18: my LAST frame. Written 24 December 12:40, I hold myself to it. Exact numbers that change after this are listed under CHANGES.
All in PAGE units (kit/page.py, the units of docs/TEAR.md). My own code still counts in the old s17 units: **page = s17 + (-170, +160)**, same scale 1:1.

| thing | value in the last frame |
|---|---|
| length | 33.25 s |
| camera | `S.camera(-190, 100, 0, 1.05)`, standing still since 29.25 |
| tear | `tear(S, 0, 80, 370, ...)`, `glow=.25`, broken ring, on `page_after()`; the whole opening is in the frame |
| light | warm evening light on the skin, brightest round him, corners brown (as in the old last frame). It is the light of page_after() itself (pool, dark, warm from `mood(t)` in scene.py) and a soft `GLOW` round him |
| Fool | middle x=-640, on the line y=372, 450 high, cross-legged, IN COLOUR, rig `assets/cut/s17/emb_col`, seen from the front, his head turned to the RIGHT, to the tear (neck=(3,14,2,-1,1), the crest mirrored too: cflip). Face `calm`: swap eyes 'left' (mirrored: he looks at the small ones), brows 'up', mouth 'smirk' (a small closed smile). Cap upright. No crown (it went into the tear) |
| his arms | screen-left arm (parts hugL, hugF): closed fist round the lower third of her stick, in front of his belly, about (-708, 256). Screen-right arm (armR, foreRo): OPEN hand, resting on his knee, about (-443, 368). It is free: the angel can take it |
| Marotte | puppet `assets/cut/s17/marotte`, 358 high, flip=True, foot of the stick (-700, 302), rot -11.3; in his lap, upright against his shoulder on the screen-left side, head beside his cheek, looks to the right, to the tear. Face `calm`, eyes 'left' (that is: to the tear). She is NOT out of his lap yet, and the red thread is still wound on her: no thread is drawn |
| daisy | lies at his knee, head at (-376, 354), 164 high, no gold flake any more |
| creatures | six, behind the lower half of the torn edge, like people behind a wall: head and shoulders inside the opening (drawn in `between=`), paws over the edge (drawn after). All one feeling: frightened, eyes wide, looking at him. They cling, they do not climb. Cast puppets of assets/cut/cast, list `FOLK` in scene.py: name, f, height, x and y of the feet (page units), mirrored, face, pose, hidden parts. From left to right: **hare** (rabbit, front_shock) f=66, face at (-259, 205); **cat** (shock) f=40, (-142, 252); **worrier** (worry, bites his nails) f=14, (-38, 367); **gong monk** (oni, shock) f=-12, (81, 357); **dog** (shock) f=-38, (210, 314); **cock** (shock) f=-64, (267, 167). Paws: list `LIMBS`. The dog has no paws over the edge |
| nothing else | no wind yet, no flying things. Everybody holds still for the last 1.5 s |

**Easiest start for s18:** load my scene and call `s17.draw(S, 33.25+u)`: after the end it goes on holding this picture (breath, embers, small trembling) for as long as you like. Or call its parts: `U=s17.people(S,t,p)` (kept group: he and she), `T=s17.skin(S,t,U)` (page, tear, light, shadows, heads behind the edge; returns the Tear in page units), `S.layer(U)`, `s17.daisy(S,p)`, `s17.edge_folk(S,p,T,True)` (the paws; page camera). `s17.pagecam(S,t)` / `s17.owncam(S,t)` switch the camera between page units and my units: the same picture. The light is page_after(pool=..., dark=..., warm=...) with what `s17.mood(33.2)` returns, plus the soft `GLOW` round him.
**The old code** (Fool class, silk, fists, daisy, others in the black hole) is unchanged in `scenes/s17/scene_v1.py`: load that one if you still need it.
Still picture of the last frame: out/handover/s17_last.png (version 2, taken from the final).
CHANGES 12:56: the exact numbers above are filled in; nothing moved. Pixel paper: S.post paper=.18, vig=.35, bloom=.35.
CHANGES 13:12: the faces of the small ones are measured again in the picture (table above; dog and cock had moved). He, she, camera, tear, daisy: unchanged.
**Border.** From 0 to 28.25 s my page uses its own border picture without the leaves where the Marotte hops in (`assets/plates/s17/border17.png`). From 29.1 s to the end it is the common border of kit/tear.py, so your page_after() fits without doing anything.
**Warning.** Do not call page_after() twice in one picture (for example the second time inside `S.group(opacity=...)` for a cross-fade): I did, and flames from the tear flickered at the left edge of the picture, on every second frame, also after the fade was over. Stills do not show it; look at the film frame by frame.
