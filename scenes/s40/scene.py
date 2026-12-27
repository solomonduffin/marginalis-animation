"""s40 THE ROSE WINDOW. A window that turns through itself. Everything moves at 24: it comes from outside. Glass and gold: r40.py (Blender, out/frames3d/s40/). White rings: rings.py. One clock: tl.py."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import cv2
from kit import *
import numpy as np, tl
DUR=tl.DUR; D3='out/frames3d/s40/'; NIGHT=(.0040,.0065,.0200)
def setup(S): S._l3=None; S._lr=None
def near(d,f):
    for k in range(400):
        for g in(f-k,f+k):
            if g>=0 and os.path.exists(f'{d}{g:05d}.png'): return g
def lut(w):
    """the colour of the rings by their strength: gold wire first, then white, blue where they are few"""
    x=np.linspace(0,1,256); cold=np.stack([x**1.22,x**1.08,x**.90],1)*(1.,1.,.985); gold=np.stack([x**.85,x**1.15*.86,x**1.9*.60],1); return (255*(cold*w+gold*(1-w))).clip(0,255).astype(np.uint8)
def put(S,slot,d,f,gray,w=1.):
    g=near(d,f)
    if g is None: return None
    last=getattr(S,slot)
    if last and last[0]==g: return last[1]
    a=cv2.imread(f'{d}{g:05d}.png',0 if gray else 1)
    if a.shape[1]<1920: a=cv2.resize(a,(1920,1080),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(a,(0,0),1.6); a=cv2.addWeighted(a,1.55,b,-.55,0)      # draft frames are 1280 wide
    a=lut(w)[a] if gray else cv2.cvtColor(a,cv2.COLOR_BGR2RGB)
    if last: last[1].release(); S._texs.pop(slot,None)
    t=S.tex(np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)])),key=slot); setattr(S,slot,(g,t)); return t
def draw(S,t):
    q=tl.state(t); f=int(round(t*24)); S.camera(0,0,0,1,0); w=q['white']; k=ramp(t,11.2,tl.B1,1,0)
    S.shader('uniform vec3 col; vec4 image(vec2 p){ float r=length(p*vec2(.62,1.)); return vec4(col*(1.35-.85*smoothstep(.0,1.25,r)),1.); }',dict(col=NIGHT))
    if k>0:
        x=put(S,'_l3',D3,f,False)
        if x is not None: S.sprite(x,0,0,w=1920,opacity=k,screen=True)
    if q['lines']>0:
        x=put(S,'_lr',D3+'rings/',f,True,w)
        if x is not None: S.sprite(x,0,0,w=1920,opacity=q['lines'],tint=(1.10,1.10,1.10),blend='add',screen=True)
    S.post.update(bloom=.42,vig=.22,paper=.25,sat=1.04,contrast=1.03)
