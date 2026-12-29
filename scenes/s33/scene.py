"""s33 The Reader and the offered hand. See NOTES.md. Order of the pictures: reader.py (wide), slices.py + bl_hand.py (hand), pages.py (the leaves that turn)."""
import sys,os; sys.path[:0]=['scenes/s33','scenes/s14']
from kit import *; from kit.acting import beats
import numpy as np,math,him,reader as RD; from reader import ALL,FAST,TREE,SHEEP,quad,CUT; from rrig import ease; from sun import SUN; import pages as PG; from hclock import INS,CLOSE,hand_t,clock; import hclock as HC
DUR=20.25; P='assets/plates/s33/'; FR=os.environ.get('S33_FR','out/frames3d/s33/')
PAGE=19.125; TWO=HC.at(INS); NEARER=HC.at(CLOSE)          # when the row comes and turns over with the valley; the cut to the two fists (16.0); the cut to his face (17.875)
SUNX,SUNY,SUNR=-780.,-392.,68.
def setup(S):
    S.fool=Puppet(S,'assets/cut/fool/motley'); S.pp={}; him.load(S)
    for n in('sky_A','land_A','bare_A','sky_B','bare_B','patch','page','vellum','tuft','glow','shade'): 
        if os.path.exists(P+n+'.png'): S.tex(P+n+'.png')
    for o in ALL: S.tex(o['f']); S.tex(P+f"h_{o['n']}.png")
def pic(S,name,t,x=0,**k):
    if t<0: return
    """a picture made in Blender, laid over everything; the last one there is stays"""
    f=int(round(t*24)); p=f'{FR}{name}/{f:05d}.png'
    if os.path.exists(p): S.sprite(S.tex(p),x,0,w=1920,**k); return True
_tx={}
def free(S):
    # the 3D pictures are used once: do not keep hundreds of them
    for k in [k for k in S._texs if isinstance(k,str) and 'frames3d' in k]: S._texs.pop(k).release()
# ---------------------------------------------------------------- the wide valley
HOLD=dict(armR=-8,foreR=120,h_compass=-112,armL=18,foreL=-104)          # both hands before his breast, as in the near view
ST=dict(legL=-13,shinL=4,legR=13,shinR=-4)          # he stands on two feet
A=[dict(t=0,pose=dict(torso=0,head=0,**ST),face='shock',x=0,y=0),
   dict(t=1.625,pose=dict(torso=0,head=2,armL=-22,armR=22,**ST),face='shock',mv=2),
   dict(t=2.5,pose=dict(torso=-5,head=-13,armL=-12,armR=8,**ST),face='wonder',mv=3),          # something comes through the sky
   dict(t=4.5,pose=dict(torso=-10,head=-15,armL=-58,foreL=-30,armR=14,legL=-20,shinL=6,legR=8,shinR=0),face='shock',mv=2),          # the tree!
   dict(t=6.25,pose=dict(torso=5,head=8,armL=-40,foreL=-34,armR=14,**ST),face='shock',mv=2),          # the sheep
   dict(t=7.0,pose=dict(torso=-8,head=-14,armL=-10,armR=12,**ST),face='worry',mv=2),
   dict(t=7.75,pose=dict(torso=6,head=9,armL=-10,armR=12,**ST),face='worry',mv=2),
   dict(t=8.5,pose=dict(torso=-8,head=-14,armL=-10,armR=12,**ST),face='worry',mv=2),
   dict(t=9.5,pose=dict(torso=-10,head=8,armL=-46,foreL=-40,armR=30,legL=-4,shinL=2,legR=44,shinR=-66),face='shock',mv=2),          # the ground goes
   dict(t=10.375,pose=dict(torso=-7,head=-8,legL=-9,shinL=3,legR=9,shinR=-3,**HOLD),face='shock',mv=3)]
