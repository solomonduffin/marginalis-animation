"""THE SECOND HAND (version 2, 24 December): the tower gives way, the giant holds out its palm as a landing stage, he is afraid of it and hugs the Compass; the hand closes and goes; then the tower falls.
All times here are seconds of the FILM. One set of paper and one 3D set, looked at through views (zoom, centre), so near and far shots fit together. The giant is smooth, the Fool, the tower and the stones have 8 poses a second."""
from kit import *
from kit.acting import beats
from kit.puppet import mat
import numpy as np, math, skia
from ink3d import *
from gods import pose
import close as C, fool14 as G
from fool14 import KN
# ---- the clock of this version (4): 26 s. The time belongs to four pictures: the palm that waits, the look at the Compass, the no, the hand held out too late
import clock
TG=clock.W0                                                   # 4.0 cut to the giant's face: it notices the tower
EYE=4.25                                                      # its eyes go to the tower, its head follows (until 5.25)
T1=6.                                                         # cut near: he on the tower
J1,J2=6.25,7.                                                 # the two jerks
T2=8.                                                         # cut to both: the hand
ARR=9.25                                                      # the palm stands still, until 15.5
SEE=9.5                                                       # he looks at it and shrinks back
T3=10.5                                                       # cut close: his face, the Compass, the tips of the fingers
LOOK=11.                                                      # he looks at the Compass
HUGT=12.25                                                    # he presses it to himself
T3B=13.                                                       # cut near: he and the palm
BACK_=13.125                                                  # two steps back on his knees, away from the hand (until 13.875)
NO=14.                                                        # he shakes his head: four slow swings (until 15.5)
NEAR=15.5                                                     # the palm comes a little nearer (until 16.25)
TURN=16.                                                      # he turns his shoulder to it (until 16.625), and holds
T4=17.125                                                     # cut to both
LID,SHUT,GO=17.25,17.75,18.5                                  # the giant's eyes sink (until 17.9); the hand closes (until 19.05); it goes
OUT=19.5                                                      # it is gone, and the giant with it
T45=19.5                                                      # cut: he is alone; he has turned round in the cut and looks after the hand
CR=20.25                                                      # the tower cracks
REACH=20.625                                                  # his open hand
DROP=21.5                                                     # the tower falls; from 22.5 only his hand is left
T5=clock.W1                                                   # 23.0 the wide view
def drift(t): return t-11+(1.4 if t<T3B else 2.6 if t<T4 else 5.1 if t<T45 else 7.875)          # the clouds stand where they stood in the longer version
def step(t): return math.floor(t*8+1e-6)/8
sm=lambda t,a,b:(lambda u:u*u*u*(u*(u*6-15)+10))(min(1.,max(0.,(t-a)/(b-a))))
def ks(t,K):
    if t<=K[0][0]: return np.asarray(K[0][1],float)
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: return np.asarray(x,float)+(np.asarray(y,float)-np.asarray(x,float))*sm(t,a,b)
    return np.asarray(K[-1][1],float)
uni=C.uni
FX,FY,TS,FH=-330.,238.,.62,560.                               # the tower's floor, its scale, his height, in paper units
class View(Cam):
    """the same lens, looked at through a window: zoom k and centre (cx,cy) in paper units"""
    def __init__(s,k,cx,cy): Cam.__init__(s,(0,0,0),foc=C.FOC*k); s.k,s.cx,s.cy=k,cx,cy
    def vp(s,n=2.,f=4000.): P=Cam.vp(s,n,f); O=np.eye(4); O[0,3]=-s.cx*s.k/960; O[1,3]=s.cy*s.k/540; return O@P
    def proj(s,p): x,y,q=Cam.proj(s,p); return x-s.cx*s.k,y-s.cy*s.k,q
def view(t):
    if t<T1: return .72,250.,-250.
    if t<T2: return 1.78,-250.,118.
    if t<T3: return 1.,0.,0.
    if t<T3B: return 3.5,-215.,20.
    if t<T4: return 2.2,-222.,62.
    if t<T45: return 1.,0.,0.
    return 1.75,-262.,78.
# ---- the tower
def tower(p):
    """lean in degrees, how far it has sunk"""
    if p<J1: return 6.,6.
    if p<J2: return [(10.5,22.),(8.,17.),(8.6,18.)][min(2,round((p-J1)*8))]
    if p<CR: return [(13.,40.),(9.6,33.),(10.4,35.)][min(2,round((p-J2)*8))]
    if p<DROP: return [(5.,50.),(7.,45.),(6.4,46.)][min(2,round((p-CR)*8))]
    u=p-DROP+.125; return 6.4-22*u**1.4,46+520*u*u
