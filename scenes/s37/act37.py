"""One clock for s37: what the solid Fool does at time t (8 poses a second) and where the camera is (24). Plain python, used inside Blender (r37.py) and by scene.py.
Angles as in rig/solidfool.py. L = the blue arm (screen left when he faces us)."""
import math
DA=7.14; ZA=.3933; WY=.36; HX=1.30
T3D=3.625          # from here on the pictures come from Blender; before it he is the paper puppet of the kit
_v=lambda P,k:(tuple(P[k])+(0,)*3)[:3] if isinstance(P.get(k,0),(tuple,list)) else (P.get(k,0),0,0)
def lerp(a,b,t): return {k:tuple(x+(y-x)*t for x,y in zip(_v(a,k),_v(b,k))) for k in set(a)|set(b)}
# ---------------------------------------------------------------- poses
OUTL=dict(torso=-6,head=-8,crest=8,armL=84,foreL=74,handL=(0,0,-90),armR=-16,foreR=-12,legL=5,shinL=2,legR=-9,shinR=10,tasL=8,tasR=-6,tasB=14)          # his picture: the shape of the hole
FEEL=dict(hips=(-1,0,0),torso=(-3,4,0),head=(-8,14,8),armL=(10,8,74),foreL=(0,102,0),handL=(0,0,0),armR=(-10,-6,0),foreR=(-6,14,0),legL=(4,0,0),legR=(-5,0,0),crest=10,tasL=(-6,0,0),tasR=(-6,0,0))
FEEL2={**FEEL,'torso':(-4,7,2),'head':(-10,18,10),'armL':(9,6,80),'foreL':(0,97,0)}
PUFF1=dict(hips=(0,-4,0),torso=(4,-12,0),head=(6,14,0),armL=(40,20,0),foreL=(20,50,0),handL=(0,0,50),armR=(-36,14,0),foreR=(-20,40,0),handR=(0,0,-50),legL=(6,6,0),shinL=(0,-8,0),legR=(-7,6,0),shinR=(0,-8,0),crest=-10,tasL=(20,0,0),tasR=(-20,0,0),tasC=16,tasD=-16)
PUFF2={**PUFF1,'torso':(3,-7,3),'head':(-3,-12,4),'armL':(34,24,0),'foreL':(18,62,0),'armR':(-32,20,0),'foreR':(-18,58,0)}
NOSEP={**PUFF2,'head':(4,-16,0),'torso':(2,-9,2),'crest':-22,'tasL':(34,0,0),'tasR':(-34,0,0)}
KUP=dict(hips=(-1,0,0),torso=(2,-2,0),head=(-7,13,12),armL=(26,46,34),foreL=(0,116,0),handL=(0,0,0),armR=(-12,-4,0),foreR=(-6,22,0),legL=(5,0,0),legR=(-5,2,0),shinR=(0,-4,0),crest=6,tasL=(-4,0,0),tasR=(-4,0,0))
KHIT={**KUP,'torso':(2,-5,0),'armL':(18,22,62),'foreL':(0,120,0),'head':(-8,15,12)}
JOY=dict(hips=(1,0,-2),torso=(4,-6,2),head=(8,-8,2),armL=(34,30,0),foreL=(-14,104,0),handL=(0,-8,60),armR=(-32,32,0),foreR=(18,104,0),handR=(0,-8,-60),legL=(5,8,0),shinL=(0,-14,0),legR=(-6,4,0),shinR=(0,-10,0),crest=-10,tasL=(22,0,0),tasR=(18,0,0),tasC=-12,tasD=12)
OVER=dict(hips=(0,0,8),torso=(2,-3,18),head=(2,4,62),armL=(10,-20,0),foreL=(6,20,0),armR=(-18,-34,0),foreR=(26,44,0),handR=(0,0,40),legL=(5,0,0),legR=(-4,6,0),shinR=(0,-6,0),crest=6,tasL=(8,0,0),tasR=(-6,0,0))
BACK=dict(hips=(1,0,6),torso=(-2,-3,12),head=(3,6,100),armL=(12,-6,0),foreL=(4,22,0),armR=(-14,-34,-100),foreR=(0,82,0),handR=(0,0,0),legL=(5,0,0),shinL=(0,-3,0),legR=(-4,-3,0),shinR=(0,-3,0),crest=4,tasL=(6,0,0),tasR=(-6,0,0),tasA=-6,tasB=8,tasC=4,tasD=-6)
SEEH=dict(hips=(0,0,-6),torso=(0,-2,-16),head=(0,-4,-78),armL=(14,6,0),foreL=(4,30,0),armR=(-12,4,0),foreR=(-6,30,0),legL=(5,0,0),legR=(-4,-3,0),crest=-8,tasL=(10,0,0),tasR=(-10,0,0))
IN=dict(hips=(0,4,0),torso=(-4,-4,0),head=(-6,-4,0),armL=(98,8,0),foreL=(62,8,0),handL=(0,0,-90),armR=(-22,6,0),foreR=(-14,10,0),legL=(5,6,0),shinL=(0,-8,0),legR=(-9,8,0),shinR=(0,-12,0),crest=8)
BUMP={**IN,'torso':(-3,12,0),'head':(-4,20,4),'crest':20,'armL':(84,20,0),'legL':(6,16,0),'shinL':(0,-22,0),'legR':(-9,18,0),'shinR':(0,-26,0)}
BEL1=dict(hips=(0,4,0),torso=(0,2,0),head=(-3,24,0),armL=(26,22,56),foreL=(0,104,0),handL=(0,-20,0),armR=(-26,22,-56),foreR=(0,104,0),handR=(0,-20,0),legL=(7,8,0),shinL=(0,-12,0),legR=(-9,8,0),shinR=(0,-12,0),crest=12,tasL=(-4,0,0),tasR=(-4,0,0))
BEL2={**BEL1,'hips':(0,-6,0),'torso':(0,-6,0),'head':(-3,18,0),'armL':(24,10,64),'foreL':(0,98,0),'armR':(-24,10,-64),'foreR':(0,98,0),'legL':(8,18,0),'shinL':(0,-30,0),'legR':(-10,18,0),'shinR':(0,-30,0)}
FREE=dict(hips=(0,4,0),torso=(-3,16,0),head=(-4,-8,0),armL=(34,30,0),foreL=(20,50,0),armR=(-34,26,0),foreR=(-20,50,0),legL=(5,20,0),shinL=(0,-26,0),legR=(-5,-10,0),shinR=(0,-10,0),crest=-20,tasL=(24,0,0),tasR=(-24,0,0))
SAD0=dict(hips=(1,0,-6),torso=(3,6,-12),head=(7,8,-34),armL=(4,8,0),foreL=(-4,18,0),armR=(-14,20,0),foreR=(-10,40,0),legL=(4,0,0),legR=(-4,2,0),shinR=(0,-6,0),crest=12,tasL=(-4,0,0),tasR=(-4,0,0))
SADT=dict(hips=(1,0,-4),torso=(5,5,-8),head=(12,14,-14),armL=(4,6,0),foreL=(-6,20,0),handL=(0,14,0),armR=(-84,14,0),foreR=(-42,26,0),handR=(0,0,10),legL=(4,0,0),legR=(-4,2,0),shinR=(0,-6,0),crest=18,tasL=(-8,0,0),tasR=(-8,0,0),tasC=-3,tasD=-3)
def walk(p):
    s=math.sin(math.pi*p); c=math.cos(math.pi*p); A=20*s; up=max(0,c); un=max(0,-c)
    return dict(hips=(1.5*s,0,-5*s),torso=(-1.5*s,5,9*s),head=(2*c,-3,-4*s),legL=(0,A+10*up,0),legR=(0,-A+10*un,0),shinL=(0,-(8+34*up),0),shinR=(0,-(8+34*un),0),armL=(12,-26*s,0),armR=(-12,26*s,0),foreL=(0,24-10*s,0),foreR=(0,24+10*s,0),crest=(9*c),tasL=(14*c,0,0),tasR=(-14*c,0,0),tasC=(8*s,-12*s,0),tasD=(8*s,12*s,0))
