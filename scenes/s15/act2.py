"""s15, version 2 (docs/ACTING.md): what the Fool does and when. Times are film seconds. The land has its own clock: old(t) gives the time of the first version, for which the 3D frames were made.
Shots: A the empty plain | P he draws one arc, the valley stands up | H his face: home | N1 the hole | N2 he folds the land over it, once; the folds run on | C the great folding, the cap, the goodbye."""
import math,numpy as np
from kit.motion import step,add,dangle
from kit.acting import beats
import geo,act
from act import P
DUR=25.; TP,TH,T1,T2,TC=2.75,6.125,8.625,10.75,15.875       # the cuts. From TC to the end one shot
SET=3.375; DRAW=3.625; RUNS=4.375; FULL=5.75; T_HAPPY=5.0     # the Compass stands; he draws the arc; the land runs out from it; everything stands; he lifts his face: happy
GREET=6.375; T_LAUGH=7.125                                  # the people lift their arms to him; he laughs and answers them
HOLE=8.875; T_FOLK=9.25; T_WORRY=9.375                      # the hole tears open among them
T_CARE=11.125; GRIP=11.375; FOLD=11.625; TIP=12.375; GONE=12.625; T_GLAD=13.125      # he takes hold of the land; lifts it, holds it upright; it goes over; it lies on the hole, his hand on it: gone; relief
HOLE2=14.125; T_AGAIN=14.25; RUN1=14.75; BURST=15.25         # it opens again beside it; now the land folds itself, faster and faster
LOOSE=19.125; BYE=20.125; GO=23.5; T_SAD=19.625; MAR=20.375; T_SEES=21.; T_REACH=21.25
C=('compass','crown'); CO=('compass','crown','openL'); O=('crown','openL','openR')
def ta(t):
    """shot A: the sinking of the pale ball is half a second quicker in its middle; it begins as scene 14 leaves it"""
    u=min(max(t/1.75,0.),1.); return t+.5*u*u*(3-2*u)
def old(t):
    """film time -> the time of the 3D frames"""
    if t<TP: return min(ta(t),2.08)
    if t<LOOSE: return float(geo.spline(t,[(TC,9.3),(TC+.5,9.8),(TC+1.9,12.1),(TC+2.5,13.9),(LOOSE,15.)]))      # quick where the mountain only stands
    if t<GO: return float(geo.spline(t,[(LOOSE,15.0),(BYE,15.98),(GO,16.45)]))
    d=DUR-GO; x=(t-GO)/d; return 16.45*(2*x**3-3*x*x+1)+18.*(3*x*x-2*x**3)+1.*d*(x**3-x*x)      # at the last picture the ball turns at the speed at which scene 16 takes it over
def camt(t):
    """the camera of shot A goes on settling while the land waits"""
    t=ta(t); u=max(t-1.4,0.); return t-(.25*u*u if u<1 else .25+.5*(u-1))
# ---------------------------------------------------------------- A: he gets up, alone
HEAP=P(dy=392,dx=-20,hips=-8,torso=-62,legL=34,shinL=-112,legR=2,shinR=-80,head=-26,crest=-30,armL=34,foreL=8,armR=46,foreR=10,h_compass=30)
PUSH=P(dy=330,dx=-10,hips=-4,torso=-34,legL=62,shinL=-108,legR=0,shinR=-92,head=-30,crest=-22,armL=26,foreL=20,armR=30,foreR=0,h_compass=30)
BA=[dict(t=0,pose=HEAP,face='sad'),dict(t=1.75,pose=PUSH,face='sad')]
# ---------------------------------------------------------------- N1
JOY =P(legL=8,shinL=-6,legR=-10,shinR=2,torso=-7,head=2,crest=8,armL=62,foreLo=26,armR=-14,foreR=6,h_compass=20)
FEAR=P(dx=26,legL=20,shinL=-16,legR=-20,shinR=-6,torso=13,head=-10,crest=24,armL=46,foreLo=88,armR=-12,foreR=4,h_compass=18)
B1=[dict(t=T1,pose=JOY,face='happy'),dict(t=T_WORRY,pose=FEAR,face='worry',mv=4)]
# ---------------------------------------------------------------- N2: on his knees
K_=dict(legL=34,shinL=-112,legR=2,shinR=-80)
KNEE=P(dy=386,dx=0,hips=-6,torso=-8,head=-14,crest=-8,armL=34,foreL=30,armR=20,foreRo=60,**K_)
OVER=P(dy=390,dx=-26,hips=-12,torso=-38,head=0,crest=-14,armL=52,foreL=30,armR=40,foreRo=40,**K_)
HOPE=P(dy=380,dx=6,hips=-4,torso=-4,head=-10,crest=14,armL=34,foreL=34,armR=30,foreRo=34,**K_)
BACK=P(dy=384,dx=34,hips=-2,torso=12,head=-12,crest=22,armL=-12,foreL=112,armR=-30,foreRo=-20,**K_)
PUSHD=P(dy=386,dx=-24,hips=-10,torso=-30,head=-8,crest=-16,armL=40,foreL=40,armR=40,foreRo=40,**K_)
DOWNH=P(dy=392,dx=-62,hips=-16,torso=-54,head=6,crest=-22,armL=40,foreL=40,armR=40,foreRo=40,**K_)
UP  =P(dy=440,dx=0,hips=4,torso=6,legL=88,shinL=-74,legR=52,shinR=-66,head=-4,crest=26,armL=78,foreL=34,armR=-84,foreRo=-34,h_compass=60)
# P: he draws the arc
SWEEP=P(dy=390,dx=-44,hips=-14,torso=-48,head=8,crest=-20,armL=52,foreL=30,armR=40,foreRo=40,**K_)
LOOK=P(dy=380,dx=10,hips=-4,torso=-2,head=8,crest=16,armL=34,foreL=34,armR=30,foreRo=34,**K_)
BP=[dict(t=TP,pose=KNEE,face='sad'),dict(t=SET-.125,pose=OVER,face='concentrate'),dict(t=DRAW+.25,pose=SWEEP,face='concentrate'),dict(t=T_HAPPY,pose=LOOK,face='happy',swap=dict(eyes='left'),mv=3)]
def landP(p):
    if p<RUNS: return geo.KE
    n=int(round((p-RUNS)*8)); return [31,31,32,33,34,35,36,37,38,39,40][n] if n<11 else geo.K2
