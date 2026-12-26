# The page: vellum, holes, silk, borders that grow

The film's real stage. Everything is in `kit/page.py`; pictures in `assets/cut/page/`; rebuild with `tools/page/leaves.py`, `parchment.py`, then `prelayout.py` (lays the two big borders out, 1 to 2 minutes, no GPU) and `sprigs.py` (GPU queue). See it: `python render.py t_page --at 0.5,1.5,5.5,8.7,9.45` and `docs/cast/page.jpg`.

```python
from kit import *
from kit.page import *          # page frame vine Vine hole hole_mask punched dimple seam seam_points thread leaves names rays buckle ...
```

All sizes are stage units. `scale=1` is the page at reading distance: **the picture frame is then exactly 1920 x 1080 and (x,y) is the centre of the picture**, so `page(S,'ivy',0,0,1)` puts the empty frame exactly over the screen (the end of s01). The page is 3300 x 2320 and its centre lies 80 lower (`PAGE_DY`). The whole page filling the height of the frame (OUT of s18, IN of s19): `s=.4655; page(S,'full',0,-PAGE_DY*s,s)`. Zoom between the two by animating scale, x and y together, or use `S.camera(zoom=)`. The sheet is 4125 px wide, sharp up to about scale 1.4.

Colour: measured on finished frames the vellum is about #E2D6BB with the whole page in view and about #D3C4A9 in close-up near the frame edge (the house vignette darkens it), a little under the #E9DDC0 of the brief; raise `S.post['expo']` slightly if a scene needs it paler. `page()` sets `S.post['paper']=.18`, because the sheet brings its own grain; pass `paper=None` to leave the house paper alone.

## At a glance
| name | what | source | keys, useful range | natural size | one line |
|---|---|---|---|---|---|
| page | the vellum sheet with its border | W.75 + LJS 225; borders below | `scale` .4 to 1.4, `k` 0 to 1, `suck` u 0 to 1 | 3300 x 2320 | `page(S,'ivy',0,0,1)` |
| frame | the gold and blue picture frame | Saint James leaf | `k` 0 to 1 | 1920 x 1080 | `frame(S,0,0,1)` |
| vine | border that grows on any path | Saint James leaf / Charles the Noble 3r, 80r | `k` 0 to 1, `width` 300 to 560, `red` 0 to 1500 | stem 20, leaves 60 to 300 | `V=vine(S,path,k,seed=6,width=380)` |
| hole | opening in the skin | Fribourg L 34, Lucerne P 33 | `r` 6 to 1100, `tear` 0 to 1, `slit` 0 to .95 | 40 to 900 | `hole(S,0,0,190,t,.6)` |
| dimple | skin giving way | painted by code | `k` 0 to 1 | r 30 to 80 | `dimple(S,0,0,50,k)` |
| seam | red stitches | Engelberg 16 f. 81r | `k` 0 to 1, `gap` 26 to 60, `size` 30 to 70 | width 7 to 16 | `e=seam(S,seam_points(0,0,190,-20),k)` |
| thread | loose red silk | Engelberg 16 f. 81r | `k` 0 to 1, `width` 5 to 18 | width 12 | `thread(S,[(-300,0),(0,90),(300,-20)],k)` |
| leaves | single painted leaves | as vine | rows, `glint` 0 to 1 | 40 to 300 long | `leaves(S,[(names('ivy')[0],0,0,-90,80)])` |
| sprig_* | whole sprays, scissor rim | grown from the vine | `rot`, `flip` | h 200 to 700 | `S.sprite('assets/cut/page/sprig_ivy_a.png',0,0,h=300,shadow=.4)` |
| rays, buckle | light, and the skin giving | code | `k` 0 to 1 | | `rays(S,0,0,300,k=.5)` |

## page
`V = page(S, state, x, y, scale, k=1, suck=None, red=0, framed=None, sheet=True, shadow=0, seed=4)`
- `'ivy'`: act 1 (s01, s09). Ivy on all four sides, gold, red and blue leaves, little bell flowers. **Leaves only.**
- `'bare'`: s17. Skin, faint brown ruling, toned edges. Nothing else.
- `'full'`: s18, s19. The great acanthus border, grown to `k` 0..1. The gold frame draws itself in the first third.
- `shadow=.5` puts a soft shadow under the sheet when it lies on a desk. `framed=True/False` forces the gold frame on or off; `sheet=False` draws only border and frame (to put them over something).
- Returns the Vine (None for `'bare'`), which knows its perches.
- Put your miniature under the border like this: `page(S,'ivy',..)`, then your picture as a sprite of w=1920*scale at (x,y), then `frame(S,x,y,scale)` again on top.

