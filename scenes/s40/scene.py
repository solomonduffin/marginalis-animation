"""s40 THE ROSE WINDOW. A window that turns through itself. Everything moves at 24: it comes from outside. Glass and gold: r40.py (Blender, out/frames3d/s40/g/ up to 5.0; from 5.0 to 8.0 fall.py, the window falling into itself; then black and the rings alone, g3/). Rings: rings.py (out/frames3d/s40/ringse/). One clock: tl.py (film second -> tl.clock)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import cv2
from kit import *
import numpy as np, tl, fall
DUR=tl.FILM; D3='out/frames3d/s40/g/'; D4='out/frames3d/s40/g3/'; NIGHT=(.0040,.0065,.0200)
def setup(S): S._l3=None; S._lr=None; fall.load(S)
def near(d,f):
    for k in range(400):
        for g in(f-k,f+k):
            if g>=0 and os.path.exists(f'{d}{g:05d}.png'): return g
def put(S,slot,d,f):
    g=near(d,f)
    if g is None: return None
    last=getattr(S,slot)
    if last and last[0]==g: return last[1]
    a=cv2.imread(f'{d}{g:05d}.png')
    if a.shape[1]<1920: a=cv2.resize(a,(1920,1080),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(a,(0,0),1.6); a=cv2.addWeighted(a,1.42,b,-.42,0)      # draft frames are 1280 wide
    a=cv2.cvtColor(a,cv2.COLOR_BGR2RGB)
    if last: last[1].release(); S._texs.pop(slot,None)
    t=S.tex(np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)])),key=slot); setattr(S,slot,(g,t)); return t
def draw(S,t):
    c=tl.clock(t); q=tl.state(c); f=int(round(t*24)); S.camera(0,0,0,1,0); k=ramp(c,11.15,tl.B1-.05,1,0)
    S.shader('uniform vec3 col; vec4 image(vec2 p){ float r=length(p*vec2(.62,1.)); return vec4(col*(1.35-.85*smoothstep(.0,1.25,r)),1.); }',dict(col=NIGHT))
    if fall.T0-1e-4<=t<fall.T1-1e-4: fall.draw(S,t)
    elif k>0:
        x=put(S,'_l3',D3 if t<fall.T0 else D4,f if t<fall.T0 else max(200,f))
        if x is not None: S.sprite(x,0,0,w=1920,opacity=k,screen=True)
    if q['lines']>0:
        x=put(S,'_lr','out/frames3d/s40/ringse/',f)
        if x is not None: S.sprite(x,0,0,w=1920,opacity=q['lines'],tint=(1.10,1.10,1.10),blend='add',screen=True)
    S.post.update(bloom=.42,vig=.22,paper=.25,sat=1.04,contrast=1.03)
