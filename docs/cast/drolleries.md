# The drolleries: refugees of the margin

Look at them: `docs/cast/drolleries.jpg` (labelled sheet), `python render.py t_drolleries --at 0.5,1.5,2.5,3.5,4.5,5.5,6.5,7.5,8.5` and `--preview` (9 to 15 s is a small parade using the moves). Rebuild: `tools/drolleries/` (masks.py, then w102.py, snail.py snail, snail.py snail_knight, hellmouth.py, extras.py; cut server running).

    S.snail = Puppet(S,'assets/cut/cast/snail')
    import sys; sys.path.insert(0,'scenes/t_drolleries'); import moves as dm      # helpers, all take p=step(t)

**Which way they face.** Everything from Walters W.102 and the three rabbits faces screen RIGHT. The snails, hellmouth, knight, neck, hood and snailman face screen LEFT. `flip=True` turns them round.
**Joints.** Degrees, clockwise positive. Legs are one stiff piece each (legL = the near leg, legR = the far one): keep them within +-18. Use `dm.beast_walk`, not the kit's `walk` (too wide for them). All poses accept (deg,dx,dy,sx,sy).
**Faces** (part `eye`, so the original mouth stays): `calm` (the untouched original), `us` (looks straight at us), `shock`, `blink`, `asleep`, `happy`, `angry`, `smug`, `sad`. Not everyone has all of them: snail and snail_knight have no `angry` or `smug` but have `patient`; the hellmouth has no `asleep`. Faces snap, never blend. The best joke is `calm`, one blink, `us`, hold.
**Rim.** These cuts have their paper edge painted in, so the kit's `rim` light is switched off inside the rigs (it drew pale arcs over the joints). Passing rim= does nothing; use parts_fx if you want it on one part.
**Height** in the draw call is the figure's own height without ears or horns that stick out. "Max" is the height at which the scan is still sharp.

**What is original and what is not.** Repainted by us: both snails (redrawn over the enlarged scan), all `front` rabbit faces, all faces except `calm`. Assembled from two or more pages: pig, rabbit_horn, rabbit_spear, snail_knight, the hellmouth's legs. The rest are the real drawings, cut out.
**Credits owed.** Ormesby Psalter: CC BY-NC (non-commercial only). Walters W.102 and W.90: CC0 by the museum's manuscripts site (an older data page said CC BY-SA 3.0; both are noted in docs/CREDITS.md). Getty: CC0.

## Moves (`scenes/t_drolleries/moves.py`)
| helper | for | note |
|---|---|---|
| `snail_crawl(p, rate=.45)` + `snail_x(p, rate, stride)` | snails | stretch, hold, the shell catches up. Move x by `-snail_x(p)` so the foot does not slide; scale stride with height (60 suits 330 tall) |
| `snail_hide(k)` | snails | k 0..1: flinches and draws its head and eyes in. It does not vanish into the shell. Add face='blink' |
| `hop(p)` | rabbits, cock, neck, hood | both feet together, ears late |
| `beast_walk(p)` | all bipeds here | stiff procession |
| `trot(p)` | hellmouth | four chicken legs, passengers bounce out of time |
| `chomp(p)` | hellmouth | slow open, snap at 60% of each cycle; `add(dm.trot(p), dm.chomp(p))` is safe |
| `gallop(p)` | centaur, boar | |
| `play(p, who)` | dog, pig, cat, bull, sheep, rabbit_horn, hood | works the instrument, taps a foot |
| `charge(p)` | snail_knight | cavalry charge at snail speed; use snail_x(p,1.1) |

