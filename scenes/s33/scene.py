"""s33 The Reader and the offered hand. See NOTES.md. Order of the pictures: reader.py (wide), slices.py + bl_hand.py (hand), pages.py (the leaves that turn)."""
import sys,os; sys.path[:0]=['scenes/s33','scenes/s14']
from kit import *; from kit.acting import beats
import numpy as np,math,him,reader as RD; from reader import ALL,FAST,TREE,SHEEP,quad,CUT; from rrig import ease; from sun import SUN
DUR=24.; P='assets/plates/s33/'; FR=os.environ.get('S33_FR','out/frames3d/s33/')
HAND0=11.95; PAGE=22.2          # when the hand begins (its own second 0); when the page begins to turn
SUNX,SUNY,SUNR=-780.,-392.,68.
def setup(S):
    S.fool=Puppet(S,'assets/cut/fool/motley'); S.pp={}; him.load(S)
    for n in('sky_A','land_A','bare_A','sky_B','bare_B','patch','page'): 
        if os.path.exists(P+n+'.png'): S.tex(P+n+'.png')
    for o in ALL: S.tex(o['f']); S.tex(P+f"h_{o['n']}.png")
def pic(S,name,t,x=0,**k):
    """a picture made in Blender, laid over everything; the last one there is stays"""
    f=int(round(t*24)); p=f'{FR}{name}/{f:05d}.png'
    if os.path.exists(p): S.sprite(S.tex(p),x,0,w=1920,**k); return True
_tx={}
def free(S):
    # the 3D pictures are used once: do not keep hundreds of them
    for k in [k for k in S._texs if isinstance(k,str) and 'frames3d' in k]: S._texs.pop(k).release()
# ---------------------------------------------------------------- the wide valley
A=[dict(t=0,pose=dict(torso=0,head=0),face='shock',x=0,y=0),
   dict(t=1.25,pose=dict(torso=14,head=8,legL=16,shinL=-30,legR=-16,shinR=26,armL=30,armR=-30),face='worry',mv=1),
   dict(t=1.75,pose=dict(torso=-4,head=-12,armL=-8,armR=-12),face='wonder',mv=3),
   dict(t=2.875,pose=dict(torso=-7,head=-15,armL=-8,armR=-14),face='wonder',mv=3),
   dict(t=4.0,pose=dict(torso=-9,head=-19,armL=26,foreL=-60,armR=-20),face='shock',mv=2),
   dict(t=5.75,pose=dict(torso=2,head=2,armL=12,foreL=-30,armR=-12),face='shock',mv=3),
   dict(t=6.5,pose=dict(torso=-4,head=-14,armL=10,armR=-14),face='worry',mv=2),
   dict(t=7.125,pose=dict(torso=3,head=6,armL=10,armR=-14),face='worry',mv=2),
   dict(t=7.75,pose=dict(torso=-3,head=-12,armL=14,armR=-14),face='worry',mv=2),
   dict(t=8.5,pose=dict(torso=-6,head=-2,armL=-30,foreL=-20,armR=-10),face='shock',mv=2),
   dict(t=9.25,pose=dict(torso=-10,head=10,armL=36,foreL=-70,armR=8,legL=26,shinL=-52),face='shock',mv=2),
   dict(t=9.875,pose=dict(torso=-5,head=-17,armL=6,foreL=-34,armR=-4,foreR=-20),face='shock',mv=3)]
FEET=(-745,470); HF=285
def zoom(t): return 1+3.41*(1-ease(t/1.15))
def fool_wide(S,t):
    p=step(t); a=beats(t,A)
    if p<1.25:
        u=max(0.,p/1.25); k=u**1.7; x=SUNX+(FEET[0]-SUNX)*k; y=SUNY+(FEET[1]-SUNY)*u**2.1; h=3+(HF-3)*u**2.2
        S.fool.draw(x,y+h*.5*(1-u),h,t=t,pose=dict(torso=16,head=-20,armL=70,foreL=20,armR=-30,legL=36,shinL=-30,legR=-30,shinR=30),face='shock',show=('compass','crown'),flip=True,rot=-200*(1-u),shadow=.2,rim=.2); return
    S.sprite(P+'shade.png',FEET[0]+6,FEET[1]-2,w=150,opacity=.5) if os.path.exists(P+'shade.png') else None
    S.fool.draw(*FEET,HF,t=t,pose=a['pose'],face=a['face'],show=('compass','crown'),flip=True,shadow=.4,seed=3)
