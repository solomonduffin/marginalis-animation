"""The paper people: a strip of vellum along the foot of the frame, a crowd at 8 poses a second, and the Fool's own proud tower."""
from kit import *
from kit.motion import dangle
import numpy as np, math, skia
from vmoves import *
from vmoves import _own
from clock import tau,near,CUT0,CUT1,step
C='assets/cut/cast/'; GY=462.                                       # the ground line in paper units
TX=-196.; TH=352.; TS=TH/2148; AX=490/1134; TUFT=9.4                          # the tower of scene 09: place of its foot, height, scale, where the middle of its shaft is
def tpt(x,rot,px,py):
    '''a pixel of the tower picture -> paper units, with the tower at x, leaning rot degrees'''
    a=math.radians(rot); u,v=(px-490)*TS,(py-2148)*TS; return x+u*math.cos(a)-v*math.sin(a),GY+5+u*math.sin(a)+v*math.cos(a)
sm=lambda t,a,b:(lambda u:u*u*u*(u*(u*6-15)+10))(min(1.,max(0.,(t-a)/(b-a))))
def ks(t,K):
    if t<=K[0][0]: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: return x+(y-x)*sm(t,a,b)
    return K[-1][1]
# groups of people, as people stand: (centre, [(name, dx, height, looks left, dy)]); the ground by the tower and under the finger stays free
G=[(-905,[('vil_green',-34,64,0,-5),('vil_redlady',12,62,0,3),('kneel_blue',52,44,0,9)]),
(-752,[('wrk_mason',-22,62,0,6),('vil_pilgrim',20,63,0,-5)]),
(-622,[('vil_astronomer',-52,64,0,2),('vil_yellow',-16,61,0,-6),('sol_red',26,72,0,-4),('vil_orange',60,60,0,8)]),
(-462,[('vil_redhood',-26,63,0,-5),('kneel_beard',6,45,0,9),('vil_overseer',34,63,0,-3)]),
(-318,[('vil_pinkrobe',-18,62,0,-4),('kneel_red',22,44,0,8)]),
(-68,[('kneel_dark',-24,44,1,8),('vil_pointer',8,64,1,-5),('vil_bluelady',44,61,1,2)]),
(108,[('trm_red',-20,64,1,-3),('vil_astronomer',26,63,1,6)]),
(292,[('vil_green',-70,63,1,-6),('wrk_hod',-36,60,1,5),('sol_green',4,73,1,-6),('vil_rosegown',38,60,1,7),('vil_overseer',74,63,1,-4)]),
(468,[('vil_pilgrim',-26,62,1,-5),('kneel_green',6,45,1,9),('trm_pink',36,62,1,-1)]),
(612,[('vil_redhood',-20,63,1,-4),('vil_bluelady',22,62,1,5)]),
(752,[('vil_pointer',-52,62,1,3),('vil_green',-18,64,1,-6),('kneel_red',14,45,1,9),('sol_red',48,72,1,-5)]),
(908,[('vil_yellow',-36,62,1,5),('vil_astronomer',4,64,1,-5),('trm_red',42,64,1,2)])]
CROWD=[]; RUN=set()
for gx,g in G:
    for n,dx_,h,fl,dy in g: CROWD.append((n,gx+dx_,h,fl,(math.sin(gx*.37+dx_*1.9)*43.7)%1.,dy))
CROWD=[(n,x,h*1.22,f,p,d) for i,(n,x,h,f,p,d) in enumerate(CROWD) if i%4!=3]      # fewer, larger, sharp
CROWD.sort(key=lambda c:c[5]); RUN={i for i,c in enumerate(CROWD) if not c[0].startswith(('kneel','sol','trm','wrk')) and abs(c[1]-430)<190 and i%2==0}        # these make a run for it
def psetup(S):
    d=S.pp=dict(cast={n:Puppet(S,C+n) for n in {c[0] for c in CROWD}}); d['fool']=Puppet(S,'assets/cut/fool/motley'); d['tower']=S.tex('assets/cut/s14/tower_dial.png'); d['tuft']=S.tex('assets/cut/s14/tuft.png'); d['stone']=[S.tex(f'assets/cut/s14/stone{i}.png') for i in(0,1,2)]; d['stub']=S.tex('assets/cut/s14/stub.png'); d['strip']=S.tex('assets/cut/s14/strip.png'); d['turf']=S.tex('assets/cut/s14/turf.png'); d['crow']=[S.tex(f'assets/plates/s02/crow{i}.png') for i in(0,1,2)]; d['furrow']=S.tex('assets/plates/s02/furrow_tip.png'); d['hats']=[S.tex(C+n) for n in('hat_straw.png','hat_mauve.png','hat_grey.png')]
