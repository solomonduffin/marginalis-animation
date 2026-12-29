"""s34 Five red suns. A ruled page on which a flat village lives; red suns come up in it; the page is seen from the side; the suns were the fingers of a hand.
clock.py: every time and place, camera. handmesh.py: the hand and its true sections. Blender (bl_hand.py) gives light and shadow, bake_hand.py paints and engraves the hand. The village is drawn here, live, and laid on the sheet as a mesh."""
import sys,os,math; sys.path[:0]=[p for p in(os.path.dirname(os.path.abspath(__file__)),'scenes/t_villagers') if p not in sys.path]
from kit import *
import numpy as np,cv2,skia; from PIL import Image
import clock as K, handmesh as HM, discs as DI
from moves import *
from kit.puppet import Puppet
DUR=K.DUR; U=360.; A='assets/plates/s34/'; C='assets/cut/'; FR=os.environ.get('S34FR','out/frames3d/s34/')
ln=lambda k:-(-1.42+.142*k)*U          # screen y of ruled line k (0 = the lowest)
XF,YF=lambda x:x*U,lambda y:-y*U
G='assets/plates/s34/cast/'
def setup(S):
    S.edge=0.                              # bake_cast.py has taken the pale rims away and drawn one ink line round everything
    for n in('green','redlady','yellow','redhood','pilgrim','bluelady'): setattr(S,'v_'+n,Puppet(S,G+'vil_'+n))
    S.yhand=(372,236); S.cock=Puppet(S,G+'cock'); S.H=HM.Hand(); S.page=S.tex('assets/plates/s33/page.png')
    S.dog={n:S.tex(G+f'{n}.png') for n in('alert','crouch','lieA','lieB','skid','leap',*('g%d'%i for i in range(6)))}
SH=dict(shadow=0.)                         # they are painted on the page, not lying on it: the only shadow in this land is that of the hand
# ---------------------------------------------------------------- how a thing is written on the page: brown ink, then colour
PEN=[0.]                                   # the clock of the pen: the first line stands on the page at .083 s (picture 2)
def born(p,x,extra=0.):
    k=(PEN[0]-(.10+.21*(x+2.67)/2.67+extra*.5))*8
    ink=dict(blend='mul',sat=0.,contrast=1.25,bright=1.12,tint=(.98,.84,.68)); return None if k<0 else dict(ink,opacity=.55) if k<1 else ink if k<2 else dict(sat=.45,opacity=.85) if k<3 else {}
def foot(S,x,y,w,b,o=.75,sy=1.):
    """the small dark patch under whatever stands on the grass"""
    if 'blend' not in b: S.sprite(G+'foot.png',x,y-1,w=w,blend='mul',opacity=o*b.get('opacity',1),sy=sy,**SH)
def thing(S,p,img,x,y,h,flip=False,dy=0,e=0.,fw=0.,**kw):
    b=born(p,x,e)
    if b is None: return
    if fw: foot(S,XF(x),YF(y),fw*U,b)
    S.sprite(G+img,XF(x),YF(y)+dy,h=h*U,anchor=(.5,1),flip=flip,**{**SH,**b,**kw})
# ---------------------------------------------------------------- the people. Who stands nearer is larger
SIZE=lambda y: .52-.23*y
def at(path,p):
    """path: (time, x, y[, looks left]). Between two different places he runs along a smooth curve, else he stands -> x,y,runs,looks left,units a second"""
    i=max([j for j,q in enumerate(path) if q[0]<=p+1e-6],default=0); a=path[i]; c=path[min(i+1,len(path)-1)]
    if (a[1],a[2])==(c[1],c[2]) or c[0]<=a[0]: return a[1],a[2],False,(a[3] if len(a)>3 else (i>0 and a[1]<path[i-1][1])),0.
    P=lambda j: np.array(path[j][1:3],float); u=clamp((p-a[0])/(c[0]-a[0])); far=lambda j: 0<=j<len(path) and (path[j][1],path[j][2])!=(path[min(max(j+(1 if j<i else -1),0),len(path)-1)][1],path[min(max(j+(1 if j<i else -1),0),len(path)-1)][2])
    h=c[0]-a[0]; m0=(P(i+1)-P(i-1))/(c[0]-path[i-1][0])*h if i>0 and far(i-1) else (P(i+1)-P(i))*.6; m1=(P(i+2)-P(i))/(path[i+2][0]-a[0])*h if i+2<len(path) and far(i+2) else (P(i+1)-P(i))*.6
    f=lambda u:(2*u**3-3*u**2+1)*P(i)+(u**3-2*u**2+u)*m0+(-2*u**3+3*u**2)*P(i+1)+(u**3-u**2)*m1
    q=f(u); v=(f(min(1,u+.05))-f(max(0,u-.05)))/(.1*h if .05<u<.95 else .05*h); return q[0],q[1],True,v[0]<0,float(np.hypot(*v))