STRIPW=1920/13
def strips(S,t):
    """the painted land: whole, then strip after strip pulled up out of the page"""
    if t<RD.STRIPS[0]: S.sprite(P+'land_A.png',0,0,w=1920); return
    for k in range(12,-1,-1):
        i=12-k; x0=i*STRIPW; u=(t-RD.STRIPS[k])/.52
        if u<=0: S.sprite(P+'land_A.png',-960,-540,w=1920,anchor=(0,0),crop=(x0/1920,0,(x0+STRIPW)/1920,1)); continue
    for k in range(12,-1,-1):
        i=12-k; x0=i*STRIPW; u=(t-RD.STRIPS[k])/.52
        if not 0<u<1: continue
        e=ease(u); up=u*u*(1.6-.6*u)*1150; yaw=math.radians(90*ease((u-.25)/.75))*(1 if k%2 else -1); roll=math.radians(5*math.sin(k*2.1)*e); g=[]
        xs=np.linspace(-STRIPW/2,STRIPW/2,5); ys=np.linspace(-540,540,9); X,Y=np.meshgrid(xs,ys); D=1500.; z=X*math.sin(yaw)-190*e+60*e*np.sin(Y/300.+t*9); q=D/(D+z); xx=X*math.cos(yaw); XX=xx*math.cos(roll)-Y*math.sin(roll); YY=xx*math.sin(roll)+Y*math.cos(roll)-up; cx=x0+STRIPW/2-960
        uv=np.stack(np.meshgrid(np.linspace(x0/1920,(x0+STRIPW)/1920,5),np.linspace(0,1,9)),-1); pts=np.stack([cx+XX*q,YY*q],-1); c=math.cos(yaw)
        S.mesh(P+'land_A.png',pts+np.array([10,22]),uv=uv,opacity=.32*(1-e*.6),tint=(0,0,0)); S.mesh(P+'land_A.png',pts,uv=uv,shade=np.full(X.shape,.66+.42*abs(c)))
def wide(S,t):
    z=zoom(t); u=ease(t/1.15); S.camera(x=SUNX-SUNX*u/z,y=SUNY-SUNY*u/z,zoom=z)          # the sun goes in a straight line from the middle to its place
    if t<1.15: S.sprite(P+'sky_A.png',-1919,0,w=1920,flip=True); S.sprite(P+'sky_A.png',0,-1079,w=1920,sy=-1); S.sprite(P+'sky_A.png',-1919,-1079,w=1920,flip=True,sy=-1)
    S.sprite(P+'sky_A.png',0,0,w=1920); cx,cy=S.project(SUNX,SUNY); S.shader(SUN,dict(rad=300.*(SUNR/300. if t>=1.15 else (SUNR*z)/300.),r0=1.02,fl=1.,o0=1.,o1=1.,o2=1.,o3=1.,o4=1.,am=.75-.45*u,zoom=1.,ce=(cx/540,-cy/540)))
    p=step(t); dark=ease((t-8.6)/1.2)
    if t>=RD.STRIPS[0]: S.sprite(P+'bare_A.png',0,0,w=1920)
    strips(S,t)
    later=[]
    for o in ALL[::-1]:
        q=quad(t,o)
        if q!='still': S.sprite(P+f"h_{o['n']}.png",o['x']-960,o['y']-540,h=o['h'],anchor=(.5,1),flip=bool(o['flip']))
        later.append((o,q))
    if t>=RD.STRIPS[-3]: S.sprite(P+'patch.png',0,0,w=1920,shadow=.35,shadow_off=(3,7),shadow_blur=8)
    pic(S,'reader',t,x=290*(1-ease((t-1.0)/.85)),shadow=.32,shadow_off=(20,44),shadow_blur=26)
    fx=lambda o:dict(tint=o['tint'])
    for o,q in later:
        X,Y=o['x']-960,o['y']-540
        if q=='still':
            gr=(0,0,1.5,1.5,0,-1,0,0)[int(p*4)%8] if o is SHEEP else (0,0,0,-1.2,-1.2,0,0,0)[int(p*4+3)%8] if o['pic'] in(8,9,10) else 0
            S.sprite(o['f'],X,Y,h=o['h'],anchor=(.5,1),flip=bool(o['flip']),shadow=.40,shadow_off=(5,8),shadow_blur=8,edge=.3,rot=gr,**fx(o)); continue
        if q is None: continue
        g,c=q; g=g-np.array([960,540.])
        if o['flip']: g=g[:,::-1]
        if c>.04: S.mesh(o['f'],g+np.array([5.,8.]),opacity=.40*c,tint=(0,0,0)); S.mesh(o['f'],g,shade=np.full(g.shape[:2],.72+.28*c),tint=o['tint'])
    fool_wide(S,t)