def pcam(t):
    """zoom and centre of the paper layer, following the push-in"""
    rt=t; t=tau(t)
    if rt<CUT1: z,_,cx,cy=near(rt); return z,cx,cy-(1-sm(t,1.9,4.6))*560          # one long push towards the tower
    lean=ks(t,[(8.7,0.),(11.,1.),(14.9,1.),(17.,0.)]); k=lean; z=1+.5*k; cx=60*k
    return z,cx,(GY-430/1.5)*k-(1-sm(t,1.9,4.6))*560-sm(rt,17.6,20.2)*640
TOUCH=15.08; SHOVE=15.24; UP=15.5; FALLS=[(8.10,1.),(8.22,.7),(14.74,1.),(14.76,.6)]          # the finger touches the tower; shoves it; it stands. When stones break off, and how large
def push(t):
    """the tower: shift and lean (degrees). It is falling; the finger sets it straight with one shove."""
    if t<CUT1-1e-6: return 0.,4.          # crooked, on its last stones. It holds until the near shot
    return 0.,ks(t,[(14.5,10.5),(14.70,10.5),(14.86,17.5),(14.98,16.),(SHOVE,16.4),(UP,-3.2),(UP+.14,1.8),(UP+.28,-.7),(UP+.42,0.)])          # once more it gives way; the finger touches it, and with one shove it stands
def tower_at(t):
    z,cx,cy=pcam(t); dx,rot=push(t); x,y=tpt(TX+dx,rot,838 if t<CUT1 else 800,1190); return (x-cx)*z,(y-cy)*z
BIRDS=[(np.random.default_rng(40+i).random(6)) for i in range(26)]
def birds(S,t):
    """the birds of the shoulder towns leave when the giant bends"""
    p=step(t); S.camera(0,0,0,1.)
    for i,r in enumerate(BIRDS):
        side=i%5==4; u=p-9.0-1.1*r[0]
        if u<0 or u>7: continue
        x=(840 if side else 420)+90*(r[1]-.5)+(1 if side else -1)*(60+150*r[2])*u+16*math.sin(u*2+r[3]*6); y=20+30*r[4]-(95+70*r[5])*u*(1-.055*u)+10*math.sin(u*3.1+r[1]*6); f=[0,1,2,1][int(p*8+i*1.7)%4]
        S.sprite(S.pp['crow'][f],x,y,w=(20+15*r[3])*min(1,.6+u*.4),flip=side,rot=(-14 if not side else 14)*min(1,u),tint=(.55,.38,.42),shadow=0)
def paper(S,t,cam):
    d=S.pp; p=step(t); z,cx,cy=pcam(t); q=tau(t)
    flock(S,t)
    if 8.9<q<17.5: birds(S,q)
    if cy<-530: return
    j=sm(q,8.9,11.1)*(1-sm(q,15.1,17.3)); ecl=sm(t,17.2,20.3); S.camera(cx,cy,0,z); S.light=(-1.6,-2.); lum=1-.24*j
    def tone(x,b=1.):
        """warm light from the sun; the shadow of the god comes over them from the right"""
        k=j*min(1,max(0,.45+x/900)); q=np.array([1.04,.93,.80])*(1-.34*k)*b*(1-.5*ecl); q=q*(1-ecl)+np.array([.62,.72,.80])*.72*ecl; return tuple(q)
    S.sprite(d['strip'],-60,GY-10,w=2700,anchor=(.5,0),tint=tone(0,.90),sat=.9,shadow=.55,shadow_off=(0,-7),shadow_blur=22,rim=.3)
    S.sprite(d['turf'],-420,GY+13,w=1450,anchor=(.5,.5),tint=tone(-300,.92),sat=.85,shadow=.3,shadow_off=(2,4),shadow_blur=6); S.sprite(d['turf'],760,GY+14,w=1300,flip=True,anchor=(.5,.5),tint=tone(700,.92),sat=.85,shadow=.3,shadow_off=(2,4),shadow_blur=6)
    dx,rot=push(t); x=TX+dx
    S.sprite(d['twr'][0] if t<CUT1 else d['stub'],x,GY+5,h=TH,rot=rot,anchor=(AX,1),tint=tone(TX,1.04),sat=.95,shadow=.5,shadow_off=(7,6),shadow_blur=11,rim=.42)
    if t<CUT1: fool(S,d,t,p,tpt(x,rot,540,300),rot,tone(TX,1.06))
    else: heap(S,d,t,p,tone(TX,1.))
    S.sprite(d['tuft'],x+8,GY-13,w=230,sy=.50,anchor=(.5,0),tint=tone(TX,.92),sat=.85,shadow=.25,shadow_off=(0,-2),shadow_blur=4)          # it stands in the grass, both corners
    crowd(S,d,t,p,j,tone,x)