# ---------------------------------------------------------------- beats: time, pose, face, hands, (x,y,turn), how many poses to arrive
X0,X1,XS=HX,.42,.80          # where he stands: as the line, after the turn, at the end
B=[(3.625,OUTL,'look','open','relaxed',(X0,0,90),1),
   (3.875,OUTL,'look','open','relaxed',(X0,0,30),3),
   (4.875,FEEL,'look','open','relaxed',(X0,0,46),3),
   (5.25 ,FEEL2,'look','open','relaxed',(X0,0,46),2),
   (5.50 ,PUFF1,'shock','open','open',(X0,-.02,44),3),
   (6.125,PUFF2,'shock','open','open',(X0,-.02,40),3),
   (6.75 ,NOSEP,'shock','open','open',(X0,-.03,30),1),
   (6.875,PUFF2,'shock','open','open',(X0,-.03,30),2),
   (7.375,KUP,'look','fist','relaxed',(X0,-.04,14),3),
   (7.75 ,KHIT,'look','fist','relaxed',(X0,-.04,14),1),
   (7.875,KUP,'look','fist','relaxed',(X0,-.04,14),1),
   (8.0  ,KHIT,'look','fist','relaxed',(X0,-.04,14),1),
   (8.125,KUP,'look','fist','relaxed',(X0,-.04,14),1),
   (8.5  ,JOY,'delight','open','open',(X0,-.04,4),3),
   (9.875,OVER,'curious','relaxed','open',(X0,-.04,-14),3)]
