"""The fall (22.625 to 24.7): one action. The camera hangs on him, he drops down the breast of the Form, between its hands, turning over himself; the night grows
round him, he gets smaller and smaller, and in the end he is one of the stars. The Marotte falls after him and is the star above him.
Place, size and camera run smoothly (we fall with him); his poses change 8 times a second like everything made of paper."""
import math
import fool12 as F12
import numpy as np
from kit import *
T0,T1,TE=22.625,24.68,25.05      # the cut; they are stars; the camera is at rest
H0=430.                          # his height at the cut, in pixels
U0=math.log(2.42)/math.log(19.6) # how near the Form is at the cut (19.6: at the end)
A0,A1=(-8.,131.),(-11.,198.)       # where he is on the Form (stage units): under the garland; the open night above and between the hands
def _near(t):
    v=clamp((t-T0)/(TE-T0),0,1); w=.5*(v**3-2*v*v+v)+3*v*v-2*v**3; return U0+(1-U0)*w
def near(t,old):
    """how far we have come; from 24.7 on it is what it always was, so the last picture stays the first of s13"""
    return lerp(_near(t),old,smooth(prog(t,24.2,24.7)))
M_=lambda t:19.6**near(t,smoother(prog(t,22.1,25.05)))
# speed of the breast that rises past him (it only shares out the way from A0 to A1), and of the stars, in pixels a second
_t=np.linspace(T0,T1+.02,400); _v=np.array([1-smooth(prog(t,22.95,24.5)) for t in _t]); _m=np.array([M_(t) for t in _t]); _d=_t[1]-_t[0]; _w=np.array([470*(1-smooth(prog(t,23.3,T1))) for t in _t])
_y=np.concatenate([[0],np.cumsum((_v/_m)[1:]+(_v/_m)[:-1])*_d/2]); _s=np.concatenate([[0],np.cumsum(_w[1:]+_w[:-1])*_d/2])
def where(t): f=float(np.interp(t,_t,_y))/_y[-1]; return lerp(A0[0],A1[0],f),lerp(A0[1],A1[1],f)
def star_off(t): return float(_s[-1]-np.interp(t,_t,_s))
def size(t): v=clamp((t-T0)/(T1-T0),0,1); return H0*math.exp(-3.7*v**2.4)
S1,S2=(-5.5,-4.7),(-40.1,-137.)  # the two stars of the next scene that they become
def screen(t):
    """his middle on the screen: one arc from the upper left, then in the middle"""
    a=clamp((t-T0)/1.25,0,1); return lerp(-130,S1[0],1-(1-a)**2),lerp(-150,S1[1],a**1.4*(2.4-1.4*a))
def cam(t): x,y=where(t); sx,sy=screen(t); M=M_(t); return x-sx/M,y-sy/M
ORDER=(dict(torso=6,head=10,legL=40,shinL=-60,legR=-52,shinR=78),dict(torso=4,head=8,legL=54,shinL=-76,legR=-38,shinR=60),dict(torso=6,head=10,legL=52,shinL=-74,legR=-44,shinR=70)) # a ball round the Compass; one pose after another, held
def turning(P,x,y,h,mid,**k):
    """draw puppet P so that the point mid=(part,px,py) lies at (x,y)"""
    kk={a:b for a,b in k.items() if a in('pose','flip','jitter','seed','t')}; M=P.solve(0,0,h,**kk); a,b=P.point(M,*mid); return P.draw(x-a,y-b,h,**k)
def draw(S,t):
    p=step(t); n=round((p-T0)*8)
    for c,a in ((S1,T1-.10),): # where each of them went out, that star gives one short gleam; at 24.93 it is as before
        k=math.sin(math.pi*clamp((t-a)/.25,0,1)); d=S.st
        if k>.01: i=int(np.argmin(((d['xy']-np.array(c))**2).sum(1))); S.points([tuple(d['xy'][i])],float(d['sz'][i])*1.9*(1+.4*k),(2.0,1.6,.9,k),rot=float(d['ro'][i]),img=S.star)
    if t>=T1+.06: return
    f=1-smooth(prog(t,T1-.10,T1+.05)); sh=1-smooth(prog(t,23.2,24.0))
    fx=dict(shadow=.42*sh,shadow_off=(10,20),shadow_blur=12,rim=.4*sh,opacity=f,jitter=.5*sh)
    # both arms round the Compass, the same drawing as in the first seconds of s13; he turns over slowly, once
    h=size(t); x,y=screen(t); k=prog(p,T0,T1); q=dict(ORDER[min(len(ORDER)-1,int((p-T0)/.75))]); rot=lerp(52,196,k); F=S.hug; q['HT']=170+8*math.sin(p*9); q['mir']=1
    kk=dict(pose=F12.rig(F,q),rot=rot,seed=13,jitter=.5*sh,t=t); M=F.solve(0,0,h,**kk); a,b=F.point(M,'torso',312,420)
    F12.draw(S,F,x-a,y-b,h,q,'shock',t,swap=dict(eyes='tiny',brows='sad',mouth='o'),robe=False,rot=rot,seed=13,lum=(1.12,1.10,1.06),**fx)
