"""One clock for s37: what the solid Fool does at time t (8 poses a second) and where the camera is (24). Plain python, used inside Blender (r37.py) and by scene.py.
Angles as in rig/solidfool.py. L = the blue arm (screen left when he faces us). Where the head looks = turn - (hips+torso+head twist): plus is screen left. Legs: legL (blue, screen right) minus and legR plus stand APART; the other way round they cross to one peg."""
import math
DA=7.14; ZA=.3933; WY=.36; HX=1.30
T3D=3.25          # from here on the pictures come from Blender; before it he is the paper puppet of the kit
_v=lambda P,k:(tuple(P[k])+(0,)*3)[:3] if isinstance(P.get(k,0),(tuple,list)) else (P.get(k,0),0,0)
def lerp(a,b,t): return {k:tuple(x+(y-x)*t for x,y in zip(_v(a,k),_v(b,k))) for k in set(a)|set(b)}
# ---------------------------------------------------------------- poses
ST=dict(legL=(-15,12,0),shinL=(6,-20,0),legR=(1,0,0),shinR=(-2,-3,0))          # his weight is on the ochre leg (hips +4), the blue one is free; chest and head lean against it
SD=dict(footL=(0,0,46),footR=(0,0,-46))          # as long as he is paper his shoes are seen from the side, as in his drawing
OUTL=dict(torso=-6,head=-8,crest=8,armL=84,foreL=74,handL=(0,0,-90),armR=-34,foreR=-22,handR=(0,0,60),legL=-9,shinL=4,legR=9,shinR=-2,tasL=8,tasR=-6,tasB=14,**SD)          # his picture: the shape of the hole
RIP={**OUTL,'torso':(-4,16,0),'head':(-4,6,0),'armL':(74,24,0),'foreL':(84,20,0),'armR':(-52,24,0),'legR':(12,20,0),'shinR':(-4,-34,0)}
FEEL=dict(hips=(4,0,0),torso=(-7,6,-6),head=(-9,20,2),armL=(20,15,85),foreL=(0,115,0),handL=(0,0,0),armR=(-24,-4,0),foreR=(-14,24,0),crest=10,tasL=(-6,0,0),tasR=(-6,0,0),**ST,**SD)
FEEL2={**FEEL,'torso':(-8,10,-4),'head':(-11,24,6),'armL':(8,22,85),'foreL':(0,124,0)}
PUFF1=dict(hips=(0,-4,0),torso=(4,-12,0),head=(6,14,0),armL=(58,16,0),foreL=(26,34,0),handL=(0,0,-50),armR=(-54,14,0),foreR=(-26,30,0),handR=(0,0,50),legL=(-9,6,0),shinL=(4,-8,0),legR=(10,6,0),shinR=(-4,-8,0),crest=-10,tasL=(20,0,0),tasR=(-20,0,0),tasC=16,tasD=-16)
PUFF2={**PUFF1,'torso':(3,-7,3),'head':(-3,-8,10),'armL':(52,20,0),'foreL':(34,40,0),'armR':(-48,18,0),'foreR':(-34,40,0)}
NOSEP={**PUFF2,'head':(4,-6,-14),'torso':(2,-9,2),'crest':-22,'tasL':(34,0,0),'tasR':(-34,0,0)}
KUP=dict(hips=(4,0,0),torso=(-4,-6,-6),head=(-8,13,12),armL=(74,30,0),foreL=(66,62,0),handL=(0,0,0),armR=(-26,-4,0),foreR=(-14,26,0),crest=6,tasL=(-4,0,0),tasR=(-4,0,0),**ST)          # the fist goes far out
KHIT={**KUP,'torso':(-6,2,-2),'armL':(28,34,54),'foreL':(0,128,0),'head':(-11,18,10),'crest':-8,'tasL':(14,0,0),'tasR':(12,0,0)}
JOY=dict(hips=(4,0,-2),torso=(6,-6,2),head=(8,-8,2),armL=(56,18,0),foreL=(92,16,0),handL=(0,-6,-90),armR=(-50,18,0),foreR=(-98,16,0),handR=(0,-6,90),legL=(-13,16,0),shinL=(4,-26,0),legR=(5,4,0),shinR=(-3,-10,0),crest=-10,tasL=(22,0,0),tasR=(18,0,0),tasC=-12,tasD=12)
JOY2={**JOY,'hips':(-4,0,2),'torso':(-6,-6,2),'head':(-7,-8,2),'armL':(66,18,0),'foreL':(72,16,0),'armR':(-60,18,0),'foreR':(-78,16,0),'legL':(-5,4,0),'shinL':(3,-10,0),'legR':(13,16,0),'shinR':(-4,-26,0),'crest':8}
OVB=dict(hips=(-3,0,-10),torso=(4,-3,-20),head=(2,10,-42),armR=(-26,-36,0),foreR=(-8,-6,0),armL=(34,10,0),foreL=(20,40,0),crest=-6,tasL=(-8,0,0),tasR=(6,0,0),legL=(-3,0,0),shinL=(2,-3,0),legR=(13,10,0),shinR=(-4,-18,0))          # over his left shoulder: something is there
BACK=dict(hips=(3,0,-6),torso=(-5,-2,-14),head=(4,8,-150),armL=(36,-20,0),foreL=(20,18,0),armR=(-44,-22,0),foreR=(-18,22,0),crest=4,tasL=(6,0,0),tasR=(-6,0,0),tasA=-6,tasB=8,tasC=4,tasD=-6,legL=(-10,4,0),shinL=(4,-10,0),legR=(3,0,0),shinR=(-2,-3,0))          # three quarters from behind, the hollow free, his face over the shoulder
FRIGHT={**BACK,'torso':(-8,-10,-12),'head':(-2,12,-152),'armL':(66,-14,0),'foreL':(44,20,0),'armR':(-74,-16,0),'foreR':(-46,24,0),'crest':-14,'tasL':(26,0,0),'tasR':(-26,0,0)}
FRIG2={**FRIGHT,'head':(2,18,-156),'torso':(-6,-4,-14),'armL':(56,-16,0),'armR':(-64,-18,0),'crest':-2}
SEEH=dict(hips=(3,0,-4),torso=(-4,0,-10),head=(0,-2,24),armL=(30,14,0),foreL=(16,40,0),armR=(-62,26,0),foreR=(-22,14,0),handR=(0,0,0),crest=-8,tasL=(10,0,0),tasR=(-10,0,0),**ST)          # there! he points at it
IN={**OUTL,'torso':(-4,-5,0),'head':(-6,-6,-16),'footL':0,'footR':0}
BUMP={**IN,'torso':(-3,16,0),'head':(-4,12,-30),'crest':20,'armL':(80,26,0),'foreL':(60,24,0),'armR':(-60,20,0),'foreR':(-40,24,0),'legL':(-10,16,0),'shinL':(4,-26,0),'legR':(10,18,0),'shinR':(-4,-28,0)}
BELLY=dict(hips=(0,-4,0),torso=(0,-6,0),head=(0,18,-52),armL=(52,-26,0),foreL=(14,-4,0),handL=(0,0,0),armR=(-22,29,-73),foreR=(0,110,0),handR=(0,0,0),legL=(-8,2,0),shinL=(3,-5,0),legR=(8,2,0),shinR=(-3,-5,0),crest=14,tasL=(-4,0,0),tasR=(4,0,0))          # both hands on the round belly, that is what is in the way
WIND=dict(hips=(0,16,0),torso=(0,30,0),head=(0,-16,-34),armL=(20,60,0),foreL=(6,40,0),armR=(-20,60,0),foreR=(-6,40,0),legL=(-9,44,0),shinL=(4,-70,0),legR=(9,44,0),shinR=(-4,-70,0),crest=16,tasL=(-10,0,0),tasR=(-10,0,0))
JAM=dict(hips=(0,-6,0),torso=(0,38,0),head=(0,-26,-38),armL=(44,84,0),foreL=(16,30,0),armR=(-44,84,0),foreR=(-16,30,0),legL=(-13,86,0),shinL=(4,-26,0),legR=(13,74,0),shinR=(-4,-44,0),footL=(0,20,0),footR=(0,20,0),crest=-22,tasL=(34,0,0),tasR=(-34,0,0),tasC=(0,40,0),tasD=(0,40,0))          # stuck with his seat in the hole, the legs in the air
JAM2={**JAM,'legL':(-13,72,0),'shinL':(4,-50,0),'legR':(13,88,0),'shinR':(-4,-22,0),'torso':(3,44,0),'head':(4,-28,-38),'armL':(56,70,0),'armR':(-34,96,0),'crest':-4}
LAND=dict(hips=(0,10,0),torso=(0,22,0),head=(0,-10,-20),armL=(46,40,0),foreL=(10,30,0),armR=(-46,40,0),foreR=(-10,30,0),legL=(-10,34,0),shinL=(4,-54,0),legR=(10,34,0),shinR=(-4,-54,0),crest=18,tasL=(-20,0,0),tasR=(20,0,0))
SAD0=dict(hips=(4,0,6),torso=(-7,6,10),head=(-6,8,-18),armR=(-18,8,0),foreR=(-6,18,0),armL=(50,-20,0),foreL=(20,20,0),crest=-10,tasL=(4,0,0),tasR=(4,0,0),**ST)
SADT=dict(hips=(4,0,4),torso=(-9,5,5),head=(-12,9,-20),armR=(-14,4,0),foreR=(-2,16,0),handR=(0,14,0),armL=(70,-42,0),foreL=(14,6,0),handL=(0,0,60),crest=-18,tasL=(8,0,0),tasR=(8,0,0),tasC=3,tasD=3,**ST)
def walk(p):
    s=math.sin(math.pi*p); c=math.cos(math.pi*p); A=20*s; up=max(0,c); un=max(0,-c)
    return dict(hips=(1.5*s,0,-5*s),torso=(-1.5*s,5,9*s),head=(2*c,-3,-4*s),legL=(-2,A+10*up,0),legR=(2,-A+10*un,0),shinL=(0,-(8+34*up),0),shinR=(0,-(8+34*un),0),armL=(16,-26*s,0),armR=(-16,26*s,0),foreL=(4,24-10*s,0),foreR=(-4,24+10*s,0),crest=(9*c),tasL=(14*c,0,0),tasR=(-14*c,0,0),tasC=(8*s,-12*s,0),tasD=(8*s,12*s,0))