FEET=(-638,470); HF=345
def zoom(t): return 1+3.41*(1-ease(t/1.15))
LAND=1.0
def stand(S,t,x,y,h,pose,face,rot=0,squash=1.,feet=True):
    """x,y: where his lower foot touches the ground, whatever his knees do"""
    F=S.fool; kw=dict(flip=True,rot=rot,seed=3,t=t); T=lambda M:[F.point(M,s,62,1150) for s in('shinL','shinR')]; M=F.solve(x,y,h,pose,jitter=0.,**kw); q=T(M); y=y+y-max(a[1] for a in q); q=[(a,b+y-(y if 0 else y)) for a,b in q]; M=F.solve(x,y,h,pose,jitter=0.,**kw); q=T(M)
    if feet:
        g=max(b for _,b in q)
        for a,b in q: S.sprite(P+'shade.png',a+4,min(b,g)+3,w=74*(1-min(1,(g-b)/60.)*.5),h=20,opacity=.85*(1-min(1,(g-b)/50.)))
    F.draw(x,y,h,pose=pose,face=face,show=('compass','crown'),shadow=.34,rim=.35,**kw)
    if feet:
        for a,b in q:
            if g-b<12:
                for k in range(3): S.sprite(P+'tuft.png',a+(-13,2,15)[k],b+9+(k%2)*2,w=(30,34,27)[k],anchor=(.5,1),flip=k==1)
def fool_wide(S,t):
    p=step(t)
    if p<LAND:          # out of the middle of the sun, in a bow, head over heels
        u=max(0.,p/LAND); z=zoom(p); e=ease(p/1.15); sx=(FEET[0]+20)*u+330*math.sin(math.pi*u); sy=(FEET[1]-HF*.5)*u**1.8; h=(12+(HF-12)*u**1.12)/z; x=SUNX-SUNX*e/z+sx/z; y=SUNY-SUNY*e/z+sy/z          # his way on the screen, while the picture opens round him
        pose=dict(torso=14,head=-16,armL=-120,foreL=-20,armR=100,foreR=10,legL=-38,shinL=30,legR=36,shinR=-44); a=math.radians(-330*(1-u)); S.fool.draw(x,y+h*.5,h,t=t,pose=pose,face='shock',show=('compass','crown'),flip=True,rot=-330*(1-u)-14,shadow=.25,rim=.5); return
    S.sprite(P+'glow.png',FEET[0]+10,FEET[1]-190,w=520,h=560,opacity=.34*ease((t-1.)/.6)*(1-ease((t-9.4)/.6)),blend='add',tint=(1.,.86,.52))          # the sun falls on him: he is the lightest thing on the left
    if p<1.625:          # feet, knees, up
        k=min(3,int(round((p-LAND)*8))); pose=[dict(torso=-6,head=-10,armL=-125,armR=118,legL=-30,shinL=44,legR=34,shinR=-38),dict(torso=-22,head=-12,armL=-70,foreL=-20,armR=64,legL=-58,shinL=76,legR=54,shinR=-72),dict(torso=-26,head=-14,armL=-52,foreL=-24,armR=46,legL=-63,shinL=84,legR=59,shinR=-80),dict(torso=-24,head=6,armL=-48,foreL=-24,armR=42,legL=-63,shinL=84,legR=59,shinR=-80)][k]
        stand(S,t,FEET[0],FEET[1],HF,pose,'shock'); burst(S,p-LAND); return
    a=beats(t,A); stand(S,t,FEET[0],FEET[1],HF,a['pose'],a['face'])
def burst(S,s):
    "grass and petals fly up where he lands"
    r=np.random.default_rng(4)
    for k in range(16):
        vx,vy=r.uniform(-190,190),r.uniform(-330,-120); x=FEET[0]+r.uniform(-40,40)+vx*(s+.06); y=FEET[1]+vy*(s+.06)+520*(s+.06)**2
        if y<FEET[1]+22: S.sprite(P+'tuft.png',x,y,w=r.uniform(12,24),rot=r.uniform(0,360)+500*s)
