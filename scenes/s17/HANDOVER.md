# From s17 (version 2) to s18: my LAST frame. Written 24 December 12:40, I hold myself to it. Exact numbers that change after this are listed under CHANGES.
All in PAGE units (kit/page.py, the units of docs/TEAR.md). My own code still counts in the old s17 units: **page = s17 + (-170, +160)**, same scale 1:1.

| thing | value in the last frame |
|---|---|
| length | 33.25 s |
| camera | `S.camera(-190, 100, 0, 1.05)`, standing still since 29.25 |
| tear | `tear(S, 0, 80, 370, ...)`, `glow=.25`, broken ring, on `page_after()`; the whole opening is in the frame |
| light | warm evening light on the skin, brightest round him, corners brown (as in the old last frame). It is a layer of mine over page_after(): `light(S,t,...)` in scene.py |
| Fool | middle x=-640, on the line y=372, 450 high, cross-legged, IN COLOUR, rig `assets/cut/s17/emb_col`, seen from the front, his head turned to the RIGHT, to the tear. Face `calm`: eyes fwd, brows calm, mouth smile (closed and small). Cap upright. No crown (it went into the tear) |
| his arms | screen-left arm: closed fist round the lower third of her stick, in front of his belly. Screen-right arm: OPEN hand (foreRo), resting on his knee. It is free: the angel can take it |
| Marotte | in his lap, upright against his shoulder on the screen-left side, head beside his cheek, looks to the right, to the tear. Face `calm`. She is NOT out of his lap yet, and the red thread is still wound on her: no thread is drawn |
| daisy | lies at his knee, head at (-376, 354), 164 high, no gold flake any more |
| creatures | six, behind the lower half of the torn edge, like people behind a wall: head and shoulders inside the opening, paws over the edge. All one feeling: frightened, eyes wide, looking at him, ears down. They cling, they do not climb. From left to right (f = degrees along the edge as in T.edge(f)): **hare** f=66 (nearest to him), **cat** f=40, **worrier** f=14, **gong monk** (oni) f=-12, **dog** f=-38, **cock** f=-64. Cast puppets of assets/cut/cast |
| nothing else | no wind yet, no flying things. Everybody holds still for the last 1.5 s |

**Easiest start for s18:** load my scene and call `s17.draw(S, 33.25+u)`: after the end it goes on holding this picture (breath, embers, small trembling) for as long as you like. Or call its parts: `s17.skin(S,t)`, `s17.people(S,t)`, `s17.edge_folk(S,...)`.
**The old code** (Fool class, silk, fists, daisy, others in the black hole) is unchanged in `scenes/s17/scene_v1.py`: load that one if you still need it.
Still picture of the last frame: out/handover/s17_last.png (new one follows; the file there now is the OLD one until this line says otherwise).
CHANGES: none yet.
