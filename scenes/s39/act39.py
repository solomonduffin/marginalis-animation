"""One clock for s39: what he and his days do (8 poses a second) and where the lens is (24). Plain numpy; used in Blender (r39.py) and by scene.py.
Joints as in rig/solidfool.py: (in the picture plane, forward, twist)."""
import math,numpy as np
from life39 import *
DUR=13.0; N=312
_v=lambda P,k:(tuple(P[k])+(0,)*3)[:3] if isinstance(P.get(k,0),(tuple,list)) else (P.get(k,0),0,0)
def lerp(a,b,t): return {k:tuple(x+(y-x)*t for x,y in zip(_v(a,k),_v(b,k))) for k in set(a)|set(b)}
def plus(a,b): return {k:tuple(x+y for x,y in zip(_v(a,k),_v(b,k))) for k in set(a)|set(b)}
# ---------------------------------------------------------------- the lens: second | q X Z | looks at q X Z | mm
CAM=[(0.0,-.42,1.20,.86,1.24,.72,.80,66),(.8,-1.55,.90,.84,.35,.30,.66,48),(1.5,-1.95,.72,.82,.22,.14,.60,44),(2.65,-2.05,.72,.86,.22,.15,.60,44),
     (3.65,-1.2,5.2,7.6,-.9,1.7,-1.6,30),(4.15,-1.0,5.4,7.7,-.7,1.7,-1.5,30),
     (5.0,5.2,2.5,1.10,7.4,.8,.55,34),(5.9,5.9,2.4,1.00,7.5,.9,.55,34),(6.3,7.6,2.8,1.10,9.7,1.2,.50,34),(7.1,8.4,2.7,1.00,9.8,1.2,.50,34),
     (7.7,14.3,2.7,.95,16.2,1.3,.35,34),(8.5,15.1,2.55,.80,16.3,1.3,.32,36),(8.95,20.8,2.7,.75,22.4,1.5,.20,38),(9.6,21.4,2.6,.65,22.5,1.5,.18,40),
     (10.25,24.6,.75,.75,26.9,.0,.45,40),(10.8,24.9,.42,.80,26.9,-.05,.50,42),(13.6,25.0,.40,.80,26.9,-.05,.52,44)]          # q along the body, X from the middle of the page, Z up
_t=np.linspace(-1,15,16*96+1); _c=np.array(CAM); _k=np.hanning(75); _k/=_k.sum(); _C=np.stack([np.convolve(np.pad(np.interp(_t,_c[:,0],_c[:,i]),37,'edge'),_k,'valid') for i in range(1,8)],1)
def ease(t,a,b): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def cam(t): r=[float(np.interp(t,_t,_C[:,i])) for i in range(7)]; return r[:3],r[3:6],r[6]
# ---------------------------------------------------------------- he himself
WALK=10          # so many poses he walks: with each the body grows by one slat
def front(n): return WALK-min(n,WALK)          # number of the first slat that is there at pose n
def walk(p,b=0.):
    s=math.sin(math.pi*p); c=math.cos(math.pi*p); A=26*s; up=max(0,c); un=max(0,-c)
    return dict(hips=(1.5*s,0,-5*s),torso=(-1.5*s,5+b,9*s),head=(3*c,-3,-4*s),legL=(-3,A+10*up,0),legR=(3,-A+10*un,0),shinL=(0,-(8+36*up),0),shinR=(0,-(8+36*un),0),armL=(20,-30*s,0),armR=(-20,30*s,0),foreL=(8,28-10*s,0),foreR=(-8,28+10*s,0),crest=(9*c),tasL=(14*c,0,0),tasR=(-14*c,0,0),tasA=(10*s,14*c,0),tasB=(-10*s,14*c,0),tasC=(8*s,-12*s,0),tasD=(8*s,12*s,0))