## The cast
| name | what it is | source | faces | parts (useful range) | height, max | grade |
|---|---|---|---|---|---|---|
| **snail** | THE snail. Patient, unhurried, slightly concerned | Ormesby Psalter, Bodleian MS Douce 366 f. 38r, about 1310 (CC BY-NC). 150 px in the scan, so every stroke and dot was drawn again in ink over the enlarged original | left | foot (root), neck (-14..14, may slide dx -40..70), head (-16..16), shell (-6..6, dy), eyeL eyeR (-25..25), feelL feelR (+-20), mouth | 60 to 1900; the shell alone is 1560 px wide and holds up filling the frame | A |
| **snail_knight** | A blue-shelled snail ridden by a knight with kettle hat, lion shield and an unreasonable spear | same snail repainted after the blue snail of Walters W.90 f. 134r; the knight is the real man from that page (CC0) | left | as snail, plus rider (-10..10), lance (-12..8), shield (+-10), riderhead (+-10), riderlegL riderlegR (+-8). Snail's own faces and the rider's follow the same `face=`; split them with swap={'ridereye':'shock'} | 150 to 650 | A |
| **rabbit** | Brown rabbit, upright. The one that looks at us | Walters W.102 f. 81r, about 1300 (CC0) | right | head (-12..12), earL earR (+-25), armR (-15..12), legL legR, tail. Extra faces that TURN THE HEAD to the camera: `front`, `front_blink`, `front_shock`, `front_happy`, `front_angry` (drawn new, in the page's ink) | 120 to 950 | A |
| **rabbit_horn** | Red-gold hare blowing a horn | same hare, retinted; horn from f. 74r | right | as rabbit, plus horn (+-10). The horn vanishes in the `front` faces | 120 to 950 | A |
| **rabbit_spear** | Grey hare with a boar spear | same hare, retinted; spear built from f. 73v staff and f. 82v arrowhead | right | as rabbit, plus spear (+-30) | 120 to 950 | B |
| **hellmouth** | The mouth of hell on four chicken legs, with three resigned passengers | Barlaam und Josaphat, workshop of Diebold Lauber, 1469, Getty Ms. Ludwig XV 9 (CC0); legs from the W.102 cock | left | head = upper jaw (-32 shut .. +8 wide), flames (+-5), demon woman manR (move with dy -25..25), legL legR legL2 legR2 (+-20) | 200 to 1400 | A |
| **dog** | Pink dog with animal-headed bagpipe | W.102 f. 75v | right | head (+-8), armR = arms and bagpipe (-10..6), legs, tail (+-15) | 150 to 1500 | A |
| **pig** | The same piper with a boar's head and curly tail | W.102 f. 75v and f. 80v | right | as dog | 150 to 1100 | B |
| **cat** | Blue striped cat beating a square cymbal, both eyes on one side | W.102 f. 78v | right | head (+-10), armR = beating paw (-14..8), drum (+-6), legs, tail (+-15) | 150 to 1500 | A |
| **bull** | Trumpeter with a monstrous horn | W.102 f. 74r | right | head (-10..8), horn (+-6, scale it to blow), armR (+-8), legs, tail | 150 to 1700 | A |
| **wolf** | Ysengrin the wolf as a bishop. Mitre, crozier, deadpan | W.102 f. 78r | right | head (+-8), earL = mitre ribbons (-10..25), armR = blessing paw (-20..8), staff (+-6), legs, tail | 150 to 1700 | A |
| **elephant** | Pilgrim elephant with satchel and staff; the trunk goes up and back | W.102 f. 73v | right | head (+-6), trunk (-10..25), armR with staff (-10..6), staff (+-12), legs, tail | 150 to 1500 | A |
| **cock** | Chanticleer carrying a gold lamp in his beak. `glint=.4` on part lamp shines | W.102 f. 77v | right | head (+-12), lamp (+-25), wing (0..40), tail (+-10), legs | 100 to 950 | A |
| **sheep** | Sheep ringing two hand bells | W.102 f. 73r | right | head (+-10), armR (+-13), bellR (+-25), armL (-5..5; a dark sliver shows at the chest beyond that), legs, tail | 150 to 1450 | B |
| **centaur** | Blue dappled centaur archer | W.102 f. 82v | faces left, SHOOTS RIGHT over his own back | torso (-8..5), legF (-1..11, never lower: a gap opens), legB (+-10), tail (-2..14). No swappable face | 150 to 1000 | B |
| **boar** | Boar with a mattock in its mouth | W.102 f. 80v | right | head with tool (-4..5), armR armL (+-5), legL legR (+-12), tail (+-15) | 100 to 700 | B |
| **neck** | Dog-headed, all neck, orange stockings | Walters W.90 f. 155r | left | neckB (+-16), neckA (+-15), head (-20..20), legs (+-12), tail | 100 to 850 | A |
| **hood** | A face in a very long hood on two red legs | W.90 f. 67v | left | head (+-10), horn = the hood's tail (+-15), legs (+-12) | 100 to 350, crowd only: the face is faint | C |
| **snailman** | Bearded gentleman in a snail shell, on his hands | Ormesby Psalter f. 131r | left | head (-3..5, a gap opens at the neck below that), armL armR (+-8). No swappable face | 80 to 420, small scan | B |
| **knight** | The snail's knight on foot | W.90 f. 134r | left | lance (-12..8), shield (+-10), head (+-10), legL legR (+-10) | 100 to 640 | A |

## Copy these
    S.snail.draw(x-dm.snail_x(p), ground, 330, t=t, pose=dm.snail_crawl(p), face='patient', shadow=.38, seed=1)
    S.snail_knight.draw(x-dm.snail_x(p,1.1,70), ground, 420, t=t, pose=dm.charge(p), face='angry', shadow=.38, seed=2)
    S.rabbit.draw(x, ground, 360, t=t, pose=dm.hop(p) if moving else {}, face=pick(t,[(0,'calm'),(1.5,'front'),(2.6,'front_blink'),(2.75,'front')]), shadow=.38, seed=3)
    S.rabbit_horn.draw(x, ground, 360, t=t, pose=dm.play(p,'rabbit_horn'), face='happy', shadow=.38, seed=4)
    S.rabbit_spear.draw(x, ground, 360, t=t, pose=dm.beast_walk(p), face='angry', shadow=.38, seed=5)
    S.hellmouth.draw(x, ground, 520, t=t, pose=add(dm.trot(p), dm.chomp(p)), face='angry', shadow=.38, seed=6)
    S.dog.draw(x, ground, 440, t=t, pose=dm.play(p,'dog'), shadow=.38, seed=7)          # same for pig, cat, bull, sheep, hood
    S.wolf.draw(x, ground, 460, t=t, pose=dm.beast_walk(p), face='smug', shadow=.38, seed=8)   # same for elephant, cock, neck
    S.centaur.draw(x, ground, 380, t=t, pose=dm.gallop(p), shadow=.38, seed=9)               # same for boar
    S.snailman.draw(x, ground, 300, t=t, pose=dict(armL=10*s, armR=-10*s, head=3*s), shadow=.38, seed=10)   # s = math.sin(p*7)

## The shell that fills the frame (end of s10, start and end of s25, start of s11)
In the film the shell is `assets/cut/s10/shell_big.png` (3123 x 2693 px, made by `scenes/s10/bake_shell.py`), pen-sharp when it fills the screen. Set `dm.SHELL='assets/cut/s10/shell_big.png'` before `shell_fill`, as s10, s25 and s11 do. `assets/cut/cast/snail_shell.png` is an older drawing and only the default.

    dm.shell_fill(S, w=3600, rot=0)          # big shell, centre of the spiral exactly at (0,0); 3600 covers the whole frame
    dx,dy = dm.spiral_offset(height)         # where the spiral's centre is, measured from the snail's feet (snail facing left)

To push in on the live snail until it becomes the big shell: draw the snail at (-dx,-dy) with the growing height, and cut to `shell_fill` with w = height*1.022 on a step. The painted strokes are the same shapes but not the same seed grain, so cut on a pose change, do not dissolve.
