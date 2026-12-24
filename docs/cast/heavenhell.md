# Heaven and hell: 8 demons, 7 angels

See them: `out/frames/cast_heavenhell.jpg`, or `python render.py t_heavenhell --at 0.5,1.5,2.5,3.5,4.5,5.5,6.5,7.5,8.5,9.5,10.5`.
While the GPU queue is long: `python scenes/t_heavenhell/build/cpu.py 7.5 8.5` draws the same frames on the CPU in seconds (no lighting, to the scratch folder set in `SP`).

    P = Puppet(S,'assets/cut/cast/NAME')
    P.draw(x, groundY, height, t=step(t), pose={...}, face='shock', shadow=.4, rim=.4)

Angles are degrees, positive turns clockwise on screen. Every puppet also takes `root`, `flip`, `rot`. `calm` is always the untouched painting (just leave `face` out). "Left/right" means screen left/right; parts ending in L are on screen left.
Max height = where the scan reaches 1.6x on a 1080p screen.

## Moves
    from scenes.t_heavenhell.moves import *
- `flap(t, rate=1.1, amp=14, seed=0)` wings of any angel and of the worrier. rate 2.5 flutters, .5 breathes.
- `tumble(t, t0, t1, (ax,ay), (bx,by), height, turns=1.5)` a fall through the air, turning about the belly: `P.draw(t=p, face='shock', **tumble(p,0,2,(-300,-700),(200,300),500))`. Whole turns land upright, 1.5 lands on the head.
- `argue(t, side, beat=1.5, amp=1)` returns `(pose, talking)`. Give the two parties side 0 and side 1. amp 1 suits sitter, giant, violet, trumpeter; .5 sewer, helper; .3 whome, worrier.
- `hold_hands_ring(n, radius, t, turn=6, heads='out', height=None)` list of placements for `golden`: `for q in hold_hands_ring(24,430,p): P.draw(t=p, gild=1, **q)`. Hands meet at `radius`. Natural height = radius*sin(180/n)/.427, so 12 at 430 gives 260, 24 at 430 gives 131, 48 at 860 gives 132. Pass a bigger `height` and the arms rise so that the hands still meet. `heads='in'` turns them round.
- `offer(t, t0, dur=1.4)` the LITTLE ANGEL's shy half-reach, then the whole hand. `pull(t)` heave on a rope (sewer, stocking). `sew(t)` needle hand (sewer). `preen(t)` the SITTER arranging himself.

All are plain pose dicts, so `add(flap(p), dict(head=-5))` works.

## Demons (Livre de la Vigne, Bodleian MS. Douce 134, about 1450-70)

**sitter** THE SITTER, scene 11. Horned, hairy, with a second face on his belly. Seated, frontal, very wide (about .95 x height). fol. 67v. Max 3000.
Faces: vain, waiting, shock, insulted, pleased, sad. Pose: head +-10, armL -10..70, foreL -30..60, armR -60..10, foreR -90..40, legL/legR +-8, shinL/shinR +-12, torso +-3.
He needs a seat. `assets/cut/cast/tub.png` is made for him; draw it first:

    S.sprite('assets/cut/cast/tub.png', x, 480+900*.012, w=900*.29, anchor=(.5,1), shadow=.4, rim=.4)
    S.sitter.draw(x, 480, 900, t=p, face='vain', pose=preen(p), shadow=.4, rim=.4)

**laundry** the laundry carrier. Turquoise above, orange below, pig nose, arms up. Body turned left. fol. 86r. Max 2900.
Faces: worry, shock, happy, tired, concentrate. Pose: head +-8, armL +-15 and armR +-10 (keep both within 5 while he holds the basket), tail +-25, legL/legR +-12 (walk works at amp .5).
The basket is an optional group: `S.laundry.draw(0,480,760,t=p,face='tired',show=('basket',),pose=dict(legL=10*math.sin(p*6),legR=-10*math.sin(p*6),tail=8*math.sin(p*4)),shadow=.4,rim=.4)`
On its own: `assets/cut/cast/basket.png` (full of blue washing), `tub.png` (same tub, no washing).

