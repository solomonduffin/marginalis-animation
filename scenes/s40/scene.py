"""s40 THE ROSE WINDOW. A window that turns through itself. Everything moves at 24: it comes from outside. 0 to loop.S0 filmed glass (r40.py, out/frames3d/s40/g/); to loop.TF filmed again (g4/): the room closes behind the window, slowed (clock loop.moment); from loop.T0 the endless loop (loop.py): the hub opens, window, room, window, and it bends into a spiral; from loop.TG the panes go out, the gold stays and draws back into the middle, and out of it grow the rings, alone: rings.py (out/frames3d/s40/ringse/). The rings run on the old clock, late by LATE: tl.py (tl.clock)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import cv2
from kit import *
import numpy as np, tl, loop
LATE=loop.T1-8.0; DUR=tl.FILM+LATE; D3='out/frames3d/s40/g/'; D4='out/frames3d/s40/g3/'; NIGHT=(.0040,.0065,.0200)
def setup(S): S._l3=None; S._lr=None; loop.setup(S)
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
    S.camera(0,0,0,1,0)
    if t<loop.T1-1e-4:
        f=int(round(t*24)); x=put(S,'_l3',D3 if t<loop.S0-1e-4 else loop.G4,f) if t<loop.TF-1e-4 else None
        if t<loop.T0: S.sprite(x,0,0,w=1920,screen=True)
        else: loop.draw(S,t,x)
    else:
        t0=t; t=t-LATE; c=tl.clock(t); q=tl.state(c); f=int(round(t*24)); k=ramp(c,11.15,tl.B1-.05,1,0)
        S.shader('uniform vec3 col; vec4 image(vec2 p){ float r=length(p*vec2(.62,1.)); return vec4(col*(1.35-.85*smoothstep(.0,1.25,r)),1.); }',dict(col=tuple(v*ramp(t0,loop.T1,loop.T1+.9,0,1) for v in NIGHT)))
        if k>0:
            x=put(S,'_l3',D4,max(200,f))
            if x is not None: S.sprite(x,0,0,w=1920,opacity=k,screen=True)
        if q['lines']>0:
            x=put(S,'_lr','out/frames3d/s40/ringse/',f)
            if x is not None: S.sprite(x,0,0,w=1920,opacity=q['lines'],tint=(1.10,1.10,1.10),blend='add',screen=True)
        if t0<loop.TH_+1.3: loop.draw(S,t0,None,blend='add')
    S.post.update(bloom=.42,vig=.22,paper=.25,sat=1.04,contrast=1.03)