# ---------------------------------------------------------------- beats: time, pose, face, hands, (x,y,turn), how many poses to arrive
XA,YA,XS,YS=.36,-.18,1.62,.215          # where he stands: after he has stepped out of the page; at the end, on the other side of the hole
YI=WY-.035          # flat in the page
YB=WY-.075          # with his back against the page
W_=lambda k,**q:{**walk(k*.5),**q}
UP=dict(armL=(70,10,0),foreL=(66,16,0),handL=(0,0,-90))          # he still holds the arm of his picture up while he walks out of it
B=[(3.25 ,OUTL,'look','open','open',(HX,.10,90),1),
   (3.375,OUTL,'look','open','open',(HX,YI,0),3),
   (3.875,RIP,'look','open','open',(HX,.20,4),1),
   (4.0  ,W_(1.,**UP),'look','open','open',(1.20,.10,22),1),
   (4.125,W_(2.,**UP),'look','open','open',(1.05,.02,30),1),
   (4.25 ,W_(3.,**UP),'look','open','open',(.88,-.05,30),1),
   (4.375,W_(4.,**UP),'look','open','open',(.70,-.11,30),1),
   (4.5  ,W_(5.,**UP),'look','open','open',(.52,-.16,30),1),
   (4.625,OUTL,'look','open','open',(XA,YA,26),1),
   (4.875,FEEL,'look','open','relaxed',(XA,YA,30),2),
   (5.25 ,FEEL2,'look','open','relaxed',(XA,YA,30),1),
   (5.375,FEEL,'look','open','relaxed',(XA,YA,30),1),
   (5.5  ,PUFF1,'shock','open','open',(XA,YA-.02,36),3),
   (6.125,PUFF2,'shock','open','open',(XA,YA-.02,32),3),
   (6.5  ,NOSEP,'shock','open','open',(XA,YA-.03,26),1),
   (6.875,KUP,'look','fist','relaxed',(XA,YA-.04,14),2),
   (7.125,KHIT,'look','fist','relaxed',(XA,YA-.04,14),1),
   (7.375,KUP,'look','fist','relaxed',(XA,YA-.04,14),1),
   (7.5  ,KHIT,'look','fist','relaxed',(XA,YA-.04,14),1),
   (7.875,JOY,'delight','open','open',(XA,YA-.04,6),2),
   (8.25 ,JOY2,'delight','open','open',(XA,YA-.04,-2),2),
   (8.5  ,JOY,'delight','open','open',(XA,YA-.04,6),2),
   (8.75 ,JOY2,'delight','open','open',(XA,YA-.04,0),1),
   (8.875,OVB,'curious','open','relaxed',(XA,YA-.05,4),2)]
