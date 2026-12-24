"""THE SECOND HAND (version 2, 24 December): the tower gives way, the giant holds out its palm as a landing stage, he is afraid of it and hugs the Compass; the hand closes and goes; then the tower falls.
All times here are seconds of the FILM. One set of paper and one 3D set, looked at through views (zoom, centre), so near and far shots fit together. The giant is smooth, the Fool, the tower and the stones have 8 poses a second."""
from kit import *
from kit.acting import beats
from kit.puppet import mat
import numpy as np, math, skia
from ink3d import *
from gods import pose
import close as C, fool14 as G
from kit import tear as TR
from fool14 import KN
# ---- the clock of this version (6, after the first viewing of the whole film): 22 s. The short echo of the angel, that ends with the new thing: too late
import clock
TG=clock.W0                                                   # 3.0 cut to the giant's face, he and the piece of his tower beside it, the hole above him
OPEN=3.25                                                     # its eyes open: they are on the hole
EYE=3.75                                                      # they go from the hole down to him, the head follows (until 4.5)
J0=4.625                                                      # the piece of tower sinks a jerk, stones fall
T2=5.25                                                       # cut to both: the hand
ARR=6.375                                                     # the palm stands still, until 12.0
SEE=6.5                                                       # it is there: he shuffles away from it as far as he can (until 7.125)
T3=8.                                                         # cut near: he on the left, the whole open hand on the right
LOOK=8.375                                                    # he bows his head to the Compass in his arms
HUGT=9.375                                                    # he hugs it, his eyes on the hand
TURN=9.875                                                    # he turns his back to it (until 10.125); his face still looks at it
T4=10.875                                                     # cut to both
LID,SHUT,TA,GO=11.,12.,13.,13.25                              # the giant's eyes sink (until 11.65) and it only looks; the hand closes, finger by finger (until 13.2); the head turns away; both go
OUT=14.25                                                     # they are gone; the sky is empty
T45=14.375                                                    # cut: he is alone, still turned away
ROUND=14.625                                                  # he turns round, after the hand (until 15.0)
CR=15.875                                                     # the tower cracks
REACH=16.375                                                  # cut near: his face and his open hand, held from 16.75 to 18.25, while the tower sinks under him
DROP=18.25                                                    # it falls; from 18.875 only his hand is left
T5=clock.W1                                                   # 19.25 the wide view
HOLE=(-667.,-792.,100.)                                       # the tear in the sky, above him and the sun: middle and radius in paper units
def drift(t): return t-11+(4. if t<T45 else 12.)
def step(t): return math.floor(t*8+1e-6)/8
sm=lambda t,a,b:(lambda u:u*u*u*(u*(u*6-15)+10))(min(1.,max(0.,(t-a)/(b-a))))
ss=lambda t,a,b:(lambda u:u*u*(3-2*u))(min(1.,max(0.,(t-a)/(b-a))))          # a softer ease, for what must be followed with the eyes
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
    if t<T2: return .72,250.,-250.
    if t<T3: return 1.,0.,0.
    if t<T4: return 1.75,-42.,62.
    if t<T45: return 1.,0.,0.
    if t<REACH: return 1.85,-300.,72.
    return 3.,-272.,40.
# ---- the tower
def tower(p):
    """lean in degrees, how far it has sunk"""
    if p<J0: return 7.,-10.
    if p<CR: return [(15.,54.),(9.2,31.),(10.4,35.)][min(2,round((p-J0)*8))]
    if p<REACH: return [(3.5,66.),(7.6,49.),(6.4,52.)][min(2,round((p-CR)*8))]
    n=round((min(p,DROP-.125)-REACH)*8); a,b=6.4-.25*n,52+3.*n          # it sinks under him, slowly
    if p<DROP: return a,b
    u=p-DROP+.125; return a-22*u**1.4,b+520*u*u
def floor_(x,p): r,d=tower(p); return FY+d+34*TS+(x-FX)*math.tan(math.radians(r))
def tpt(p,px,py):
    r,d=tower(p); a=math.radians(r); u,v=(px-567)*TS,(py-267)*TS; return FX+u*math.cos(a)-v*math.sin(a),FY+d+u*math.sin(a)+v*math.cos(a)