def man(S,t,n,path,faces,acts=(),seed=1,hop=(),k=1.,lean=()):
    """acts: (time, 'point'|'look'|'tremble'|'idle'|'flee'|'talk')"""
    p=step(t); P=getattr(S,'v_'+n); b=born(p,path[0][1],.12)
    if b is None: return
    x,y,run,flip,sp=at(path,p); H=SIZE(y)*k*U
    if run: fast=sp*U/H>1.3; pose=VWALK(P,p,H,rate=min(2.1,max(.9,sp*U/(.62*H))),amp=1.3 if fast else .9,ph=seed); pose['torso']=pose.get('torso',0)+(11 if fast else 0)
    else: w=[m for s_,m in acts if s_<=p+1e-6]; w=w[-1] if w else 'idle'; pose=dict(point=POINT,look=LOOKUP,tremble=TREMBLE,idle=IDLE)[w](P,p,seed)
    Y=YF(y); up=0
    for h0 in hop:
        d=(p-h0)*8
        if 0<=d<4: up=(.10,.15,.11,.03)[int(d)]*H
    f='calm'
    for s_,m in faces:
        if s_<=p+1e-6: f=m
    if up:                                                                 # both arms up in the air
        u_=P.rig.get('up',{}); pose={**pose,**{q:v*.8 for q,v in u_.items()},'torso':-6,'head':-8}
    foot(S,XF(x),Y,H*.42*(1-.25*(up>0)),b); P.draw(XF(x),Y-up,H,t=t,pose=pose,face=f,flip=flip,seed=seed,**{**SH,**b})
PIG=[(0,-.95,-1.22),(.75,-.95,-1.22),(2.4,2.34,-1.30),(14,2.34,-1.30)]
DOG=[(0,-1.65,-1.18),(.75,-1.65,-1.18),(1.9,-.10,-.98,False),(14,-.10,-.98,False)]
def pig(S,t):
    p=step(t); b=born(p,-.95,.05)
    if b is None: return
    x,y,run,_,_=at(PIG,p); n=int(round(p*8)); foot(S,XF(x),YF(y),.30*U,b); S.sprite(G+'pig.png',XF(x),YF(y)-(9 if run and n%2 else 0),h=.27*U,rot=(6 if n%2 else -5) if run else 0,anchor=(.5,1),flip=False,**{**SH,**b})
def dog(S,t):
    """hunts the pig, stops dead when the ground opens, barks at it, crouches and watches; when the hand is gone it lies down quietly, head on its paws, before the man moves"""
    p=step(t); b=born(p,-1.6,.1)
    if b is None: return
    x,y,run,fl,_=at(DOG,p); n=int(round(p*8))
    if run: q='g%d'%(n%6)
    elif p<.8: q='crouch'
    else: fl=False; q='skid' if p<2.25 else ('crouch','alert','leap','alert')[n%4] if p<3.9 and p%1.<.55 else ('alert' if p<4.6 else 'crouch' if p<10.875 else 'lieA' if p<11.125 else 'lieB')
    foot(S,XF(x),YF(y)-2,.52*U,b); S.sprite(S.dog[q],XF(x),YF(y)+11,h=.50*U,anchor=(.5,.99),flip=fl,**{**SH,**b})