SPIN=(10.375,11.5); TURN0,TURN1=-14,-14-502          # one round and a half like a dog, ends with his back to us (-516 = -156)
B2=[(11.5,BACK,'curious','relaxed','open',(X1,-.06,TURN1+(-186+516-360+30)*0),2),
    (12.25,SEEH,'shock','relaxed','relaxed',(X1,-.06,TURN1),2)]
WALK=(13.25,13.875)
YB=WY-.075          # with his back against the page
B3=[(13.875,IN,'happy','open','relaxed',(HX-.05,.12,0),2),
    (14.125,IN,'happy','open','relaxed',(HX-.045,YB,0),1),
    (14.25,BUMP,'worry','open','relaxed',(HX-.045,YB-.035,0),1),
    (14.375,IN,'worry','open','relaxed',(HX-.045,YB,0),1),
    (14.5,BEL1,'worry','open','open',(HX-.045,YB-.01,0),2),
    (14.75,BEL2,'worry','open','open',(HX-.045,YB,0),1),
    (14.875,BEL1,'worry','open','open',(HX-.045,YB-.01,0),1),
    (15.0,BEL2,'worry','open','open',(HX-.045,YB,0),1),
    (15.125,SAD0,'worry','relaxed','relaxed',(XS,.02,-24),3),
    (15.5,SADT,'sad','relaxed','open',(XS,.02,-16),3)]
def _seg(t,L):
    i=max([k for k,b in enumerate(L) if t>=b[0]-1e-6] or [0]); b=L[i]; a=L[i-1] if i else b; n=b[6]; k=round((t-b[0])*8)+1; u=1. if i==0 or k>=n else k/n; e=u*u*(3-2*u) if u<1 else 1.
    P=lerp(a[1],b[1],e); held=max(0,k-n)
    if u>=1 and i: P=swing(P,a[1],b[1],held)
    return P,b[2],b[3],b[4],tuple(x+(y-x)*e for x,y in zip(a[5],b[5])),held
def swing(P,A,Bp,k):
    """bells and crest go on swinging after a move"""
    P=dict(P); amp=min(16,4+.4*sum(abs(x-y) for j in('torso','head','hips','armL') for x,y in zip(_v(A,j),_v(Bp,j))))
    for q,j in enumerate(('tasL','tasR','tasA','tasB','tasC','tasD','crest','compass')): v=_v(P,j); P[j]=(v[0]+(amp if j!='crest' else amp*.4)*math.sin((k+1)*1.7+q*.9)*math.exp(-(k+1)*.30),v[1],v[2])
    return P