# N2: one fold
LEAN=P(dy=388,dx=-20,hips=-10,torso=-32,head=-2,crest=-10,armL=34,foreL=30,armR=40,foreRo=40,**K_)
B2=[dict(t=T2,pose=KNEE,face='worry'),dict(t=T_CARE,pose=LEAN,face='concentrate'),dict(t=FOLD+.25,pose=PUSHD,face='concentrate',mv=2),dict(t=GONE-.125,pose=DOWNH,face='concentrate',mv=2),dict(t=T_GLAD,pose=HOPE,face='happy',swap=dict(eyes='down'),mv=3),dict(t=T_AGAIN,pose=BACK,face='shock',mv=2,ant=False),dict(t=BURST,pose=UP,face='shock',mv=3,ant=False)]
def land2(p):
    if p<FOLD: return geo.K2
    if p<TIP: return geo.KF0+min(int(round((p-FOLD)*8)),2)
    if p<RUN1: return geo.KF0+3+min(int(round((p-TIP)*8)),2)
    if p<BURST: return [47,47,48,49][min(int(round((p-RUN1)*8)),3)]
    return 16+min(int(round((p-BURST)*8)),6)
# ---------------------------------------------------------------- C, D: carried up; the cap
CARR=P(dy=440,dx=0,hips=2,torso=9,legL=88,shinL=-58,legR=58,shinR=-60,head=-6,crest=26,armL=66,foreLo=30,armR=-70,foreR=-30,h_compass=58)      # thrown about: both arms out
CLNG=P(dy=440,dx=0,hips=2,torso=4,legL=88,shinL=-58,legR=58,shinR=-60,head=-4,crest=16,armL=22,foreLo=-10,armR=14,foreR=112,h_compass=-86)      # he holds on to the Compass
DOWN=P(dy=440,dx=0,hips=2,torso=-20,legL=88,shinL=-58,legR=58,shinR=-60,head=-24,crest=-30,armL=30,foreLo=8,armR=-6,foreR=40,h_compass=-10)
SEE  =P(dy=440,dx=0,hips=2,torso=-13,legL=88,shinL=-58,legR=58,shinR=-60,head=-10,crest=4,armL=34,foreLo=14,armR=-6,foreR=40,h_compass=-10)      # he sees her
REACH=P(dy=440,dx=-400,hips=-8,torso=-46,legL=80,shinL=-44,legR=60,shinR=-52,head=12,crest=4,armL=112,foreLo=0,armR=-22,foreR=58,h_compass=-10)      # his hand goes out to her
TOPS=17.375                                                      # the folds have carried him to the top
B3=[dict(t=TC,pose=CARR,face='shock'),dict(t=TOPS,pose=CLNG,face='shock'),dict(t=T_SAD,pose=DOWN,face='sad',mv=4),dict(t=T_SEES,pose=SEE,face='sad',mv=3),dict(t=T_REACH,pose=REACH,face='sad',mv=4,ant=False)]
def climb(t):
    """the folds hand him up: row on his ridge, his height in the picture"""
    p=step(t); u=min(max((p-TC)/(TOPS-TC),0.),1.); e=u*u*(3-2*u); return 4.7+6.8*e,372-118*e
