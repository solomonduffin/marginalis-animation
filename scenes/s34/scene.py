"""s34 Five red suns. A ruled page on which a flat village lives; red suns come up in it; the page is seen from the side; the suns were the fingers of a hand.
clock.py: every time and place, camera. handmesh.py: the hand and its true sections. Blender (bl_hand.py) gives light and shadow, bake_hand.py paints and engraves the hand. The village is drawn here, live, and laid on the sheet as a mesh."""
import sys,os,math; sys.path[:0]=[p for p in(os.path.dirname(os.path.abspath(__file__)),'scenes/t_villagers') if p not in sys.path]
from kit import *
import numpy as np,cv2,skia; from PIL import Image
import clock as K, handmesh as HM, discs as DI
from moves import *
from kit.puppet import Puppet
DUR=K.DUR; U=360.; A='assets/plates/s34/'; C='assets/cut/'; FR='out/frames3d/s34/'
ln=lambda k:-(-1.42+.142*k)*U          # screen y of ruled line k (0 = the lowest)
XF,YF=lambda x:x*U,lambda y:-y*U
def setup(S):
    S.edge=.85
    for n in('green','redlady','yellow','orange','redhood','pilgrim','pointer','bluelady','overseer','rosegown'): setattr(S,'v_'+n,Puppet(S,C+'cast/vil_'+n))
    S.yhand=(395,225); S.cock=Puppet(S,C+'cast/cock'); S.H=HM.Hand(); S.page=S.tex('assets/plates/s33/page.png')
    S.dog={n:S.tex(C+f's02/dog4/{n}.png') for n in('alert','crouch','skid','leap',*('g%d'%i for i in range(6)))}
SH=dict(shadow=.34,shadow_off=(3,5),shadow_blur=6)
# ---------------------------------------------------------------- how a thing is written on the page: brown ink, then colour
def born(p,x,extra=0.):
    k=(p-(.375+.42*(x+2.67)/2.67+extra))*8
    return None if k<0 else dict(flat=.95,flatcol=(.36,.22,.13),opacity=.35) if k<1 else dict(flat=.75,flatcol=(.40,.25,.15),opacity=.7) if k<2 else dict(flat=.35,flatcol=(.5,.36,.24)) if k<3 else {}
def thing(S,p,img,x,k,h,flip=False,dy=0,e=0.,**kw):
    b=born(p,x,e)
    if b is None: return
    S.sprite(C+img,XF(x),(ln(k) if k<30 else YF(k-100))+dy,h=h*U,anchor=(.5,1),flip=flip,**{**dict(edge=.85),**SH,**b,**kw})
# ---------------------------------------------------------------- the people
def man(S,t,n,path,faces,h=.61,acts=(),seed=1,hop=()):
    """path: (time, x, line). Between two different places he runs; else he stands. acts: (time, 'point'|'look'|'tremble'|'idle')"""
    p=step(t); P=getattr(S,'v_'+n); b=born(p,path[0][1],.12)
    if b is None: return
    H=h*U; i=max([j for j,q in enumerate(path) if q[0]<=p+1e-6],default=0); a=path[i]; c=path[i+1] if i+1<len(path) else a; run=(a[1],a[2])!=(c[1],c[2]) and c[0]>a[0]; u=clamp((p-a[0])/(c[0]-a[0])) if run else 0.; u=u*u*(3-2*u)*.35+u*.65; x,k=a[1]+(c[1]-a[1])*u,a[2]+(c[2]-a[2])*u
    if run: flip=c[1]<a[1]; sp=math.hypot((c[1]-a[1])*U,(c[2]-a[2])*51)/(c[0]-a[0]); pose=VWALK(P,p,H,rate=min(1.95,max(.9,sp/(.6*H))),amp=1.25 if sp>200 else .9,ph=seed); pose['torso']=pose.get('torso',0)+(9 if sp>200 else 0)
    else:
        q=[j for j in path[:i+1]]; flip=(q[-1][3] if len(q[-1])>3 else (q[-1][1]<q[-2][1] if len(q)>1 else False)); w=[m for s_,m in acts if s_<=p+1e-6]; w=w[-1] if w else 'idle'; pose=dict(point=POINT,look=LOOKUP,tremble=TREMBLE,idle=IDLE)[w](P,p,seed)
    y=ln(k)
    for h0 in hop:
        d=(p-h0)*8
        if 0<=d<4: y-=(26,40,30,8)[int(d)]
    f='calm'
    for s_,m in faces:
        if s_<=p+1e-6: f=m
    P.draw(XF(x),y,H,t=t,pose=pose,face=f,flip=flip,seed=seed,**{**SH,**b})
