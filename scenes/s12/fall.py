"""The fall: ONE action with ONE puppet, no cut. The floor gives way under both his feet, he drops with it over the broken edge, the camera goes after him, the tower shoots up out of the picture;
he falls into the starry breast of the Form, between its hands, turning over himself once, the Compass at his breast, his other hand stretched up to the hole; the night grows round him, he gets smaller and smaller, and in the end he is one of the stars.
Place, size and camera run smoothly (we fall with him); his poses change 8 times a second like everything made of paper. t is the clock of the film; T (to) is the clock of the Form (fclock in scene.py)."""
import math
import fool12 as F12
import numpy as np
from kit import *
SPLIT,CRACK,TIPS,I0,END=26.0,26.75,26.875,27.375,31.0      # the floor cracks | gives way under him | he drops | the camera goes after him
T0,T1,TE=22.625,24.68,25.05      # Form clock: the camera goes; he is a star; the camera is at rest
FEET=(50.,33.)                   # where he stands (stage units about the tower)
H0=170*3.7                       # his height at the edge (FH and the camera of that shot), in pixels
U0=math.log(2.42)/math.log(19.6) # how near the Form is at the start (19.6: at the end)
A0,A1=(38.,108.),(-11.,198.)     # where he is on the Form (stage units): under the garland; the open night above and between the hands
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
def size(T): v=clamp((T-T0)/(T1-T0),0,1); return H0*math.exp(-3.9*v**4.2)
S1=(-5.5,-4.7)                   # the star of the next scene that he becomes
G,V0,VX=900.,150.,250.           # half the pull, first speed down, speed to the side: pixels and seconds
MID0=((FEET[0]-37.2)*3.7-20,(FEET[1]-20+37.2)*3.7-436+18)      # the middle of his breast when he begins to drop
def _drop(u): return MID0[0]+VX*u,MID0[1]+V0*u+G*u*u
UF=I0-TIPS; P0=_drop(UF); VY=V0+2*G*UF; DUR_=1.3               # there the camera begins to follow
def screen(t):
    """the middle of his breast on the screen: he drops, and the camera catches up with him"""
    if t<=I0: return _drop(max(0.,t-TIPS))
    s=clamp((t-I0)/DUR_,0,1); a=2*s**3-3*s*s+1; b=(s**3-2*s*s+s)*DUR_; c=1-a; return a*P0[0]+b*VX+c*S1[0],a*P0[1]+b*VY+c*S1[1]
def tower(t):
    """how far the tower has moved on the screen: up, and out to the left"""
    u=max(0.,t-I0); x,y=screen(t); return x-P0[0]-VX*u-620*u*u,y-P0[1]-VY*u-G*u*u
def cam(T,t): x,y=where(T); sx,sy=screen(t); M=M_(T); return x-sx/M,y-sy/M
def turn(t):
    """how far he has turned over: feet first, leaning back, his face to the hole; then he tumbles on over his back, slowly"""
    u=max(0.,t-TIPS); v=min(u,1.6); return -(7+16*v+19*v*v+76*(u-v))
def hole(t):
    """place and size of the hole on the screen: above him; three times as large as at the end"""
    u=smooth(prog(t,TIPS,END-.2)); v=math.sin(math.pi*u); return lerp(520,640,u)-165*v,lerp(-330,-262,u)-50*v,math.exp(lerp(math.log(192),math.log(66),smooth(prog(t,TIPS,END-.8))))      # it keeps clear of the hands
KICK=(dict(legL=-26,shinL=34,legR=16,shinR=4),dict(legL=-8,shinL=44,legR=30,shinR=16),dict(legL=20,shinL=22,legR=-14,shinR=30),dict(legL=6,shinL=8,legR=-30,shinR=42))      # the legs look for the ground; each held three poses
MID=('torso',312,420); FACE=dict(eyes='tiny',brows='sad',mouth='o')
def hug(S,x,y,h,rot,q,t,lum=(1.12,1.10,1.06),to=None,**fx):
    """one arm holds the Compass to his breast; (x,y): the middle of his breast. He looks to the right (flip), like everywhere since he turned round. to: the other arm is stretched out to this place on the screen, the hand open"""
    F=S.hug; q=dict(q,rot=-rot,HT=-q['HT']); sv=lambda:(lambda M:(M,F.point(M,*MID)))(F.solve(0,0,h,pose=F12.rig(F,q),rot=rot,flip=True,jitter=0.)); M,(a,b)=sv()
    if to:
        T_=M['torso']; sx,sy=F.point(M,'torso',56,189); v=np.linalg.inv(T_[:2,:2])@np.array([to[0]-(x-a+sx),to[1]-(y-b+sy)]); v=v/np.hypot(*v); q.update(hL=0.,LX=56+v[0]*610,LY=189+v[1]*610,LS=1,OH=math.degrees(math.atan2(v[1],v[0])))
    F12.draw(S,F,x-a,y-b,h,q,'shock',t,swap=FACE,robe=False,flip=True,rot=rot,seed=13,lum=lum,pose=F12.rig(F,q),open_=bool(to),**fx)
def body(S,t,p,lum,**fx):
    """from the moment the floor gives way he goes with it, at once"""
    k=round((p-CRACK)*8); h=fx.pop('h',H0); x,y=screen(t); r=turn(p) if k>0 else -4
    q=dict(F12.HUG,torso=2 if k<2 else 6,head=(4,8,12)[min(k,2)],**(dict(legL=-14,shinL=10,legR=14,shinR=-4) if k<2 else KICK[(k//3)%4])); q['HT']=lerp(0,-176,smooth(prog(p,TIPS,TIPS+.5)))+9*math.sin(p*9)
    hug(S,x,y,h,r,q,t,lum=lum,jitter=0.,to=hole(p)[:2] if k>=2 else None,**fx)
def draw(S,T,t,p):
    """T: the clock of the Form, t: the clock of the film, p: the same for his poses"""
    a=T1-.20; k=math.sin(math.pi*clamp((T-a)/.38,0,1)); d=S.st      # where he goes out, that star flashes once; in the last frame it is as before
    if k>.01: i=int(np.argmin(((d['xy']-np.array(S1))**2).sum(1))); S.points([tuple(d['xy'][i])],float(d['sz'][i])*1.9*(1+1.6*k),(2.6,2.1,1.2,k),rot=float(d['ro'][i]),img=S.star)
    if T>=T1+.06: return
    f=1-smooth(prog(T,T1-.06,T1+.06)); sh=1-smooth(prog(T,23.2,24.0)); l=smooth(prog(t,I0,I0+.4)); body(S,t,p,tuple(lerp(a_,b_,l) for a_,b_ in zip((1.08,1.05,1.0),(1.12,1.10,1.06))),h=size(T),shadow=.42*sh,shadow_off=(10,20),shadow_blur=12,rim=.4*sh,opacity=f)