ST=dict(legL=(-12,10,0),shinL=(5,-17,0),legR=(2,0,0),shinR=(-2,-3,0))
PULL=dict(hips=(0,10,0),torso=(0,26,0),head=(0,-14,0),armL=(26,-34,0),foreL=(10,16,0),armR=(-26,-34,0),foreR=(-10,16,0),legL=(-4,30,0),shinL=(2,-30,0),legR=(4,-22,0),shinR=(-2,-6,0),crest=16,tasL=(-16,0,0),tasR=(16,0,0))          # something holds him
JERK={**PULL,'torso':(0,-10,0),'head':(0,-14,0),'hips':(0,-4,0),'armL':(52,30,0),'foreL':(20,40,0),'armR':(-52,30,0),'foreR':(-20,40,0),'crest':-20,'tasL':(26,0,0),'tasR':(-26,0,0),'legL':(-8,18,0),'legR':(6,-8,0)}
BACK=dict(hips=(3,0,8),torso=(-3,-2,26),head=(3,4,44),armL=(34,8,0),foreL=(16,38,0),armR=(-30,-16,0),foreR=(-14,10,0),crest=-6,tasL=(10,0,0),tasR=(-10,0,0),**ST)
BACK2={**BACK,'torso':(-6,-6,28),'head':(6,-4,46),'armL':(60,22,0),'foreL':(48,44,0),'armR':(-52,-4,0),'foreR':(-34,34,0),'crest':-16,'tasL':(22,0,0),'tasR':(-22,0,0)}
SEE=dict(hips=(3,0,4),torso=(-3,10,6),head=(-4,18,-14),armL=(16,8,0),foreL=(4,28,0),armR=(-18,-6,0),foreR=(-8,18,0),crest=6,tasL=(4,0,0),tasR=(-4,0,0),**ST)          # there is somebody before his feet
LIFT=dict(hips=(3,0,2),torso=(3,3,2),head=(-5,20,-18),armL=(128,22,0),foreL=(22,14,0),handL=(0,0,-80),armR=(-24,2,0),foreR=(-12,24,0),crest=-10,tasL=(16,0,0),tasR=(-10,0,0),**ST)
T_SEE=10.25; T_WAVE=10.625; T_STEP=11.25; NG=5; T_JOY=11.875          # he goes so many poses towards the child with his hand out, and every one of them stays behind him
STILL={**ST,'armL':(14,8,0),'armR':(-14,8,0),'foreL':(4,20,0),'foreR':(-4,20,0),'head':(0,2,0)}
def himself(n):
    """pose number n -> pose, face, hands, q, turn"""
    t=n/8
    if n<WALK: return walk(.225*n*1.1),'calm','relaxed','relaxed',EDGE[front(n)]-.13,0
    if n<WALK+2: return PULL if n==WALK else JERK,'calm','relaxed','relaxed',-.13,0
    if n<20: k=min(1,(n-WALK-1)/3); return lerp(JERK,BACK,k),'shock','open','relaxed',-.13,-24*k
    if t<7: return lerp(BACK,BACK2,min(1,(n-19)/2)),'shock','open','relaxed',-.13,-24
    if t<T_SEE: return STILL,'wonder','open','relaxed',-.13,12
    if t<T_STEP: return lerp(STILL,SEE,min(1,(n-T_SEE*8+1)/2)),'wonder','open','relaxed',-.13,16
    i=int(n-T_STEP*8)+1; k=min(1,i/NG); j=min(i,NG); w=0 if i<=NG else (1 if (i-NG)//2%2 else -1)
    P=lerp(SEE,LIFT,k)
    if i<NG: W=walk(.5*i+.25); P.update({x:W[x] for x in('legL','legR','shinL','shinR')})
    return plus(P,dict(foreL=(w*4,0,0),crest=w*3,tasL=w*3)),'wonder' if t<T_JOY else 'delight','open','relaxed',-.13-SL*j,16
# ---------------------------------------------------------------- his days: q, side, face, crown, hands, what
DAYS=[dict(q=7.3,side=1,face='laugh',crown=1,hands=('open','fist'),kind='king',big=1.12,head=1.,seen=4.75),
      dict(q=9.7,side=1,face='delight',crown=0,hands=('open','fist'),kind='dance',big=1.12,head=1.,seen=5.9),
      dict(q=16.2,side=1,face='curious',crown=0,hands=('open','relaxed'),kind='snail',big=.92,head=1.28,seen=7.35),
      dict(q=22.4,side=1,face='happy',crown=0,hands=('open','open'),kind='crawl',big=1.05,head=1.5,seen=8.6),
      dict(q=26.2,side=-1,face='happy',crown=0,hands=('open','open'),kind='first',big=1.25,head=1.5,seen=8.6)]
def day(i,n):
    """day i at pose n -> pose, out (0 in the body .. 1 beside it), hop"""
    D=DAYS[i]; k=D['kind']; m=n+i*3; s=math.sin(m*.785); c=math.cos(m*.785); a=1 if m%4<2 else -1; h=0.
    if k=='fear': P=dict(hips=(2,0,0),torso=(3*a,14,0),head=(6*a,10,0),armL=(48,34,0),foreL=(96,34,0),handL=(0,0,-60),armR=(-48,34,0),foreR=(-96,34,0),handR=(0,0,60),legL=(-9,22,0),shinL=(3,-40,0),legR=(9,22,0),shinR=(-3,-40,0),crest=18*a,tasL=16*a,tasR=16*a)          # both hands to his head
    elif k=='king': P=dict(hips=(0,-4,0),torso=(3*a,2,0),head=(5*a,14,0),armL=(104,20,0),foreL=(26+10*a,16,0),handL=(0,0,-90),armR=(-46,4,0),foreR=(66,44,0),crest=8*a,tasL=12*a,tasR=12*a)
    elif k=='dance': P=dict(hips=(5*a,0,8*a),torso=(-9*a,2,-10*a),head=(12*a,-6,0),armL=(74,10,0),foreL=(-46+20*a,40,0),armR=(-112,14,0),foreR=(-26+10*a,10,0),legL=(-16,46 if a>0 else 0,0),shinL=(6,-66 if a>0 else -4,0),legR=(12,0 if a>0 else 46,0),shinR=(-4,-4 if a>0 else -66,0),crest=-18*a,tasL=26*a,tasR=26*a,tasC=20*a,tasD=20*a); h=.05*abs(math.sin(m*.785))
    elif k=='balls': P=dict(hips=(3*a,0,0),torso=(-3*a,-2,0),head=(2*a,-20,0),armL=(20,22,0),foreL=(8,62+16*s,0),handL=(0,-20,0),armR=(-20,22,0),foreR=(-8,62-16*s,0),handR=(0,-20,0),legL=(-9,10,0),shinL=(3,-18,0),legR=(9,4,0),shinR=(-3,-8,0),crest=9*a,tasL=8*a,tasR=8*a)
    elif k=='jump': j=m%6; u=(0,.6,1.,.9,.5,0)[j]; P=dict(torso=(4*a,-6 if u>.3 else 26,0),head=(-4*a,-10,0),armL=(22+104*u,14,0),foreL=(40*u,20,0),handL=(0,0,-80),armR=(-22-96*u,14,0),foreR=(-34*u,20,0),handR=(0,0,80),legL=(-26*u-6,30-10*u,0),shinL=(4,-50*(1-u)-20,0),legR=(26*u+6,30-10*u,0),shinR=(-4,-50*(1-u)-20,0),crest=-20*u+14,tasL=40*u-16,tasR=-40*u+16); h=.42*u
    elif k=='snail': P=dict(hips=(0,34,0),torso=(0,34,0),head=(6*(1 if m%12<6 else -1),-10,0),armL=(8,44,0),foreL=(0,34+(10 if m%8<2 else 0),0),handL=(0,0,-90),armR=(-14,-30,0),foreR=(-6,30,0),legL=(-10,64,0),shinL=(2,-76,0),legR=(10,50,0),shinR=(-2,-68,0),crest=10,tasL=6*a,tasR=6*a)          # bent down to a snail
    elif k=='crawl': P=dict(hips=(0,74,0),torso=(0,10,6*a),head=(5*a,-72,0),armL=(4,84+16*a,0),foreL=(0,4,0),handL=(0,60,-90),armR=(-4,84-16*a,0),foreR=(0,4,0),handR=(0,60,90),legL=(-8,82-14*a,0),shinL=(0,-88,0),legR=(8,82+14*a,0),shinR=(0,-88,0),footL=(0,-50,0),footR=(0,-50,0),toe=1,crest=8*a,tasL=8*a,tasR=8*a)          # on all fours
    else:
        w=dict(hips=(4*a,0,0),torso=(-5*a,8,0),head=(6*a,-14,0),armL=(64+6*a,24,0),foreL=(20,20,0),armR=(-64+6*a,24,0),foreR=(-20,20,0),legL=(-10,20 if a>0 else -6,0),shinL=(4,-26 if a>0 else -4,0),legR=(10,-6 if a>0 else 20,0),shinR=(-4,-4 if a>0 else -26,0),crest=9*a,tasL=10*a,tasR=10*a)          # his first steps
        if n/8>=T_SEE: g=min(1,(n-T_SEE*8+1)/2); w=lerp(w,dict(torso=(0,-6,0),head=(-3,-26,0),armL=(20,8,0),foreL=(6,24,0),armR=(-24,10,0),foreR=(-10,24,0),legL=(-9,8,0),shinL=(3,-12,0),legR=(9,4,0),shinR=(-3,-8,0),crest=4),g)
        if n/8>=T_WAVE: g=min(1,(n-T_WAVE*8+1)/3); wv=0 if g<1 else 14*(1 if n//2%2 else -1); w=lerp(w,dict(torso=(-3,-8,0),head=(-5,-28,0),armR=(-136,16,0),foreR=(-16+wv,14,0),handR=(0,0,80),armL=(24,8,0),foreL=(8,24,0),legL=(-9,8,0),shinL=(3,-12,0),legR=(9,4,0),shinR=(-3,-8,0),crest=-8,tasL=8,tasR=-8),g)
        P=w
    o=min(1,max(0,(n/8-D['seen'])/.5)); return P,1-(1-o)**2,h
def balls(i,n):
    """three balls in the air, seen from the front: x, z over his hands"""
    L=[]
    for b in range(3): u=((n+i*3)/6.+b/3.)%1.; d=1 if (int((n+i*3)/6.+b/3.)+b)%2 else -1; L.append((d*(.14-.28*u),.62+.62*4*u*(1-u)*.9))
    return L