## vine: the happiest moment
`V = vine(S, path, k, seed=1, width=460, style='acanthus' | 'ivy', x=0, y=0, scale=1, glint=.55, red=0, clip=None, avoid=(), rooms=2, dense=1)`
- `path`: a few points; it is smoothed. The stem swings along it, throws a scroll into every bay, and everything else is packed in round them so nothing overlaps: big leaves, flowers, berries on stalks, gold dots with ink rays, squiggles. A new path is laid out once (8 to 50 s, on the CPU) and then kept in `assets/cut/page/cache/`, so the second run is instant. **Lay yours out before you render**, so the GPU does not wait: `python -c "from kit.page import *; plan(None, path, seed=1, width=460)"` with exactly the arguments you will give `vine`. `plan` and `page_plan(None,'full')` also return the Vine without drawing, for its perches.
- `k` 0..1: the stem runs ahead, leaves pop open behind it with a small overshoot, then gold, then ink. **Use k from step(t)**. The whole border needs 7 to 12 s to be enjoyed.
- `red=900`: the first 900 units of stem are still the red silk thread, thinning out as it turns into painted stem.
- `V.tip(k,x,y,scale)`: where the growing end is (for the Marotte, a spark, or the camera). `loop_path()[0]` is where the page border starts, at the foot of the page: end your thread there.
- `V.perches`: list of dicts. `kind='scroll'`: an empty round room; (x,y) is the bottom inside it, `r` its free radius, about 85 units at scale 1 on the big border. `kind='branch'`: the top of the stem, `rot` its slope. `k` = when it is ready to be sat on. Placed on screen: `p=V.perch(i,x,y,scale)`; a creature about `2*p['r']` tall fits a scroll, `1.5*p['r']` on a branch. Creatures may be bigger: they simply cover leaves, as in the real books.
- The big border (`'full'`, seed 4) has 17, in order of growth (x, y, ready at k). Scrolls: (-656,995,.14) (-1322,827,.22) (-1332,118,.30) (-1323,-597,.38) (-637,-751,.45) (53,-748,.54) (737,-751,.62) (1328,-475,.70) (1336,219,.78) (1259,915,.85) (562,1005,.94). Branches: (-627,752,.07) (-1000,-889,.35) (-319,-880,.43) (376,-893,.51) (1065,-884,.59) (587,755,.87). Frame 11.5 of t_page shows them as dots.
- `avoid=[(x0,y0,x1,y1)]` leaves holes in the foliage for big creatures (path coordinates).

## hole
**The hole of the film is always `kit/tear.py` (docs/TEAR.md), never this one.** `hole` is a helper for small damage in the skin.
`hole(S, x, y, r, t, tear, light=None, behind=None, seed=3, slit=0, ang=0, curl=1, part='all', power=1)` holds from r=6 to r=1100.
- `tear` 0 = small clean puncture, .2 to .5 = ragged, 1 = ripped, tongues of skin curling back, rips running on. Animate r and tear together (`tear_open` in moves.py does it in jerks). Same `seed` = same hole.
- `light=(.93,.89,1.)` pours the outside through: inside, edge and page are lit. Add `rays(S,x,y,r,k=..)` for shafts (smooth t).
- `behind`: a function that draws the world behind, or a kept group. Without it: darkness, or light.
- To have whatever is already on the screen show through: `with punched(S,[(x,y,r,tear,seed)]): page(...)` then `hole(...,behind=False)` with the same numbers.
- Creatures climbing out: `hole(...,part='back')`, creatures, `hole(...,part='lip')`.
- `slit` 0..1 with `ang` pulls the hole together to a wound; `seam_points(x,y,r,ang)` is the line to sew.
- `dimple(S,x,y,r,k)`: the skin giving way under the compass point, just before. Small and quiet on purpose; put the point itself on top.
- `buckle(S,g,x,y,k,t,r,wind=0)`: draws a kept group with the skin buckling towards the hole; `wind=.6` alone makes the sheet breathe (s17).
- `page(...,suck=(hx,hy,u))`: u 0..1 pulls the whole border into the hole, nearest first; stems unravel like threads.

