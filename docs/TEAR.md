# THE TEAR: `kit/tear.py`

One tear in the whole film: the same outline at every size, the same thick pale torn vellum, the same engraved purple and blue flames, the Fool's broken gold circle round it. Use only this, in every scene. Nothing else may look like a hole.

**Its face** (never mirror it, never rotate it, never change its numbers): the GREAT FLAP curled back at the upper left; the TOOTH, a tongue of skin that hangs into the light right of the top; a small flap at the right; a low curled SILL at the bottom, where things climb over; eight cracks, at the angles of the great cracks in the page of s09.

```python
from kit.tear import *
T = tear(S, x, y, r, t)                                  # the blaze (s10)
T = tear(S, x, y, r, t, glow=.25)                        # embers (s17)
T = tear(S, x, y, r, t, between=lambda: P.draw(...))     # P stands in the light, behind the torn edge
```
Call it after the background and before whatever stands in front: it takes the picture painted so far on the current layer and paints into it. x, y = its middle, r = mean radius, in stage units (camera, zoom, z work). It reaches from about -1.05 r to +1.05 r; with skin, flaps and cracks about 1.6 r.

Every state on one sheet: `docs/tear.jpg` (open, blaze, grown, haul, figures, embers, small, crack, bulge_floor, bulge_sky, halfshut, sewing, shut, page_close, page_wide). The code of each: `scenes/t_tear/scene.py`; a large picture of one: `python render.py t_tear --at 0.5` (one state a second). The flap in "haul" has changed since: it now shows its painted front.

## tear(S,x,y,r,t,...)
| parameter | what it does |
|---|---|
| `glow` | 1 the blaze, .5 burning down, .25 low slow embers with a black heart, 0 out. **If it changes during a shot give a function of time**, `glow=lambda t: ramp(t,2,5,1,.25)`, defined once in setup or at the top of the file, so that the flames do not jump |
| `open` | 0..1 from a pinhole to the whole outline, always the same shape; the cracks run ahead |
| `grow` | 0..1 torn on to 1.9 times the width, same features (s10) |
| `shut` | 0..1 pulled together: slit, line, puckered seam. `zip=0` everywhere at once, `zip=1.5` from the top down, stitch by stitch |
| `ring` | 0..1 his gold circle (radius 1.22 r), drawn clockwise from the top. `snap=0` whole, 1 broken (default). `ringhot=1` burning gold while he draws |
| `haul` | 0..1 the great flap is dragged across the light. In the film it is only used at .03, in s10, where the loose skin stirs in the draught. If someone pulls at it, the hands go to about `T.pt(-.45,-.45)` at .5 and `T.pt(-.1,-.1)` at 1 |
| `between` | a function that draws figures between the light and the edge, same camera. `behind=` a kept group instead of the flames |
| `amb` | (r,g,b) the light on the skin from outside. In a dark picture darker, for example (.7,.62,.55) |
| `spill shadow band cracks flaps ringw` | strengths, 1 = normal. `reach` = how far the cracks run, in r (1.62; on the page 2.7) |
| `white` | 0..1 floods the light with the violet-white #EDE3FF |

It gives back T: `T.mask` (texture, alpha = the opening: `S.group(mask=T.mask)`), `T.light` (the flames), `T.edge(f)` = stage position of the torn edge at angle f (degrees from straight down, clockwise: left 90, top 180, right 270), `T.pt(ux,uy)` = stage position of a point of the skin given in radii, also while it is pulled shut.

**Over the edge.** Draw the figure in `between`, and after `tear(...)` once more only the part that is already outside (a paw, a head: `hide=`, `crop=`, or a group with a mask). Into the tear: the other way round.
**Light on figures near it.** `with S.group(keep=True) as g: ...figures...` then `lit(S,g,T)` instead of `S.layer(g)`: a thin edge of light and strokes on the side that looks to the tear. `k` strength.

## bulge(S, shape, amount, ...): something behind the page
Stretches the finished picture so far over a silhouette. Works on any picture: floor, sky, bare skin.
```python
def things(): 
    S.sprite('assets/cut/cast/worrier/head.png',-520,-40,h=640,rot=-14)       # a horned head
    hand(S,470,60,760,n=5,claw=1.,rot=12)                                     # drawn hand; n=8 for a thing that is no man; curl=1 a fist
    S.sprite('assets/cut/cast/simurgh/wingL.png',60,-330,h=330,opacity=.7)    # its opacity = its own push
bulge(S, things, amount=.8, crack=.4)
```
- `amount` 0..1 the push. Move it in jerks (step(t)): push, hold, sink. `height` 1 = 90 units; a head that fills the frame 1.5, fingers .6.
- `crack` 0..1: the skin breaks where it is tightest, light inside; only for the hardest push. `thin` 0..1: violet light leaking round the thing. `wrinkle`, `hatch`, `detail`: strength.
- What must not be stretched (the Fool who lies on it) is drawn afterwards. One bulge() for all things of a frame, not one each.
- Give it silhouettes with a strong outline: horns, spread fingers, claws, a wing. An arm must run out of the frame or end under something: a straight cut shows. `claw` of cloak_one, `worrier/head`, `oni/head_shock`, `simurgh/wingL` are good.

