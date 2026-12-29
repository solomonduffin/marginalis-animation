"""s15, version 3: the pictures Blender makes, by number. numpy only; shared by world3.py (Blender) and scene.py. geo.py (version 2) stays as it is: the paper, the pop-ups and the last camera come from there.
  2400          N1, the valley from the right; 2406 and 2430 to 2440: P, the page, and the valley that runs out from his arc (states of geo.py)
  3000 + f      B, 24 a second from T2, over the near edge of the land; picB(f) says which picture to take. States: landB, ROLL, KP
  2600 + f      F, 24 a second: the valley folds behind the people
  2700 + f      R, 24 a second: the land gathers, the ball, the dark; the last one is the last picture of version 2"""
import math,numpy as np
import geo
from geo import *
# ---------------------------------------------------------------- B: he kneels on his land beside the hole; we look at him over its near edge, the valley behind him
YE=float(Y0[0,0]); WB=1.2                      # the near edge of the land; how much of it he turns over
HOLEB=(1.85,YE+1.5*WB+.02)                     # the middle of the hole
MANB=np.array([HOLEB[0]+2.05,YE+.95,0.]); FHB=4.35       # where he kneels; how high he would stand
MARP=np.array([2.7,-17.0,0.])                  # where the Marotte stands, from the first picture to the folding
T2,TF=7.625,13.                               # the shot B
CAMB=[(7.8,(.75,-8.0,3.7,12.4)),(8.75,(.55,-5.5,2.75,13.6)),(12.3,(.55,-5.5,2.75,13.6)),(13.0,(.9,-7.6,3.2,11.6))]      # from the middle of the hole, from the edge, height, how far down it looks: nearer, still while he works and starts, back when the land leaves him
def camB3(t):
    q=CAMB[0][1] if t<=CAMB[0][0] else CAMB[-1][1]
    for (a,u),(b,v) in zip(CAMB,CAMB[1:]):
        if a<=t<b: e=float(ss(t,a,b)); q=tuple(np.array(u)*(1-e)+np.array(v)*e)
    p=np.array([HOLEB[0]+q[0],YE+q[1],q[2]]); d=math.radians(q[3]); return p,p+np.array([-.004,math.cos(d),-math.sin(d)])*40,1950/1920*36
SW=.58                                        # the width of one pleat when it folds on by itself
_x0,_x1=float(X0[:,0].max())+.02,float(X0[:,-1].min())-.02
_bx=HOLEB[0]+np.unique(np.concatenate([np.arange(-90,91)*SW/6,np.arange(-66,67)*SW/12]).round(6))
BI=np.concatenate([np.arange(0,1.5,.025),np.arange(1.5,2.6,.05),np.arange(2.6,8.,.15),np.linspace(8.,NI-1.0,16)]); BX=np.concatenate([np.linspace(_x0,_bx[0]-.4,14),_bx,np.linspace(_bx[-1]+.4,_x1,10)])         # the whole sheet, fine where he works; its columns lie on the creases
def _fine():
    P=np.zeros((len(BI),len(BX),3)); W_=np.zeros((len(BI),len(BX),2)); U=UV.reshape(NI,NJ,2)
    for a_,i in enumerate(BI):
        k=min(int(i),NI-2); f=i-k; R=FV[0][k]*(1-f)+FV[0][k+1]*f; Q=U[k]*(1-f)+U[k+1]*f; P[a_,:,0]=BX; P[a_,:,1]=np.interp(BX,R[:,0],R[:,1]); W_[a_]=np.stack([np.interp(BX,R[:,0],Q[:,c]) for c in (0,1)],-1)
    return P,W_