def heap(S,d,t,p,tint):
    """it has fallen: stones lie round the stump, the last ones come down"""
    for i,(x,y,w,k,r) in enumerate([(-330,6,34,0,20),(-296,12,26,2,-30),(-92,8,36,1,15),(-58,14,24,0,70),(-128,16,28,2,-10),(-262,18,30,1,200),(-10,10,20,0,40),(-372,12,20,1,-60)]):
        u=p-17.8-.125*(i%5); dy=-300*max(0.,1-(u/.5)**2)*(i%5>1) if u<.5 else 0.; S.sprite(d['stone'][k],x,GY+y+dy,w=w*1.15,rot=r+(dy*.4),anchor=(.5,.8),tint=tint,shadow=.4,shadow_off=(3,4),shadow_blur=4,rim=.2)
def flock(S,t):
    """a few birds cross the sun from the first frame on: paper, 8 poses a second, in front of the giants"""
    if t>4.2: return
    p=step(t); k=1-.45*sm(t,.0,3.4); S.camera(0,0,0,1.)
    for i in range(7):
        r=np.random.default_rng(300+i).random(5); u=p-.05*i; x=-470+(250+50*r[0])*u-62*i*(1 if i%2 else .6)+30*r[1]; y=-10-46*u*(1+.4*r[2])+44*((i+1)//2)*(1 if i%2 else -1)*.7+12*math.sin(p*3+r[3]*6)
        S.sprite(S.pp['crow'][[0,1,2,1][int(p*8+i*1.7)%4]],x*k,y*k,w=(54+20*r[4])*k,flip=False,rot=-10+6*math.sin(p*2+i),tint=(.30,.16,.17),shadow=0)
def fool(S,d,t,p,top,rot,tint):
    """small on his broken tower: on his knees, both arms round the Compass. He does nothing else"""
    import fool14 as G
    G.draw(S,d['f14'],top[0]-4,top[1]+4,FOOLH,dict(**G.KN,**G.HUG,torso=4,head=-4),'shock',t=t,rot=rot*.6,seed=3,lum=tuple(.98*v for v in tint),edge=1.7/pcam(t)[0],jitter=.5,shadow=0,rim=.12)
FOOLH=560/.62*TS          # the same size on the same tower as in the near shots (palm.FH, palm.TS)
def crowd(S,d,t,p,j,tone,tx):
    o=tau(p)                                                                  # the old timing, for what they react to; p keeps the 8 poses
    for i,(n,x,h,fl,ph,yy) in enumerate(CROWD):
        P=d['cast'][n]; q=p+ph*3; near=math.exp(-((x-TX)/420)**2); t0=9.3+.0011*abs(x-650)+ph*.35; face='shock'; k=P.rig.get('up',{}); po=LOOKUP(P,q,ph*6)
        if o<9.3: po=add(po,_own(P,{a:v*.95 for a,v in k.items()}) if ph<.35 and k else {}); face='shock'          # they all look up; some hold their hats
        else: po=LOOKUP(P,p,ph); face='shock'
        run=0
        S.sprite(S.pp['blob'],x+run,GY+5,w=h*.62,opacity=.38,anchor=(.5,.5)) if 'blob' in S.pp else None
        P.draw(x+run,GY+6+yy,h,t=t,pose=po,face=face,flip=bool(fl),seed=20+i,tint=tone(x),shadow=.4,shadow_off=(2,4),shadow_blur=5,rim=.22,sharp=-1.6,contrast=1.08)
