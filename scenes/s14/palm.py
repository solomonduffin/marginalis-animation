"""THE SECOND HAND (version 2, 24 December): the tower gives way, the giant holds out its palm as a landing stage, he is afraid of it and hugs the Compass; the hand closes and goes; then the tower falls.
All times here are seconds of the FILM. One set of paper and one 3D set, looked at through views (zoom, centre), so near and far shots fit together. The giant is smooth, the Fool, the tower and the stones have 8 poses a second."""
from kit import *
from kit.acting import beats
from kit.puppet import mat
import numpy as np, math, skia
from ink3d import *
from gods import pose
import close as C, fool14 as G
from fool14 import KN,HUG,ONE
# ---- the clock of this version
T1,T2,T3,T4,T45,T5=5.5,7.875,11.5,16.875,19.75,22.5       # cuts: near | the hand | he and the palm | the hand goes | alone, the tower falls | the wide view
J1,J2=6.0,6.875                                               # the two jerks
ARR,NEAR,LID,SHUT,GO,OUT=9.625,15.625,17.,17.45,18.3,20.    # the palm stands still; comes a little nearer; the giant's eyes sink; the hand closes; it goes; it is gone
CR,REACH,DROP=20.25,20.5,21.375                            # the tower cracks; his hand; it falls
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
    if t<T2: return 1.78,-250.,118.
    if t<T3: return 1.,0.,0.
    if t<T4: return 2.6,-157.,68.
    if t<T45: return 1.,0.,0.
    return 1.6,-235.,85.
# ---- the tower
def tower(p):
    """lean in degrees, how far it has sunk"""
    if p<J1: return 4.,0.
    if p<J2: return [(8.5,15.),(6.6,12.),(7.4,13.)][min(2,round((p-J1)*8))]
    if p<CR: return [(12.5,34.),(9.6,29.),(10.6,31.)][min(2,round((p-J2)*8))] if p<J2+.4 else (10.,30.)
    if p<DROP: return [(5.,44.),(7.,40.),(6.4,41.)][min(2,round((p-CR)*8))]
    u=p-DROP+.125; return 6.4-26*u**1.4,41+560*u*u
def floor_(x,p): r,d=tower(p); return FY+d+34*TS+(x-FX)*math.tan(math.radians(r))
def tpt(p,px,py):
    r,d=tower(p); a=math.radians(r); u,v=(px-567)*TS,(py-267)*TS; return FX+u*math.cos(a)-v*math.sin(a),FY+d+u*math.sin(a)+v*math.cos(a)
# what breaks off: when, where on the tower (its own pixels), speed, width in paper units, picture (c0, c1: the wall itself; 0-2: single stones)
FALL=[(J1,(990,155),(70,-30),236*TS,'c0'),(J1+.125,(960,420),(46,0),60,0),(J1+.25,(120,470),(-40,0),52,1),(J2,(1071,350),(60,-20),124*TS,'c1'),(J2+.125,(800,640),(20,0),70,2),(J2+.25,(1000,560),(70,0),48,1),
 (CR,(1010,560),(70,0),74,0),(CR+.125,(150,560),(-60,0),66,2),(CR+.375,(700,600),(30,0),56,1),(DROP,(980,470),(110,-60),92,0),(DROP+.125,(60,420),(-120,-40),86,2),(DROP+.125,(250,90),(-70,-90),70,1),(DROP+.25,(1040,240),(150,-70),62,0),(DROP+.375,(330,40),(-90,-60),60,1)]
def stones(S,p,k):
    q=S.pp
    for i,(t0,at,(vx,vy),w,im) in enumerate(FALL):
        u=p-t0
        if u<-1e-6 or (t0<T2)!=(p<T2): continue
        x,y=tpt(t0,*at); x+=vx*u; y+=vy*u+620*u*u
        if y>620: continue
        img=q['ch'][int(im[1])] if isinstance(im,str) else q['stone'][im]; S.sprite(img,x,y,w=w,rot=u*(95 if i%2 else -80)+(0 if isinstance(im,str) else 40*i),anchor=(.5,.5),tint=LUM,sat=.95,shadow=.5,shadow_off=(-5,7),shadow_blur=8,rim=.3)