BP,BUV=_fine(); BJ=BX
BGL=np.stack([(BP[...,0]-HOLEB[0]+1.6)/3.2,(BP[...,1]-YE)/WB],-1)      # where a point of the turned strip lies in the picture of the light (glow15.py)
BT=[]
for a in range(len(BI)-1):
    for b in range(len(BJ)-1): q=a*len(BJ)+b; BT+=[(q,q+1,q+len(BJ)+1),(q,q+len(BJ)+1,q+len(BJ))] if BX[b]<HOLEB[0]+.15 else [(q,q+1,q+len(BJ)),(q+1,q+len(BJ)+1,q+len(BJ))]      # the diagonals run along the oblique creases
BT=np.array(BT)
BCK=(5.,2.8)      # the picture of the turned side (bake15.py back): from -5 to 5 round the middle of the hole, 2.8 from the edge
#      angle it has turned (radians), roundness of the bend, how deep the folds of the skin are, how much it hangs beside his hands
ROLL=[(0.,.3,0.,0.),(.22,.34,.04,.45),(.50,.32,.08,.42),(.85,.30,.125,.36),(1.20,.27,.155,.30),(1.50,.25,.17,.25),(1.90,.23,.16,.20),(2.35,.19,.14,.14),(2.78,.14,.11,.07),(3.00,.105,.085,0.),
      (3.10,.05,.050,0.),(3.05,.08,.065,0.),(3.12,.035,.036,0.),(3.12,.04,.038,0.)]      # 9 it lies on the hole, puffed up; 10 first pat (it gives way), 11 it comes up a little, 12 second pat, 13 it lies
LIE,PAT1,PAT2,KP=9,10,12,14                   # from KP on it folds by itself
FLW=(1.45,2.95); GRIPX=(.20,1.20)             # half the width of what he turns over, and where the turning has died out; where his two hands hold it (from the middle of the hole)
PATX=(.35,.62)                                # where he pats: from the middle of the hole; from the bend
BACK=[-.10,-.04,.06,.18,.29,.40,.56,.74,.94,1.10,1.18,1.18,1.18,1.18]      # how far he has drawn back on his knees while he pulls
GLOW=[0.,0.,.25,.6,.9,1.,1.,1.,1.,1.,.40,.34,0.,0.]; LEAK=(.75,.7,.6,.45,.25,0.,0.,0.,0.)      # the light of the hole in the skin over it; when it folds by itself
A9=.90
def wide_(dx): q=np.clip((FLW[1]-np.abs(dx-.15))/(FLW[1]-FLW[0]),0,1); return q*q*(3-2*q)*.75+q*.25      # a soft shoulder: no corner in the edge
wide=lambda:wide_(BX-HOLEB[0])
PULL=(0.,0.,0.,0.,.5,1.3,2.2,3.0,3.6)         # how far the near edge has run away from him
CREASE=(-.55,-1.55,-.16,.42); CREAM=[0.,.05,.13,.22,.29,.33,.31,.25,.19,.15,.10,.11,.05,.05]      # the one fold of the lifted page: it starts in one point of the bend (x from the middle of the hole) and opens towards the edge; left foot, ridge, right foot (x over height). How far the ridge stands out in every state
def crease(dx,t):
    """one wide, unequal, angular fold, like a stiff page that is lifted at one side: a broad side to the left, a steep one to the right; flat under his hands. 0.."""
    a,l,m,r=CREASE; f=lambda x:np.clip(np.minimum((x-l)/(m-l),(r-x)/(r-m)),0,None); return t*sum(f((dx+o-a)/(t+.12)) for o in np.linspace(-.05,.05,7))/7      # the creases are as wide as two columns of the net: no teeth