# what breaks off: when, where on the tower (its own pixels), speed, width in paper units, picture (c0, c1: the wall itself; numbers: rub0..5, lumps of its wall)
FALL=[(J0,(1010,430),(90,-30),230*TS,'c1'),(J0,(980,560),(60,-10),220*TS,0),(J0+.125,(90,540),(-50,0),180*TS,1),(J0+.25,(820,640),(20,0),150*TS,3),
 (CR,(1010,560),(70,0),200*TS,0),(CR+.125,(100,560),(-60,0),170*TS,3),(CR+.25,(760,640),(30,0),120*TS,4),(REACH+.5,(900,330),(60,-10),130*TS,5),(REACH+1.125,(180,330),(-40,-10),140*TS,1),(DROP,(980,470),(120,-70),250*TS,0),(DROP+.125,(60,420),(-130,-50),210*TS,1),(DROP+.125,(250,90),(-80,-110),150*TS,3),(DROP+.25,(1040,240),(160,-80),170*TS,4),(DROP+.375,(330,40),(-100,-70),160*TS,5)]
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
    come=sm(t,T2-.35,ARR); fist=np.array([[ss(t,SHUT+.12*(3-i),SHUT+.12*(3-i)+.85)] for i in range(4)]); g=max(0.,t-GO)          # the little finger first, the index last
    x=ks(t,[(T2-.35,980.),(ARR,-120.)])+1350*g*g; y=ks(t,[(T2-.35,470.),(ARR,276.)])+150*g*g
    n=uni(np.array([.02,.84,-.54])+np.array([.25,-.05,.0])*(1-come)); d=uni(np.array([-1.,.02-.10*(1-come),-.06])); R=C.aim_(d,n)
    op=np.array([[3,7,9],[1,6,8],[2,8,10],[6,11,13]],float); hf=np.array([[16,26,20],[20,32,24],[24,36,26],[28,40,30]],float); sh=np.array([[62,78,52],[66,82,54],[70,84,56],[74,86,58]],float)
    c=op*come+hf*(1-come); c=c+(sh-c)*fist; th=np.array([40.,6.,8.])*come+np.array([28.,20.,20.])*(1-come); th=th+(np.array([14.,52.,44.])-th)*ss(t,SHUT+.4,SHUT+1.225)
    B=C.handpose(R@Sc(HS),op,th,1.); tip=(B[C.K0+6]@np.array([0,-.36,-.10,1.]))[:3]; W=np.array([x/C.FOC*Z,-y/C.FOC*Z,Z])-tip; return T(*W)@C.handpose(R@Sc(HS),c,th,1.)
HOUSES=[(0,-760.,470.,16.,5.,.95),(1,120.,500.,-14.,-6.,.90)]          # the houses of the city between which the piece of tower stands wedged: which, x, y of the roof level, turn, tilt, size
def giant(t):
    """the face above: kind and curious; then its eyes sink"""
    s=2.45; sad=sm(t,LID,LID+.65); kind=sm(t,T2,T2+.6)*(1-sm(t,LID,LID+.65)); aw=ss(t,TA,TA+.75); g=max(0.,t-GO-.15); root=np.array([5.3+15.5*g*g,-12.6-.35*sad-.5*aw,22.5]); RT=T(*root)@Ry(8)@Sc(s); chest=T(0,-3.4,0)@Rx(-10)
    see=sm(t,OPEN,OPEN+.3); turn=sm(t,EYE+.125,EYE+.75)          # first the eyes, then the head
    wide=(1-see)*.50
    H=headto(RT,chest,uni(np.array([-.40+.04*turn+.98*aw,.24-.37*turn-.05*sad-.16*aw,-1.])),6.-14.*turn-2.*sad+12.*aw); P=pose(RT,chest=chest,headM=T(0,3.4,0)@H,lid=.06+.15*kind+.56*sad+wide,brow=(8*kind+15*sad,-8*kind-15*sad),browup=.08*kind+.05*sad+(.12*see if t<T2 else 0.),look=tuple(ks(t,[(EYE,(-.13,.10)),(EYE+.25,(-.14,-.13)),(LID,(-.14,-.12)),(LID+.65,(-.12,-.15)),(TA,(-.12,-.15)),(TA+.5,(.02,-.16))])),wheel=0.,arms=[dict(to=(-6,-3,2),pole=(-1,-.5,0)),dict(to=(6,-3,2),pole=(1,-.5,0))]); return P,kind