LUM=(1.06,.98,.86)
def setup(S):
    d=S.pp; G.load(S); d['twr']=[S.tex(f'assets/cut/s14/{n}.png') for n in('tower_broken','tower_b1','tower_b2')]; d['ch']=[S.tex(f'assets/cut/s14/chunk{i}.png') for i in(0,1)]
# ---- the giant and its hand
Z=8.; HS=2.5
def palm(t):
    """the matrices of the hand: palm up, fingers towards him, level with his floor"""
    come=sm(t,T2-.35,ARR); fist=sm(t,SHUT,SHUT+1.35); near=sm(t,NEAR,NEAR+.9)
    x=ks(t,[(T2-.35,980.),(ARR,-62.),(NEAR,-62.),(NEAR+.9,-122.),(GO,-122.),(OUT,1080.)]); y=ks(t,[(T2-.35,470.),(ARR,276.),(GO,276.),(OUT,560.)])
    n=uni(np.array([.02,.84,-.54])+np.array([.25,-.05,.0])*(1-come)); d=uni(np.array([-1.,.02-.10*(1-come),-.06])); R=C.aim_(d,n)
    op=np.array([[3,7,9],[1,6,8],[2,8,10],[6,11,13]],float); hf=np.array([[16,26,20],[20,32,24],[24,36,26],[28,40,30]],float); sh=np.array([[62,78,52],[66,82,54],[70,84,56],[74,86,58]],float)
    c=op*come+hf*(1-come); c=c+(sh-c)*fist; th=np.array([40.,6.,8.])*come+np.array([28.,20.,20.])*(1-come); th=th+(np.array([14.,52.,44.])-th)*fist
    B=C.handpose(R@Sc(HS),op,th,1.); tip=(B[C.K0+6]@np.array([0,-.36,-.10,1.]))[:3]; W=np.array([x/C.FOC*Z,-y/C.FOC*Z,Z])-tip; return T(*W)@C.handpose(R@Sc(HS),c,th,1.)
def giant(t):
    """the face above: kind and curious; then its eyes sink"""
    s=2.45; sad=sm(t,LID,LID+.9); kind=sm(t,T2,T2+.6)*(1-sm(t,LID,LID+.9)); off=sm(t,18.5,21.2); root=np.array([5.3+6.5*off,-12.6-.35*sad+.8*off,22.5]); RT=T(*root)@Ry(8)@Sc(s); chest=T(0,-3.4,0)@Rx(-10)
    H=headto(RT,chest,uni(np.array([-.36,-.13-.05*sad,-1.])),-8.-2.*sad); P=pose(RT,chest=chest,headM=T(0,3.4,0)@H,lid=.06+.48*sad,brow=(4*kind+13*sad,-4*kind-13*sad),browup=.10*kind+.05*sad,look=tuple(ks(t,[(LID,(-.14,-.12)),(LID+.9,(-.10,-.16))])),wheel=0.,arms=[dict(to=(-6,-3,2),pole=(-1,-.5,0)),dict(to=(6,-3,2),pole=(1,-.5,0))]); return P,kind
def headto(root,chest,f,roll=0.):
    f=uni(f); R=(Ry(math.degrees(math.atan2(-f[0],-f[2])))@Rx(math.degrees(math.asin(f[1])))@Rz(roll))[:3,:3]; K=(root@chest)[:3,:3]; K=K/np.linalg.norm(K[:,0]); m=np.eye(4); m[:3,:3]=K.T@R; return m