FL=-.047                                   # height of his floor on the page
SIT=dict(legL=(-62,),legR=(-66,),shinL=(66,),shinR=(74,))
def yellow(S,t):
    """the man who has barred his door: he sits and drinks; it comes up before him; he is against the door; when it has gone he kneels and feels the boards"""
    p=step(t); P=S.v_yellow; b=born(p,-1.8,.12)
    if b is None: return
    H=.64*U; fl=YF(FL); x=-2.02; jug='hand'; tip=0.; swap={}; face='calm'; how='sit'; rz=(0,0)
    if p<5.5: d=(p%1.75) if p<4.4 else 1.2 if p<4.625 else 0.; tip=1. if d<1. else 0.; pose=dict(armL=-58 if tip else -26,foreL=-66 if tip else -38,head=-14 if tip else 3,torso=-4 if tip else 0)
    elif p<5.875: pose=dict(armL=-26,foreL=-38,head=4,torso=5); face='calm' if p<5.625 else 'shock'                       # the jug sinks; he looks
    elif p<6.0: how='up'; pose=dict(armL=-40,foreL=-50,head=-6,torso=-8); face='shock'
    elif p<6.125: how='stand'; x=-2.12; rz=(-7,-34); pose=dict(armL=-52,foreL=-62,armR=-70,head=-14,torso=-10,legL=-26,legR=18,shinR=34); face='shock'
    elif p<6.25: how='stand'; x=-2.18; rz=(-4,-8); pose=dict(armL=-50,foreL=-66,armR=-60,head=-10,torso=-8,legL=-14); face='shock'
    elif p<11.5: how='stand'; x=-2.19; k=int(p*8)%2; q=K.pinch(t); pose=dict(armL=-20+3*k,foreL=-74-3*k,armR=-34-3*k,head=-4+2*k-6*q,torso=-6+k); rz=(-2,-14*(q>.3)*k); face='shock' if p<7.6 or 8.75<p<9.6 else 'scared'
    elif p<11.625: how='stand'; x=-2.10; pose=dict(armL=-45,foreL=-45,armR=-20,head=8,torso=6); face='scared'; jug='stool'; swap=dict(foreL='open')
    else:                                                                   # he kneels down and feels the boards where it stood
        x=-1.80; how='kneel'; jug='stool'; n=int(round((p-11.625)*8)); face='scared' if n<7 else 'shock'; swap=dict(foreL='open'); d=n in(2,3,5,6,7,8); PT=PAT if n<7 else PAT[:4]+(-26,); pose=BOW(*PT) if d else BOW(PT[0]-3,PT[1]-5,PT[2]-16,PT[3]-12,PT[4])
    r=pose.pop('root',None)
    if how=='sit': q=dict(legL=-60,legR=-66,shinL=64,shinR=70,root=(0,0,.112*H))
    elif how=='up': q=dict(legL=-34,legR=-38,shinL=44,shinR=50,root=(3,0,.07*H))
    elif how=='kneel': q=KNEEL(P,H,1.); q['shinL']*=1.13; q['shinR']*=1.14
    else: q=dict(root=(rz[0],0,rz[1]))
    if r: q['root']=(r[0],0,q.get('root',(0,0,0))[2]+r[2]-(.045*H if how=='kneel' else 0))
    pose={**q,**{k:v for k,v in pose.items() if k!='root'}}
    if 'blend' not in b:
        S.sprite(G+'stool.png',XF(-2.045),fl+4,h=.205*U,anchor=(.5,1),**SH)
        if jug=='stool': S.sprite(G+'jug5.png',XF(-2.055),fl+4-.170*U,h=.165*U,anchor=(.5,1),**SH)
        else: M=P.solve(XF(x),fl,H,pose=pose,t=t,seed=4); X,Y=P.point(M,'foreL',*S.yhand); S.sprite(G+'jug5.png',X,Y,h=.175*U,rot=-62 if tip else 4 if how=='sit' else 16,anchor=(.17,.36),**SH)
    P.draw(XF(x),fl,H,t=t,pose=pose,face=face,swap=swap,seed=4,**{**SH,**b})