def sheetB(k):
    """the land in state k: its near edge turned over once, like the hem of a blanket; from KP on it goes on by itself in pleats that spring up where he patted it and run out to both sides and into the valley, and then it runs away from under him"""
    P=BP.copy(); s=P[...,1]-YE; r0=min(k,KP-1); th,r,fo,ha=ROLL[r0]; dx=P[...,0]-HOLEB[0]; w=wide_(dx); hang=0.
    if ha:      # it hangs from his two hands: a little between them, more on both sides
        hang=ha*np.maximum(np.clip((-.72-dx)/2.0,0,1),np.clip((dx-GRIPX[1]-.15)/1.5,0,1))      # straight between his hands and to the ridge of the fold, then falling off in a straight line
    th=th*(1-hang); u=s-WB*w; t=np.where(u<0,-u,0.); L_=r*th
    yb=np.where(t<L_,r*np.sin(np.minimum(t/r,th)),r*np.sin(th)+(t-L_)*np.cos(th)); zb=np.where(t<L_,r*(1-np.cos(np.minimum(t/r,th))),r*(1-np.cos(th))+(t-L_)*np.sin(th))
    if fo:
        a=np.minimum(t/r,th); d=CREAM[r0]*crease(dx,t)*np.clip(w*1.6,0,1); yb=yb+np.sin(a)*d; zb=zb-np.cos(a)*d
        if r0 in (PAT1,PAT2): e=np.exp(-(((dx-PATX[0])/.62)**2+((t-PATX[1])/.40)**2)); zb=zb-(zb-.012)*e*.92; zb=zb+.05*np.exp(-((np.hypot((dx-PATX[0])/.62,(t-PATX[1])/.40)-1.7)/.45)**2)*np.clip(t/.2,0,1)
        zb=np.where(t>0,np.maximum(zb,.012),zb)
    ov=(t>0)&(r0>0); P[...,1]=np.where(ov,YE+WB*w-yb,P[...,1]); P[...,2]=np.where(ov,zb,P[...,2])
    if k>=KP:
        h=k-KP; m=np.linspace(-20,20,8001); d=m[1]-m[0]; fl=np.abs(np.floor(m/SW)+.5)*SW; a0=A9*np.clip((.75+1.15*h-fl)/.7,0,1)*(1.12 if h==1 else 1.); sg=np.where(np.floor(m/SW).astype(int)%2==0,-1.,1.); q=P[...,0]-HOLEB[0]
        for i in range(len(P)):
            e=float(np.clip((2.5+.62*h-(BP[i,0,1]-YE))/1.3,0,1)); e=e*e*(3-2*e)
            if e<=0: continue
            a=a0*e; x=np.cumsum(np.cos(a)*d); x-=np.interp(0,m,x); z=np.cumsum(np.sin(a)*sg*d); z-=z.min()*np.clip((1.45+1.15*h-np.abs(m))/.7,0,1); P[i,:,0]=HOLEB[0]+np.interp(q[i],m,x); P[i,:,2]+=np.interp(q[i],m,z)
        D_=PULL[min(h,len(PULL)-1)]; P[...,1]+=D_*np.clip(1-(P[...,1]-YE)/9.,0,1)**1.15
    return P
# the clock of the shot: what the land does, by the poses of the film
LAY=7.875; GRIP=8.625; PAT=(10.5,10.875); RUNB=11.25; T_SHOCK=11.875
STB=[(0.,0)]+[(8.875+.125*i,1+i) for i in range(5)]+[(9.625+.125*i,6+i) for i in range(4)]+[(PAT[0],10),(PAT[0]+.25,11),(PAT[1],12),(PAT[1]+.25,13),(RUNB,KP)]+[(T_SHOCK+.125*(1+i),KP+1+i) for i in range(8)]
def landB(p): return [k for a,k in STB if p>=a-1e-6][-1]
NB=round((TF-T2)*24)
def picB(f):
    """the number of the picture for frame f of the shot: a still camera over a still land needs one picture only"""
    key=lambda f:(landB(math.floor((T2+f/24.)*8+1e-6)/8.),tuple(np.round(camB3(T2+f/24.)[0],4))); f=min(max(int(f),0),NB-1); a=key(f)
    while f>0 and key(f-1)==a: f-=1
    return 3000+f
# ---------------------------------------------------------------- F: the people fold too
NF=48
def clockF(f): return 9.55+2.05*(f/NF)
def foldF(f):
    """the far corners of the sheet stay down while nothing hides them"""
    t=clockF(f); V=fold(t).copy(); q=np.clip((np.arange(NI)-11.)/5.,0,1)*(1-float(ss(t,9.3,11.2))); V[...,2]*=(1-q)[:,None]; return V
