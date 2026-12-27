# The solid Fool: how to use the rig

Everything is in this folder. Size: 1 unit is his height (3130 px of his drawing); x right, z up, he looks along -y.

Build once (about 5 minutes, no graphics card needed):

    python out/check/solid/tex.py             woods, gold, gesso from the museum photographs
    python out/check/solid/build_fool.py      body, limbs, bells, shoes, four pairs of hands -> parts/
    python out/check/solid/build_head.py      eleven heads, crown, collar -> parts/
    python out/check/solid/card.py            the flat paper Fool (for the change from paper to wood)
    python out/check/solid/hole.py OUT cx size   the page with his hole: page_front.png .70 .95, page_back.png .735 .95

Use it in a Blender script that is started with `python tools/blend.py "label" script.py out`:

    import sys; sys.path[:0]=['out/check/solid']; from solidfool import *
    s=start(1920,1080,128)
    F=Fool(faces=('shock','delight'),hands=(('relaxed','open'),('relaxed',)),crown=True)
    F.pose(dict(head=(-4,-9,2),armL=(22,40,0),foreL=(-30,96,0)))
    F.face('shock'); F.hand('open','relaxed'); F.place(x,y,turn)
    shoot(out)                                or loop(n,setup,out_dir) for resumable frames

* Joints: hips torso head crest armL/R foreL/R handL/R legL/R shinL/R footL/R earL/R tasL tasR tasA to tasD.
  Each takes degrees as (in the picture plane, forward, twist); one number means the first only.
* L is the blue arm (left on the screen). Forward is positive: the head nods, the body bows, an arm comes to the front.
* Faces: calm shock delight sad wonder happy worry curious laugh look blink. They are separate carved heads: swap, never blend. Name every face you need when he is made.
* Hands: open relaxed fist point (also separate carvings).
* `place(x,y,turn,z,scale,thick)` stands him on his lower shoe. turn 0 faces us, positive turns him to screen left. thick .02 is paper, 1 is carved: this is how he swells.
* `walk(p)`: p counts steps, p = pose/4 is the walk at 8 poses a second. A step is .30 long.
* `lerp(a,b,t)` goes between two poses. Use two or three in-between poses, then hold.
* More of him in one picture share their meshes: ten cost little more than one.
* Never both arms straight out with the legs together.

Examples: r_front r_back r_faces r_test r_walk r_days r_doors.
