"""writes docs/cast/villagers.md from the rigs"""
import json,os
W=dict(vil_green=('A','man, green coat, orange hose','all; the best all-rounder','both arms up, walk, kneel'),vil_redlady=('A','woman, orange-red gown, white veil, little stick in her hand','all','gown: rocks along instead of stepping'),vil_yellow=('A','man in yellow with a big mauve hat (own part `hat`, he can tip it)','05 06 07 hat tricks','TIP_HAT, near arm straight up'),vil_pointer=('A','young man in a green hood, one finger up','05 07 08 18','armL -25..15 (pointing up), armR + foreR free'),vil_orange=('A','woman, orange gown, white veil, points ahead','all','armR -45..20; leave armL within +-12'),vil_overseer=('A','bearded man, pink coat, blue and fur hat (part `hat`)','07 08 11 14 the grumbler','TIP_HAT, near arm -90..25'),vil_redhood=('A','man in a red hood with a long tail (part `tail`), looks up scared','05 08 11 15','tail +-25, armL -80..40'),vil_pilgrim=('B','man in green, blue hat (part `hat`), hands in prayer','06 08 11 18','armL -85..15; he keeps his hands together in every action'),vil_pinkrobe=('B','old man, pink robe, white head cloth, points down his nose','07 08 14','armR -30..15 only; more shows a grey patch'),vil_astronomer=('A','the stargazer: orange cloak, book, hand shading his eyes','08 15 18 look_up','armR 0..60 opens the hand to the sky, armL (book) +-12'),
 vil_bluelady=('A','vil_redlady from another dye pot: blue gown','crowds','as vil_redlady'),vil_rosegown=('B','vil_orange from another dye pot: mauve gown','crowds','as vil_orange'),
 wrk_hod=('A','tower worker carrying a block on his shoulder (part `load`, hide=("load",) puts it down)','07','WORK hod, VWALK(arms=0), armR -70..10'),wrk_mason=('B','tower worker, straw hat, long mortar pole (part `tool` on armL)','07',"WORK mason: move him with torso -10..14 and both arms together +-6; hands must stay on the pole"),wrk_crank=('A','old man with both hands forward, for a crank, wheel, rope or cart','07 14','WORK crank, arms -40..40; the wheel is not included'),
 trm_pink=('A','trumpeter in pink (parts `trumpet`, `banner`, both hang on the head)','06 14 18','head -14..12 lifts the trumpet with him, banner +-12'),trm_red=('A','trumpeter in red, red and green hat','06 14 18','as trm_pink; let armL follow the head by half'),
 sol_red=('A','soldier, plate armour, red skirt, spear','06 14 15','armL free (up is a salute), spear hangs on armR: spear=-(armR+torso) keeps it upright'),sol_green=('A','soldier, pointed helmet, green coat, spear','06 14 15','armR +-15 with the spear'),
 crown_bearer_pink=('A','kneels and holds the crown up (part `crown`)','14 18','armR -30..20, torso -8..10; hide=("crown",) when somebody has taken it'),crown_bearer_orange=('B','second one, grey beard, orange','14 18','armL -25..15, torso -8..10; hem a little ragged'),
 kneel_blue=('A','woman kneeling, blue cloak, hands together','06 08 11 18','armR +-10, torso -6..8, head -10..15'),kneel_red=('B','woman kneeling, red cloak, golden head-dress','06 08 11 18','as kneel_blue; front hem of the cloak is mirrored cloth'),kneel_dark=('B','bearded man kneeling, red coat, hood on his back','06 08 11 18','as kneel_blue; rests on toes and one knee'),kneel_green=('A','grey man kneeling in green','06 08 11 18','as kneel_blue'),kneel_beard=('A','curly man kneeling in blue','06 08 11 18','as kneel_blue'))
