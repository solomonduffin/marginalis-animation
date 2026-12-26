# Villagers (group VILLAGERS)
One family: Weltchronik, Regensburg about 1400, Getty Ms. 33 (CC0), scans in research/raw/people. Sheet: docs/cast/villagers.jpg. Test scene: scenes/t_villagers/scene.py.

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
Measured in scenes/t_villagers (60 people, 90 to 102 px, still quality with 2x supersampling): 22 to 31 ms a frame once the poses are cut, 0.3 to 2 s in the first frame of a new action.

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

## The people
The scene numbers after "Scenes:" are suggestions from the time the figures were made, not a list of where they are used.
Height range: villagers, workers, soldiers, trumpeters 90 to 700 px (vil_green, vil_bluelady, vil_yellow, vil_redhood, vil_overseer, sol_red and trm_pink were looked at up to 880 px, the others up to 440); kneelers 60 to 500 px. A kneeler next to a standing person of height h is about .72*h.

### vil_green  (A)
man, green coat, orange hose. Scenes: all; the best all-rounder. Source: weltchronik_golden_image.jpg. Faces right.
Parts: hips torso legL shinL legR shinR head armL foreL armR foreR. Use: both arms up, walk, kneel. Hat seat: 143,75 scale 0.95 rot 2.
`P=Puppet(S,'assets/cut/cast/vil_green'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_redlady  (A)
woman, orange-red gown, white veil, little stick in her hand. Scenes: all. Source: weltchronik_temple.jpg, mirrored. Faces right.
Parts: hips torso head armR armL foreL. Use: gown: rocks along instead of stepping. Kneeling twin: kneel_blue. Hat seat: 207,92 scale 0.89 rot -6.
`P=Puppet(S,'assets/cut/cast/vil_redlady'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_yellow  (A)
man in yellow with a big mauve hat (own part `hat`, he can tip it). Scenes: 05 06 07 hat tricks. Source: weltchronik_golden_image.jpg, mirrored. Faces right.
Parts: hips torso legR shinR legL shinL hat head armR armL foreL. Use: TIP_HAT, near arm straight up. Hat seat: 121,117 scale 0.86 rot -12.
`P=Puppet(S,'assets/cut/cast/vil_yellow'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_pointer  (A)
young man in a green hood, one finger up. Scenes: 05 07 08 18. Source: weltchronik_manna.jpg, mirrored. Faces right.
Parts: hips torso legR shinR legL shinL head armL armR foreR. Use: armL -25..15 (pointing up), armR + foreR free. Hat seat: 129,46 scale 0.95 rot 16.
`P=Puppet(S,'assets/cut/cast/vil_pointer'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_orange  (A)
woman, orange gown, white veil, points ahead. Scenes: all. Source: weltchronik_log_hut.jpg, mirrored. Faces right.
Parts: hips torso head armR armL foreL. Use: armR -45..20; leave armL within +-12. Kneeling twin: kneel_red. Hat seat: 151,69 scale 0.86 rot 4.
`P=Puppet(S,'assets/cut/cast/vil_orange'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_overseer  (A)
bearded man, pink coat, blue and fur hat (part `hat`). Scenes: 07 08 11 14 the grumbler. Source: weltchronik_slavery.jpg. Faces right.
Parts: hips torso legL shinL legR shinR hat head armR armL foreL. Use: TIP_HAT, near arm -90..25. Hat seat: 117,33 scale 0.86 rot 14.
`P=Puppet(S,'assets/cut/cast/vil_overseer'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_redhood  (A)
man in a red hood with a long tail (part `tail`), looks up scared. Scenes: 05 08 11 15. Source: weltchronik_grapes_giant.jpg. Faces right.
Parts: hips torso legL shinL legR shinR tail head armR armL foreL. Use: tail +-25, armL -80..40. Hat seat: 154,95 scale 0.92 rot 14.
`P=Puppet(S,'assets/cut/cast/vil_redhood'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_pilgrim  (B)
man in green, blue hat (part `hat`), hands in prayer. Scenes: 06 08 11 18. Source: weltchronik_kneeling_brothers.jpg. Faces right.
Parts: hips torso legL shinL legR shinR hat head armL foreL. Use: armL -85..15; he keeps his hands together in every action. Hat seat: 123,35 scale 0.86 rot 18.
`P=Puppet(S,'assets/cut/cast/vil_pilgrim'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_pinkrobe  (B)
old man, pink robe, white head cloth, points down his nose. Scenes: 07 08 14. Source: weltchronik_two_walkers.jpg, mirrored. Faces right.
Parts: torso head armR. Use: armR -30..15 only; more shows a grey patch. Kneeling twin: kneel_green. Hat seat: 323,72 scale 0.92 rot 6.
`P=Puppet(S,'assets/cut/cast/vil_pinkrobe'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_astronomer  (A)
the stargazer: orange cloak, book, hand shading his eyes. Scenes: 08 15 18 look_up. Source: weltchronik_astronomer.jpg. Faces right.
Parts: torso head armR armL. Use: armR 0..60 opens the hand to the sky, armL (book) +-12. Kneeling twin: kneel_beard. Hat seat: 173,114 scale 0.95 rot -12.
`P=Puppet(S,'assets/cut/cast/vil_astronomer'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_bluelady  (A)
vil_redlady from another dye pot: blue gown. Scenes: crowds. Source: weltchronik_temple.jpg, mirrored. Faces right.
Parts: hips torso head armR armL foreL. Use: as vil_redlady. Kneeling twin: kneel_blue. Hat seat: 207,92 scale 0.89 rot -6.
`P=Puppet(S,'assets/cut/cast/vil_bluelady'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### vil_rosegown  (B)
vil_orange from another dye pot: mauve gown. Scenes: crowds. Source: weltchronik_log_hut.jpg, mirrored. Faces right.
Parts: hips torso head armR armL foreL. Use: as vil_orange. Kneeling twin: kneel_red. Hat seat: 151,69 scale 0.86 rot 4.
`P=Puppet(S,'assets/cut/cast/vil_rosegown'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### wrk_hod  (A)
tower worker carrying a block on his shoulder (part `load`, hide=("load",) puts it down). Scenes: 07. Source: weltchronik_slavery.jpg. Faces right.
Parts: hips torso legL shinL legR shinR head load armR foreR. Use: WORK hod, VWALK(arms=0), armR -70..10. Hat seat: 123,32 scale 0.72 rot 6.
`P=Puppet(S,'assets/cut/cast/wrk_hod'); P.draw(0,400,420,t=t,pose=WORK(P,p,'hod'),face='calm',seed=1)`

### wrk_mason  (B)
tower worker, straw hat, long mortar pole (part `tool` on armL). Scenes: 07. Source: weltchronik_babel.jpg. Faces right.
Parts: hips torso legL shinL legR shinR tool hat head armR armL. Use: WORK mason: move him with torso -10..14 and both arms together +-6; hands must stay on the pole. Hat seat: 74,43 scale 0.98 rot 4.
`P=Puppet(S,'assets/cut/cast/wrk_mason'); P.draw(0,400,420,t=t,pose=WORK(P,p,'mason'),face='calm',seed=1)`

### wrk_crank  (A)
old man with both hands forward, for a crank, wheel, rope or cart. Scenes: 07 14. Source: weltchronik_babel.jpg. Faces right.
Parts: hips torso legL shinL legR shinR head armR armL. Use: WORK crank, arms -40..40; the wheel is not included. Hat seat: 115,67 scale 0.83 rot -6.
`P=Puppet(S,'assets/cut/cast/wrk_crank'); P.draw(0,400,420,t=t,pose=WORK(P,p,'crank'),face='calm',seed=1)`

### trm_pink  (A)
trumpeter in pink (parts `trumpet`, `banner`, both hang on the head). Scenes: 06 14 18. Source: weltchronik_grapes_giant.jpg. Faces right.
Parts: hips torso legL shinL legR shinR head armL armR foreR trumpet banner. Use: head -14..12 lifts the trumpet with him, banner +-12. Hat seat: 203,66 scale 0.98 rot 4.
`P=Puppet(S,'assets/cut/cast/trm_pink'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### trm_red  (A)
trumpeter in red, red and green hat. Scenes: 06 14 18. Source: weltchronik_grapes_giant.jpg. Faces right.
Parts: hips torso legR shinR legL shinL hat head armL foreL armR trumpet banner. Use: as trm_pink; let armL follow the head by half. Hat seat: 180,26 scale 0.95 rot -6.
`P=Puppet(S,'assets/cut/cast/trm_red'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### sol_red  (A)
soldier, plate armour, red skirt, spear. Scenes: 06 14 15. Source: weltchronik_soldiers.jpg, mirrored. Faces right.
Parts: hips torso legR shinR legL shinL head armR armL foreL spear. Use: armL free (up is a salute), spear hangs on armR: spear=-(armR+torso) keeps it upright. Hat seat: 215,141 scale 1.03 rot 0.
`P=Puppet(S,'assets/cut/cast/sol_red'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### sol_green  (A)
soldier, pointed helmet, green coat, spear. Scenes: 06 14 15. Source: weltchronik_soldiers.jpg, mirrored. Faces right.
Parts: hips torso legR shinR legL shinL head armR spear. Use: armR +-15 with the spear. Hat seat: 176,115 scale 1.03 rot -14.
`P=Puppet(S,'assets/cut/cast/sol_green'); P.draw(0,400,420,t=t,pose=IDLE(P,p),face='calm',seed=1)`

### crown_bearer_pink  (A)
kneels and holds the crown up (part `crown`). Scenes: 14 18. Source: weltchronik_adam_working.jpg. Faces right.
Parts: hips torso head armR legs crown. Use: armR -30..20, torso -8..10; hide=("crown",) when somebody has taken it. Hat seat: 88,27 scale 0.80 rot -4.
`P=Puppet(S,'assets/cut/cast/crown_bearer_pink'); P.draw(0,400,300,t=t,pose=dict(torso=2*math.sin(p*2)),face='calm',seed=1)`

### crown_bearer_orange  (B)
second one, grey beard, orange. Scenes: 14 18. Source: weltchronik_adam_working.jpg, mirrored. Faces right.
Parts: hips torso head armL legs crown. Use: armL -25..15, torso -8..10; hem a little ragged. Hat seat: 82,38 scale 0.80 rot 14.
`P=Puppet(S,'assets/cut/cast/crown_bearer_orange'); P.draw(0,400,300,t=t,pose=dict(torso=2*math.sin(p*2)),face='calm',seed=1)`

### kneel_blue  (A)
woman kneeling, blue cloak, hands together. Scenes: 06 08 11 18. Source: weltchronik_fire_worship.jpg. Faces right.
Parts: torso head armR. Use: armR +-10, torso -6..8, head -10..15. Hat seat: 124,61 scale 0.86 rot 4.
`P=Puppet(S,'assets/cut/cast/kneel_blue'); P.draw(0,400,300,t=t,pose=dict(torso=2*math.sin(p*2)),face='calm',seed=1)`

### kneel_red  (B)
woman kneeling, red cloak, golden head-dress. Scenes: 06 08 11 18. Source: weltchronik_fire_worship.jpg. Faces right.
Parts: torso head armR. Use: as kneel_blue; front hem of the cloak is mirrored cloth. Hat seat: 151,55 scale 0.92 rot 4.
`P=Puppet(S,'assets/cut/cast/kneel_red'); P.draw(0,400,300,t=t,pose=dict(torso=2*math.sin(p*2)),face='calm',seed=1)`

### kneel_dark  (B)
bearded man kneeling, red coat, hood on his back. Scenes: 06 08 11 18. Source: weltchronik_fire_worship.jpg. Faces right.
Parts: torso head armR. Use: as kneel_blue; rests on toes and one knee. Hat seat: 128,64 scale 0.86 rot -6.
`P=Puppet(S,'assets/cut/cast/kneel_dark'); P.draw(0,400,300,t=t,pose=dict(torso=2*math.sin(p*2)),face='calm',seed=1)`

### kneel_green  (A)
grey man kneeling in green. Scenes: 06 08 11 18. Source: weltchronik_fire_worship.jpg. Faces right.
Parts: hips torso head armR. Use: as kneel_blue. Hat seat: 121,56 scale 0.86 rot -8.
`P=Puppet(S,'assets/cut/cast/kneel_green'); P.draw(0,400,300,t=t,pose=dict(torso=2*math.sin(p*2)),face='calm',seed=1)`

### kneel_beard  (A)
curly man kneeling in blue. Scenes: 06 08 11 18. Source: weltchronik_golden_image.jpg. Faces right.
Parts: hips torso head armR. Use: as kneel_blue. Hat seat: 136,51 scale 0.92 rot 4.
`P=Puppet(S,'assets/cut/cast/kneel_beard'); P.draw(0,400,300,t=t,pose=dict(torso=2*math.sin(p*2)),face='calm',seed=1)`

## Weak spots, honestly
- When a near arm is lifted far, the coat behind it is invented cloth with folds added by brush (vil_green, vil_yellow, vil_pilgrim, vil_overseer, wrk_hod). Fine up to about 450 px, a careful eye finds it above that.
- Heads with a loose hat have invented hair under it, simple waves with an ink outline. Do not hold a bare head big for long.
- wrk_mason cannot let go of his pole. wrk_crank has no wheel. vil_pinkrobe hardly moves his arm.
- `gold` and `shock` eyes on faces that look up (vil_redhood, vil_pilgrim) are a little large; good for comedy, not for tenderness.

## Remaking them
masks.py, build.py (specs.py holds all cutting lines), touch.py (`touch.py cloth` repeats only the folds), faces.py, poses.py, dye.py, in this order. build.py overwrites rig.json, so the later steps must follow.