BACK=[(-9.8,-5.6,23.,13.,2,1,3,.13,.10),(-3.4,-5.9,18.,8.,0,-1,3,.31,.08),(9.5,-6.5,17.,11.,1,1,0,.43,.0),(2.8,-7.0,16.5,10.,4,1,3,.52,.05)]
FRONT=[(-4.0,-2.95,7.2,3.6,3,1,1,.21,-.05),(-1.6,-3.10,7.0,3.2,5,-1,3,.63,.02),(.7,-3.55,6.9,2.6,1,1,0,.72,.0),(3.7,-3.75,6.8,3.0,0,-1,2,.83,.02),(-5.0,-2.6,7.3,2.6,4,-1,2,.91,.0)]
DUST=[(-3.0,-2.6,6.2,3.4,1,1,3,.17,.10),(-1.4,-2.5,6.0,3.0,3,-1,3,.27,.14),(.3,-2.7,6.1,2.8,5,1,3,.37,.10),(-4.1,-2.4,6.1,2.6,0,1,3,.47,.12),(-2.2,-2.9,5.8,3.4,4,1,3,.57,.06)]
def draw(S,t,SKY,PAL,CPAL):
    d=S.d; I=d['I']; q=S.pp; p=step(t); k,cx,cy=view(t); cam=View(k,cx,cy); kw=dict(light=(-.62,.55,-.56),sun=(-40,8,300),hazec=((1.,.70,.32),(.95,.50,.22)),lowc=(1.,.74,.40),lw=.85,ink=(.150,.072,.048),cut=1.)
    S.shader(SKY,dict(T=t,sr=.86*k,ecl=0.,warm=.25,calm=0.,off=((-432.-cx)*k/540.,(92.+cy)*k/540.)))
    P,kind=giant(t); near_=T1<=t<T2 or T3<=t<T4; it=[] if near_ else [(d['look'],P)]          # near, only he and the hand
    if kind>.02 and not near_: Q_=P.copy(); Q_[47]=P[2]@T(0,-.07*(1-kind),.30*(1-kind)); it.append((d['smile'],Q_))
    cl=np.array(BACK,'f4'); cl[:,0]+=np.array([.10,-.12,-.10,.12])*(t-11)
    I.nocast=set(); I.draw(cam,it,PAL,cl=cl,cpal=CPAL,bounds=((5.,-1.,22.),14.),haze=(17.,60.,.34,.10),low=(-15,-28,.5) if k==1. else (-1e9,-1e9,0),**kw)
    S.camera(cx,cy,0,k); S.light=(-1.6,-2.); r,dy=tower(p)
    S.sprite(q['twr'][0 if p<J1 else 1 if p<J2 else 2],FX,FY+dy,scale=TS,anchor=(.5,267/2148),rot=r,tint=LUM,sat=.95,shadow=.45,shadow_off=(-10,8),shadow_blur=22,rim=.25)
    if T2<=t<OUT+.05:
        a_,b_=palm(t-1/96),palm(t+1/96); v=max(np.hypot(*np.subtract(cam.proj((a_[j]@np.array([0,-.3,0,1.]))[:3])[:2],cam.proj((b_[j]@np.array([0,-.3,0,1.]))[:3])[:2])) for j in(C.K0,C.K0+3,C.K0+9,C.K0+14)); n=min(10,1+int(v/2.4))
        for i in range(n): I.draw(cam,[(d['hand'],palm(t+((i+.5)/n-.5)/48))],PAL,acc=(i,n),bounds=((2.2,-1.2,8.),5.),haze=(0,1,0,0),low=(-1e9,-1e9,0),**{**kw,'lw':.95,'amb':.29,'kkey':.47})
    S.camera(cx,cy,0,k); stones(S,p,k); fool(S,t,p,k)
    # the clouds in front: he and the stones go down behind them
    fc=np.array(FRONT,'f4'); fc[:,0]+=np.array([.05,-.05,.06,-.05,.04])*(t-11); u=sm(t,DROP+.1,T5+.3)
    if u>0: du=np.array(DUST,'f4'); du[:,1]+=-2.6*(1-u)+.25*u; du[:,3]*=.55+.55*u; fc=np.concatenate([fc,du])
    I.draw(cam,[],PAL,cl=fc,cpal=CPAL,shadow=False,haze=(0,1,0,0),low=(-1e9,-1e9,0),**{**kw,'lw':.95})
    S.camera(0,0,0,1.); S.post.update(bloom=.30,paper=.55,sat=.95,contrast=.97,lift=(.045,.030,.017),vig=.34,grain=.018,sharpen=.10)