SHIN=lambda q:q
def scaled(q,h):
    r=q.get('root',(0,0,0)); q=dict(q); q['root']=(r[0],r[1]*h/1000,r[2]*h/1000); return q
def flat(B,t,seed=0):
    """beats() mixes numbers only: the root travels as dx, dy"""
    a=beats(t,B,seed=seed); return a
def ik(Q,M_,T,side='R',bend=1,part=None):
    """two joint angles that bring a hand to the screen point T. M_(pose) solves the rig with these two at 0"""
    A,F=('armR','foreR') if side=='R' else ('armL','foreL') if side=='Lc' else ('armL','foreLo'); Po=Q.parts; q=M_({A:0.,F:0.})
    f=part or F; s=np.array(Q.point(q,A,*Po[A]['pivot'])); e=np.array(Q.point(q,f,*Po[f]['pivot'])); h=np.array(Q.point(q,f,*(Po['handR']['at'] if f=='foreR' else Po['handL']['at'] if f=='foreL' else (200,640) if f=='foreLo' else (220,640)))); a,b=e-s,h-e; T=np.asarray(T,float); la,lb=np.hypot(*a),np.hypot(*b); D=min(max(np.hypot(*(T-s)),abs(la-lb)+2),la+lb-1); an=lambda v:math.atan2(v[1],v[0]); ph=bend*math.acos(max(-1,min(1,(D*D-la*la-lb*lb)/(2*la*lb)))); be=ph-(an(b)-an(a)); c,s_=math.cos(be),math.sin(be); r=a+np.array([c*b[0]-s_*b[1],s_*b[0]+c*b[1]]); al=an(T-s)-an(r); w=lambda x:(math.degrees(x)+180)%360-180; return {A:w(al),f:w(be)}
def bye(t):
    """how far the cap has drifted away, 0 to 1: it hangs still for the goodbye"""
    return geo.keys(t,[(T_SAD,0.),(T_SAD+1.,.34),(GO,.40),(DUR+.05,1.30),(30,1.30)])
def isle(t):
    """the cap: x, y, his height, width, tilt, lift"""
    o=min(old(t),act.FREE); CF=geo.camF(o); w=geo.ap(geo.body(geo.told(o)),geo.bil(geo.paper(o),11.5,17.)); s0=geo.pxc(w,CF); u=max(t-LOOSE,0.); k=bye(t); up=20*min(u/.08,1)+62*u**1.2*(1+.10*math.sin(u*14)*math.exp(-u)) if u<1.2 else 20+62*1.2**1.2
    x=float(s0[0])+7*min(u/.5,1)*math.sin(u*7)*math.exp(-u*.6)+(790*k**1.35 if k<.4 else 229.3+774*(k-.4)); y=float(s0[1])-up*(1-.3*k)-160*k**.95+5*math.sin(t*2.)*min(u,1); q=float(geo.ss(k,.25,1.05)); h=act.TOP*(1-.60*q); ro=8.5*math.exp(-u*1.5)*math.sin(u*8.4)+5*k if u>0 else 0.; return x,y,h,h*1.1,ro,up
def fool(t):
    """shots C and D: his place on the land or on the cap"""
    o=old(t); CF=geo.camF(o); a=flat(B3,t,3); pose=a['pose']; V=geo.paper(o); M=geo.body(geo.told(o)); (i,hh),j=climb(t),17.; U=geo.frames_(V)[2]; up=geo.unit(geo.bil(U,i,j)); w=geo.ap(M,geo.bil(V,i,j)-up*.1); up=up@M[:3,:3].T; q,b=geo.pxc([w,w+up*geo.FH],CF); rot=math.degrees(math.atan2(b[0]-q[0],q[1]-b[1]))*.75
    if t<TOPS+.25: k=round((step(t)-TC)*8); rot+=[-7,5][k%2]*(1 if t<TOPS else .3)      # every fold gives him a push
    if t<LOOSE: return dict(x=float(q[0]),y=float(q[1]),h=hh,rot=rot,pose=scaled(pose,hh),face=a['face'],show=CO,swap=a['swap'],world=w,up=up,depth=float(q[2]),shot='C')
    x,y,hh,iw,ro,lift=isle(t); return dict(x=x,y=y,h=hh,rot=ro*.8,pose=scaled(pose,hh),face=a['face'],show=CO,swap=a['swap'],world=w,up=up,depth=float(q[2]),shot='C',isl=1.,iw=iw,irot=ro,lift=lift)