## small, crack
- `small(S,x,y,r,t,...)`: the same tear far off in a sky (in the film now only in s32, where it floats up and out over the top edge; since version 4 there is no hole in the heaven of s13), r 25 to 160. Fewer, larger tongues. Takes everything tear() takes.
- `crack(S,points,t,open=1,run=1,width=26,...)`: the crack in the valley (s15). points = the way it runs; run 0..1 how far it has got; open 0..1 how wide; width = half its width, one number or one for each point (near wide, far thin).

## The page: scenes 9, 17, 18
Units of `kit/page.py`: (0,0) = middle of the picture frame, frame 1920 x 1080, page 3300 x 2320, y down.
- **The middle of the tear: `PAGE_XY` = (0, 80). Its radius: `PAGE_R` = 370.** The opening is then about 830 wide and 805 high: x -425 to 405, y -320 to 487 (raw skin and flaps reach about 60 further, the great flap 170). The great circle of s09 has the same middle, `CIRCLE_R` = 1000.
- **The wide picture of the torn page is the same in s26 (the page bursts, from 0.6 s) and s17 (2.25 to 2.5 s): `S.camera(0,80,0,.4655)`.** In s26 it is `tear(S,0,80,370,t,reach=2.7,arc=1,open=...)` over the painted page. The two pictures must stay the same: this is how one knows the hole again.
- **He sits** left of it on the ruled line `SEAT_Y` = 372, his middle at x = -640, 450 units high. The tear is 1.8 times as high as he is. Free floor for others: x 480 to 930 on the right, -930 to -860 at the far left, and the margins.
- Close: `S.camera(-190,70,0,1.12)` shows him and the whole tear. Zoom up to about 2 stays crisp.

```python
S.camera(-190,70,0,1.12)
with S.group(keep=True) as g: ...the Fool...
T = page_after(S, t, fig=g)       # table, page, rags, broken frame, great circle, his shadow, and the tear with embers
S.layer(g)                        # or lit(S,g,T)
S.post['paper'] = .18
```
`fig` only throws the shadow. `pool dark warm night` are the lamp of scenes/s17/world.py. `rags` 1 torn off, 0 whole border; `frame`, `circle` how broken, how visible; `heal` 0..1 the crumbs of paint go. Everything else goes to tear().
Out of the black at the start of s17: `S.camera(0,80,0,12)` is wholly inside the black heart; at zoom 4 the flames come in at the sides, at 1.3 the whole edge is seen; back to .4655 with a steady factor per second, `zoom=12*math.exp(-k*t)` (picture 17 of the test scene).

## The sewing (s18)
```python
k = keys(p, [(0,0),(1.2,1),(2.6,2) ...])                 # stitches done, n = 7 in all; 2.5 = the third is half way across
T = page_after(S, t, fig=g, shut=shut_for(k), zip=1.5)   # or tear(...)
x,y,a = sew(S, T, k)                                     # red thread; the needle (the Marotte) goes to x,y
```
`stitch(T,i)` gives the two needle holes of stitch i, moving with the skin. shut 1 = a closed seam with puckers, no light. The seam is a line from T.pt(0,-1.05) to T.pt(0,1.05).

## What to know
- Cost: 0.01 to 0.03 s a frame at final quality.
- The drawn `hand` with curl=1 is a stump rather than a fist; for a fist use a small round shape or a real cut-out. Spread fingers are the strong ones.
- bulge() on bare pale skin looks softer than on a painted picture: use hatch=.9 there.
- `tear()` sets `S.hm` (the mask as a group), as s10 did.
- The pictures 7 and 8 of the test scene show the floor and the sky of s09, kept as `assets/cut/_inputs/tear/s09_15.12.png` and `s09_8.00.png` (stills of s09 at 15.12 and 8.0 s).
- If the outline is ever changed, delete `assets/plates/tear/sdf.npy`. `border.png` beside it is the painted border of s09, made by itself when missing.
- Name clashes: a scene that has its own `small`, `lit`, `tear`, `crack` or `hand` uses `from kit import tear as TR` and `TR.tear(...)`.

**`haul`:** the flap rolls out from its hinge and shows its painted front (the picture that was painted on the layer before tear() was called), creased towards the pulling hand. So paint the background before you call tear().
