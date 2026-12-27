"""the first picture of s16 is the last of s40: its 1200 white rings, drawn by its own code, go on for 1.6 s here.  python scenes/s16/bake_rings40.py -> out/frames3d/s16/v3r/00000.png ... (number = frames after the end of s40)
Run it again when s40 changes its clock (scenes/s40/tl.py) or its rings."""
import sys,os; sys.path.insert(0,'scenes/s40'); import tl,rings as Q,cv2,numpy as np
D='out/frames3d/s16/v3r/'; os.makedirs(D,exist_ok=True); cv2.setNumThreads(4)
for f in range(40): cv2.imwrite(f'{D}{f:05d}.png',(255*Q.tone(Q.pic(tl.DUR+f/24.,sub=2))).round().astype(np.uint8))
print('done',tl.DUR)
