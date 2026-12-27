# s40 THE ROSE WINDOW: 13 s, 312 frames

A vision, no Fool. The exact 120-cell (120 rooms, 720 windows, 1200 beams), built of gold and glass, turned in the fourth dimension. Everything moves at 24.

## What happens (scene seconds)
- **0 to 2.8** a round window of gold and coloured glass hangs in the lapis night with gold stars. The lens goes round it by 19 degrees until it stands exactly in front (3.4): one sees that there are rooms behind the windows, and one small red room in the middle.
- **2.8 to 5.3** the red room grows towards us, through the blue ones.
- **5.3 to 6.9** it opens round us: red glass on every side, the whole window seen through its far door.
- **6.9 to 7.6** out through that door: the sky is ruby glass now, in lead, the painted stars still gold; the window hangs in it.
- **7.6 to 9.2** the red room is behind us, so it comes from behind the window: its red walls stand round the window like a chapel.
- **9.2 to 10.4** it closes behind and into the window and is the small red room in the middle again. The night is blue.
- **10.2 to 11.1** the glass goes out. **10.4 to 11.7** every beam grows on along its own bend until it is a whole circle, and gets thin as a wire. The sky goes to black.
- **11.0 to 11.9** the gold wires turn into white lines of light. **11.4 to 12.8** they fan out from ring to ring, outside first, and lie down in four shells of ten petals: every ring goes once through every other one. The lens rises and looks down into them. **12.8 to 13** they turn on, slowly.

## First and last frame
- **First:** the window in the lapis night, seen a little from the left and above. The night is the one of s39 (`out/check/dim/s13bg.png`).
- **Last:** 1200 white rings on black-blue; `out/handover/s40_last.png`.

## The rings, for s16 (it goes on from them)
- `scenes/s40/tl.py`, `state(t)`: the only clock, and it goes on after 13 s (th grows by 15.3 degrees a second there, tw = .30 th, the lens still sinks into its place until 13.6). `rings.pic(t)` draws the picture of any t, `rings.tone()` turns it into 0..1, `scene.lut(1)` gives its colour. `four.rings(grow,hopf,n)` gives the 1200 rings as points in four dimensions, `four.st()` brings them into three.
- They are Hopf circles: x = (sin e cos(b+a), cos e cos a, sin e sin(b+a), cos e sin a), a from 0 to 360; axes x right, y away from us, z up, w. Four shells: e = 20, 38, 56, 74 degrees, with 200, 300, 300, 400 rings; b in 10 petals each, a petal .42, .50, .50, .60 of its place wide, the petals of the second and fourth shell half a place further. `RSH` says which shell a ring is in.
- Lens: 45 mm on 36, 1920 x 1080, distance 7.6 going to 6.2, looks at the middle from above (44 degrees at 13.6).
- Ground: colour (.0040,.0065,.0200) as in `scene.py`.
- **s16 uses this code (bake_rings40.py). Whoever changes tl.py, four.py or rings.py runs that again.**