def headto(root,chest,f,roll=0.):
    f=uni(f); R=(Ry(math.degrees(math.atan2(-f[0],-f[2])))@Rx(math.degrees(math.asin(f[1])))@Rz(roll))[:3,:3]; K=(root@chest)[:3,:3]; K=K/np.linalg.norm(K[:,0]); m=np.eye(4); m[:3,:3]=K.T@R; return m
BACK=[(-9.8,-5.6,23.,13.,2,1,3,.13,.10),(-3.4,-5.9,18.,8.,0,-1,3,.31,.08),(9.5,-6.5,17.,11.,1,1,0,.43,.0),(2.8,-7.0,16.5,10.,4,1,3,.52,.05)]
FRONT=[(-4.0,-2.95,7.2,3.6,3,1,1,.21,-.05),(-1.6,-3.10,7.0,3.2,5,-1,3,.63,.02),(.7,-3.55,6.9,2.6,1,1,0,.72,.0),(3.7,-3.75,6.8,3.0,0,-1,2,.83,.02),(-5.0,-2.6,7.3,2.6,4,-1,2,.91,.0)]
DUST=[(-3.0,-2.6,6.2,3.4,1,1,3,.17,.10),(-1.4,-2.5,6.0,3.0,3,-1,3,.27,.14),(.3,-2.7,6.1,2.8,5,1,3,.37,.10),(-4.1,-2.4,6.1,2.6,0,1,3,.47,.12),(-2.2,-2.9,5.8,3.4,4,1,3,.57,.06)]
def draw(S,t,SKY,PAL,CPAL):
    d=S.d; I=d['I']; q=S.pp; p=step(t); k,cx,cy=view(t); cam=View(k,cx,cy); kw=dict(light=(-.62,.55,-.56),sun=(-40,8,300),hazec=((1.,.70,.32),(.95,.50,.22)),lowc=(1.,.74,.40),lw=.85,ink=(.150,.072,.048),cut=1.)
    if t<T2: PAL=[*PAL]; PAL[1]=[*PAL[1][:3],(.435,.64,.58),PAL[1][4]]          # his lit stones stay blue-green when he looks up
    S.shader(SKY,dict(T=t,sr=.86*k,ecl=0.,warm=.25,calm=0.,off=((-432.-cx)*k/540.,(92.+cy)*k/540.)))
    if t<T2: S.camera(cx,cy,0,k); TR.small(S,*HOLE,t,amb=(.86,.70,.58))
    P,kind=giant(t); near_=T3<=t<T4 or t>=T45 or t>OUT+.15; it=[] if near_ else [(d['look'],P)]          # near, only he and the hand
    if kind>.02 and not near_: Q_=P.copy(); Q_[47]=P[2]@T(0,-.07*(1-kind),.30*(1-kind)); it.append((d['smile'],Q_))
    cl=np.array(BACK,'f4'); cl[:,0]+=np.array([.10,-.12,-.10,.12])*drift(t)
    if t>=T45: cl[0,1]-=1.9; cl[1,1]-=1.5          # his hand must stand before the sun, not before a white cloud
    it+=[(d['blk'][i],[T((x+330.-330.)/C.FOC*13.,-y/C.FOC*13.,13.)@Ry(r_)@Rz(q_)@Sc(s_)]) for i,x,y,r_,q_,s_ in HOUSES]
    I.nocast=set(); I.draw(cam,it,PAL,cl=cl,cpal=CPAL,bounds=((5.,-1.,22.),14.),haze=(17.,60.,.34,.10),low=(-15,-28,.5) if k<=1. else (-1e9,-1e9,0),**kw)
    S.camera(cx,cy,0,k); S.light=(-1.6,-2.); r,dy=tower(p)
    n_=1 if p<J0 else 2; kw_=dict(rot=r,tint=LUM,sat=.95,opacity=1. if p<DROP+.74 else 0.); S.sprite(q['tw3'][n_],FX,FY+dy,scale=TS,anchor=(.5,267/2148),shadow=.45,shadow_off=(-10,8),shadow_blur=22,rim=.25,**kw_); S.sprite(q['fine'][n_],FX,FY+dy,scale=TS/2.5,anchor=(.5,267/900),shadow=0,**kw_)          # over it the same wall, finely drawn
    if T2<=t<OUT:
        sh=1/48 if t<SHUT else 1/120; a_,b_=palm(t-sh/2),palm(t+sh/2); v=max(np.hypot(*np.subtract(cam.proj((a_[j]@np.array([0,-.3,0,1.]))[:3])[:2],cam.proj((b_[j]@np.array([0,-.3,0,1.]))[:3])[:2])) for j in(C.K0,C.K0+3,C.K0+9,C.K0+14)); n=min(10,1+int(v/2.4))
        for i in range(n): I.draw(cam,[(d['hand'],palm(t+((i+.5)/n-.5)*sh))],PAL,acc=(i,n),bounds=((2.2,-1.2,8.),5.),haze=(0,1,0,0),low=(-1e9,-1e9,0),**{**kw,'lw':.95,'amb':.29,'kkey':.47})
    S.camera(cx,cy,0,k); stones(S,p,k); fool(S,t,p,k)
    # the clouds in front: he and the stones go down behind them
    fc=np.array(FRONT,'f4'); fc[:,0]+=np.array([.05,-.05,.06,-.05,.04])*drift(t); u=ss(t,DROP+.05,DROP+.75)
    if u>0: du=np.array(DUST,'f4'); du[:,1]+=-2.6*(1-u)+.96*u; du[:,0]-=.22; du[:,3]*=.55+.55*u; fc=np.concatenate([fc,du])
    I.draw(cam,[],PAL,cl=fc,cpal=CPAL,shadow=False,haze=(0,1,0,0),low=(-1e9,-1e9,0),**{**kw,'lw':.95})
    S.camera(0,0,0,1.); S.post.update(bloom=.30,paper=.55,sat=.95,contrast=.97,lift=(.045,.030,.017),vig=.34,grain=.018,sharpen=.10)
