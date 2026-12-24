# The Fool and his props

All cut from the Cloisters Playing Cards, South Netherlandish, about 1475-80 (Met Museum, CC0), and a pair of 1600s dividers (Cleveland Museum of Art, CC0).
Look at them: `python render.py t01 --at 0.5,1.5,2.5`.

    S.fool = Puppet(S,'assets/cut/fool/motley')          # full colour
    S.line = Puppet(S,'assets/cut/fool/outline')         # same rig, bare ink on vellum (s16, s17)
    S.mar  = Puppet(S,'assets/cut/fool/marotte')         # the Marotte alone, full stick
    S.marS = Puppet(S,'assets/cut/fool/marotte_short')   # after the stick breaks
    S.comp = Puppet(S,'assets/cut/fool/compass')         # the Compass (gold)
    S.fool.draw(x, groundY, height, t=t, pose=walk(p), face='curious', show=('marotte',), mface='smug', shadow=.4, rim=.4)

**He faces screen LEFT. Use `flip=True` to face right.** He is never without the Marotte until s15, so pass `show=('marotte',)`.

## Optional groups (`show=`)
- `marotte`: held in his right-hand fist, with its own face (`mface=`), red silk coil and loose thread.
- `compass`: the Compass in the same fist. Turn it with pose `h_compass` (70 hangs it point down when the arm is raised).
- `robe`: the emperor's red ermine robe. Hides the legs, so he glides or shuffles: move x, rock `rot` by 1-2 degrees.
- `crown`: sits on top of the fool's cap. The cap must always show.

## Joints (pose keys, degrees; positive turns clockwise on screen)
hips (root), torso, head, crest (cock's head), earL, tasL, earR, tasR, armL, foreL, tasA, armR, foreR, handR, tasB, legL, shinL, legR, shinR, tasC, tasD, m_stick, m_head, m_crest, m_earL, m_earR, m_thread, h_compass.
A hanging arm: positive swings it to screen left, negative to screen right. Good ranges: head +-18, torso +-12, armL -10..80, armR -80..15, crest +-20, tassels +-35.
Tassels should always lag the body by one step (1/8 s). `kit.motion.dangle(t, amp)` gives you that for free: `pose=add(walk(p), dangle(t))`.

Marotte alone: stick (root), head, crest, earL, earR, thread. Compass: legA (root), legB (open/close: 0 as cut, -22 wide, +30 nearly shut), joint.

## Faces (Fool `face=`, Marotte `face=` or `mface=`)
calm (the 1475 original), delight, happy, curious, wonder, sad, cry, worry, shock, smug, blink, asleep, blank, power, mad, cruel, concentrate, angry, laugh, stare.
Gold eyes: blank, power, mad, cruel. Make them glow with `parts_fx={'eyes':dict(emit=1.2)}`.
Mix by part: `swap={'eyes':'left','brows':'up','mouth':'o'}`. Eyes: fwd left right up down wide tiny half closed happy asleep tight gold goldwide. Brows: calm up sad angry one flat wild. Mouth: smile laugh grin mad o flat frown wobble smirk tongue. `orig` is the original of each.
Faces SNAP. Never blend them. Hold a face at least 8 steps (docs/ACTING.md). Blink for one step now and then.

## Sizes
Resolution holds to about 1500 px figure height; for closer shots frame the head only (the face is stored at 3x) up to about 900 px head height.

## New at 22:00
- Shoulders: the left sleeve has a real rounded head now, and both shoulders are held by a brass pin (the joint of the Compass). The right fist comes out of a dark slit in the hanging sleeve. Same names, joints and sizes: nothing to change in your code.
- With `show=('robe',...)` his left arm now comes from BEHIND the robe, like the right one. If a gesture must be in front of the cloth: `draw(..., sleeves='front')`.
- The crown stays on his cap from s05 until he throws it away in s17: `show=('compass','crown')`.
- **THE OPEN HAND** (21:58). `show=(...,'openL')` gives his left arm a blue forearm with a gold cuff and an open hand (joint `foreLo`); `show=(...,'openR')` the same in ochre for the right arm (joint `foreRo`; use it only when he holds nothing). They replace foreL/foreR and hang from the same elbows; hanging down = 0 degrees. Both exist in colour (motley) and as a drawing (outline). Reaching to screen left: armL 60, foreLo 38; to screen right: armR -60, foreRo -35. Picture: out/frames/t_pose_open_0.20.png. Use it for every reaching, giving, refusing or helping gesture: the open hand is the theme of the film.

## New at 01:24: REAL FOREARMS (in use everywhere, from `rig.json`)
- Both forearms are fitted sleeves with a gold cuff, and the hand sits at the END of the arm. The left arm has a closed hand (new part `handL`; `show='openL'` replaces it by the open hand, as before). The small tassel hangs from the elbow.
- Same names, joints and angles. The right fist (and so the stick and the Compass) sits about 100 rig units (3 percent of his height) further out: check every contact (point of the Compass, stick on the ground). Find the fist with `P.point(M,'foreR',*P.parts['handR']['at'])`, never with fixed numbers (172,184).
- Pictures: foreR_v3, foreL_v3, handR_v3, handL_v3, armR_v3.png in motley/ and outline/. Scenes with their own copy of his arms take these over, so that he is ONE drawing in the whole film. The old rig is kept as rig_v2.json; do not use it.

## NEW HANDS (24 December, 05:25)
`from kit.hands import fists; S.fool=fists(S,Puppet(S,...))` gives him closed hands with four fingers and a thumb round the shaft (made by `scenes/t_arm/build_fist.py`, drawn with the pen and brush of the emperor of scene 7, grain from the same scan, Getty Ms. Ludwig XV 9, CC0). Opt-in for each scene, because the picture is four times finer than the old one: the middle of the fist is `P.parts['handR']['pivot']`.