def act(t):
    """-> pose, face, handL, handR, (x,y,turn), swell"""
    t=math.floor(t*8+1e-4)/8.
    if t<SPIN[0]: P,f,l,r,pl,h=_seg(t,B)
    elif t<SPIN[1]:
        n=round((SPIN[1]-SPIN[0])*8); k=round((t-SPIN[0])*8)+1; u=k/n; e=u*u*(3-2*u)*.6+u*.4; w=walk(k*.5); P={**w,**{j:OVER[j] for j in('torso','head','armR','foreR','handR')}}; P['head']=(2,8,70); f='curious'; l,r='relaxed','open'; pl=(X0+(X1-X0)*e,-.05-.10*math.sin(math.pi*u),TURN0+(TURN1-TURN0)*e); h=0
    elif t<WALK[0]: P,f,l,r,pl,h=_seg(t,B2)
    elif t<WALK[1]: n=round((WALK[1]-WALK[0])*8); k=round((t-WALK[0])*8)+1; u=k/n; P=walk(k*.5); f='happy'; l=r='relaxed'; pl=(X1+(HX-.03-X1)*u,-.06+.17*u,(-118,-86,-74,-66,-34)[min(k,5)-1]); h=0
    else: P,f,l,r,pl,h=_seg(t,B3)
    P=dict(P); q=_v(P,'compass'); hp=_v(P,'hips'); P['compass']=(q[0]*.5-hp[0],q[1]-hp[1]*-1.,q[2])          # it hangs straight down
    return P,f,l,r,pl,swell(t)
def swell(t):
    """how thick each part is: first the belly, then the limbs, cheeks last, and at the end his nose"""
    def c(t0,v): k=round((t-t0)*8); return .03 if k<0 else v[min(k,len(v)-1)]
    if t>=7.375: return {}
    be=c(5.5,(.30,.75,(1.35,1.05),(1.95,1.16),(1.6,1.10),(1.15,1.03),(.88,.98),1.)); li=c(5.75,(.35,.8,(1.3,1.1),(1.1,1.04),.95,1.)); hd=c(6.125,(.45,(1.1,1.08),(1.75,1.22),(1.45,1.15),(1.08,1.04),(.92,.98),1.)); T={}
    for j in('torso','collar','hips'): T[j]=be
    for j in('armL','armR','foreL','foreR','handL','handR','legL','legR','shinL','shinR','footL','footR','tasA','tasB','tasC','tasD','compass'): T[j]=li
    for j in('handL','handR'): T[j]=li if li!=.03 else .30
    for j in('head','crown','crest','earL','earR','tasL','tasR'): T[j]=hd
    T['nose']=0. if t<6.75 else {0:2.6,1:.5,2:1.7,3:.9}.get(round((t-6.75)*8),1.); return T
# ---------------------------------------------------------------- camera: time, eye, target
Z1,CX,CY=1.6,330.,-24.          # where the paper camera of scene.py stands at the end of its push
CA=((CX/478,-DA/Z1,ZA-CY/478),(CX/478,0,ZA-CY/478))
C=[(0,)+CA,(4.375,)+CA,(5.375,(1.21,-2.0,.74),(1.265,0,.70)),(7.0,(1.22,-1.92,.75),(1.265,0,.715)),(7.6,(1.20,-1.50,.78),(1.275,0,.745)),(9.8,(1.20,-1.44,.78),(1.275,0,.75)),
   (10.5,(1.06,-3.05,.60),(1.06,0,.56)),(11.5,(.30,-2.05,.72),(.345,0,.685)),(12.45,(.31,-1.92,.73),(.355,0,.70)),(13.2,(.08,-3.05,.62),(.95,0,.485)),(13.6,(.08,-3.05,.62),(.98,0,.485)),(14.3,(-.30,-1.34,.74),(1.14,.2,.68)),(15.1,(-.28,-1.30,.74),(1.14,.2,.68)),(15.65,(.12,-2.86,.62),(1.03,0,.485)),(17.2,(.20,-2.50,.63),(1.02,0,.545))]
LIN={4,6,9,11}          # slow drifts
def cam(t):
    i=max(k for k,c in enumerate(C) if t>=c[0]); a=C[i]; b=C[min(i+1,len(C)-1)]; u=0 if b is a else (t-a[0])/(b[0]-a[0]); u=u*u*u*(u*(6*u-15)+10)
    f=lambda p,q:tuple(x+(y-x)*u for x,y in zip(p,q)); ea,eb=a[1],b[1]
    if i==1: d=-math.exp(math.log(-ea[1])+(math.log(-eb[1])-math.log(-ea[1]))*u); w=(d-ea[1])/(eb[1]-ea[1]); e=tuple(x+(y-x)*w for x,y in zip(ea,eb)); w2=w; return e,tuple(x+(y-x)*w2 for x,y in zip(a[2],b[2]))          # push in: even in scale
    return f(ea,eb),f(a[2],b[2])
