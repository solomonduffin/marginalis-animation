# The kit: how to build a scene

Run everything from the project root with `.venv/Scripts/python.exe`. Your scene lives in `scenes/sNN/scene.py`. Only edit your own scene folder and your own `assets/cut/sNN*/` and `assets/plates/sNN*/` folders. If the kit itself needs a change, say so in your report; do not edit `kit/`.

```python
from kit import *
import numpy as np, skia
DUR = 18.0                      # seconds
def setup(S): ...               # load textures and puppets once: S.x = S.tex('assets/cut/..png')
def draw(S, t): ...             # paint one frame at time t. Must depend ONLY on t (frames are sampled out of order)
```

## Coordinates and depth
Units are 1080p pixels, origin at screen centre, x right, **y down**. `z` is depth: 0 is the focus plane, 300-6000 further away, -300 nearer. Give positions and sizes as they look with the camera at rest. Things are painted in the order you call them, so paint back to front.
`S.camera(x, y, z, zoom, rot)` once at the top of draw. Panning x by 400 moves z=0 things by 400 and far things less. Raising z flies forward through the layers: this is the multiplane look, use it. Things with z below about camera z - 1500 are behind you. Cover the frame edges: layers must be wide enough for the whole move.

## Paint calls
- `S.sprite(img, x, y, h=300, rot=0, anchor=(.5,.5), flip=False, z=0, **fx)`: give one of `h`, `w`, `scale`. The default anchor is the middle; (.5,1) = stands on its bottom centre.
- fx: `opacity tint=(r,g,b) add=(r,g,b) sat bright contrast`, `edge=.85` (ages a pale cut edge to old brown paper; puppets get it by themselves, single cut-out sprites need it; not for hazy scenery or tiny flowers), `shadow=.35 shadow_off=(5,9) shadow_blur=10` (paper shadow on whatever is behind), `rim=.4` (lit paper edge), `gild=0..1` (turns it into gold leaf), `glint=0..1` (only the already-golden parts catch light; great on borders and halos), `emit=1.5` (glow), `flat=0..1 flatcol` (tint towards one colour, for distance haze or silhouettes), `dissolve=0..1 dissolve_col` (burns away), `wave=(amp,wavelength,phase,0|1) wave_pin='top'|'bottom'` (flags, water, smoke), `crop=(u0,v0,u1,v1)`, `blend='over'|'add'|'screen'|'mul'`, `mask=texture`, `screen=True` (ignore the camera).
- `S.mesh(img, pts, shade)`: warp over a grid (page turns, folding land).
- `S.points(xy, size, color, rot, img)`: thousands of leaves, sparks, stars. Colours above 1 glow.
- `S.draw2d(fn, key=...)`: vector drawing with Skia; origin at centre. Pass a key if it does not change. Without a key it redraws each frame (slower).
- `S.shader(src, uniforms, blend, res)`: full-screen GLSL, `vec4 image(vec2 p)`, p.y from -1 to 1 upward. `kit/lib.glsl` has noise, fbm, palettes, SDFs.
- `with S.group(keep=True) as g:` draws into its own layer. Then `S.layer(g, mask=other['tex'])`, or `S.layer_sprite(g, x, y, w)` to use the picture as a sprite.
- `S.project(x,y,z)` gives the screen position of a point.
- `S.post.update(bloom=.5, vig=.35, sat=1, contrast=1, expo=1, paper=.55, gain=(r,g,b), lift=(r,g,b), fade=0, fcol=(0,0,0))` inside draw. Defaults are the house look: change gently.

## Time
- `p = step(t)` quantises to 8 poses a second. **Every manuscript figure, prop and expression uses step(t).** The camera and light may use smooth t. Anything from outside the page uses smooth t.
- `keys(t, [(0,a),(1.2,b),(1.5,c,'hold')])`, `ramp(t,t0,t1,a,b)`, `pick(t,[(0,'calm'),(1,'shock')])`, `back_out elastic bounce ease_in ease_out`, `rnd(...)` stable random.
- Stock moves: `walk(p) skip(p) idle(p) work(p)`; combine with `add(walk(p), {'head':8})`. The built-in speeds are too fast to follow: use `walk(p, rate=1.0)`, `skip(p, rate=.9)` or slower.
- `from kit.acting import beats`: move, arrive, hold, for poses and faces (its docstring; docs/ACTING.md). `python tools/acting.py sNN` measures the result.