def floor_(x,p): r,d=tower(p); return FY+d+34*TS+(x-FX)*math.tan(math.radians(r))
def tpt(p,px,py):
    r,d=tower(p); a=math.radians(r); u,v=(px-567)*TS,(py-267)*TS; return FX+u*math.cos(a)-v*math.sin(a),FY+d+u*math.sin(a)+v*math.cos(a)
# what breaks off: when, where on the tower (its own pixels), speed, width in paper units, picture (c0, c1: the wall itself; numbers: rub0..5, lumps of its wall)
FALL=[(J1,(1071,350),(70,-30),130*TS,'c1'),(J1+.125,(870,520),(40,0),150*TS*1.1,0),(J1+.25,(150,520),(-46,0),130*TS*1.2,1),(J2,(980,470),(60,-20),210*TS,0),(J2+.125,(1040,640),(30,0),120*TS,5),(J2+.25,(60,470),(-60,0),130*TS,3),
 (CR,(1010,560),(70,0),200*TS,0),(CR+.125,(100,560),(-60,0),170*TS,3),(CR+.375,(760,640),(30,0),120*TS,4),(DROP,(980,470),(120,-70),250*TS,0),(DROP+.125,(60,420),(-130,-50),210*TS,1),(DROP+.125,(250,90),(-80,-110),150*TS,3),(DROP+.25,(1040,240),(160,-80),170*TS,4),(DROP+.375,(330,40),(-100,-70),160*TS,5)]
def stones(S,p,k):
    q=S.pp
    for i,(t0,at,(vx,vy),w,im) in enumerate(FALL):
        u=p-t0
        if u<-1e-6 or (t0<T2)!=(p<T2): continue
        x,y=tpt(t0,*at); x+=vx*u; y+=vy*u+430*u*u
        if y>640: continue
        img=q['ch'][int(im[1])] if isinstance(im,str) else q['rub'][im]; S.sprite(img,x,y,w=w,rot=u*(80 if i%2 else -65)+(0 if isinstance(im,str) else [0,14,-9,20,-16][i%5]),anchor=(.5,.5),tint=LUM,sat=.95,shadow=.5,shadow_off=(-5,7),shadow_blur=8,rim=.3)
LUM=(1.06,.98,.86)
def setup(S):
    d=S.pp; G.load(S); d['tw3']=[S.tex(f'assets/cut/s14/{n}.png') for n in('tower_broken','tower_b1','tower_b2')]; d['fine']=[S.tex(f'assets/cut/s14/fine{i}.png') for i in(0,1,2)]; d['ch']=[S.tex(f'assets/cut/s14/chunkf{i}.png') for i in(0,1)]; d['rub']=[S.tex(f'assets/cut/s14/rub{i}.png') for i in range(6)]
# ---- the giant and its hand
Z=8.; HS=2.5
def palm(t):
    """the matrices of the hand: palm up, fingers towards him, level with his floor"""
    come=sm(t,T2-.35,ARR); fist=sm(t,SHUT,SHUT+1.3); 
    x=ks(t,[(T2-.35,980.),(ARR,-62.),(NEAR,-62.),(NEAR+.75,-176.),(GO,-176.),(OUT,1120.)]); y=ks(t,[(T2-.35,470.),(ARR,276.),(GO,276.),(OUT,560.)])
    n=uni(np.array([.02,.84,-.54])+np.array([.25,-.05,.0])*(1-come)); d=uni(np.array([-1.,.02-.10*(1-come),-.06])); R=C.aim_(d,n)
    op=np.array([[3,7,9],[1,6,8],[2,8,10],[6,11,13]],float); hf=np.array([[16,26,20],[20,32,24],[24,36,26],[28,40,30]],float); sh=np.array([[62,78,52],[66,82,54],[70,84,56],[74,86,58]],float)
    c=op*come+hf*(1-come); c=c+(sh-c)*fist; th=np.array([40.,6.,8.])*come+np.array([28.,20.,20.])*(1-come); th=th+(np.array([14.,52.,44.])-th)*fist
    B=C.handpose(R@Sc(HS),op,th,1.); tip=(B[C.K0+6]@np.array([0,-.36,-.10,1.]))[:3]; W=np.array([x/C.FOC*Z,-y/C.FOC*Z,Z])-tip; return T(*W)@C.handpose(R@Sc(HS),c,th,1.)