**sewer** brown, one mint horn, blue gloves; the one who sews and pulls with both hands. Faces right. fol. 82v. Max 2500.
Faces: concentrate, worry, happy, shock. Pose: head +-8, torso +-6, armL -8..15, foreL -40..15, armR -25..15, foreR -60..30. Keep the arm on his hip (armL) modest: past 25 the shoulder fur tears.
Needle hand for a thread: `P.point(M,'foreR',199,264)`; other hand `P.point(M,'foreL',229,346)`.
`M=S.sewer.draw(0,480,820,t=p,face='concentrate',pose=sew(p),shadow=.4,rim=.4)`

**worrier** pale blue, kneeling, winged, biting his nails. Faces right. fol. 98r. Max 2800.
Faces: worry, shock, relief, peek, shut. Pose: head +-8, wingL -5..18, wingR +-10, armL -5..8, foreL +-6 (the nail biting: +-4 at 6 Hz), armR +-6, shinR +-10, tail +-20.
`S.worrier.draw(0,480,800,t=p,face='worry',pose=dict(foreL=4*math.sin(p*30),wingL=6*math.sin(p*3)),shadow=.4,rim=.4)`

**sulker** arms folded, red bat ears that say everything. Faces right. fol. 67v. Max 3000.
Faces: sulk, shock, peek, happy, sad. Pose: head +-8, earL +-20, earR +-20, arms +-4, torso +-4. No walking: legs are one piece, so slide or hop him.
`S.sulker.draw(0,480,850,t=p,face='sulk',pose=dict(earL=-12,earR=12,head=5),shadow=.4,rim=.4)`

**whome** green, one great horn, pointing at himself: "who, me?". Faces left. fol. 67v. Max 3000.
Faces: who, innocent, shock, happy, guilty. Pose: head +-3 only (the neck opens beyond that; use rot= for more), torso +-4, foreL +-8 (jabs at his own chest), foreR +-8.
`S.whome.draw(0,480,850,t=p,face='who',pose=dict(foreL=6*math.sin(p*14)),shadow=.4,rim=.4)`

**stocking** green, orange stockings, both fists together: the second puller, or a tail-wringer. Faces left. fol. 82v. Max 2800.
Faces: effort, happy, shock, worry. Pose: head +-8, arms -12..10, tail +-20, legL/legR +-6. Fists: `P.point(M,'arms',50,67)`.
`S.stocking.draw(0,480,850,t=p,face='effort',pose=pull(p),shadow=.4,rim=.4)`

**giant** scaly, a pyramid of little heads for a hat; big and shy. Frontal. fol. 98r. Max 3200.
Faces: happy, shy, shock, sleep, sad. Pose: head +-7, crown +-5 (let it lag the head one step), armL -10..25, foreL +-20, armR -25..10, foreR +-20, legL/legR +-5.
`S.giant.draw(0,480,1000,t=p,face='shy',pose=dict(head=5,crown=-3,foreL=12),shadow=.4,rim=.4)`

Quarrel: `q,talk=argue(p,0,amp=.3); S.whome.draw(-260,480,800,t=p,face='who' if talk else 'innocent',pose=q)`.

## Angels

**little** THE LITTLE ANGEL, close-up quality. Holds out an open hand to screen LEFT, head tilted the same way (`flip=True` for the other side). Cloisters Apocalypse, about 1330 (Met, CC0): body from one angel, sleeve and hand from two others on the same page. Max 2300.
Faces: smile, blink, joy (eyes shut, smiling), wonder, sad. Pose: head -12..6, armL -55..35, foreL -35..25, wingL -10..12, wingR -12..10, armR +-8.
In a big close-up the head casts a hard V on the collar; `parts_fx=dict(head=dict(shadow=.15))` softens it.
Open palm, for the Fool's hand: `P.point(M,'foreL',50,53)`. Close-up at height 2300: put the ground at y=1560.
`M=S.little.draw(330,1560,2300,t=p,face='smile',pose=offer(p,.5),shadow=.4,rim=.4)`