def dog(S,t):
    """barks at the dot; runs when the others come; round and round in front"""
    p=step(t); D=[(0,-.16,4.6),(3.5,-.16,4.6),(4.5,.75,2.0),(5.6,1.95,2.2),(6.6,.6,2.2),(7.6,-.9,2.2),(8.9,.55,2.2),(10.1,1.7,2.2),(11.3,.2,2.2),(12.1,-.42,3),(14,-.42,3)]; b=born(p,-.3,.1)
    if b is None: return
    i=max(j for j,q in enumerate(D) if q[0]<=p+1e-6); a=D[i]; c=D[min(i+1,len(D)-1)]; run=a[1]!=c[1]; u=clamp((p-a[0])/max(.01,c[0]-a[0])); x,k=a[1]+(c[1]-a[1])*u,a[2]+(c[2]-a[2])*u; fl=c[1]<a[1] if run else i>=9
    n='g%d'%(int(round(p*8))%6) if run else ('alert' if (p<2.2 or p>11.5) else ('crouch','alert','leap','alert')[int(round(p*8))%4] if p%1.<.5 else 'crouch')
    S.sprite(S.dog[n],XF(x),ln(k)+13,h=.50*U,anchor=(.5,.99),flip=fl,edge=.85,**SH,**b)
def yellow(S,t):
    """the man who has barred his door"""
    p=step(t); P=S.v_yellow; b=born(p,-1.8,.12)
    if b is None: return
    H=.64*U; fl=YF(-.172); x=-1.80; drink=(p%1.75)<1.; jug=True; face='calm'
    if p<5.5: pose=dict(armL=-58 if drink else -20,foreL=-62 if drink else -30,head=-12 if drink else 3,torso=-4 if drink else 0); face='calm' if drink or p<1.6 else 'happy'
    elif p<5.75: pose=dict(armL=-30,foreL=-40,head=8,torso=3); face='shock'
    elif p<6.0: x=-1.93; pose=dict(armL=-95,foreL=-20,armR=-60,head=-10,torso=-12,root=(0,0,-22)); face='shock'; jug=False
    elif p<9.2: x=-2.09; k=int(p*8)%2; pose=dict(armL=-70+3*k,foreL=-35,armR=-40-3*k,head=-6+2*k,torso=-9); face='shock' if p<7.6 else 'scared'; jug=False
    elif p<11.: x=-2.0; r=p<10.3 and p>9.5; pose=dict(armL=-72 if r else -40,foreL=-8 if r else -50,armR=-10,head=2,torso=8 if r else -4); face='scared' if not r else 'calm'; jug=False
    elif p<12.5: x=-2.0; pose=dict(armL=-40,foreL=-40,armR=-20,head=8,torso=2); face='shock'; jug=False
    elif p<12.75: x=-1.86; pose=dict(armL=-55,foreL=-10,armR=-10,head=2,torso=26); face='shock'; jug=False
    else: x=-1.78; d=int(round((p-12.75)*8))%4 in(1,2); pose=dict(armL=-80 if d else -92,foreL=45 if d else 14,armR=-30,head=-26 if d else -34,torso=65 if d else 60); face='scared' if p<13.5 else 'shock'; jug=False
    pose={**KNEEL(P,H,1.),**{k:v for k,v in pose.items() if k!='root'}} if not('root' in pose) else {**KNEEL(P,H,.5),**pose}
    M=P.draw(XF(x),fl,H,t=t,pose=pose,face=face,seed=4,**{**SH,**b})
    if b=={} or 'flat' not in b or b['flat']<.5:
        if jug: X,Y=P.point(M,'foreL',*S.yhand); S.sprite(C+'s21/jug.png',X+4,Y-2,w=.115*U,rot=-28 if drink else 0,edge=.85,**SH)
        else: d=(p-5.75)*8; q=min(1.,d/4); S.sprite(C+'s21/jug.png',XF(-1.70+.10*q),fl-12-abs(math.sin(q*3.14))*34,w=.115*U,rot=100*q,edge=.85,**SH)
