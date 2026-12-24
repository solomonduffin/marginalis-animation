"""s15, version 2 (docs/ACTING.md): what the Fool does and when. Times are film seconds. The land has its own clock: old(t) gives the time of the first version, for which the 3D frames were made.
Shots: A the empty plain, HOME runs to his feet | H his face | N1 the crack comes | N2 he closes it, the land folds | C the great folding | D the cap, the goodbye."""
import math,numpy as np
from kit.motion import step,add,dangle
from kit.acting import beats
import geo,act
from act import P
DUR=25.; TH,T1,T2,TC,TD=6.25,8.875,11.,16.875,19.75      # the cuts
LINE=4.25; TAKEN=15.625                                     # the line of light starts; the folds spring up
CRACK=9.25; T_WORRY=10.; RUN=1.25; SET=12.375; CLOSE=12.875; SHUT=13.625; FOLD1=14.375; PRESS=15.25; BURST=15.875; LOOSE=20.5; BYE=21.5; GO=23.5
C=('compass','crown'); CO=('compass','crown','openL'); O=('crown','openL','openR')
def old(t):
    """film time -> the time of the 3D frames"""
    if t<TH: return min(t,2.08) if t<LINE else min(2.08+(t-LINE),4.2)
    if t<TD: return 9.3+(t-TC)
    k=[(TD,14.40),(LOOSE,15.0),(BYE,15.98),(GO,16.45)]
    if t<GO: return float(geo.spline(t,k))
    d=DUR-GO; x=(t-GO)/d; return 16.45*(2*x**3-3*x*x+1)+18.*(3*x*x-2*x**3)+1.*d*(x**3-x*x)      # at the last picture the ball turns at the speed at which scene 16 takes it over
def camt(t):
    """the camera of shot A goes on settling while the land waits"""
    u=max(t-1.4,0.); return t-(.25*u*u if u<1 else .25+.5*(u-1))
# ---------------------------------------------------------------- A: he gets up, alone
HEAP=P(dy=392,dx=-20,hips=-8,torso=-62,legL=34,shinL=-112,legR=2,shinR=-80,head=-26,crest=-30,armL=34,foreL=8,armR=46,foreR=10,h_compass=30)
PUSH=P(dy=330,dx=-10,hips=-4,torso=-34,legL=62,shinL=-108,legR=0,shinR=-92,head=-30,crest=-22,armL=26,foreL=20,armR=30,foreR=0,h_compass=30)
LOW =P(dy=6,legL=8,shinL=-14,legR=-6,shinR=-10,torso=-13,head=-24,crest=-34,armL=14,foreL=2,armR=6,foreR=2,h_compass=14)
SEES=P(dy=2,legL=8,shinL=-8,legR=-8,shinR=-2,torso=-2,head=8,crest=-8,armL=12,foreL=4,armR=2,foreR=2,h_compass=14)
BA=[dict(t=0,pose=HEAP,face='sad'),dict(t=2.25,pose=PUSH,face='sad'),dict(t=2.75,pose=LOW,face='sad'),dict(t=5.,pose=SEES,face='sad',mv=4)]
# ---------------------------------------------------------------- N1
JOY =P(legL=8,shinL=-6,legR=-10,shinR=2,torso=-7,head=2,crest=8,armL=62,foreLo=26,armR=-14,foreR=6,h_compass=20)
FEAR=P(dx=26,legL=20,shinL=-16,legR=-20,shinR=-6,torso=13,head=-10,crest=24,armL=46,foreLo=88,armR=-12,foreR=4,h_compass=18)
B1=[dict(t=T1,pose=JOY,face='happy'),dict(t=10.,pose=FEAR,face='worry',mv=4)]
# ---------------------------------------------------------------- N2: on his knees
K_=dict(legL=34,shinL=-112,legR=2,shinR=-80)
KNEE=P(dy=386,dx=0,hips=-6,torso=-12,head=-12,crest=-8,armL=34,foreL=30,armR=20,foreRo=60,**K_)
OVER=P(dy=390,dx=-22,hips=-10,torso=-32,head=-6,crest=-14,armL=52,foreL=30,armR=40,foreRo=40,**K_)
HOPE=P(dy=384,dx=-6,hips=-6,torso=-12,head=-8,crest=2,armL=34,foreL=34,armR=30,foreRo=34,**K_)
BACK=P(dy=384,dx=30,hips=-4,torso=8,head=-12,crest=18,armL=-12,foreL=112,armR=-30,foreRo=-20,**K_)
PUSHD=P(dy=386,dx=-20,hips=-10,torso=-30,head=-8,crest=-16,**K_)
DOWNH=P(dy=392,dx=-62,hips=-16,torso=-54,head=6,crest=-22,**K_)
UP  =P(dy=440,dx=0,hips=4,torso=6,legL=88,shinL=-74,legR=52,shinR=-66,head=-4,crest=26,armL=72,foreLo=30,armR=-84,foreR=-34,h_compass=60)
B2=[dict(t=T2,pose=KNEE,face='worry'),dict(t=SET-.375,pose=OVER,face='concentrate'),dict(t=SHUT+.375,pose=HOPE,face='concentrate'),dict(t=FOLD1+.25,pose=BACK,face='concentrate',mv=2),dict(t=PRESS-.375,pose=PUSHD,face='concentrate'),dict(t=PRESS,pose=DOWNH,face='concentrate',mv=2),dict(t=BURST+.0,pose=UP,face='shock',mv=3,ant=False)]
# state of the land in N2 (geo.paperN)
def land2(p):
    if p<FOLD1: return geo.K2
    if p<PRESS: return geo.K2+min(1+int(round((p-FOLD1)*8)),4)
    if p<BURST: return geo.K2+min(5+int(round((p-PRESS)*8)),6)
    return geo.K2+min(7+int(round((p-BURST)*8)),16)