SPIN=(9.375,10.0); TURN0,TURN1=4,-158          # he goes after his own back, and stops when it is half towards us
B2=[(10.0,BACK,'curious','open','open',(XA,YA-.05,TURN1),1),
    (10.25,FRIGHT,'shock','open','open',(XA,YA-.05,TURN1),2),
    (10.75,FRIG2,'shock','open','open',(XA,YA-.05,TURN1),2),
    (11.125,BACK,'shock','open','open',(XA,YA-.05,TURN1),2),
    (11.625,SEEH,'happy','relaxed','point',(XA,YA-.05,-30),3),
    (12.375,W_(1.),'happy','relaxed','relaxed',(.52,-.16,-62),1),
    (12.5 ,W_(2.),'happy','relaxed','relaxed',(.70,-.08,-68),1),
    (12.625,W_(3.),'happy','relaxed','relaxed',(.88,0.,-68),1),
    (12.75,W_(4.),'happy','relaxed','relaxed',(1.05,.06,-66),1),
    (12.875,W_(5.),'happy','relaxed','relaxed',(1.20,.10,-50),1),
    (13.0 ,W_(6.),'happy','relaxed','relaxed',(HX-.02,.12,-22),1),
    (13.125,IN,'happy','open','open',(HX,.12,0),1),
    (13.375,BUMP,'worry','open','open',(HX,YB,0),1),
    (13.625,BELLY,'worry','open','relaxed',(HX+.02,YB-.06,-22),2),
    (14.125,WIND,'worry','open','open',(HX,.06,0),2),
    (14.375,JAM,'worry','open','open',(HX,WY-.012,0),1),
    (14.625,JAM2,'worry','open','open',(HX,WY-.012,0),1),
    (14.75,JAM,'worry','open','open',(HX,WY-.012,0),1),
    (14.875,JAM2,'worry','open','open',(HX,WY-.012,0),1),
    (15.0 ,LAND,'worry','open','open',(1.36,.06,0),1),
    (15.125,W_(1.),'worry','relaxed','relaxed',(1.44,.08,-40),1),
    (15.25,W_(2.),'worry','relaxed','relaxed',(1.55,.14,-30),1),
    (15.375,SAD0,'sad','relaxed','relaxed',(XS,YS,4),1),
    (15.5 ,SADT,'sad','relaxed','relaxed',(XS,YS,12),2)]
