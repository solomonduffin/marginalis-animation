"""s15, version 2 (docs/ACTING.md): what the Fool does and when. Times are film seconds. The land has its own clock: old(t) gives the time of the first version, for which the 3D frames were made.
Shots: A the empty plain, HOME runs to his feet | H his face | N1 the crack comes | N2 he closes it, the land folds | C the great folding | D the cap, the goodbye."""
import math,numpy as np
from kit.motion import step,add,dangle
from kit.acting import beats
import geo,act
from act import P
DUR=25.; TH,T1,T2,TC=5.5,9.,11.5,16.875                      # the cuts. From TC to the end one shot
LINE=3.5                                                    # the line of light starts
GREET=6.; T_HAPPY=6.5; T_LAUGH=7.5                          # the people of the valley lift their arms to him; he knows them; he laughs
CRACK=9.25; T_WORRY=10.; T_FOLK=9.875; RUN=1.5; SET=12.5; CLOSE=12.875; SHUT=13.625; T_HOPE=13.875; FOLD1=14.875; PRESS=15.625; BURST=16.; LOOSE=20.25; BYE=21.25; GO=23.25
C=('compass','crown'); CO=('compass','crown','openL'); O=('crown','openL','openR')
def old(t):
    """film time -> the time of the 3D frames"""
    if t<TH: return min(t,2.08) if t<LINE else min(2.08+(t-LINE),4.2)
    if t<LOOSE: return float(geo.spline(t,[(TC,9.3),(17.4,9.8),(18.9,12.1),(19.5,13.9),(LOOSE,15.)]))      # quick where the mountain only stands
    if t<GO: return float(geo.spline(t,[(LOOSE,15.0),(BYE,15.98),(GO,16.45)]))
    d=DUR-GO; x=(t-GO)/d; return 16.45*(2*x**3-3*x*x+1)+18.*(3*x*x-2*x**3)+1.*d*(x**3-x*x)      # at the last picture the ball turns at the speed at which scene 16 takes it over
def camt(t):
    """the camera of shot A goes on settling while the land waits"""
    u=max(t-1.4,0.); return t-(.25*u*u if u<1 else .25+.5*(u-1))
# ---------------------------------------------------------------- A: he gets up, alone
HEAP=P(dy=392,dx=-20,hips=-8,torso=-62,legL=34,shinL=-112,legR=2,shinR=-80,head=-26,crest=-30,armL=34,foreL=8,armR=46,foreR=10,h_compass=30)
PUSH=P(dy=330,dx=-10,hips=-4,torso=-34,legL=62,shinL=-108,legR=0,shinR=-92,head=-30,crest=-22,armL=26,foreL=20,armR=30,foreR=0,h_compass=30)
LOW =P(dy=6,legL=8,shinL=-14,legR=-6,shinR=-10,torso=-13,head=-24,crest=-34,armL=14,foreL=2,armR=6,foreR=2,h_compass=14)
SEES=P(dy=0,legL=16,shinL=-10,legR=-12,shinR=0,torso=-11,head=15,crest=12,armL=44,foreLo=62,armR=2,foreR=2,h_compass=14)      # he sees something come: he leans towards it, his hand comes up
BA=[dict(t=0,pose=HEAP,face='sad'),dict(t=1.875,pose=PUSH,face='sad'),dict(t=2.375,pose=LOW,face='sad'),dict(t=4.375,pose=SEES,face='sad',mv=4,show=CO)]
# ---------------------------------------------------------------- N1
JOY =P(legL=8,shinL=-6,legR=-10,shinR=2,torso=-7,head=2,crest=8,armL=62,foreLo=26,armR=-14,foreR=6,h_compass=20)
FEAR=P(dx=26,legL=20,shinL=-16,legR=-20,shinR=-6,torso=13,head=-10,crest=24,armL=46,foreLo=88,armR=-12,foreR=4,h_compass=18)
B1=[dict(t=T1,pose=JOY,face='happy'),dict(t=10.,pose=FEAR,face='worry',mv=4)]
# ---------------------------------------------------------------- N2: on his knees
K_=dict(legL=34,shinL=-112,legR=2,shinR=-80)
KNEE=P(dy=386,dx=0,hips=-6,torso=-8,head=-14,crest=-8,armL=34,foreL=30,armR=20,foreRo=60,**K_)
OVER=P(dy=390,dx=-22,hips=-10,torso=-32,head=-6,crest=-14,armL=52,foreL=30,armR=40,foreRo=40,**K_)
HOPE=P(dy=380,dx=6,hips=-4,torso=-4,head=-10,crest=14,armL=34,foreL=34,armR=30,foreRo=34,**K_)
BACK=P(dy=384,dx=34,hips=-2,torso=12,head=-12,crest=22,armL=-12,foreL=112,armR=-30,foreRo=-20,**K_)
PUSHD=P(dy=386,dx=-20,hips=-10,torso=-26,head=-8,crest=-16,armL=40,foreL=40,armR=40,foreRo=40,**K_)
DOWNH=P(dy=392,dx=-62,hips=-16,torso=-54,head=6,crest=-22,armL=40,foreL=40,armR=40,foreRo=40,**K_)
UP  =P(dy=440,dx=0,hips=4,torso=6,legL=88,shinL=-74,legR=52,shinR=-66,head=-4,crest=26,armL=78,foreL=34,armR=-84,foreRo=-34,h_compass=60)
B2=[dict(t=T2,pose=KNEE,face='worry'),dict(t=SET-.375,pose=OVER,face='concentrate'),dict(t=T_HOPE,pose=HOPE,face='happy',swap=dict(eyes='down')),dict(t=FOLD1+.125,pose=BACK,face='worry',mv=2),dict(t=PRESS-.375,pose=PUSHD,face='worry'),dict(t=PRESS,pose=DOWNH,face='worry',mv=2),dict(t=BURST,pose=UP,face='shock',mv=3,ant=False)]
# state of the land in N2 (geo.paperN)
def land2(p):
    if p<FOLD1: return geo.K2
    if p<PRESS: return geo.K2+min(1+int(round((p-FOLD1)*8)),4)
    if p<BURST: return geo.K2+min(5+int(round((p-PRESS)*8)),6)
    return geo.K2+min(7+int(round((p-BURST)*8)),16)