# ---- the Fool: three faces in the whole scene. shock | worry | shock
X0=-318.; XB=X0-128.
CHEST=dict(jx=335,jy=70,tl=12,ha=8,dR=430,dL=270,sR=1)             # the Compass pressed against him, both fists closed round it
SEEN=dict(jx=150,jy=92,tl=-3,ha=8,dR=430,dL=270,sR=1)               # a hand's breadth before him, under his eyes
CHEEK=dict(jx=352,jy=20,tl=13,ha=8,dR=430,dL=250,sR=1)             # his cheek against it
B=[dict(t=0,x=X0,face='shock',pose=dict(**KN,torso=8,head=2),**CHEST),                                                     # he has just come down: on his knees, both arms round the Compass
   dict(t=J0,x=X0+22,mv=2,ant=False,face='shock',pose=dict(**KN,torso=-9,head=12),**CHEST),                                # the jerk
   dict(t=T2,x=X0+22,mv=1,face='shock',pose=dict(**KN,torso=2,head=2),**CHEST),                                            # something comes. He holds still
   dict(t=SEE,x=XB,mv=5,ant=False,face='worry',pose=dict(**KN,torso=17,head=-8),**CHEST),                                  # it stands there: he shuffles away from it, as far as he can, and leans away
   dict(t=LOOK,x=XB,mv=3,ant=False,face='worry',swap={'eyes':'down'},pose=dict(**KN,torso=1,head=-25),**SEEN),             # he bows his head to the Compass in his arms
   dict(t=HUGT,x=XB,mv=3,ant=False,face='worry',pose=dict(**KN,torso=17,head=-15),**CHEEK),                                # and hugs it; his eyes are on the hand again
   dict(t=TURN,x=XB,mv=3,ant=False,face='worry',pose=dict(**KN,torso=-9,head=8),**CHEEK),                                  # his back to the hand; he looks at it over his shoulder
   dict(t=ROUND,x=XB+46,mv=4,ant=False,face='worry',pose=dict(**KN,torso=-13,head=2),**CHEST),                             # it is gone: he turns round and leans after it
   dict(t=CR,x=XB+30,mv=2,ant=False,face='shock',pose=dict(**KN,torso=14,head=8),**CHEST),                                 # the tower cracks
   dict(t=REACH,x=XB+70,mv=3,ant=False,face='shock',pose=dict(legL=74,shinL=-140,legR=4,shinR=-92,torso=-19,head=12,armL=98,foreLo=18),jx=345,jy=80,tl=16,ha=9,dR=300,dL=230,sR=1),          # his open hand, after the hand that is gone
   dict(t=DROP,x=XB+70,mv=4,ant=False,face='shock',pose=dict(legL=54,shinL=-60,legR=-8,shinR=-50,torso=-8,head=14,armL=166,foreLo=10),jx=345,jy=80,tl=26,ha=13,dR=300,dL=230,sR=1)]