def giant(t):
    """the face above: kind and curious; then its eyes sink"""
    s=2.45; sad=sm(t,LID,LID+.65); kind=sm(t,T2,T2+.6)*(1-sm(t,LID,LID+.65)); off=sm(t,GO+.1,OUT+.2); root=np.array([5.3+15.*off,-12.6-.35*sad+.6*off,22.5]); RT=T(*root)@Ry(8)@Sc(s); chest=T(0,-3.4,0)@Rx(-10)
    see=sm(t,EYE,EYE+.35); turn=sm(t,EYE+.15,EYE+1.) if t<T1 else 1.          # first the eyes, then the head
    wide=(1-see)*.50
    H=headto(RT,chest,uni(np.array([.22-.58*turn,.03-.16*turn-.05*sad,-1.])),-8.*turn-2.*sad); P=pose(RT,chest=chest,headM=T(0,3.4,0)@H,lid=.06+.56*sad+wide,brow=(4*kind+13*sad,-4*kind-13*sad),browup=.10*kind+.05*sad+(.12*see if t<T1 else 0.),look=tuple(ks(t,[(EYE,(.09,.02)),(EYE+.3,(-.14,-.12)),(LID,(-.14,-.12)),(LID+.65,(-.10,-.16))])),wheel=0.,arms=[dict(to=(-6,-3,2),pole=(-1,-.5,0)),dict(to=(6,-3,2),pole=(1,-.5,0))]); return P,kind
def headto(root,chest,f,roll=0.):
    f=uni(f); R=(Ry(math.degrees(math.atan2(-f[0],-f[2])))@Rx(math.degrees(math.asin(f[1])))@Rz(roll))[:3,:3]; K=(root@chest)[:3,:3]; K=K/np.linalg.norm(K[:,0]); m=np.eye(4); m[:3,:3]=K.T@R; return m