O=["""# Villagers (group VILLAGERS)
One family: Weltchronik, Regensburg about 1400, Getty Ms. 33 (CC0), scans in research/raw/people. Sheet: out/frames/cast_villagers.jpg. Test scene: scenes/t_villagers/scene.py.

**All of them face RIGHT.** `flip=True` turns them left. Stage 0,0 is the middle of the screen, (x,y) of a draw is where the feet stand.

```python
import sys; sys.path.insert(0,'scenes/t_villagers')          # moves.py and crowd.py live there
from moves import *; from crowd import Crowd,CITIZENS,TOWN,WORKERS,GUARDS
from kit.puppet import Puppet
# setup:  S.green=Puppet(S,'assets/cut/cast/vil_green'); S.crowd=Crowd(S,TOWN,seed=5)
# draw:   p=step(t)
S.green.draw(x,groundY,420,t=t,pose=VWALK(S.green,p,420),face='happy',seed=1)
```

## Faces
Every head has `calm` (the untouched painting), `happy`, `shock`, `scared`, `blink`, `sad`, `angry`, `order` (the same neat smile for everybody, scene 06) and `gold` (gold ring eyes). Bearded or hooded people act with the eyes only: vil_redhood, vil_pinkrobe, trm_pink, trm_red, wrk_crank keep their mouths. Blink: `face='blink'` for one step.

## Moves (moves.py; give them the stepped time p=step(t))
- `VWALK(P,p,height,rate=1.4,amp=1,ph=0,arms=1)` walk to the right; move x by about 0.60*height*rate px a second (rate 1.4 and height 420: 350 px a second). Gowns rock and hop. Spears stay upright.
- `MARCH(P,p,height,rate=1.5,ph=0)` goose step; same p and ph = perfect unison. Put `**P.rig['side']` first to lay the arms at the side: `{**P.rig['side'],**MARCH(P,p,h)}`.
- `KNEEL(P,height,u)` u 0..1, over about .4 s. Works for all; a gown sinks into its folds. For a big slow shot swap a gown for its painted twin `P.rig['kneeler']`.
- `CHEER(P,p,height,ph)`, `POINT(P,p)`, `TREMBLE(P,p)`, `LOOKUP(P,p)`, `IDLE(P,p,ph)`, `WORK(P,p,'hod'|'mason'|'crank')`, `TIP_HAT(P,u)`.
- `HAT_DROP(u)`: the hat of Order falls on a head: `P.draw(...,pose={**IDLE(P,p),'order_hat':HAT_DROP(u)},show=('order',))`. `show=('order',)` hides the own hat by itself.
- Arm angles found by measuring: `P.rig['up']`, `P.rig['point']`, `P.rig['side']` are ready-made pose dicts.
- Throwing a hat: `hide=('hat',)` and fly `assets/cut/cast/hat_mauve.png`, `hat_straw.png` or `hat_grey.png` as a sprite. The heads have invented hair under the hat.

## Crowd (crowd.py)
`S.crowd.draw([(x,groundY,height,action,face,flip,delay),...],t)`; actions stand walk march kneel cheer point tremble look_up. One sprite a person, own phase and speed each; march is in unison; `unison=True` forces it for the rest; `order=True` puts the hat of Order on all. `delay` is the clock time at which the action starts (before it they stand): `delay=t0+x*.0004` makes a wave. Optional 8th item `dict(who='vil_yellow',order=True,rate=1.2,id=7)`. Up to about 300 px tall it is as sharp as the puppets. Poses are cut on first use (10 to 20 ms each), so call `S.crowd.warm(height,('march',),('order',),order=True)` in setup for a smooth preview.
@@TIMING@@

## The hat of Order
`assets/cut/cast/hat_of_order.png`, pivot (.5,.86) of the picture. Every rig has it as part `order_hat` (group `order`) and its seat under `"hat"` in rig.json: x,y in head.png pixels, scale relative to head pixels, rot.
For the other maker's rigs (not edited by me), checked by eye in a still:

| rig | x | y | scale | rot |
|---|---|---|---|---|
| painter_rig | 402 | 150 | 1.12 | 4 |
| poet_rig | 196 | 86 | .98 | 20 |
| ploughman_rig | 158 | 58 | .70 | 8 |

```python
def order_hat(S,P,M,x,y,scale,rot,dy=0):          # M = what P.draw returned; dy lifts it in head pixels
    from kit.puppet import mat; S.sprite_m('assets/cut/cast/hat_of_order.png',M['head']@mat(x,y+dy,rot,scale,scale,174,180),shadow=.4,rim=.4)
```
The two builders of scene 02 were not there yet when this was written.

## The people
Height range: villagers, workers, soldiers, trumpeters 90 to 700 px (vil_green, vil_bluelady, vil_yellow, vil_redhood, vil_overseer, sol_red and trm_pink were looked at up to 880 px, the others up to 440); kneelers 60 to 500 px. A kneeler next to a standing person of height h is about .72*h.
"""]
for n,(g,what,sc,pose) in W.items():
    r=json.load(open(f'assets/cut/cast/{n}/rig.json')); parts=[k for k in r['parts'] if k!='order_hat']; h=r['hat']; src=os.path.basename(r.get('src',''))
    mv='pose=IDLE(P,p)' if n[:3] in('vil','sol','trm') else "pose=WORK(P,p,'%s')"%n[4:] if n[:3]=='wrk' else "pose=dict(torso=2*math.sin(p*2))"
    O.append(f"### {n}  ({g})\n{what}. Scenes: {sc}. Source: {src}{', mirrored' if r.get('mirrored') else ''}. Faces right.\nParts: {' '.join(parts)}. Use: {pose}."+(f" Kneeling twin: {r['kneeler']}." if r.get('kneeler') else '')+f" Hat seat: {h['x']:.0f},{h['y']:.0f} scale {h['scale']:.2f} rot {h['rot']}.\n`P=Puppet(S,'assets/cut/cast/{n}'); P.draw(0,400,{300 if 'kneel' in n or 'crown' in n else 420},t=t,{mv},face='calm',seed=1)`\n")
O.append("""## Weak spots, honestly
- When a near arm is lifted far, the coat behind it is invented cloth with folds added by brush (vil_green, vil_yellow, vil_pilgrim, vil_overseer, wrk_hod). Fine up to about 450 px, a careful eye finds it above that.
- Heads with a loose hat have invented hair under it, simple waves with an ink outline. Do not hold a bare head big for long.
- wrk_mason cannot let go of his pole. wrk_crank has no wheel. vil_pinkrobe hardly moves his arm.
- `gold` and `shock` eyes on faces that look up (vil_redhood, vil_pilgrim) are a little large; good for comedy, not for tenderness.

## Remaking them
masks.py, build.py (specs.py holds all cutting lines), touch.py (`touch.py cloth` repeats only the folds), faces.py, poses.py, dye.py, in this order. build.py overwrites rig.json, so the later steps must follow.
""")
t='docs/cast/villagers.md'; tm=open('scenes/t_villagers/timing.txt').read().strip() if os.path.exists('scenes/t_villagers/timing.txt') else ''
open(t,'w',encoding='utf-8').write('\n'.join(O).replace('@@TIMING@@',tm)); print(len('\n'.join(O)))
