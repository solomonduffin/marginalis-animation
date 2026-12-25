"""THE SECOND HAND (version 7, 24 December): the giant holds out its palm as a landing stage; his floor breaks: he needs that hand; but to take it he would have to let go of the Compass, and he presses it to his breast, his eyes shut; the hand closes and goes; then he reaches after it, and the tower falls.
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
# ---- the clock of this version (7, after the second viewing of the whole film): 21 s. He needs the hand, and he does not let go of the Compass; and then, too late, he stretches out his own
import clock,json,him as Q
TG=clock.W0                                                   # 3.0 cut to the giant's face, he and the piece of his tower beside it, the hole above him
OPEN=3.25                                                     # its eyes open: they are on the hole
EYE=3.75                                                      # they go from the hole down to him, the head follows (until 4.5)
J0=4.625                                                      # the piece of tower sinks a jerk, stones fall
T2=5.25                                                       # cut to both: the hand
ARR=6.375                                                     # the palm stands still, until SHUT
CRK=6.875                                                     # a crack runs through the floor beside him: three poses, open from 7.125
BRK=7.375                                                     # that side of the tower falls away, the rest sinks a jerk, dust
HOPE=8.                                                       # he looks up at the hand
T3=8.5                                                        # cut close: HE, the Compass, the edge of the palm. He looks at the palm
LOOK=9.5                                                      # he looks down at the Compass; it flashes (9.875-10.375)
HUGT=10.75                                                    # he presses it to his breast with both arms, his eyes shut (there at 11.125)
T4=12.5                                                       # cut to both
LID,SHUT,TA,GO=12.625,13.375,14.25,14.5                       # the giant's eyes sink (until 13.2); the hand closes, finger by finger (until 14.6); the head turns away; both go
WAKE=14.75                                                    # he opens his eyes: it is going
REACH=15.375                                                  # they are gone. Cut near: AT ONCE his open hand goes after them; held from 15.75 to 17.25, while the tower sinks under him
DROP=17.25                                                    # it falls; from 17.875 only his hand is left
T5=clock.W1                                                   # 18.25 the wide view
HOLE=(-667.,-792.,100.)                                       # the tear in the sky, above him and the sun: middle and radius in paper units
def drift(t): return t-11+(4. if t<REACH else 13.)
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
    if t<T4: return CLOSE
    if t<REACH: return 1.,0.,0.
    return 3.,-196.,40.
CLOSE=(3.7,-206.,34.)                                          # he, from the waist up
CBACK=(1.2,-99.,-42.)                                         # sun, sky and clouds behind him in the close view: they are far away and do not grow with him
CHAND=(1.32,-276.,124.)                                         # the giant's hand in the close view
# ---- the tower
def tower(p):
    """lean in degrees, how far it has sunk"""
    if p<J0: return 7.,-10.
    if p<BRK: return [(15.,54.),(9.2,31.),(10.4,35.)][min(2,round((p-J0)*8))]
    if p<REACH: return [(3.5,66.),(7.6,49.),(6.4,52.)][min(2,round((p-BRK)*8))]
    n=round((min(p,DROP-.125)-REACH)*8); a,b=6.4-.25*n,52+3.*n          # it sinks under him, slowly
    if p<DROP: return a,b
    u=p-DROP+.125; return a-22*u**1.4,b+520*u*u
def floor_(x,p): r,d=tower(p); return FY+d+34*TS+(x-FX)*math.tan(math.radians(r))
def tpt(p,px,py):
    r,d=tower(p); a=math.radians(r); u,v=(px-567)*TS,(py-267)*TS; return FX+u*math.cos(a)-v*math.sin(a),FY+d+u*math.sin(a)+v*math.cos(a)
# what breaks off: when, where on the tower (its own pixels), speed, width in paper units, picture (c0, c1: the wall itself; numbers: rub0..5, lumps of its wall)
FALL=[(J0,(1010,430),(90,-30),230*TS,'c1'),(J0,(980,560),(60,-10),220*TS,0),(J0+.125,(90,540),(-50,0),180*TS,1),(J0+.25,(820,640),(20,0),150*TS,3),
 (BRK,(420,300),(-30,-50),120*TS,4),(BRK+.125,(380,560),(-70,-20),150*TS,3),(BRK+.25,(400,700),(20,0),130*TS,5),(REACH+.5,(900,330),(60,-10),130*TS,5),(REACH+1.125,(180,330),(-40,-10),140*TS,1),(DROP,(980,470),(120,-70),250*TS,0),(DROP+.125,(60,420),(-130,-50),210*TS,1),(DROP+.125,(250,90),(-80,-110),150*TS,3),(DROP+.25,(1040,240),(160,-80),170*TS,4),(DROP+.375,(330,40),(-100,-70),160*TS,5)]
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
    d=S.pp; G.load(S); d['tw3']=[S.tex(f'assets/cut/s14/{n}.png') for n in('tower_broken','tower_b1','tower_b2')]; d['fine']=[S.tex(f'assets/cut/s14/fine{i}.png') for i in(0,1,2)]; d['ch']=[S.tex(f'assets/cut/s14/chunkf{i}.png') for i in(0,1)]; d['rub']=[S.tex(f'assets/cut/s14/rub{i}.png') for i in range(6)]; Q.load(S); d['tw3'].append(S.tex('assets/cut/s14/tower_b3.png')); d['fine'].append(S.tex('assets/cut/s14/fine3.png')); d['slab']=S.tex('assets/cut/s14/slab.png'); d['crk']=[S.tex(f'assets/cut/s14/crack{i}.png') for i in(0,1,2)]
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
    d=S.d; I=d['I']; q=S.pp; p=step(t); fk,fx,fy=view(t); shut_in=T3<=t<T4; k,cx,cy=CBACK if shut_in else (fk,fx,fy); cam=View(k,cx,cy); hcam=View(*CHAND) if shut_in else cam;          # fk, fx, fy: he and his tower. k, cx, cy: everything behind them
    kw=dict(light=(-.62,.55,-.56),sun=(-40,8,300),hazec=((1.,.70,.32),(.95,.50,.22)),lowc=(1.,.74,.40),lw=.85,ink=(.150,.072,.048),cut=1.)
    if t<T2: PAL=[*PAL]; PAL[1]=[*PAL[1][:3],(.435,.64,.58),PAL[1][4]]          # his lit stones stay blue-green when he looks up
    S.shader(SKY,dict(T=t,sr=.86*k,ecl=0.,warm=.25,calm=0.,off=((-432.-cx)*k/540.,(92.+cy)*k/540.)))
    if t<T2: S.camera(cx,cy,0,k); TR.small(S,*HOLE,t,amb=(.86,.70,.58))
    P,kind=giant(t); near_=shut_in or t>=REACH; it=[] if near_ else [(d['look'],P)]          # near, only he and the hand
    if kind>.02 and not near_: Q_=P.copy(); Q_[47]=P[2]@T(0,-.07*(1-kind),.30*(1-kind)); it.append((d['smile'],Q_))
    cl=np.array(BACK,'f4'); cl[:,0]+=np.array([.10,-.12,-.10,.12])*drift(t)
    if t>=REACH: cl[0,1]-=1.9; cl[1,1]-=1.5          # his hand must stand before the sun, not before a white cloud
    it+=[(d['blk'][i],[T((x+330.-330.)/C.FOC*13.,-y/C.FOC*13.,13.)@Ry(r_)@Rz(q_)@Sc(s_)]) for i,x,y,r_,q_,s_ in HOUSES]
    I.nocast=set(); I.draw(cam,[] if shut_in else it,PAL,cl=cl,cpal=CPAL,bounds=((5.,-1.,22.),14.),haze=(17.,60.,.34,.10),low=(-15,-28,.5) if k<=1. else (-1e9,-1e9,0),**kw)
    S.camera(fx,fy,0,fk); S.light=(-1.6,-2.); r,dy=tower(p); n_=1 if p<J0 else 2 if p<BRK else 3
    if BRK-1e-6<=p<T3:          # the side of the tower that breaks away
        u=p-BRK+.125; x,y=tpt(BRK-.125,*POS['slab'][:2]); S.sprite(q['slab'],x-60*u,y+16+330*u*u,scale=TS/2.5,rot=tower(BRK-.125)[0]-46*u**1.3,anchor=(.5,.5),tint=LUM,sat=.95,shadow=.45,shadow_off=(-8,8),shadow_blur=14,rim=.25)
    kw_=dict(rot=r,tint=LUM,sat=.95,opacity=1. if p<DROP+.74 else 0.); S.sprite(q['tw3'][n_],FX,FY+dy,scale=TS,anchor=(.5,267/2148),shadow=.45,shadow_off=(-10,8),shadow_blur=22,rim=.25,**kw_); S.sprite(q['fine'][n_],FX,FY+dy,scale=TS/2.5,anchor=(.5,267/900),shadow=0,**kw_)          # over it the same wall, finely drawn
    if CRK-1e-6<=p<BRK-1e-6: n=min(2,round((p-CRK)*8)); S.sprite(q['crk'][n],*tpt(p,*POS[f'crack{n}'][:2]),scale=TS/2.5,rot=r,anchor=(.5,.5),shadow=0)
    if T2<=t<REACH:
        sh=1/48 if t<SHUT else 1/120; a_,b_=palm(t-sh/2),palm(t+sh/2); v=max(np.hypot(*np.subtract(hcam.proj((a_[j]@np.array([0,-.3,0,1.]))[:3])[:2],hcam.proj((b_[j]@np.array([0,-.3,0,1.]))[:3])[:2])) for j in(C.K0,C.K0+3,C.K0+9,C.K0+14)); n=min(10,1+int(v/2.4))
        for i in range(n): I.draw(hcam,[(d['hand'],palm(t+((i+.5)/n-.5)*sh))],PAL,acc=(i,n),bounds=((2.2,-1.2,8.),5.),haze=(0,1,0,0),low=(-1e9,-1e9,0),**{**kw,'lw':.95,'amb':.29,'kkey':.47})
    S.camera(fx,fy,0,fk); stones(S,p,fk); fool(S,t,p,fk); parapet(S,p)
    if shut_in: flash(S,t,p); front(S,t); return
    # the clouds in front: he and the stones go down behind them
    fc=np.array(FRONT,'f4'); fc[:,0]+=np.array([.05,-.05,.06,-.05,.04])*drift(t); u=ss(t,DROP+.05,DROP+.75)
    if u>0: du=np.array(DUST,'f4'); du[:,1]+=-2.6*(1-u)+1.12*u; du[:,0]-=.22; du[:,3]*=.55+.55*u; fc=np.concatenate([fc,du])
    if BRK<=t<T3:          # dust where the side broke off
        u=t-BRK; g=(1-(1-min(1.,u/.35))**2)*(1-.35*ss(u,.5,1.1)); fc=np.concatenate([fc,np.array([((x-20*u)/C.FOC*6.4,-(y+30*u)/C.FOC*6.4,6.4-.01*i,w*g/C.FOC*6.4,k_,f_,0,.2+.13*i,.10) for i,(x,y,w,k_,f_) in enumerate(PUFF)],'f4')])
    I.draw(cam,[],PAL,cl=fc,cpal=CPAL,shadow=False,haze=(0,1,0,0),low=(-1e9,-1e9,0),**{**kw,'lw':.95})
    front(S,t)
PUFF=[(-500.,390.,210.,1,1),(-590.,430.,230.,3,-1),(-420.,440.,190.,5,1),(-660.,360.,150.,0,-1)]          # x, y, width, picture, flip
def front(S,t): S.camera(0,0,0,1.); S.post.update(bloom=.30,paper=.55,sat=.95,contrast=.97,lift=(.045,.030,.017),vig=.34,grain=.018,sharpen=.10)
POS=json.load(open('assets/cut/s14/break3.json'))
# ---- the Fool. His faces: shock | hope | torn, his eyes on the Compass | eyes shut | shock
X0=-318.; XB=X0+22.
FEAR=dict(eyes='tiny',brows='sad',mouth='o'); GLAD=dict(eyes='left',brows='up',mouth='smile'); TORN=dict(eyes='downside',brows='sad',mouth='flat'); TIGHT=dict(eyes='closed',brows='sad',mouth='frown'); LOST=dict(eyes='left',brows='sad',mouth='o')
B=Q.acts([dict(t=0,x=X0,up=0.,face='shock',swap=FEAR,torso=-4,head=4),                                          # he has just come down: on his knees, both fists on the Compass
   dict(t=J0,x=XB,mv=2,ant=False,torso=11,head=-4),                                                         # the jerk
   dict(t=T2,mv=1,torso=2,head=2),                                                                          # something comes. He holds still
   dict(t=BRK,mv=2,ant=False,torso=13,head=-8),                                                             # the floor beside him falls away
   dict(t=HOPE,mv=3,ant=False,face='happy',swap=GLAD,torso=3,head=-6),                                      # the hand!
   dict(t=LOOK,mv=3,ant=False,face='worry',swap=TORN,torso=2,head=25,**Q.LOOK),                             # but the Compass: he holds it a little away from him and looks at it
   dict(t=HUGT,mv=4,ant=False,face='sad',swap=TIGHT,torso=-6,head=20,dL=455.,dR=330.,X=1.,**Q.HUG),          # and presses it to his breast, both arms crossed over it, his eyes shut
   dict(t=WAKE,mv=2,ant=False,face='shock',swap=LOST,torso=-2,head=2,RX=1080.,RY=260.,OH=18.),                                       # he looks up: it is going
   dict(t=REACH,mv=3,ant=False,torso=13,head=4,X=0.,dL=330.,hR=0.,RX=1176.,RY=52.,OH=-13.,ct=2.),                    # his open hand, after the hand that is gone
   dict(t=DROP,mv=4,ant=False,torso=4,head=-14,RX=690.,RY=-425.,OH=-86.,up=1.)])
FALLS=[8,40,92,148,184,200,205,207]   # how far he has sunk, pose by pose: slower than the stones; in the end only his hand is left
def fool(S,t,p,k):
    a=dict(beats(t,B,soft=0)); x=a['x']; w=p*2*math.pi; jolt=max([math.exp(-(p-t0)*2.2) for t0 in(J0,BRK,LOOK,HUGT,REACH) if p>=t0-1e-6] or [0.]); a['HT']=(3+15*jolt)*math.sin(w*.55+p*2.2); a['crest']=4*math.sin(w*.7); a['rot']=0.; y=floor_(x,p)+4; only=None
    if a['hR']<.5 or p>=REACH-1e-6: a['hR']=0.
    if p>=DROP-1e-6: n=min(len(FALLS)-1,round((p-DROP)*8)); y=floor_(x,DROP-.125)+4+FALLS[n]; a['rot']=-1.8*min(n,3)
    if p>=DROP+.62: only=('armR','foreR','q_O')          # under the clouds: nothing but the hand looks out
    glow=ss(p,LOOK+.125,LOOK+.5)*(1-ss(p,HUGT,HUGT+.375)) if T3<=p<T4 else 0.
    S.pp['himM']=Q.draw(S,x,y,FH,a,a['face'],a['swap'],t,lum=LUM,glow=glow,only=only)
def parapet(S,p):
    """a broken piece of battlement before his knees, and two stones that lie against it: they sink and tilt with the floor"""
    if p>=DROP+.62: return
    q=S.pp; r,_=tower(p); dy=0.
    if p>=DROP-1e-6: n=min(len(FALLS)-1,round((p-DROP)*8)); r=tower(DROP-.125)[0]-6*n; dy=FALLS[n]*1.25; p=DROP-.125
    for im,dx,up,w,a in((q['para'],0.,-22.,276.,0.),(q['rub'][3],104.,-10.,58.,14.),(q['rub'][4],-112.,-8.,50.,-20.)):
        S.sprite(im,XB+dx,floor_(XB+dx,p)+dy-up,w=w,rot=r+a,anchor=(.5,1.),tint=LUM,sat=.95,shadow=.4,shadow_off=(-4,5),shadow_blur=7,rim=.3)
def flash(S,t,p):
    """the gold catches the light when he looks at it: one star at the joint of the Compass, five poses"""
    n=round((p-LOOK-.375)*8); s_=[.45,1.,.8,.5,.25]
    if not 0<=n<5: return
    M=S.pp['himM']; v=M['k_A']@np.array([*Q.JO,1.]); x,y=S.project(float(v[0]),float(v[1]))[:2]; g=s_[n]; S.camera(0,0,0,1.); S.points(np.array([[x,y]],'f4'),230*g,np.array([[1.,.70,.28,.34]],'f4'),blend='add'); S.points(np.array([[x,y]],'f4'),60*g,np.array([[1.4,1.2,.8,.9]],'f4'),blend='add')
    def star(q,R=130*g):
        P=skia.Path()
        for i in range(8): a=i*math.pi/4-math.pi/2+.12; r=(R if i%2==0 and i%4==0 else R*.62) if i%2==0 else R*.055; (P.moveTo if i==0 else P.lineTo)(x+r*math.cos(a),y+r*math.sin(a))
        P.close(); q.drawPath(P,skia.Paint(Color=skia.Color(255,250,214,245),AntiAlias=True))
    S.draw2d(star,key=('star',n,round(x),round(y)),emit=.6)