# ---------------------------------------------------------------- the near view
LK=dict(cx=600.,cy=64.,ct=4.,cc=8.); HG=dict(cx=520.,cy=-6.,ct=-6.,cc=12.)
B=him.acts([dict(t=0,**LK),dict(t=11.5,torso=-2,head=8,mv=3),dict(t=12.375,torso=-9,head=-6,rot=-3,mv=3),dict(t=14.25,torso=-5,head=-2,rot=-1,mv=4),dict(t=15.875,torso=3,head=0,rot=2,mv=4),dict(t=17.0,torso=4,head=14,rot=2,mv=4),dict(t=18.0,torso=-3,head=8,rot=-1.5,mv=4,**HG),dict(t=18.875,torso=-5,head=4,rot=-2,mv=3,X=.0),dict(t=20.25,torso=2,head=2,rot=1,mv=5)])
FACE=[(11.,'worry',dict(eyes='left',brows='up',mouth='flat')),(12.375,'shock',dict(eyes='left')),(14.25,'worry',dict(eyes='left',brows='up',mouth='o')),(15.75,'wonder',dict(eyes='left')),(17.0,'worry',dict(eyes='down',brows='up',mouth='flat')),(18.25,'sad',dict(eyes='down',brows='up',mouth='flat')),(20.0,'sad',dict(eyes='left',brows='up',mouth='flat'))]
def fool_near(S,t):
    p=step(t); i=max(k for k,b in enumerate(B) if p>=b['t']); b=B[i]; a0=B[max(0,i-1)]; m=b.get('mv',3); k=round((p-b['t'])*8)+1; u=1. if i==0 or k>=m else k/m; u=u*u*(3-2*u)
    q={n:(a0[n]*(1-u)+b[n]*u if isinstance(b[n],(int,float)) and n in a0 else b[n]) for n in b}; f=[x for x in FACE if p>=x[0]][-1]
    him.draw(S,-690,880,1500.,q,f[1],f[2],p)
def near(S,t):
    S.camera(); S.sprite(P+'sky_B.png',0,0,w=1920); S.sprite(P+'bare_B.png',0,0,w=1920)
    for o in ALL[::-1]: S.sprite(P+f"h_{o['n']}.png",(o['x']-960-150)*1.3,(o['y']-540+24)*1.3,h=o['h']*1.3,anchor=(.5,1),flip=bool(o['flip']))
    if t<12.6: pic(S,'reader',t,shadow=.34,shadow_off=(18,40),shadow_blur=26)
    pic(S,'hand',hand_t(t),shadow=.42,shadow_off=(16,46),shadow_blur=26)
    fool_near(S,t)
def hand_t(t):
    """its own clock; where nothing moves one picture is used again and again"""
    h=round((t-HAND0)*24)/24
    if h<0: return 99.
    return 4.5 if 4.5<h<7. else 8.8 if 8.8<h<9.95 else h
# ---------------------------------------------------------------- the page turns
def turn(S,t):
    s=t-PAGE; S.camera(); S.sprite(P+'page.png',0,0,w=1920)
    if s<1.35:
        with S.group(keep=True) as g: near(S,t)
        leafpage(S,g['tex'],s)
    pic(S,'pages',s,shadow=.40,shadow_off=(24,40),shadow_blur=30)
def leafpage(S,tex,s):
    """the valley is a sheet of paper, bound far to the left: its right edge lifts and goes over"""
    n=64; L=2140.; x0=-1180.; b=np.linspace(0,1,n+1); e=ease(s/1.72); phi=np.radians(np.clip(150*e*1.0-46*(1-b)*math.sin(math.pi*min(1,e*1.15))-10*(1-b),0,150)); dl=L/n; X=x0+np.r_[0,np.cumsum(np.cos(phi[:-1])*dl)]; Z=np.r_[0,np.cumsum(np.sin(phi[:-1])*dl)]
    D=3400.; q=D/(D-np.minimum(Z,D*.8)); m=(X>-1e9)
    ys=np.array([-540.,540.]); px=X*q; pts=np.stack([np.stack([px,np.full(n+1,y)*q],-1) for y in ys]); uv=np.stack([np.stack([(x0+b*L+960)/1920,np.full(n+1,v)],-1) for v in(1.,0.)])
    lift=min(1.,Z.max()/500.); 
    if lift>0:          # its shadow on the clean page below
        S.shader('uniform float ex,k; vec4 image(vec2 p){ float d=p.x*540.-ex; return vec4(.10,.06,.03,k*exp(-max(d,0.)/260.)*step(-60.,d)); }',dict(ex=float(px[-1]) if px[-1]>-1300 else -1300.,k=.55*lift*(1-ease((s-.8)/.4))))
    sh=1.02-.34*np.sin(phi)+.0; k0=int(np.searchsorted((x0+b*L),-960.))-1
    S.mesh(tex,pts[:,k0:],uv=uv[:,k0:],shade=np.stack([sh,sh])[:,k0:])
def draw(S,t):
    free(S)
    if t<CUT: wide(S,t)
    elif t<PAGE: near(S,t)
    else: turn(S,t)
    S.camera(); S.post.update(paper=.42,vig=.30,sat=1.02,contrast=1.04,gain=(1.02,1.,.97),bloom=.22)