# ---------------------------------------------------------------- C, D: carried up; the cap
CARR=P(dy=440,dx=0,hips=2,torso=9,legL=88,shinL=-58,legR=58,shinR=-60,head=-6,crest=26,armL=66,foreLo=30,armR=-70,foreR=-30,h_compass=58)      # thrown about: both arms out
CLNG=P(dy=440,dx=0,hips=2,torso=4,legL=88,shinL=-58,legR=58,shinR=-60,head=-4,crest=16,armL=22,foreLo=-10,armR=14,foreR=112,h_compass=-86)      # he holds on to the Compass
DOWN=P(dy=440,dx=0,hips=2,torso=-20,legL=88,shinL=-58,legR=58,shinR=-60,head=-24,crest=-30,armL=30,foreLo=8,armR=-6,foreR=40,h_compass=-10)
TOPS=18.375                                                  # the folds have carried him to the top
B3=[dict(t=TC,pose=CARR,face='shock'),dict(t=TOPS,pose=CLNG,face='shock'),dict(t=20.75,pose=DOWN,face='sad',mv=4)]
def climb(t):
    """the folds hand him up: row on his ridge, his height in the picture"""
    p=step(t); u=min(max((p-TC)/(TOPS-TC),0.),1.); e=u*u*(3-2*u); return 2.2+9.3*e,336-84*e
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
    return geo.keys(t,[(20.75,0.),(21.75,.34),(GO,.40),(25.05,1.30),(30,1.30)])
def isle(t):
    """the cap: x, y, his height, width, tilt, lift"""
    o=min(old(t),act.FREE); CF=geo.camF(o); w=geo.ap(geo.body(geo.told(o)),geo.bil(geo.paper(o),11.5,17.)); s0=geo.pxc(w,CF); u=max(t-LOOSE,0.); k=bye(t); up=20*min(u/.08,1)+62*u**1.2*(1+.10*math.sin(u*14)*math.exp(-u)) if u<1.2 else 20+62*1.2**1.2
    x=float(s0[0])+7*min(u/.5,1)*math.sin(u*7)*math.exp(-u*.6)+790*k**1.35; y=float(s0[1])-up*(1-.3*k)-160*k**.95+5*math.sin(t*2.)*min(u,1); q=float(geo.ss(k,.25,1.05)); h=act.TOP*(1-.42*q); ro=8.5*math.exp(-u*1.5)*math.sin(u*8.4)+5*k if u>0 else 0.; return x,y,h,h*1.1,ro,up
def fool(t):
    """shots C and D: his place on the land or on the cap"""
    o=old(t); CF=geo.camF(o); a=flat(B3,t,3); pose=a['pose']; V=geo.paper(o); M=geo.body(geo.told(o)); (i,hh),j=climb(t),17.; U=geo.frames_(V)[2]; up=geo.unit(geo.bil(U,i,j)); w=geo.ap(M,geo.bil(V,i,j)-up*.1); up=up@M[:3,:3].T; q,b=geo.pxc([w,w+up*geo.FH],CF); rot=math.degrees(math.atan2(b[0]-q[0],q[1]-b[1]))*.75
    if t<TOPS+.25: k=round((step(t)-TC)*8); rot+=[-7,5][k%2]*(1 if t<TOPS else .3)      # every fold gives him a push
    if t<LOOSE: return dict(x=float(q[0]),y=float(q[1]),h=hh,rot=rot,pose=scaled(pose,hh),face=a['face'],show=CO,swap=a['swap'],world=w,up=up,depth=float(q[2]),shot='C')
    x,y,hh,iw,ro,lift=isle(t); return dict(x=x,y=y,h=hh,rot=ro*.8,pose=scaled(pose,hh),face=a['face'],show=CO,swap=a['swap'],world=w,up=up,depth=float(q[2]),shot='C',isl=1.,iw=iw,irot=ro,lift=lift)
