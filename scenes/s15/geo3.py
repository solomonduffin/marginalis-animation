"""s15, version 3: the pictures Blender makes, by number. numpy only; shared by world3.py (Blender) and scene.py. geo.py (version 2) stays as it is: the paper, the pop-ups and the last camera come from there.
  2400          N1, the valley from the right; 2406 and 2430 to 2440: P, the page, and the valley that runs out from his arc (states of geo.py)
  2500 + k      B, seen from the front: k 0 flat, 1 to 7 the blanket goes over, 8 patted flat, 9 on: it folds on, away from him
  2600 + f      F, 24 a second: the valley folds behind the people
  2700 + f      R, 24 a second: the land gathers, the ball, the dark; the last one is the last picture of version 2"""
import math,numpy as np
import geo
from geo import *
# ---------------------------------------------------------------- B: he kneels on the bare page, behind the edge of the land, and looks at us
YE=float(Y0[0,0]); WB=1.2                      # the edge of the land; how much of it he turns over
MANB=np.array([1.85,YE-.5,0.]); MANB2=np.array([1.85,YE+1.25,.05]); FHB=4.6      # where he kneels; where he kneels when he pats it
HOLEB=(1.85,YE+1.5*WB+.02)                     # the middle of the hole
def camB3(k=0): p=np.array([1.75,YE-.5+10.9,4.0]); return p,p+np.array([-.004,-math.cos(math.radians(16.0)),-math.sin(math.radians(16.0))])*40,2400/1920*36
SW=.58                                        # the width of one pleat when it folds on by itself
BI=np.concatenate([np.arange(0,2.6,.05),np.arange(2.6,8.,.15)]); BX=HOLEB[0]+np.arange(-90,91)*SW/6         # a finer mesh of the near part of the sheet; its columns lie on the creases
def _fine():
    P=np.zeros((len(BI),len(BX),3)); W_=np.zeros((len(BI),len(BX),2)); U=UV.reshape(NI,NJ,2)
    for a_,i in enumerate(BI):
        k=min(int(i),NI-2); f=i-k; R=FV[0][k]*(1-f)+FV[0][k+1]*f; Q=U[k]*(1-f)+U[k+1]*f; P[a_,:,0]=BX; P[a_,:,1]=np.interp(BX,R[:,0],R[:,1]); W_[a_]=np.stack([np.interp(BX,R[:,0],Q[:,c]) for c in (0,1)],-1)
    return P,W_
BP,BUV=_fine(); BJ=BX
BT=[]
for a in range(len(BI)-1):
    for b in range(len(BJ)-1): q=a*len(BJ)+b; BT+=[(q,q+1,q+len(BJ)+1),(q,q+len(BJ)+1,q+len(BJ))]
BT=np.array(BT)
ROLL={0:(0.,.3),1:(.45,.34),2:(.95,.30),3:(1.45,.26),4:(1.95,.24),5:(2.5,.2),6:(2.95,.13),7:(3.10,.07),8:(math.pi,.022)}      # how far it has turned (radians), how round the bend is
PULL=(0.,.05,.14,.28,.5,.8,1.2,1.7); A9=.92                                        # the width of one pleat when it folds on by itself
def sheetB(k):
    """the land in state k: rolled over once (a page being turned); from 9 on it goes on by itself in pleats and draws its edge away from him"""
    P=BP.copy(); s=P[...,1]-YE; r0=k if k<8 else 8; th,r=ROLL[r0]; lag=np.clip(np.abs(P[...,0]-HOLEB[0])-.7,0,3.4)**1.25*.17*(1 if 0<r0<7 else .35 if r0==7 else 0); th=np.maximum(th-lag,.0) if r0 else 0.*lag      # the middle, where his hands are, goes first; the sides come after, like cloth
    u=s-WB; t=np.where(u<0,-u,0.); L_=r*th
    yb=np.where(t<L_,r*np.sin(np.minimum(t/r,th)),r*np.sin(th)+(t-L_)*np.cos(th)); zb=np.where(t<L_,r*(1-np.cos(np.minimum(t/r,th))),r*(1-np.cos(th))+(t-L_)*np.sin(th))
    ov=t>0; P[...,1]=np.where(ov,YE+WB-yb,P[...,1]); P[...,2]=np.where(ov,zb,P[...,2])
    if k>=9:      # it folds on by itself: pleats spring up where he has patted it and run out to both sides; the hem draws away from him
        h=min(k-9,len(PULL)-1); m=np.linspace(-12,12,4801); d=m[1]-m[0]; fl=np.abs(np.floor(m/SW)+.5)*SW; a=A9*np.clip((.95+1.25*h-fl)/.7,0,1)*(1.12 if h==1 else 1.); sg=np.where(np.floor(m/SW).astype(int)%2==0,1.,-1.); x=np.cumsum(np.cos(a)*d); x-=np.interp(0,m,x); z=np.cumsum(np.sin(a)*sg*d); z-=np.minimum.accumulate(z)*0+z.min(); q=P[...,0]-HOLEB[0]
        P[...,0]=HOLEB[0]+np.interp(q,m,x); P[...,2]+=np.interp(q,m,z); P[...,1]+=PULL[h]
    return P
