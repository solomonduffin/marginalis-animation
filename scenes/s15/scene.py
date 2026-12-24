"""s15 THE FOLDED LAND. The picture is made in Blender (scenes/s15/world.py; the paper itself is solved in sim.py); here it gets the light, the grain and the paper of the film."""
from kit import *
import numpy as np, os, glob
from PIL import Image
DUR=20.0
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); DIRS=[os.path.join(R,'out/frames3d/s15'),os.path.join(R,'out/frames3d/s15_rough')]
def setup(S):
    S.have=[{int(os.path.basename(p)[:5]):p for p in glob.glob(d+'/?????.png')} for d in DIRS]; S.ft=None
def frame(S,n):
    for h in S.have:                      # final frames first, rough ones where the final is missing
        if n in h: return h[n]
    H=S.have[1] or S.have[0]; k=min(H,key=lambda q:abs(q-n)); return H[k]
def draw(S,t):
    n=min(int(round(t*24)),479); im=Image.open(frame(S,n)).convert('RGBA'); im=im if im.size==(1920,1080) else im.resize((1920,1080),Image.BICUBIC); a=np.ascontiguousarray(np.asarray(im))
    if S.ft is None: S.ft=S.tex(a,key='s15frame')
    else: S.ft.write(a.tobytes()); S.ft.build_mipmaps()
    S.camera(); S.sprite(S.ft,0,0,w=1920,screen=True)
    d=ramp(t,14.6,18.8)
    S.post.update(bloom=.12,vig=.30+.1*d,paper=.38-.2*d,grain=.02,sat=1.0,contrast=1.03,sharpen=.10,vcol=(.34,.36,.40))