FALLS=[8,46,122,222,304,322,328,331]   # how far he has sunk, pose by pose: slower than the stones; in the end only his hand is left
def side(p):
    """which way body and head look (1: to the hand) and how wide they are while turning. Never narrower than three quarters: no strips. He turns ONCE from the hand, and once after it"""
    if p<TURN-1e-6: return 1.,1.
    if p<ROUND+.125-1e-6: k=round((p-TURN)*8); return [(.74,1.),(-.74,-1.)][k] if k<2 else (-1. if p<ROUND-1e-6 else -.74,-1.)          # the body turns; the face stays on the hand
    return (.74 if p<ROUND+.25-1e-6 else 1.),1.          # and round again, after the hand that is gone
def fool(S,t,p,k):
    a=beats(t,B); F=S.pp['f14']; x=a['x']; po=dict(a['pose']); body,head=side(p); rot=0; open_=p>=REACH-1e-6
    if SEE-1e-6<=p<SEE+.625-1e-6: n=round((p-SEE)*8); x=[X0+10,X0-50,X0-60,X0-108,XB][n]; q=[(-20,14),(6,-4),(0,0),(-20,14),(6,-4)][n]; po['legR']=po.get('legR',0)+q[0]; po['shinR']=po.get('shinR',0)+q[1]          # two pushes backwards on his knees
    c=(a['jx'],a['jy'],a['tl'],a['ha'],.86); arms=G.hold(c,a['dR'],a['dL'],sR=a['sR'])
    if open_: arms={q:v for q,v in arms.items() if q in('armR','foreR','handR')}
    if p>=DROP+.62: po.update({q:(0,0,0,.01,.01) for q in('head','earL','tasL','earR','tasR','crest','crown')})          # under the clouds: nothing but the hand looks out
    po={**po,**arms}; y=floor_(x,p)+4
    if p>=DROP-1e-6: n=min(len(FALLS)-1,round((p-DROP)*8)); y=floor_(x,DROP-.125)+4+FALLS[n]; rot=-1.8*min(n,3)
    else: S.draw2d(lambda q:q.drawOval(skia.Rect.MakeXYWH(x-120,y-16,200,24),skia.Paint(Color=skia.Color(40,14,12,130),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7))),key=('kn',round(x),round(y),round(k*100)))
    G.draw(S,F,x,y,FH,po,a['face'],t=t,swap=a['swap'],open_=open_,flip=body>0,turn=abs(body),head=head,c=c,lum=LUM,rot=rot,shadow=0,rim=.42)          # no soft shadow round him: on the white sun it turned into a yellow smear