NS=8; STRIPW=1920/NS; ST0=[9.36+.078*k for k in range(NS)]; STD=.52
def strips(S,t):
    """the painted land: whole, then strip after strip, from the right, turns on the spot like a leaf, edge-on, and is gone"""
    if t<1.4: S.sprite(P+'land_A.png',-1919,0,w=1920,flip=True)
    if t<ST0[0]: S.sprite(P+'land_A.png',0,0,w=1920); return
    U=lambda k:(t-ST0[k])/STD
    for k in range(NS):
        x0=(NS-1-k)*STRIPW
        if U(k)<=0: S.sprite(P+'land_A.png',-960,-540,w=1920,anchor=(0,0),crop=(x0/1920,0,(x0+STRIPW)/1920,1))
    for k in range(NS):
        i=NS-1-k; x0=i*STRIPW; u=U(k)
        if not 0<u<1: continue
        e=ease(u); yaw=math.radians(90*e); xs=np.linspace(0,1,5); ys=np.linspace(-540,540,9); X,Y=np.meshgrid(xs*STRIPW,ys); D=1500.; z=-X*math.sin(yaw)-70*math.sin(math.pi*u); q=D/(D+z); XX=X*math.cos(yaw); cx=x0-960          # held at its left edge, the right one comes toward us
        uv=np.stack(np.meshgrid(np.linspace(x0/1920,(x0+STRIPW)/1920,5),np.linspace(0,1,9)),-1); pts=np.stack([cx+XX*q,470+(Y-470)*q],-1); c=math.cos(yaw)
        S.mesh(P+'land_A.png',pts+np.array([16*math.sin(yaw)+6,8]),uv=uv,opacity=.34*math.sin(math.pi*u),tint=(0,0,0)); S.mesh(P+'land_A.png',pts,uv=uv,shade=np.full(X.shape,.52+.50*c))
def thing(S,o,p):
    gr=(0,0,1.5,1.5,0,-1,0,0)[int(p*4)%8] if o is SHEEP else (0,0,0,-1.2,-1.2,0,0,0)[int(p*4+3)%8] if o['pic'] in(8,9,10) else 0
    S.sprite(o['f'],o['x']-960,o['y']-540,h=o['h'],anchor=(.5,1),flip=bool(o['flip']),shadow=.40,shadow_off=(5,8),shadow_blur=8,edge=.3,rot=gr,tint=o['tint'])
def wide(S,t):
    z=zoom(t); u=ease(t/1.15); S.camera(x=SUNX-SUNX*u/z,y=SUNY-SUNY*u/z,zoom=z)
    if t>2: x_,y_,z=RD.cam(t); S.camera(x=x_,y=y_,zoom=z)
    # the sun goes in a straight line from the middle to its place
    if t<1.15: S.sprite(P+'sky_A.png',-1919,0,w=1920,flip=True); S.sprite(P+'sky_A.png',0,-1079,w=1920,sy=-1); S.sprite(P+'sky_A.png',-1919,-1079,w=1920,flip=True,sy=-1)
    S.sprite(P+'sky_A.png',0,0,w=1920); cx,cy=S.project(SUNX,SUNY); S.shader(SUN,dict(rad=SUNR*z,r0=1.02,fl=1.,o0=1.,o1=1.,o2=1.,o3=1.,o4=1.,am=.75-.45*u,zoom=1.,ce=(cx/540,-cy/540)))
    p=step(t); dark=0.
    if t>=ST0[0]: S.sprite(P+'bare_A.png',0,0,w=1920)
    strips(S,t)
    later=[]
    for o in ALL[::-1]:
        q=quad(t,o)
        if q!='still': S.sprite(P+f"h_{o['n']}.png",o['x']-960,o['y']-540,h=o['h'],anchor=(.5,1),flip=bool(o['flip']))
        near_=q!='still' or t>=RD.TIME[o['n']][0]+(.18 if o in FAST else .02)          # its own leaf is behind it, all other leaves pass in front of it
        if near_: later.append((o,q))
        else: thing(S,o,p)
    if t>=ST0[0]: k=ease((t-ST0[-1]-.12)/.45); S.sprite(P+'patch.png',0,0,w=1920,shadow=.42*k,shadow_off=(3,8),shadow_blur=8)          # it is there from the first, and stays when the land round it goes
    pic(S,'reader',t,x=290*(1-ease((t-1.45)/.85)),screen=True,shadow=.32,shadow_off=(20,44),shadow_blur=26)
    for o,q in later:
        if q=='still': thing(S,o,p); continue
        if q is None: continue
        g,c=q; g=g-np.array([960,540.])
        if o['flip']: g=g[:,::-1]
        if c>.04: S.mesh(o['f'],g+np.array([5.,8.]),opacity=.40*c,tint=(0,0,0)); S.mesh(o['f'],g,shade=np.full(g.shape[:2],.72+.28*c),tint=o['tint'])
    fool_wide(S,t)