def cock(S,t):
    p=step(t); b=born(p,-1.5,.2)
    if b is None: return
    f=5.6<p<7.2 or 3.4<p<3.9; k=int(p*8)%2; S.cock.draw(XF(-1.95),YF(1.105),.30*U,t=t,pose=dict(wing=(-50 if k else 15),root=(0,0,-14 if k else 0)) if f else dict(head=4*math.sin(p*3)),face='shock' if f or p>5.6 else 'calm',seed=8,**{**SH,**b})
def village(S,t):
    """everything on the page, in units of the page x 360"""
    p=step(t); S.sprite(S.page,0,0,w=1920)
    T=lambda *a,**k: thing(S,p,*a,**k)
    T('s15/p_castle.png',1.92,14,.90); T('s02/tree_flora.png',1.17,14,.62,e=.05); T('s02/tree_flora3.png',-.52,15,.56,flip=True); T('s02/tree_round.png',.62,16,.36,e=.1); T('s02/tree_round.png',-2.36,0,.42,flip=True); T('s05/chapel.png',2.33,5,1.02); T('s02/tree_flora3.png',1.86,6,.62,flip=True,e=.05)
    b=born(p,-1.6)
    if b is not None: S.sprite(A+'house.png',XF((-2.62-.72)/2),YF((-.42+1.20)/2),w=1.90*U,**{**SH,**b})
    T('s02/v2/plough.png',-1.75,1,.36); T('s02/v2/sheep1.png',-.86,1,.25,dy=2*(int(p*2)%2)); T('s02/v2/sheep3.png',-.46,0,.30,e=.06); T('s02/v2/pig.png',2.2,1,.24,flip=True); T('s02/v2/lamb1.png',-1.16,.4,.18,flip=True)
    DI.draw(S,t,0.)
    cock(S,t); yellow(S,t)
    man(S,t,'orange',[(0,.12,14.6,False),(4.4,.12,14.6),(5.2,-.32,14.2,False),(7.4,-.32,14.2),(8.8,.75,14.2),(14,.75,14.2,True)],[(3.0,'shock'),(13.2,'calm')],acts=[(2.6,'point'),(5.2,'tremble'),(8.8,'point')],seed=3)
    man(S,t,'pilgrim',[(0,1.72,12,True),(1.2,1.72,12),(2.6,1.28,9.2,True),(4.85,1.28,9.2),(5.6,1.74,11,True),(14,1.74,11,True)],[(3.0,'shock'),(4.8,'scared')],acts=[(2.6,'look'),(5.6,'tremble')],seed=5,hop=(4.85,8.6))
    man(S,t,'green',[(0,1.0,7.6,True),(.9,1.0,7.6),(2.1,.36,7.6,True),(3.5,.36,7.6),(4.5,1.02,3),(5.4,2.0,3,True),(6.4,2.0,3),(7.9,.55,3),(8.4,.55,3),(9.9,-.85,3,False),(14,-.85,3,False)],[(2.35,'shock'),(3.6,'scared'),(13.,'shock')],acts=[(2.1,'look'),(2.7,'tremble'),(5.4,'tremble'),(9.9,'look')],seed=7,hop=(3.5,))
    man(S,t,'redlady',[(0,-.62,5.6,False),(3.75,-.62,5.6),(4.7,-1.45,3.2,False),(6.9,-1.45,3.2),(8.6,-.25,3.4),(9.2,-.25,3.4),(10.6,1.25,3.4,True),(14,1.25,3.4,True)],[(2.6,'shock'),(3.75,'scared')],acts=[(2.5,'point'),(4.7,'tremble'),(8.6,'tremble'),(11,'point')],seed=9,hop=(3.75,9.2))
    man(S,t,'bluelady',[(0,1.82,2.6,True),(4.2,1.82,2.6),(5.3,.7,2.9,True),(7.,.7,2.9),(8.8,-1.0,3,False),(9.6,-1.0,3),(10.9,.12,3,True),(14,.12,3,True)],[(3.2,'shock'),(4.2,'scared')],acts=[(3,'look'),(5.3,'point'),(8.8,'tremble')],seed=11)
    man(S,t,'redhood',[(0,1.25,2.6,True),(1.,1.25,2.6),(2.6,.62,2.6,True),(3.6,.62,2.6),(4.7,1.45,1.2),(5.7,2.3,1.2,True),(7.4,2.3,1.2),(8.9,1.5,1.2),(10.2,.62,1.0,True),(11.2,.62,1.0),(12.2,.85,2.4,True),(14,.85,2.4,True)],[(2.6,'shock'),(3.6,'scared')],acts=[(2.6,'look'),(5.7,'tremble'),(10.2,'look')],seed=13)
    dog(S,t)