def land1(p): return int(min(max(round((p-(CRACK+.75))*8)+1,0),geo.NP))      # the people step back, all together
# ---------------------------------------------------------------- C, D: carried up; the cap
CARR=P(dy=440,dx=0,hips=2,torso=9,legL=92,shinL=-66,legR=62,shinR=-74,head=-6,crest=26,armL=22,foreLo=-10,armR=14,foreR=112,h_compass=-86)
DOWN=dict(act.SITD,torso=-20,head=-24,crest=-30)
B3=[dict(t=TC,pose=CARR,face='shock'),dict(t=21.,pose=DOWN,face='sad',mv=4)]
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
    return geo.keys(t,[(21.,0.),(22.,.34),(GO,.40),(24.75,1.35),(30,1.35)])
def isle(t):
    """the cap: x, y, his height, width, tilt, lift"""
    o=min(old(t),act.FREE); CF=geo.camF(o); w=geo.ap(geo.body(geo.told(o)),geo.bil(geo.paper(o),11.5,17.)); s0=geo.pxc(w,CF); u=max(t-LOOSE,0.); k=bye(t); up=20*min(u/.08,1)+62*u**1.2*(1+.10*math.sin(u*14)*math.exp(-u)) if u<1.2 else 20+62*1.2**1.2
    x=float(s0[0])+7*min(u/.5,1)*math.sin(u*7)*math.exp(-u*.6)+790*k**1.35; y=float(s0[1])-up*(1-.3*k)-160*k**.95+5*math.sin(t*2.)*min(u,1); q=float(geo.ss(k,.25,1.05)); h=act.TOP*(1-.42*q); ro=8.5*math.exp(-u*1.5)*math.sin(u*8.4)+5*k if u>0 else 0.; return x,y,h,h*1.1,ro,up
def fool(t):
    """shots C and D: his place on the land or on the cap"""
    o=old(t); CF=geo.camF(o); a=flat(B3,t,3); pose=SHIN(a['pose']) if t<21.25 else a['pose']; V=geo.paper(o); M=geo.body(geo.told(o)); i,j=11.5,17.; U=geo.frames_(V)[2]; s=step(o); up=geo.unit(geo.bil(U,i,j)); w=geo.ap(M,geo.bil(V,i,j)-up*.1); up=up@M[:3,:3].T; h=geo.FH*1.98; q,b=geo.pxc([w,w+up*h],CF); hh=float(np.hypot(*(b-q)[:2])); rot=math.degrees(math.atan2(b[0]-q[0],q[1]-b[1]))*.75; hh=max(hh,h*geo.viewc(CF)[4]/q[2]*.9)
    if t<LOOSE: return dict(x=float(q[0]),y=float(q[1]),h=hh,rot=rot,pose=scaled(pose,hh),face=a['face'],show=CO,swap=a['swap'],world=w,up=up,depth=float(q[2]),shot='C')
    x,y,hh,iw,ro,lift=isle(t); return dict(x=x,y=y,h=hh,rot=ro*.8,pose=scaled(pose,hh),face=a['face'],show=CO,swap=a['swap'],world=w,up=up,depth=float(q[2]),shot='C',isl=1.,iw=iw,irot=ro,lift=lift)