PAT=(38,36,-44,4,-10)
def BOW(hip,to,arm,fore,head):
    """he bows on his knees: from the hips and the back together, so that coat and skirt stay one piece"""
    return dict(root=(hip,0,0),legL=-hip,legR=-hip,torso=to,armL=arm,foreL=fore,armR=-30,head=head)
def cock(S,t):
    p=step(t); b=born(p,-1.5,.2)
    if b is None: return
    f=5.9<p<7.0 or 2.7<p<3.3 or 1.1<p<1.5 or 8.9<p<9.7; k=int(p*8)%2; S.cock.draw(XF(-1.95),YF(1.105),.30*U,t=t,pose=dict(wing=(-50 if k else 15),root=(0,0,-14 if k else 0)) if f else dict(head=4*math.sin(p*3)),face='shock' if f or p>5.4 else 'calm',seed=8,**{**SH,**b})
def village(S,t):
    """everything on the page, in units of the page x 360: a meadow with a high horizon; house at the left, town on its hill at the right, the middle empty for what comes; the people end as one group in front at the right"""
    p=step(t); PEN[0]=step(t+1/24+1e-4)+.09; S.sprite(S.page,0,0,w=1920)
    T=lambda *a,**k: thing(S,p,*a,**k)
    if t>1.2: S.sprite(G+'land.png',0,0,w=1920,**SH)
    else:
        for i in range(64):                                                # the wash runs out from left to right (smooth, like wet colour)
            o=clamp((t-(.10+.21*(5.34*i/64)/2.67))*3.2)
            if o>0: S.sprite(G+'land.png',0,0,w=1920,crop=(i/64,0,(i+1)/64,1),opacity=o,sat=.3+.7*o,**SH)
    T('p_castle.png',2.02,.50,.92); T('tree_flora3.png',1.26,.46,.52,flip=True); T('chapel.png',2.38,.42,.74,e=.05,fw=.5); T('tree_round.png',1.60,.40,.30,e=.05,fw=.3); T('tree_flora.png',.42,.46,.46,e=.05); T('tree_round.png',.12,.44,.30,e=.1); T('tree_round.png',-.35,.43,.24)
    b=born(p,-1.6)
    if b is not None:
        foot(S,XF(-1.66),YF(-.195),2.02*U,b,.8,.28); b={**b,'contrast':.8,'bright':1.7,'opacity':b.get('opacity',1)*.8} if 'blend' in b else b; S.sprite(A+'house.png',XF((-2.62-.72)/2),YF((-.42+1.20)/2),w=1.90*U,**{**SH,**b})
    DI.draw(S,t,0.); DI.torn(S,t)
    cock(S,t); yellow(S,t); g=2*(int(p*2)%2)
    T('sheep3.png',2.36,.02,.21,e=.06,fw=.16); T('sheep1.png',2.08,.10,.15,dy=g,fw=.21)
    T('tree_round.png',-2.36,-.98,.44,flip=True,fw=.4); T('plough.png',-1.98,-1.18,.36,fw=.75)
    # the man in green: sun before him, sun behind him; he runs right round the first, the third stops him, he bolts to the others
    man(S,t,'green',[(0,1.30,-.42,True),(.75,1.30,-.42,True),(1.75,.40,-.33,True),(2.625,.40,-.33,True),(2.75,.40,-.33,False),(2.875,.40,-.33,False),(3.125,.02,-.52),(3.375,-.32,-.12),(3.625,.05,.27),(3.875,.36,-.05),(4.5,.74,-1.17,False),(14,.74,-1.17,True)],[(2.0,'shock'),(4.5,'scared')],acts=[(1.75,'idle'),(2.0,'look'),(4.5,'tremble'),(8.6,'look'),(11.25,'idle')],seed=7,hop=(2.125,2.625))
    man(S,t,'pilgrim',[(0,1.50,-.72,False),(14,1.50,-.72,True)] if p<2.2 else [(0,1.50,-.72,True),(14,1.50,-.72,True)],[(2.25,'shock'),(3.625,'scared')],acts=[(0,'idle'),(2.25,'look'),(3.625,'tremble')],seed=5,hop=(3.625,))
    dog(S,t)
    man(S,t,'bluelady',[(0,2.12,-.98,True),(14,2.12,-.98,True)],[(2.25,'shock'),(3.75,'scared')],acts=[(0,'idle'),(2.25,'point'),(3.75,'tremble'),(8.6,'point')],seed=11,k=1.02)
    man(S,t,'redhood',[(0,1.80,-1.12,False),(14,1.80,-1.12,False)] if p<2.2 else [(0,1.80,-1.12,True),(14,1.80,-1.12,True)],[(2.25,'shock'),(3.75,'scared')],acts=[(0,'idle'),(2.25,'look'),(3.75,'tremble')],seed=13,k=1.06,hop=(3.75,))
    pig(S,t)
    man(S,t,'redlady',[(0,-1.30,-.86,False),(.75,-1.30,-.86,False),(1.5,-.86,-.80,False),(3.125,-.86,-.80,False),(3.375,-.66,-1.10),(3.75,.25,-1.18),(4.125,1.26,-1.10,False),(14,1.26,-1.10,True)],[(2.25,'shock'),(3.0,'scared')],acts=[(1.5,'idle'),(2.25,'point'),(4.125,'tremble'),(8.6,'point')],seed=9,hop=(3.0,))
