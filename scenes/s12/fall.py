"""The fall: one action, and no cut before it. The camera hangs on him, the tower slides away (scene.py, falling), he drops down the breast of the Form, between its hands, turning over himself once, slowly;
the night grows round him, he gets smaller and smaller, and in the end he is one of the stars.
Place, size and camera run smoothly (we fall with him); his poses change 8 times a second like everything made of paper. t is the clock of the fall (fclock in scene.py)."""
import math
import fool12 as F12
import numpy as np
from kit import *
T0,T1,TE=22.625,24.68,25.05      # the cut; they are stars; the camera is at rest
H0=170*3.7                       # his height when he goes over (FH and the camera of the shot before), in pixels
P0=(480.,40.); R0=68.            # his middle on the screen then, and how far he has tipped
U0=math.log(2.42)/math.log(19.6) # how near the Form is at the cut (19.6: at the end)
A0,A1=(14.,74.),(-11.,198.)       # where he is on the Form (stage units): under the garland; the open night above and between the hands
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
def size(t): v=clamp((t-T0)/(T1-T0),0,1); return H0*math.exp(-3.9*v**3.4)
S1,S2=(-5.5,-4.7),(-40.1,-137.)  # the two stars of the next scene that they become
def screen(t):
    """his middle on the screen: from the edge to the middle"""
    a=clamp((t-T0)/1.25,0,1); u=1-(1-a)**2.6; return lerp(P0[0],S1[0],u),lerp(P0[1],S1[1],u)+60*math.sin(math.pi*u)
def cam(t): x,y=where(t); sx,sy=screen(t); M=M_(t); return x-sx/M,y-sy/M
ORDER=(dict(torso=2,head=4,legL=-34,shinL=30,legR=6,shinR=2),dict(torso=5,head=8,legL=-20,shinL=34,legR=22,shinR=8),dict(torso=3,head=5,legL=-32,shinL=26,legR=10,shinR=14)) # both arms round the Compass, the legs kick once; one pose after another, held
MID=('torso',312,420)
def hug(S,x,y,h,rot,q,t,lum=(1.12,1.10,1.06),mid=False,**fx):
    """both arms round the Compass, the same drawing as in the first seconds of s13. (x,y): his feet, or (mid) the middle of his breast"""
    F=S.hug; pose=F12.rig(F,dict(q,rot=rot))
    if mid: M=F.solve(0,0,h,pose=pose,rot=rot,jitter=0.); a,b=F.point(M,*MID); x,y=x-a,y-b
    F12.draw(S,F,x,y,h,q,'shock',t,swap=dict(eyes='tiny',brows='sad',mouth='o'),robe=False,rot=rot,seed=13,lum=lum,pose=pose,**fx)
def draw(S,t,p,T):
    """t: the clock of the fall, p: the same for his poses, T: the clock of the film"""
    for c,a in ((S1,T1-.10),): # where he went out, that star gives one short gleam; at 24.93 it is as before
        k=math.sin(math.pi*clamp((t-a)/.25,0,1)); d=S.st
        if k>.01: i=int(np.argmin(((d['xy']-np.array(c))**2).sum(1))); S.points([tuple(d['xy'][i])],float(d['sz'][i])*1.9*(1+.4*k),(2.0,1.6,.9,k),rot=float(d['ro'][i]),img=S.star)
    if t>=T1+.06: return
    f=1-smooth(prog(t,T1-.10,T1+.05)); sh=1-smooth(prog(t,23.2,24.0)); k=prog(p,T0,T1); q=dict(F12.HUG,mir=1,**ORDER[min(len(ORDER)-1,int(k*3))]); rot=lerp(R0,196,k); q['HT']=lerp(R0*.8,176,smooth(prog(p,T0,T0+.4)))+8*math.sin(p*9); x,y=screen(t)
    hug(S,x,y,size(t),rot,q,T,mid=True,shadow=.42*sh,shadow_off=(10,20),shadow_blur=12,rim=.4*sh,opacity=f,jitter=.5*sh)