HIPZ=[(14.375,.50),(15.0,None)]          # as long as he is stuck his hips hang at the height of the hole's
def hipz(t):
    t=math.floor(t*8+1e-4)/8.; v=None
    for a,b in HIPZ:
        if t>=a-1e-6: v=b
    return v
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
        n=round((SPIN[1]-SPIN[0])*8); k=round((t-SPIN[0])*8)+1; u=k/(n+1); w=walk(k*.5); tn=TURN0+(TURN1-TURN0)*u; P={**w,**{j:OVB[j] for j in('torso','armR','foreR','armL','foreL')}}; P['hips']=(0,0,-8); P['head']=(2,10,max(-150,-42-30*k)); f='curious'; l,r='open','relaxed'; pl=(XA,YA-.05,tn); h=0          # the head leads until the neck stops it, the back runs away from it
    else: P,f,l,r,pl,h=_seg(t,B2)
    P=dict(P); q=_v(P,'compass'); hp=_v(P,'hips'); P['compass']=(q[0]*.5-hp[0],q[1]-hp[1]*-1.,q[2])          # it hangs straight down
    if hipz(t): P['toe']=1
    return P,f,l,r,pl,swell(t)
def swell(t):
    """how thick each part is: first the belly, then the limbs, cheeks last, and at the end his nose"""
    def c(t0,v): k=round((t-t0)*8); return .03 if k<0 else v[min(k,len(v)-1)]
    FAT={'torso':(1.38,1.04),'hips':(1.24,1.),'collar':1.1}          # the belly stays rounder than the carving: that is what will not go back into the page
    if t in(7.125,7.5): return {**FAT,'torso':(1.62,1.07)}          # it sounds: the belly gives way and jumps back
    if t in(7.25,7.625): return {**FAT,'torso':(1.28,1.02)}
    if t>=6.875: return FAT
    be=c(5.5,(.30,.75,(1.5,1.08),(2.1,1.22),(1.85,1.12),(1.45,1.05),(1.25,1.02),(1.38,1.04))); li=c(5.625,(.35,.8,(1.3,1.12),(1.5,1.16),(1.3,1.10),(1.1,1.04),.95,1.)); hd=c(6.0,(.45,(1.1,1.08),(1.75,1.24),(1.45,1.16),(1.08,1.04),1.)); T={}
    for j in('torso','collar','hips'): T[j]=be
    if isinstance(be,tuple): T['hips']=(min(be[0],1.24),1.02)          # the skirt must not swallow the Compass
    for j in('armL','armR','foreL','foreR','handL','handR','legL','legR','shinL','shinR','footL','footR','tasA','tasB','tasC','tasD','compass'): T[j]=li
    for j in('handL','handR','footL','footR'): T[j]=li if li!=.03 else .30 if j[0]=='h' else .6
    if li==.03 and t>=4.75: T['foreL']=.55; T['armL']=.4          # he bends it towards us: as thin as paper it would be a blade
    for j in('head','crown','crest','earL','earR','tasL','tasR'): T[j]=hd
    T['nose']=0. if t<6.5 else {0:.6,1:1.45,2:1.3}.get(round((t-6.5)*8),1.); return T