# ---------------------------------------------------------------- one picture
def window(t):
    """the part of the page that is seen, as a picture 16:9: middle x,y and zoom"""
    e,r,u,f=K.cam(t); P=[]
    for a in np.linspace(-1,1,9):
        for b in(-1,1):
            for x,y in((a*960,b*540),(b*960,a*540)):
                d=f*1920*K.FOC+r*x-u*y; P.append(None if d[2]>-1e-3 else e-d*e[2]/d[2])
    if any(q is None for q in P): return 0.,0.,.985
    P=np.array(P); x0,x1=np.clip([P[:,0].min(),P[:,0].max()],-2.667,2.667); y0,y1=np.clip([P[:,1].min(),P[:,1].max()],-1.5,1.5); w=max(x1-x0,(y1-y0)*16/9)*1.03
    if w>=5.33: return 0.,0.,.985
    return float((x0+x1)/2),float((y0+y1)/2),5.3334/w
def sheet(S,t,g,cx,cy,z):
    C=S.H.rings(t); hw,hh=2.6667/z,1.5/z; x=np.linspace(max(-2.6667,cx-hw),min(2.6667,cx+hw),300); y=np.linspace(min(1.5,cy+hh),max(-1.5,cy-hh),180); X,Y=np.meshgrid(x,y); P,_=K.project(np.stack(K.place(X,Y,t,C),-1),t); uv=np.stack([(X-cx)/(2*hw)+.5,(Y-cy)/(2*hh)+.5],-1)
    if cy-hh<=-1.49 and t>6.9 and t<10.6:       # the cut edge of the vellum
        x=np.linspace(-2.6667,2.6667,300); E=np.stack(K.place(x,0*x-1.494,t,C),-1); Q,_=K.project(np.stack([E,E-[0,0,.022]]),t); S.mesh('assets/plates/s33/page.png',Q,uv=np.stack(np.meshgrid(np.linspace(0,1,300),[.93,.95]),-1),shade=np.array([[.98]*300,[.62]*300]))
    S.mesh(g['tex'],P,uv=uv)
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
        S.camera(); sky(S,t); sheet(S,t,g,cx,cy,z); w=K.sm(K.T0,7.6,t)*(1-K.sm(10.0,K.T1-.03,t))
        f=layer(S,'shade',t)
        if f: show(S,f,blend='mul',opacity=w)
        f=layer(S,'hand',t)
        if f: show(S,f)
        if K.clip(t)>.01: DI.cap(S,t)
    S.camera(); S.post.update(paper=.42,vig=.30,sat=1.02,contrast=1.04,gain=(1.02,1.,.97),bloom=.22)