BACK=[(-9.8,-5.6,23.,13.,2,1,3,.13,.10),(-3.4,-5.9,18.,8.,0,-1,3,.31,.08),(9.5,-6.5,17.,11.,1,1,0,.43,.0),(2.8,-7.0,16.5,10.,4,1,3,.52,.05)]
FRONT=[(-4.0,-2.95,7.2,3.6,3,1,1,.21,-.05),(-1.6,-3.10,7.0,3.2,5,-1,3,.63,.02),(.7,-3.55,6.9,2.6,1,1,0,.72,.0),(3.7,-3.75,6.8,3.0,0,-1,2,.83,.02),(-5.0,-2.6,7.3,2.6,4,-1,2,.91,.0)]
DUST=[(-3.0,-2.6,6.2,3.4,1,1,3,.17,.10),(-1.4,-2.5,6.0,3.0,3,-1,3,.27,.14),(.3,-2.7,6.1,2.8,5,1,3,.37,.10),(-4.1,-2.4,6.1,2.6,0,1,3,.47,.12),(-2.2,-2.9,5.8,3.4,4,1,3,.57,.06)]
def draw(S,t,SKY,PAL,CPAL):
    d=S.d; I=d['I']; q=S.pp; p=step(t); k,cx,cy=view(t); cam=View(k,cx,cy); kw=dict(light=(-.62,.55,-.56),sun=(-40,8,300),hazec=((1.,.70,.32),(.95,.50,.22)),lowc=(1.,.74,.40),lw=.85,ink=(.150,.072,.048),cut=1.)
    S.shader(SKY,dict(T=t,sr=.86*k,ecl=0.,warm=.25,calm=0.,off=((-432.-cx)*k/540.,(92.+cy)*k/540.)))
    P,kind=giant(t); near_=T1<=t<T2 or T3<=t<T4 or t>=T45; it=[] if near_ else [(d['look'],P)]          # near, only he and the hand
    if kind>.02 and not near_: Q_=P.copy(); Q_[47]=P[2]@T(0,-.07*(1-kind),.30*(1-kind)); it.append((d['smile'],Q_))
    cl=np.array(BACK,'f4'); cl[:,0]+=np.array([.10,-.12,-.10,.12])*drift(t)
    if t>=T45: cl[0,1]-=1.9; cl[1,1]-=1.5          # his hand must stand before the sun, not before a white cloud
    I.nocast=set(); I.draw(cam,it,PAL,cl=cl,cpal=CPAL,bounds=((5.,-1.,22.),14.),haze=(17.,60.,.34,.10),low=(-15,-28,.5) if k<=1. else (-1e9,-1e9,0),**kw)
    S.camera(cx,cy,0,k); S.light=(-1.6,-2.); r,dy=tower(p)
    n_=1 if p<J1 else 2; kw_=dict(rot=r,tint=LUM,sat=.95); S.sprite(q['tw3'][n_],FX,FY+dy,scale=TS,anchor=(.5,267/2148),shadow=.45,shadow_off=(-10,8),shadow_blur=22,rim=.25,**kw_); S.sprite(q['fine'][n_],FX,FY+dy,scale=TS/2.5,anchor=(.5,267/900),shadow=0,**kw_)          # over it the same wall, finely drawn
    if T2<=t<OUT+.05:
        a_,b_=palm(t-1/96),palm(t+1/96); v=max(np.hypot(*np.subtract(cam.proj((a_[j]@np.array([0,-.3,0,1.]))[:3])[:2],cam.proj((b_[j]@np.array([0,-.3,0,1.]))[:3])[:2])) for j in(C.K0,C.K0+3,C.K0+9,C.K0+14)); n=min(10,1+int(v/2.4))
        for i in range(n): I.draw(cam,[(d['hand'],palm(t+((i+.5)/n-.5)/48))],PAL,acc=(i,n),bounds=((2.2,-1.2,8.),5.),haze=(0,1,0,0),low=(-1e9,-1e9,0),**{**kw,'lw':.95,'amb':.29,'kkey':.47})
    S.camera(cx,cy,0,k); stones(S,p,k); fool(S,t,p,k)
    # the clouds in front: he and the stones go down behind them
    fc=np.array(FRONT,'f4'); fc[:,0]+=np.array([.05,-.05,.06,-.05,.04])*drift(t); u=sm(t,DROP+.05,DROP+1.15)
    if u>0: du=np.array(DUST,'f4'); du[:,1]+=-2.6*(1-u)+1.12*u; du[:,3]*=.55+.55*u; fc=np.concatenate([fc,du])
    I.draw(cam,[],PAL,cl=fc,cpal=CPAL,shadow=False,haze=(0,1,0,0),low=(-1e9,-1e9,0),**{**kw,'lw':.95})
    S.camera(0,0,0,1.); S.post.update(bloom=.30,paper=.55,sat=.95,contrast=.97,lift=(.045,.030,.017),vig=.34,grain=.018,sharpen=.10)
# ---- the Fool: three faces in the whole scene. shock | worry | shock
X0=-318.; XB=X0-92.
CHEST=dict(jx=335,jy=70,tl=12,ha=8,dR=430,dL=270,sR=1)             # the Compass pressed against him, both fists closed round it
OUT_=dict(jx=-62,jy=70,tl=-20,ha=6,dR=285,dL=455,sR=-1)       # held out before his face, alone against the sky
B=[dict(t=0,x=X0,face='shock',pose=dict(**KN,torso=6,head=-4),**CHEST),                                                    # on his knees, both arms round it
   dict(t=J1,x=X0+14,mv=2,ant=False,face='shock',pose=dict(**KN,torso=17,head=10),**CHEST),                                # it sinks: he is thrown back, and clings
   dict(t=J2,x=X0+30,mv=2,ant=False,face='shock',pose=dict(**KN,torso=-11,head=15),**CHEST),                               # again: thrown forward
   dict(t=T2,x=X0+8,mv=1,face='shock',pose=dict(**KN,torso=3,head=2),**CHEST),                                             # something comes. He holds still
   dict(t=SEE,x=X0,mv=3,ant=False,face='worry',pose=dict(**KN,torso=13,head=-7),**CHEST),                                  # it stands there: he looks at it and shrinks back
   dict(t=LOOK,x=X0,mv=4,ant=False,face='worry',swap={'eyes':'down'},pose=dict(**KN,torso=2,head=-20),**OUT_),             # he looks at the Compass: he holds it before him with both hands
   dict(t=HUGT,x=X0,mv=3,ant=False,face='worry',pose=dict(**KN,torso=12,head=-9),**{**CHEST,'jx':345,'jy':44,'dL':250}),   # and presses it to himself; his eyes are on the hand again
   dict(t=BACK_,x=XB,mv=6,ant=False,face='worry',pose=dict(**KN,torso=15,head=-5),**{**CHEST,'jx':345,'jy':44,'dL':250}),  # two steps back on his knees
   dict(t=TURN,x=XB,mv=4,ant=False,face='worry',pose=dict(**KN,torso=-9,head=8),**{**CHEST,'jx':345,'jy':44,'dL':250}),    # his shoulder to the hand; he looks back at it
   dict(t=T45,x=XB+14,mv=1,ant=False,face='worry',pose=dict(**KN,torso=-4,head=4),**CHEST),                              # alone: he looks after it
   dict(t=CR,x=XB+22,mv=2,ant=False,face='shock',pose=dict(**KN,torso=13,head=8),**CHEST),                                 # the tower cracks
   dict(t=REACH,x=XB+62,mv=3,ant=False,face='shock',pose=dict(legL=74,shinL=-140,legR=4,shinR=-92,torso=-19,head=12,armL=98,foreLo=18),jx=345,jy=80,tl=16,ha=9,dR=300,dL=230,sR=1),          # his open hand, after the hand that is gone
   dict(t=DROP,x=XB+62,mv=6,ant=False,face='shock',pose=dict(legL=54,shinL=-60,legR=-8,shinR=-50,torso=-8,head=14,armL=160,foreLo=18),jx=345,jy=80,tl=26,ha=13,dR=300,dL=230,sR=1)]