## silk
- `thread(S, points, k=1, width=12, shadow=.38, lift=1)`: the loose red thread. Its red is graded to the Marotte's own thread (#DE402A); the twist is a different real silk. Returns (x,y,angle) of its end. Around the Marotte use width about 0.028 x the Marotte's height.
- `e = seam(S, points, k, width=11, gap=38, size=44)`: crooked stitches sewn one after another; each is laid loose, then snaps taut. `e['end']` is where the thread is now (attach the Marotte's thread there), `e['i']`, `e['n']` count stitches: use them for sound cues. Alone on whole skin add `wound=True`.

## loose leaves
- `leaves(S, rows, shadow=.3)`, rows of `(name, x, y, angle, length[, flip[, opacity]])`; `names('ivy')`, `names('bell')`, `names('leaf')`, `names('flower')`, `names('big')`, `names('dot')`. Hundreds are cheap.
- Whole sprays with a scissor rim: `assets/cut/page/sprig_ivy_a|b|c.png`, `sprig_acanthus_a|b.png` for `S.sprite`.

## Copy these
```python
page(S,'ivy',0,0,1)                                                        # s01 out: empty frame = screen
s=.4655; V=page(S,'full',0,-PAGE_DY*s,s,k=ramp(p,9,20),red=900,shadow=.5)   # s18: p=step(t)
r,q=tear_open(t,14.5,5,360,hold=1.,dur=5.); hole(S,hx,hy,r,t,q,light=(.93,.89,1.))          # s09
with S.group(keep=True) as g: page(S,'ivy',0,y,s,suck=(hx,hy,u)); hole(S,hx,hy,r,t,q,light=L)
buckle(S,g,hx,hy,u,t,r); rays(S,hx,hy,r,k=u)
hole(S,x,y,190,t,.8,seed=5,slit=ramp(p,0,2)*.95,ang=-20); e=seam(S,seam_points(x,y,190,-20),ramp(p,2,8,ease=lambda u:u))   # s18
leaves(S,gust(S,t,40))                                                    # moves.py
```

## Motion helpers
`scenes/t_page/moves.py`: `import sys; sys.path.insert(0,'scenes/t_page'); from moves import *`
`gust(S,t,n)` leaves blown across, `spiral_in(S,u,n,at)` leaves going down the hole, `tug(t,t0,a,b)` points of a thread pulled taut with a twang, `tear_open(t,t0,r0,r1)` gives (r,tear): a prick, one second of nothing, then rips in jerks.

## Facing
Nothing here faces a side: no creatures. Sprigs grow from lower left to upper right (`flip=True` for the other hand).

## Known limits
- Pieces are cut from a page where leaves overlap, so some acanthus leaves have one straight scissor edge or a scrap of a neighbour's colour. Invisible with the whole page in view; at scale 1 you can find it if you look, and from 1.3 up it shows. For a close-up choose your spot.
- Ivy leaves are 60 to 90 px in the scan: soft from scale 1.4 up.
- `hole` at r above 700: only the edges carry detail, so keep some edge in the picture.
- `rays` is light on top of the page: with k near 1 and a white light the page bleaches. That is meant for the climax; elsewhere k .3 to .6.

## Sources
- Vellum: Walters W.75 flyleaf (skin), Penn LJS 225 (toning). Public domain.
- Acanthus, flowers, berries, gold dots, squiggles, green and blue stems, gold frame: Leaf from a Book of Hours, Saint James the Greater, Cleveland. CC0.
- Ivy leaves and bells: Hours of Charles the Noble f. 3r and 80r, Cleveland. CC0. Its birds and butterflies were left out. Ivy stems, gold filigree and ink stalks are redrawn to match.
- Torn edges: Fribourg L 34 f. 1r and Lucerne P 33 f. 27r. Needle pricks: the same Lucerne leaf. Silk: Engelberg Cod. 16 f. 81r. All e-codices, CC BY-NC 4.0: credit needed.