def camF3(f): u=f/NF; p=np.array([-.6-.4*u,-28.3+.5*u,4.3]); return p,p+np.array([math.sin(math.radians(12.)),math.cos(math.radians(12.)),-math.tan(math.radians(7.5))])*40,LENS*1.06
# ---------------------------------------------------------------- R: he is left behind
T_R=15.0; FR=round((18-T_R)*24)
def clockR(f):
    t=T_R+f/24.; o0=told_old(17.9583); return float(spline(t,[(T_R,12.4),(T_R+.45,13.9),(T_R+.95,15.35),(T_R+1.45,16.6),(17.05,17.25),(17.35,17.9),(17.67,19.1),(17.9583,o0)]))
def told_old(T):
    x=(T-geo._t1)/geo._S; b=x-math.sin(2*math.pi*x)/(2*math.pi); return geo._c1+(T-geo._t1)+(geo._E-geo._S)*b
def bodyR(f):
    """it lies on the page while he reaches; when she is gone it goes up into the dark, to the place of the last picture"""
    t=clockR(f); M=body(t); lo=float(ap(M,fold(t))[...,2].min()); T=T_R+f/24.; e=float(ss(T,17.05,17.82)); N=M.copy(); N[2,3]-=lo*(1-e); N[:3,3]+=AWAY_*(1-.5*(1-min((T-T_R)/1.7,1.))**2)*(1-e); return N
AWAY_=np.array([-1.5,14.0,0.])                   # it rolls away from him
PR=np.array([-12.2,-32.0,2.3]); MANR=np.array([PR[0]+6.9*math.sin(math.radians(52.)),PR[1]+6.9*math.cos(math.radians(52.)),0.])
def carry(q):
    """R: what brings the things that stand on the land (geo.place puts them on body(t)) to where the land is now"""
    return q['M']@np.linalg.inv(body(q['t'])) if q['kind']=='R' else np.eye(4)
def camR(f):
    t=T_R+f/24.; e=float(ss(t,17.0,17.82)); p1,g1,_=cam(20.); d1=unit(g1-p1); p0=PR; d0=np.array([math.sin(math.radians(31.5)),math.cos(math.radians(31.5)),-.035]); p=p0*(1-e)+p1*e; p[2]=max(p[2],1.2); c=bodyR(f)@np.append(BC,1); d=unit(d0)*(1-e)+unit(c[:3]-p)*e; return p,p+unit(d)*40,LENS
def state(n):
    """number -> dict(kind, V the paper, M its place, cam, t the clock of the paper, tp the clock of what stands on it)"""
    if n<2500: T=n/24.; return dict(kind='N',V=paper(T),M=np.eye(4),cam=camF(T),t=9.2,tp=T,k=kN(T))
    if n>=3000: t=T2+(n-3000)/24.; return dict(kind='B',k=landB(math.floor(t*8+1e-6)/8.),V=FV[0],M=np.eye(4),cam=camB3(t),t=9.2,tp=100.,)
    if n<2700: f=n-2600; t=clockF(f); return dict(kind='F',V=foldF(f),M=body(t),cam=camF3(f),t=t,tp=t,k=-1)
    f=n-2700; t=clockR(f); return dict(kind='R',V=fold(t),M=bodyR(f),cam=camR(f),t=t,tp=t,k=-1)
def need():
    """every picture the film shows, the telling ones first"""
    b=lambda t:picB(round((t-T2)*24)); A=[2400,2406,b(9.5),b(10.0),b(10.55),b(12.4),b(12.95),b(8.),2604,2630,2647,2700,2712,2730,2700+FR-1]+list(range(2430,2441))+[picB(f) for f in range(NB)]+list(range(2700,2700+FR))+list(range(2600,2600+NF)); return list(dict.fromkeys(A))