## Puppets
`P = Puppet(S, 'assets/cut/.../name_rig')`, then `P.draw(x, y, height, t=t, pose={...}, face='shock', swap={'head':'sad'}, flip=False, z=0, rot=0, squash=1, seed=3, **fx)`. (x,y) is where the feet stand. Pose values are degrees, clockwise positive, or (deg,dx,dy) or (deg,dx,dy,sx,sy). `root` moves the whole body. `M = P.solve(...)`, `P.point(M,'foreR',px,py)` finds where a hand is, to attach a prop. Give every puppet its own seed. The kit adds a little hand-moved jitter each pose.

## Making cut-outs
`tools/cut.py` needs the cut server. Start it once in the background with `.venv/Scripts/python.exe tools/cutserver.py` (127.0.0.1:8765) and stop it at the end: it holds memory on the graphics card.

`tools/cut.py` (cuts by box, points or polygon; also patches holes) and `tools/rig.py` (splits into limbs). Read their docstrings. Look at every cut on the check sheet. Source scans and their pixel boxes are listed in `research/*.md`. A bad cut is recut, never hidden.
- Figures: thin cream paper rim (default). Scenery: `border: 0` or 1-2 px.
- Never enlarge a scan past about 1.6 times its own pixels on screen. If it looks soft, find a bigger source or show it smaller.
- Every source must be logged in `research/sources/*.jsonl` (tools/fetch.py does this).

## Rendering
`python render.py s02 --at 1.5,6` | `--sheet` | `--strip 3.0` | `--preview` | `--final`. All of them take turns on the GPU by themselves. The preview shows every second frame (`--smooth` for all 24). `--final` refuses a scene that is longer than the last "longest length" in its DIRECTOR.md. For Blender: `python tools/blend.py "label" script.py [arguments]` (the right Blender, its place in the line, repeats until all frames exist). For any other GPU program: `python -m kit.gpuq run "s14 blender" -- <command>`; for heavy CPU work: `python -m kit.gpuq cpu "label" -- <command>`. Never start GPU work outside the queue. Blender is `tools/bin/blender-4.5.18-windows-x64/blender.exe` (the installed 5.3 silently renders on the CPU). Use `tools/blend_common.py` to switch Cycles to CUDA and assert it. Render Blender frames in chunks of about 2 minutes so others can get frames in between.
Look at your frames with the Read tool constantly. You are the only one who will notice an ugly edge.

## The Fool
Read `docs/cast/FOOL.md`. **The Fool in use is finished: do not run `tools/fool/build.py`, `faces.py` or `props.py` over it.** They write `assets/cut/fool/` (not in git) from nothing and lose the shoulder pins (`pins.py`), the open hands (`openhand.py`) and the forearms and fists (`scenes/t_arm/build.py --use`). To try something, set the environment variable FOOL_OUT to another folder. Optional groups: `show=('marotte','robe','crown','compass')`; the Marotte's face is `mface=`. Tassels: `add(pose, dangle(t))`.
Engine internals start with `_`, so `S.anything` is free for your scene to use.

## The light behind the page
`from kit.riftlight import rift; rift(S,x,y,r,white=0,pw=1,side=-1,N=30,sp=.55,ink=.85)`: drawn, engraved tongues in rings that open endlessly towards us; x, y, r in world units. This is only the light INSIDE the hole. **The hole itself is always `kit/tear.py`** (manual: docs/TEAR.md): one outline in every scene from s09 on, so that it is recognised like a face. Do not lay glows over it.

## Other parts of the kit
`kit/page.py`: the vellum page with borders that grow (docs/cast/page.md). `kit/hands.py`: `fists`, closed hands with fingers for the Fool (docs/cast/FOOL.md). `kit/outsider.py`: a small glowing thing from outside the page; it moves smoothly and casts light (s18, s19).