# ---------------------------------------------------------------- the near view
LK=dict(cx=600.,cy=64.,ct=4.,cc=8.); HG=dict(cx=535.,cy=-10.,ct=-4.,cc=10.); LF=dict(eyes='left',brows='up')
B=him.acts([dict(t=0,torso=-2,head=0,LS=1,RS=1,**LK),
   dict(t=11.5,torso=-7,head=12,mv=3),                                                   # it bends to his hand: he draws back and looks at it
   dict(t=12.25,torso=-9,head=-4,rot=-2,mv=3),                                          # the leaves become a hand
   dict(t=13.0,torso=2,head=-5,rot=0,mv=3),                                             # it is there, open, for him
   dict(t=13.25,torso=11,head=-6,rot=2,hR=0.,RX=1105.,RY=60.,OH=-14.,ct=8.,cx=425.,cy=215.,dL=215.,mv=4),      # and he lets go with one hand and holds it out; the Compass goes to his other side, out of the way of the arm
   dict(t=14.25,torso=6,head=22,rot=0,ct=26.,cy=240.,mv=3),                               # but the Compass, held by one hand only, sinks
   dict(t=15.0,torso=-7,head=20,rot=-1,mv=4,hR=1.,dL=255.,dR=455.,LS=1,RS=1,**HG),      # he snatches it back: both fists round it, on his breast, eyes shut
   dict(t=17.875,torso=-5,head=-3,rot=0,mv=1),                                            # he looks up: a fist like his
   dict(t=18.625,torso=-1,head=24,mv=3)])                                                  # he looks at his own, and does not see it go
FACE=[(11.,'shock',dict(eyes='downside')),(12.25,'shock',dict(eyes='left')),(13.0,'wonder',dict(eyes='left')),(14.25,'worry',dict(eyes='downside',brows='sad',mouth='flat')),(15.0,'sad',dict(eyes='closed',brows='sad',mouth='frown')),(17.875,'sad',dict(eyes='left',brows='sad',mouth='frown')),(18.625,'sad',dict(eyes='downside',brows='sad',mouth='frown'))]
def fool_near(S,t,x=-640,y=880,H=1500.,**k):
    p=step(t); i=max(k_ for k_,b in enumerate(B) if p>=b['t']); b=B[i]; a0=B[max(0,i-1)]; m=b.get('mv',3); n_=round((p-b['t'])*8)+1; u=1. if i==0 or n_>=m else n_/m; u=u*u*(3-2*u)
    q={n:(a0[n]*(1-u)+b[n]*u if isinstance(b[n],(int,float)) and n in a0 else b[n]) for n in b}; f=[x_ for x_ in FACE if p>=x_[0]][-1]; S.pp['him'].parts['armR']['img']='../../../plates/s33/sleeve.png' if q['hR']<.5 else '../../fool/motley/armR_v3.png'          # the arm he holds out has a round elbow
    return him.draw(S,x,y,H,q,f[1],f[2],p,**k)
def scan(S,t):
    """light falls through its holes on his hand: rows of small lights that run down over his fingers"""
    u=(t-11.66)/.62
    if not 0<u<1: return
    a=math.radians(17); X=[];C=[]
    for j in range(10):
        for i in range(9):
            x,y=(i-4)*25.,(j-4.5)*25.; k=math.exp(-((j/9.-1.3*u+.15)/.17)**2); X.append((-505+x*math.cos(a)-y*math.sin(a),318+x*math.sin(a)+y*math.cos(a))); C.append((1.5,1.05,.42,.85*k))
    S.points(np.array(X),19.,color=np.array(C),blend='add')
def ground(S):
    for n in('sky_B','bare_B'): S.sprite(P+n+'.png',-1919,0,w=1920,flip=True,**(dict(flat=.20,flatcol=(.42,.60,.78)) if n[0]=='s' else {}))
    S.sprite(P+'sky_B.png',0,0,w=1920,flat=.20,flatcol=(.42,.60,.78)); S.sprite(P+'bare_B.png',0,0,w=1920)
    for o in ALL[::-1]: S.sprite(P+f"h_{o['n']}.png",(o['x']-960-150)*1.3,(o['y']-540+24)*1.3,h=o['h']*1.3,anchor=(.5,1),flip=bool(o['flip']))