**golden** THE GOLDEN ANGELS, scene 13. Symmetrical: spread arms, both wings, tapering robe. Beatus leaf, about 1180 (Met, CC0): the trumpet painted out, the open arm and clean wing mirrored. Max 1390.
Faces: smile, blink, sing. Pose: armL -20..45 and armR the mirror of it, wingL -14..14, wingR mirror, head +-6. Hands: `P.point(M,'armL',49,62)`, `P.point(M,'armR',574,62)`.
Tested on lapis (vellum with `tint=(.075,.13,.42)`): `gild=1, glint=.4, rim=.2, shadow=.5`. gild .5 lets the paint show through. Above height 500 use `face='smile'`, because the calm face keeps a dark speck of the old mouthpiece at the lips.
`for q in hold_hands_ring(12,235,p,turn=-8): S.golden.draw(t=p,gild=1.,glint=.4,rim=.2,shadow=.5,**q)`

**trumpeter** the same angel with his golden horn, faces right. Max 1390. No spare faces. Pose: armL -20..25, wingL/wingR +-14; tilt horn and head together, +-3, or the lips part from the horn.
`S.trumpeter.draw(0,480,860,t=p,pose=add(flap(p,.6),dict(armL=8)),shadow=.4,rim=.4)`

**helper** both arms reaching forward, orange wings, faces right: steadies, catches, pushes, passes things. Cloisters Apocalypse. Max 2200.
Faces: smile, blink, joy, wonder, sad. Pose: head +-6, armR -10..12, armL -10..15, wingL/wingR +-10. Hands: `('armR',801,187)`, `('armL',456,196)`.
`S.helper.draw(0,480,860,t=p,face='smile',pose=add(flap(p,.6,8),dict(armR=5*math.sin(p*5))),shadow=.4,rim=.4)`

**violet** bare hands raised in mild surprise, head tilted left. Same body and head as **little**, so never put the two in one shot. Cloisters Apocalypse. Max 2200.
Faces: smile, blink, joy, wonder, sad, sing. Pose: head +-8, armL +-15, armR +-15, wingL/wingR +-12.
`S.violet.draw(0,480,860,t=p,face='sing',pose=flap(p,.5,10),shadow=.4,rim=.4)`

**lute** plays the lute, faces right, gold halo. Panel by Pietro di Domenico da Montepulciano, 1420 (Met, CC0). It is a real panel painting, softer than the ink angels: best on gold or lapis, or as the one musician. Max 2000.
Faces: smile, blink, sing. Pose: hand +-8 (strumming), head +-5, wingL -5..12, wingR -12..5.
`S.lute.draw(0,480,800,t=p,face='blink',pose=add(flap(p,.4,6),dict(hand=7*math.sin(p*9))),shadow=.4,rim=.4)`

**waver** half figure in orange, waving with an open hand, a book in the other. Faces right. He ends at the hips: stand him behind a wall, a cloud, a page edge. Cloisters Apocalypse. Max 1200.
Faces: smile, blink, joy, wonder, sad. Pose: foreR -18..18 (the wave), head +-8, wingL/wingR +-10.
`S.waver.draw(0,480,700,t=p,face='joy',pose=dict(foreR=14*math.sin(p*9)),shadow=.4,rim=.4)`

## Credits these need
Demons: Oxford, Bodleian Libraries, MS. Douce 134, photo (c) Bodleian Libraries, University of Oxford, CC BY-NC 4.0 (changed: cut out, joints and faces added). The licence asks for this credit and for non-commercial use.
Angels: The Metropolitan Museum of Art, CC0. Basket and tub: Codex Manesse, Heidelberg University Library, Cod. Pal. germ. 848, fol. 71v, public domain.

## Rebuilding
`python scenes/t_heavenhell/build/d1.py sitter laundry`, `d2.py` (other demons), `d3.py` (angels), one or two names at a time, then always `props.py` (basket group, sources). The cut server must be running.