def edgeB(k,x):
    """a point of the edge he holds, at x"""
    V=sheetB(k)[0]; return np.array([np.interp(x,V[:,0],V[:,c]) for c in range(3)])
# ---------------------------------------------------------------- F: the people fold too
NF=54
def clockF(f): return 8.45+3.1*(f/NF)**1.1
def camF3(f): u=f/NF; p=np.array([.4-.5*u,-30.2+1.5*u,5.0]); return p,p+np.array([math.sin(math.radians(-3.)),math.cos(math.radians(-3.)),-math.tan(math.radians(7.5))])*40,LENS*1.05
# ---------------------------------------------------------------- R: he is left behind
T_R=15.375; FR=round((18-T_R)*24)
def clockR(f):
    t=T_R+f/24.; o0=told_old(17.9583); return float(spline(t,[(T_R,12.5),(T_R+.4,15.),(T_R+.75,16.55),(17.0,17.25),(17.3,17.9),(17.65,19.1),(17.9583,o0)]))
def told_old(T):
    x=(T-geo._t1)/geo._S; b=x-math.sin(2*math.pi*x)/(2*math.pi); return geo._c1+(T-geo._t1)+(geo._E-geo._S)*b
def bodyR(f):
    """it lies on the page while he reaches; when she is gone it goes up into the dark, to the place of the last picture"""
    t=clockR(f); M=body(t); lo=float(ap(M,fold(t))[...,2].min()); e=float(ss(T_R+f/24.,17.,17.8)); N=M.copy(); N[2,3]-=lo*(1-e); return N
PR=np.array([-12.2,-32.0,1.55]); MANR=np.array([PR[0]+6.1*math.sin(math.radians(53.)),PR[1]+6.1*math.cos(math.radians(53.)),0.])
def camR(f):
    t=T_R+f/24.; e=float(ss(t,16.95,17.8)); p1,g1,_=cam(20.); d1=unit(g1-p1); p0=PR; d0=np.array([math.sin(math.radians(31.5)),math.cos(math.radians(31.5)),.03]); p=p0*(1-e)+p1*e; p[2]=max(p[2],1.2); c=bodyR(f)@np.append(BC,1); d=unit(d0)*(1-e)+unit(c[:3]-p)*e; return p,p+unit(d)*40,LENS
def state(n):
    """number -> dict(kind, V the paper, M its place, cam, t the clock of the paper, tp the clock of what stands on it)"""
    if n<2500: T=n/24.; return dict(kind='N',V=paper(T),M=np.eye(4),cam=camF(T),t=9.2,tp=T,k=kN(T))
    if n<2600: return dict(kind='B',k=n-2500,V=FV[0],M=np.eye(4),cam=camB3(n-2500),t=9.2,tp=100.,)
    if n<2700: f=n-2600; t=clockF(f); return dict(kind='F',V=fold(t),M=body(t),cam=camF3(f),t=t,tp=t,k=-1)
    f=n-2700; t=clockR(f); return dict(kind='R',V=fold(t),M=bodyR(f),cam=camR(f),t=t,tp=t,k=-1)
def need():
    """every picture the film shows, the telling ones first"""
    A=[2406,2430,2400,2504,2508,2511,2620,2650,2712,2735,2745,2700+FR-1]+list(range(2431,2441))+list(range(2500,2517))+list(range(2700,2700+FR))+list(range(2600,2600+NF)); return list(dict.fromkeys(A))