# ---------------------------------------------------------------- camera: time, eye, target
Z1,CX,CY=1.6,330.,-24.          # where the paper camera of scene.py stands when he comes out
CA=((CX/478,-DA/Z1,ZA-CY/478),(CX/478,0,ZA-CY/478))
SIDE=((-1.15,-1.15,.72),(1.32,.27,.58))          # from the left along the page: his thickness against the thin sheet
C=[(0,)+CA,(4.55,)+CA,(5.4,(.27,-2.12,.74),(.295,0,.70)),(6.8,(.24,-2.02,.76),(.265,0,.72)),(7.2,(.25,-1.86,.79),(.27,0,.75)),(8.85,(.25,-1.80,.79),(.27,0,.75)),
   (9.4,(.24,-2.35,.69),(.25,0,.645)),(10.0,(.24,-2.3,.69),(.25,0,.645)),(10.6,(.26,-1.98,.74),(.27,0,.70)),(11.4,(.26,-1.94,.74),(.27,0,.70)),(12.0,(.62,-3.75,.62),(.84,0,.50)),(12.5,(.62,-3.75,.62),(.86,0,.50)),(13.25,)+SIDE,(14.95,(-1.08,-1.11,.72),(1.34,.27,.58)),(15.7,(1.38,-3.45,.60),(1.45,0,.51)),(17.2,(1.42,-2.55,.72),(1.47,0,.63))]
def cam(t):
    i=max(k for k,c in enumerate(C) if t>=c[0]); a=C[i]; b=C[min(i+1,len(C)-1)]; u=0 if b is a else (t-a[0])/(b[0]-a[0]); u=u*u*u*(u*(6*u-15)+10)
    f=lambda p,q:tuple(x+(y-x)*u for x,y in zip(p,q)); ea,eb=a[1],b[1]
    if i==1: d=-math.exp(math.log(-ea[1])+(math.log(-eb[1])-math.log(-ea[1]))*u); w=(d-ea[1])/(eb[1]-ea[1]); e=tuple(x+(y-x)*w for x,y in zip(ea,eb)); return e,tuple(x+(y-x)*w for x,y in zip(a[2],b[2]))          # push in: even in scale
    return f(ea,eb),f(a[2],b[2])