# ---- the Fool: three faces in the whole scene. shock | worry | shock
X0=-318.
HOLD=dict(**KN,**ONE,armL=30,foreL=74,foreLo=74)               # one hand off the Compass, open
B=[dict(t=0,x=X0,face='shock',pose=dict(**KN,**HUG,torso=4,head=-4,foreLo=-112)),                                          # on his knees, both arms round it
   dict(t=J1,x=X0+16,mv=2,ant=False,face='shock',pose=dict(**KN,**HUG,torso=16,head=10,foreLo=-112)),                      # it sinks: he is thrown back, and clings
   dict(t=J2,x=X0+34,mv=2,ant=False,face='shock',pose=dict(**KN,**HUG,torso=-10,head=16,foreLo=-112)),                    # again: thrown forward
   dict(t=T2,x=X0+10,mv=1,face='shock',pose=dict(**KN,**HUG,torso=4,head=2,foreLo=-112)),                                 # something comes. He holds still
   dict(t=ARR+.375,x=X0,mv=3,face='worry',show=('open',),pose=dict(**HOLD,torso=0,head=4)),                                 # it stands there: he looks at it, one hand off the Compass
   dict(t=T3,x=X0,mv=1,face='worry',show=('open',),pose=dict(**HOLD,torso=0,head=4)),                                      # near: he looks at the palm
   dict(t=12.5,x=X0,mv=3,face='worry',swap={'eyes':'down'},show=('open',),pose=dict(**{**HOLD,'armL':18,'foreLo':84,'foreL':84},torso=-4,head=-17)),   # he looks at the Compass
   dict(t=13.5,x=X0-100,mv=5,face='worry',show=(),pose=dict(**KN,**HUG,torso=9,head=0,foreLo=-112)),                     # he backs away from the hand, and puts both arms round it
   dict(t=14.5,x=X0-100,mv=2,ant=False,face='worry',show=('back',),pose=dict(**KN,**HUG,torso=9,head=6,foreLo=-112)),        # no
   dict(t=15.,x=X0-100,mv=2,ant=False,face='worry',show=(),pose=dict(**KN,**HUG,torso=9,head=-2,foreLo=-112)),
   dict(t=15.5,x=X0-100,mv=2,ant=False,face='worry',show=('back',),pose=dict(**KN,**HUG,torso=9,head=6,foreLo=-112)),        # no
   dict(t=16.125,x=X0-104,mv=3,ant=False,face='worry',show=('left','back'),pose=dict(**KN,**HUG,torso=-13,head=10,foreLo=-112)),       # it comes nearer: he turns his shoulder to it, and looks at it over the shoulder
   dict(t=CR,x=X0-60,mv=2,ant=False,face='shock',show=(),pose=dict(**KN,**HUG,torso=14,head=8,foreLo=-112)),                # the tower cracks
   dict(t=REACH,x=X0-20,mv=3,face='shock',show=('open',),pose=dict(legL=74,shinL=-140,legR=4,shinR=-92,**ONE,armL=108,foreL=0,foreLo=0,torso=-20,head=12)),          # his open hand, after the hand that is gone
   dict(t=DROP,x=X0-20,mv=6,ant=False,face='shock',show=('open',),pose=dict(legL=54,shinL=-60,legR=-8,shinR=-50,**ONE,armL=140,foreL=8,foreLo=8,torso=-8,head=14))]
def fool(S,t,p,k):
    a=beats(t,B); sh=a['show']; F=S.pp['f14']; x=a['x']; y=floor_(x,p)+4; stand=True; rot=0
    if p>=DROP: u=p-DROP+.125; y=floor_(x,DROP-.125)+4+400*u*u; x-=20*u; rot=-20*u          # he hangs in the air a moment longer than the stones
    x_=x; edge=0.
    if y>1100: return
    if p<DROP: S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(x_-120,y-16,200,24),skia.Paint(Color=skia.Color(40,14,12,130),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7))),key=('kn',round(x_),round(y),round(k*100)))
    G.draw(S,F,x,y,FH,a['pose'],a['face'],t=t,swap=a['swap'],open_='open' in sh,flip='left' not in sh,back='back' in sh,lum=LUM,rot=rot,stand=stand,shadow=.30,shadow_off=(-4,6),shadow_blur=8,rim=.42)
