"""makes the first frame equal to the last frame of s02: compares out/frames/s03_0.00.png with a target picture and corrects the light and colour of in_trunk.png.
python scenes/s03/fit_in.py [target.png]   (render `--at 0` before; repeat once or twice)"""
import sys,cv2,numpy as np
from PIL import Image
T=sys.argv[1] if len(sys.argv)>1 else 'out/handover/s02_last.png'; L=lambda p:np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
a,b=L('out/frames/s03_0.00.png'),L(T); print('mean difference before',abs(a-b).mean().round(3)); G=lambda x:cv2.GaussianBlur(x,(0,0),14); g=np.clip((G(b)+.35)/(G(a)+.35),.4,2.5)
p='assets/cut/s03/in_trunk.png'; t=np.asarray(Image.open(p)).astype(np.float32); H,W=t.shape[:2]; k=1290/H; Y,X=np.mgrid[0:H,0:W].astype(np.float32); m=cv2.remap(g,X*k-1060+960,Y*k-645+540,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
t[...,:3]=np.clip(t[...,:3]*m**.9,0,255); Image.fromarray((t+.5).clip(0,255).astype(np.uint8)).save(p,compress_level=3); print('gain',m.min().round(2),m.max().round(2),m.mean((0,1)).round(2))