STEP_=[(.18,dict(legR=-26,shinR=10,torso=5)),(.44,dict(legR=-10,torso=3)),(.5,{}),(.62,dict(legL=24,shinL=-10,torso=5)),(.92,dict(legL=10,torso=3)),(1.,{})]          # a knee lifts, the body goes, the knee comes down: twice
FALLS=[5,20,48,90,140,200,262,312,328,334,338,346,410]   # how far he has sunk, pose by pose: slower than the stones; for half a second only his hand is left
def side(p):
    """which way body and head look (1: to the hand) and how wide they are while turning"""
    if p<NO-1e-6: return 1.,1.
    k=round((p-NO)*8)
    if k<12: return 1.,[(.42,-1.,-1.),(-.42,1.,1.)][(k//3)%2][k%3]          # no: slowly, left, right, left, right
    k=round((p-TURN)*8)
    if k<0: return 1.,1.
    if p<T45-1e-6: return [(.76,1.),(.46,1.),(-.46,1.),(-.80,1.),(-1.,1.),(-1.,.42)][k] if k<6 else (-1.,-1.)          # the whole figure turns, then the head comes back
    return 1.,1.          # he has turned round in the cut
def fool(S,t,p,k):
    a=beats(t,B); F=S.pp['f14']; x=a['x']; po=dict(a['pose']); body,head=side(p); rot=0; open_=p>=REACH-1e-6
    if NO-1e-6<=p<NO+1.625-1e-6: a['swap']={**a['swap'],'eyes':'closed'}          # he does not even look: no
    if BACK_-1e-6<=p<BACK_+.75-1e-6: u,o=STEP_[round((p-BACK_)*8)]; x=X0+(XB-X0)*u; po.update({q:po.get(q,0)+v for q,v in o.items()})
    c=(a['jx'],a['jy'],a['tl'],a['ha'],.86); arms=G.hold(c,a['dR'],a['dL'],sR=a['sR'])
    if open_: arms={q:v for q,v in arms.items() if q in('armR','foreR','handR')}
    if p>=DROP+.87: po.update({q:(0,0,0,.01,.01) for q in('earL','tasL')})          # under the clouds: nothing but the hand looks out
    po={**po,**arms}; y=floor_(x,p)+4
    if p>=DROP-1e-6: n=min(len(FALLS)-1,round((p-DROP)*8)); y=floor_(x,DROP-.125)+4+FALLS[n]; rot=-1.8*min(n,9)
    else: S.draw2d(lambda q:q.drawOval(skia.Rect.MakeXYWH(x-120,y-16,200,24),skia.Paint(Color=skia.Color(40,14,12,130),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7))),key=('kn',round(x),round(y),round(k*100)))
    G.draw(S,F,x,y,FH,po,a['face'],t=t,swap=a['swap'],open_=open_,flip=body>0,turn=abs(body),head=head,c=c,lum=LUM,rot=rot,shadow=.30,shadow_off=(-4,6),shadow_blur=8,rim=.42)
