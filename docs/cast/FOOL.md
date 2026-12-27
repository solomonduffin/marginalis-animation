# The Fool and his props

All cut from the Cloisters Playing Cards, South Netherlandish, about 1475-80 (Met Museum, CC0), and a pair of 1600s dividers (Cleveland Museum of Art, CC0).
Look at them: `python render.py t01 --at 0.5,1.5,2.5`.

    S.fool = Puppet(S,'assets/cut/fool/motley')          # full colour
    S.line = Puppet(S,'assets/cut/fool/outline')         # same rig, bare ink on vellum (s16, s17)
    S.mar  = Puppet(S,'assets/cut/fool/marotte')         # the Marotte alone, full stick
    S.marS = Puppet(S,'assets/cut/fool/marotte_short')   # after the stick breaks
    S.comp = Puppet(S,'assets/cut/fool/compass')         # the Compass (gold)
    S.fool.draw(x, groundY, height, t=t, pose=walk(p), face='curious', show=('marotte',), mface='smug', shadow=.4, rim=.4)

**He faces screen LEFT. Use `flip=True` to face right.** Where he holds the Marotte pass `show=('marotte',)`. In the film he holds it in s02 and s03, lets go of it for the Compass in s04, and it stands on the ground beside him in s05 and s06. On the throne of s07 he picks it up, does not know it and drops it. It is back in his hands in s17.

## Optional groups (`show=`)
- `marotte`: held in his right-hand fist, with its own face (`mface=`), red silk coil and loose thread.
- `compass`: the Compass in the same fist. Turn it with pose `h_compass` (70 hangs it point down when the arm is raised).
- `robe`: the emperor's red ermine robe. Only for small figures: the king's real gown has red sleeves (docs/DIRECTION.md). Hides the legs, so he glides or shuffles: move x, rock `rot` by 1-2 degrees.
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

## Shoulders, robe, crown, open hands
- Shoulders: the left sleeve has a rounded head, and both shoulders are held by a brass pin (the joint of the Compass). The right fist comes out of a dark slit in the hanging sleeve.
- With `show=('robe',...)` his left arm comes from BEHIND the robe, like the right one. If a gesture must be in front of the cloth: `draw(..., sleeves='front')`.
- The crown stays on his cap from s05 until he throws it away in s17: `show=('compass','crown')`.
- **THE OPEN HAND.** `show=(...,'openL')` gives his left arm a blue forearm with a gold cuff and an open hand (joint `foreLo`); `show=(...,'openR')` the same in ochre for the right arm (joint `foreRo`; use it only when he holds nothing). They replace foreL/foreR and hang from the same elbows; hanging down = 0 degrees. Both exist in colour (motley) and as a drawing (outline). Reaching to screen left: armL 60, foreLo 38; to screen right: armR -60, foreRo -35. Picture: `history/fool/2158_t_pose_open_1.20.jpg`. **Only for small figures.** Larger than about a quarter of the frame it reads as a mitten. There use a painted hand with five fingers: `assets/cut/s04/rh_open.png` (as in `scenes/s14/him.py`), `assets/cut/s03/p_palm8.png` (as in `scenes/s15/hands15.py`) or `assets/cut/s13/fool13/hand_open.png`. The open hand is the theme of the film.

## Real forearms (in use everywhere, from `rig.json`)
- Both forearms are fitted sleeves with a gold cuff, and the hand sits at the END of the arm. The left arm has a closed hand (part `handL`; `show='openL'` replaces it by the open hand, as before). The small tassel hangs from the elbow.
- Find the fist, for every contact (point of the Compass, stick on the ground), with `P.point(M,'foreR',*P.parts['handR']['at'])`, never with fixed numbers (172,184).
- Pictures: foreR_v3, foreL_v3, handR_v3, handL_v3 in motley/ and outline/; armR_v3.png in motley/ only (the outline Fool uses armR.png). A scene with its own copy of his arms must use the same drawing, so that he is ONE drawing in the whole film. `rig_v2.json` is the old rig; do not use it.

## Closed hands with fingers
`from kit.hands import fists; S.fool=fists(S,Puppet(S,...))` gives him closed hands with four fingers and a thumb round the shaft (made by `scenes/t_arm/build_fist.py`, drawn with the pen and brush of the emperor of scene 7, grain from the same scan, Getty Ms. Ludwig XV 9, CC0). Opt-in for each scene, because the picture is four times finer than the old one: the middle of the fist is `P.parts['handR']['pivot']`.