# ---------------------------------------------------------------- one picture
def window(t):
    """the part of the page that is seen, as a picture 16:9: middle x,y and zoom"""
    e,r,u,f=K.cam(t); P=[]
    for a in np.linspace(-1,1,9):
        for b in(-1,1):
            for x,y in((a*960,b*540),(b*960,a*540)):
                d=f*1920*K.FOC+r*x-u*y; P.append(None if d[2]>-1e-3 else e-d*e[2]/d[2])
    if any(q is None for q in P): return 0.,0.,1.
    P=np.array(P); x0,x1=np.clip([P[:,0].min(),P[:,0].max()],-2.667,2.667); y0,y1=np.clip([P[:,1].min(),P[:,1].max()],-1.5,1.5); w=max(x1-x0,(y1-y0)*16/9)*1.03
    if w>=5.33: return 0.,0.,1.
    return float((x0+x1)/2),float((y0+y1)/2),5.3334/w
def sheet(S,t,g,cx,cy,z):
    hw,hh=2.6667/z,1.5/z; x=np.linspace(max(-2.6667,cx-hw),min(2.6667,cx+hw),130); y=np.linspace(min(1.5,cy+hh),max(-1.5,cy-hh),80); X,Y=np.meshgrid(x,y); Z=K.curlpage(X,Y,t); P,_=K.project(np.stack([X,Y,Z],-1),t); uv=np.stack([(X-cx)/(2*hw)+.5,(Y-cy)/(2*hh)+.5],-1); S.mesh(g['tex'],P,uv=uv)
    if cy-hh<=-1.49 and t>7.2:       # the cut edge of the vellum
        x=np.linspace(-2.6667,2.6667,130); E=np.stack([x,0*x-1.5,K.curlpage(x,0*x-1.5,t)],-1); Q,_=K.project(np.stack([E,E-[0,0,.022]]),t); S.mesh('assets/plates/s33/page.png',Q,uv=np.stack(np.meshgrid(np.linspace(0,1,130),[.93,.95]),-1),shade=np.array([[.98]*130,[.62]*130]))
def sky(S,t): DI.sky(S,t)
def layer(S,kind,t):
    f=FR+kind+'/%05d.jpg'%round(t*24); f=f if os.path.exists(f) else f[:-3]+'png'
    return f if os.path.exists(f) else None
def show(S,f,**k):
    a=np.asarray(Image.open(f).convert('RGBA')); key=('L',f); tx=S.tex(a,key=key); S.sprite(tx,0,0,w=1920,**k); S.junk.append(key)
def draw(S,t):
    S.junk=getattr(S,'junk',[]); [S._texs.pop(k).release() for k in S.junk if k in S._texs]; S.junk=[]
    if t<=K.T0 or t>=K.T1:
        e,_,_,_=K.cam(t); S.camera(e[0]*U,-e[1]*U,0,K.FULL/e[2]); village(S,t)
    else:
        cx,cy,z=window(t); S.camera(cx*U,-cy*U,0,z)
        with S.group(keep=True) as g: village(S,t)
        S.camera(); sky(S,t); sheet(S,t,g,cx,cy,z); w=K.sm(6.9,8.0,t)*(1-K.sm(11.6,12.45,t))
        f=layer(S,'shade',t)
        if f: show(S,f,blend='mul',opacity=w)
        f=layer(S,'hand',t)
        if f: show(S,f)
        if K.clip(t)>.01: DI.cap(S,t)
    S.camera(); S.post.update(paper=.42,vig=.30,sat=1.02,contrast=1.04,gain=(1.02,1.,.97),bloom=.22)
