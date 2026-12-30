"""s18 / s19: the stretch of the vine between the painter and the last hole. The red thread of the seam lies there from the beginning; under his brush it becomes a living branch, and this branch grows along the thread, under the snail, to the last hole. The camera follows the tip.
 Times are the clock of the margin (scenes/s19/margin.py; timing.margin_). vines(S,V,k,tip): the border as V1.vines(), but this one stretch only as far as x = tip; tip None = all of it (the finished page, also for scene 19)."""
import math
import numpy as np
from kit import *
from kit.motion import clamp
from kit.page import _ribbons,_P,resample,A as PA
import layout as LY
V1=SW=None
NONE=-1e6; SPOT=(-436.,1012.); DOWNB=1.75; UPB=2.875          # nothing has grown yet; where his brush touches the thread; when; when he lifts it
X0,X1=-452.,462.; END_=418.          # the stretch; where the branch stops: before the head of the snail, where the thread of the seam goes over into the vine
def tip(m):
    """how far the new branch has come"""
    return keys(step(m+1e-4),[(DOWNB,X0),(DOWNB+.125,X0+26.),(3.625,END_,lambda u:u*u*(3-2*u)*.55+u*.45)]) if m<3.625 else END_
def vines(S,V,k,x=None):
    K_=V1.PC_pagekit(S); old=K_['atlas']; K_['atlas']=S.tex('assets/cut/s18/atlas18.png'); g=k*V.G; rib,ig=V.rib,V.ig; near=lambda q:(q[:,0]>X0)&(q[:,0]<X1)&(q[:,1]>990)&(q[:,1]<1080)
    if x is not None:
        L=[]
        for r in rib:
            p=r['p']; m=near(p) if r['l']==1 and r['g'][-1]<1100 else np.zeros(len(p),bool)
            if not m.any(): L.append(r); continue
            for keep in(~m,m&(p[:,0]<x)):          # what is not of this stretch grows as ever; this stretch as far as x
                if keep.sum()<2: continue
                w=r['w'][keep]*(np.clip((x-p[keep,0])/90.,.30,1) if keep is not None and m[keep].any() else 1.); L.append(dict(r,p=p[keep],g=np.zeros(int(keep.sum())) if m[keep].any() else r['g'][keep],w=w))
        V.rib=L; ip=np.array(V.ip,float); m=(ip[:,0]>X0)&(ip[:,0]<X1)&(ip[:,1]>990)&(np.array(ig)<1100); V.ig=np.where(m,g-(x-ip[:,0]),ig)
    try:
        with S.group(keep=True) as gr: V.draw(k,red=0.,glint=.40,shadow=.10,sat=.86)
    finally: V.rib,V.ig=rib,ig; K_['atlas']=old
    S.layer(gr,opacity=.87)          # as one sheet, so that no stem shows through a leaf
    red=900.
    if g/V.G>.955:                                                       # the ring closes: the green end tapers and slips under the loop of the red thread
        e=np.array(V.stem[-1]); u=clamp((k-.955)/.04); q=resample([e+(26,1.5),e,e+(-14,-2),(484,1025),(468,1014)],1.6)[:max(3,int(40*u))]; _ribbons(S,PA+'stem_green.png',[(q,np.linspace(8.7,5.,len(q))*1.45,.3)],1.,opacity=.92)
    n=min(len(V.stem),int(min(g,red)/6)+1)
    if n>2:
        P=V.stem[:n]; u=np.arange(n)*6./red; w=9.3*np.clip((1.-u)/.45,0,1)**.7*1.12*np.clip((g-np.arange(n)*6.)/40.,.3,1)*np.clip(.42+np.arange(n)*6./150.,0,1)
        if x is not None: thin=np.clip((x-P[:,0])/110.,0,1); w=np.minimum(w,3.1)*(1-thin)+w*thin          # before the tip only the thread
        _ribbons(S,_P(S)['soft'],[(P,w*1.9,0.)],1.,0,.30,(.16,.05,.05),off=(2.2,4.5)); _ribbons(S,PA+'silk.png',[(P,w*1.45,0.)],1.)
    if x is None or x>X0+1: shoot(S,END_ if x is None else x)
def shoot(S,x):
    """the growing end: a young green shoot that winds along the thread and rolls up at its tip like a fern; it unrolls as it goes. When it has arrived it is a small curl over the branch, and stays: scene 19 has it, too"""
    y=lambda v:float(LY.by(v)); n=46; a=np.linspace(0,1,n); L=min(150.,x-X0+14.); xs=x-L*(1-a); w=np.stack([xs,[y(v)+4-9.*math.sin((x-v)*.052)*min(1.,(x-v)/40.) for v in xs]],1)
    R=26.; th=np.linspace(math.pi/2,math.pi/2-2*math.pi*1.45,54); r=R*(1-np.linspace(0,1,54)*.80); sd=1.-2.*float(np.clip((x+70.)/110.,0,1)); sd=math.copysign(max(abs(sd),.25),sd); c=np.array([x,w[-1,1]+R*sd]); sp=np.stack([c[0]+r*np.cos(th),c[1]-sd*r*np.sin(th)],1)          # it hangs below the branch as long as the snail sits above it, so that one sees it all the way; before her head it swings up
    q=np.vstack([w[:-1],sp]); wd=np.concatenate([np.linspace(1.5,6.4,n-1),np.linspace(6.4,3.4,54)]); _ribbons(S,_P(S)['soft'],[(q,wd*2.,0.)],1.,0,.30,(.10,.10,.04),off=(2.5,4.5)); _ribbons(S,PA+'stem_green.png',[(q,wd*1.5,.4)],1.,tint=(1.12,1.16,.92))