FY=(-470.,40.,3.7)          # where his lower fist lies in the picture of the two fists, and how much larger than in the near view
def two(S,t):
    """his fist round the Compass, and beside it, as large and lying the same way, the other one, round nothing"""
    S.camera(); S.sprite(P+'vellum.png',0,0,w=1920); h=hand_t(clock(t)); pic(S,'hand',h,shadow=.46,shadow_off=(14,40),shadow_blur=24)
    x,y,k=FY; fool_near(S,t,x=x-148*k,y=y+581*k,H=1500.*k,jitter=.12)
def near(S,t):
    if TWO-.01<=t<NEARER-.01: return two(S,t)
    x_,y_,z=HC.cam(clock(t)) if t>=NEARER-.01 else RD.cam(t); S.camera(x=x_,y=y_,zoom=z); ground(S)
    h=hand_t(clock(t))
    if t<13.0:          # it is whole from the first, but the last leaves stand before it
        if t>12.3: pic(S,'hand',h,shadow=.42,shadow_off=(16,46),shadow_blur=26)
        pic(S,'reader',t,screen=True,shadow=.34,shadow_off=(18,40),shadow_blur=26)
    elif h<10.55: pic(S,'hand',h,screen=True,shadow=.42,shadow_off=(16,46),shadow_blur=26)
    fool_near(S,t); scan(S,t)
# ---------------------------------------------------------------- the page turns
def turn(S,t):
    s=t-PAGE; S.camera(); S.sprite(P+'page.png',0,0,w=1920); hd=PG.head(s)-960; k=hd/960.; edge=hd+30*math.cos(math.radians(PG.yaw(hd+960)))          # the first leaf holds the right edge of the sheet
    if edge>-960:
        if edge<960:
            with S.group(keep=True) as g: near(S,t)
            S.camera(); leafpage(S,g['tex'],edge)
        else: near(S,t)
    S.camera(); pic(S,'pages',s,shadow=.40,shadow_off=(24,40),shadow_blur=30)
def leafpage(S,tex,edge):
    """the valley is a sheet of paper, bound at the left; it bends up as it is pulled over"""
    n=72; b=np.linspace(0,1,n+1); L=1920.; u=min(1.,(960-edge)/1920.); D=3000.
    def sheet(m):
        phi=np.radians(m*b**1.5); dl=L/n; X=-960+np.r_[0,np.cumsum(np.cos(phi[1:])*dl)]; Z=np.r_[0,np.cumsum(np.sin(phi[1:])*dl)]; q=D/(D-np.minimum(Z,D*.6)); return X*q,q,phi
    lo,hi=0.,175.
    for _ in range(26):
        m=(lo+hi)/2; lo,hi=(m,hi) if sheet(m)[0][-1]>edge else (lo,m)
    X,q,phi=sheet(lo); ys=np.linspace(-540,540,7); pts=np.stack([np.stack([X,y*q],-1) for y in ys]); uv=np.stack([np.stack([b,np.full(n+1,1-(y+540)/1080)],-1) for y in ys]); li=.62+.40*np.cos(phi*.9)+.10*np.sin(phi*3.); sh=np.tile(li,(7,1))
    S.shader('uniform float ex,k; vec4 image(vec2 p){ float d=p.x*540.-ex; return vec4(.10,.06,.03,k*exp(-max(d,0.)/300.)); }',dict(ex=float(X.max()),k=.55*min(1.,u*3)))
    for i in range(n):          # from the binding outwards; what has turned over shows its bare back
        back=phi[i+1]>math.pi/2; c=slice(i,i+2); S.mesh(P+'page.png' if back else tex,pts[:,c],uv=(uv[::-1] if back else uv)[:,c],shade=sh[:,c])
def draw(S,t):
    free(S)
    if t<CUT: wide(S,t)
    elif t<PAGE: near(S,t)
    else: turn(S,t)
    S.camera(); S.post.update(paper=.42,vig=.30,sat=1.02,contrast=1.04,gain=(1.02,1.,.97),bloom=.22)
