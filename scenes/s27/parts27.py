"""s27: what the shots share: the two torn paintings as sheets of paper (Land), fire on their edges, smoke, the Compass in the ground, people who are thrown, crowds that stick to a tilted sheet"""
import sys,os,math,contextlib; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H_,'wayB')]
import numpy as np, skia
from kit import *
from kit.engine import F
from kit.flow import *
from kit import flow as FL, gags, chaosfool as CF, tear as TR
from paper3 import Paper,Geo,sheet,tearmap
O='assets/plates/s27/'; CAST='assets/cut/cast/'; R27='assets/cut/s27/ploughman'
@contextlib.contextmanager
def turned(S,x,y,ro):
    """everything inside is turned by ro degrees about (x,y): the camera is turned the other way for it alone"""
    c0=list(S.cam); a=math.radians(ro); P=np.array([x,y],float); d=np.array(c0[:2])-P; n=P+np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])@d; S.cam=[n[0],n[1],c0[2],c0[3],c0[4]+ro]
    try: yield
    finally: S.cam=c0
def inked(S,fn,w=2.2,mul=(.98,.86,.62)):
    with S.group(keep=True) as g: fn()
    S.shader(CF.INK,dict(g=g['tex'],px=(1/S.RW,1/S.RH),Ld=(1.,.2),w=w*S.ss,lit=0.,sh=.2,hot=(1,1,1),cool=(.5,.36,.5),inkc=(.075,.035,.05),mul=mul))
def stuck(S,x,y,L,lean=-74.,crack=True):
    """the Compass stands in a crack of the ground: its points at (x,y), length L"""
    a=math.radians(lean); p=skia.Path(); p.moveTo(-46,-4); p.lineTo(-20,3); p.lineTo(-4,-3); p.lineTo(16,5); p.lineTo(44,-2); p.lineTo(17,9); p.lineTo(-4,4); p.lineTo(-22,9); p.close()
    if crack: S.draw2d(lambda c:c.drawPath(p,skia.Paint(Color4f=skia.Color4f(.08,.03,.03,1),AntiAlias=True)),key='s27crack',w=100,h=30,x=x,y=y,sx=L/150.,sy=L/150.,res=2)
    inked(S,lambda:CF._shears(S,(x+L*.95*math.cos(a),y+L*.95*math.sin(a)),math.degrees(a)+270,13.,L))
class Land:
    """one painting as a torn sheet. (px,py) = the point of the picture (0..1) that lies at (x,y); scale; rot; amp = how deep its creases are"""
    def __init__(s,S,R,file,w,seed,panel=230,row=210,z=0.,shard=9999,crop=None,tint=(1,1,1),vell=(.80,.66,.48),slant=.5):
        s.S,s.R=S,R; s.t=S.tex(file); tw,th=s.t.size; s.w=w; s.h=w*th/tw; s.z=z; s.tint=tint; s.vell=vell; s.g=sheet((0,0,s.w,s.h),panel,row,shard,seed,slant=slant); s.dm=tearmap(S._gl,s.g,pad=1,img=file,res=.6); s.UV=s.g.V/[s.w,s.h]
    def put(s,x,y,p,scale=1.,rot=0.): s.M=(x,y,p[0]*s.w,p[1]*s.h,scale,math.radians(rot)); return s
    def at(s,u,v):
        """stage position of the point (u,v) of the picture, 0..1, and the turn of the sheet in degrees"""
        x,y,px,py,k,a=s.M; X,Y=u*s.w-px,v*s.h-py; c,q=math.cos(a),math.sin(a); return x+k*(c*X-q*Y),y+k*(q*X+c*Y)
    @property
    def rot(s): return math.degrees(s.M[5])
    def draw(s,level,amp=1.,ember=1.,thick=16.,tint=None,crack=.7,wob=0.,t=0.,shm=(.30,1.35),bend=None):
        x,y,px,py,k,a=s.M; g=s.g; V=g.V; X,Y=V[:,0]-px,V[:,1]-py
        if bend is not None: X,Y=bend(V[:,0]/s.w,V[:,1]/s.h,X,Y)
        X=X+g.jit[:,0]*8*amp; Y=Y+g.jit[:,1]*8*amp+wob*np.sin(V[:,0]*.006+t*11)*(V[:,0]/s.w); c,q=math.cos(a),math.sin(a); m=(F+s.z)/F; H=46*amp; W=np.stack([(x+k*(c*X-q*Y))*m,(y+k*(q*X+c*Y))*m,s.z-g.sig*H*k],1); tn=tint or s.tint
        if thick:          # the thickness of the skin it is painted on: the same sheet once more, bare, a little lower and to the right
            D=W+np.array([thick*.75*m*k,thick*m*k,6.]); s.R.draw(s.t,g,D,s.UV,hgt=level-14,op=1.,dm=s.dm,k=1.,rimk=1.,tint=(.0,.0,.0),flat=1.,flatcol=tuple(np.array(s.vell)*.46),crack=0.,vell=tuple(np.array(s.vell)*.62),ember=ember*.4)
        s.R.draw(s.t,g,W,s.UV,hgt=level+g.sig*18*amp,op=1.,dm=s.dm,k=1.1,rimk=1.3,ember=ember,tint=tn,crack=crack,vell=s.vell,shmin=shm[0],shmax=shm[1])
def flames(S,t,P,h=(70,150),seed=0,tint=(1.5,1.02,.62),op=1.,sway=1.):
    """painted fire: P = points (x,y[,k]) where a tongue stands. A new picture at each pose, every tongue on its own beat"""
    p=step(t)
    for i,q in enumerate(P):
        k=q[2] if len(q)>2 else 1.; 
        if k<=.03: continue
        n=int(p*8+rnd('fa',seed,i)*7); j=(n*5+i*3)%6; hh=(h[0]+(h[1]-h[0])*rnd('fh',seed,i))*k*(.8+.4*rnd('fj',seed,i,n)); S.sprite(O+f'flame{j}.png',q[0],q[1]+hh*.10,h=hh,w=None,sx=1.+.0*k,anchor=(.5,1.),flip=n%2==0,rot=sway*(8*math.sin(p*5+i)),tint=tint,opacity=op,emit=.35,wave=(hh*.05,hh*.8,p*7+i,1),wave_pin='bottom')
def sparks(S,t,x0,x1,y0,y1,n=160,seed=0,k=1.,up=520.):
    r=np.random.RandomState(seed+40); a=r.rand(n,5); ph=(t*(.35+.5*a[:,0])+a[:,1])%1; x=x0+(x1-x0)*a[:,2]+26*np.sin(ph*11+a[:,3]*6); y=y0+(y1-y0)*a[:,3]-ph*up; o=np.sin(ph*math.pi)*k; S.points(np.stack([x,y],1),2.5+6*a[:,4]**2,np.stack([2.3*o,.85*o,.18*o,o],1),blend='add')
def smoke(S,i,x,y,w,rot=0.,o=1.,flip=False,tint=(1,1,1),z=0): S.sprite(f'assets/cut/s10/smoke{i}.png',x,y,w=w,rot=rot,opacity=o,flip=flip,tint=tint,z=z,shadow=.45,shadow_off=(10,18),shadow_blur=26)
def birds(S,t,P,h=20,**k):
    p=step(t)
    for i,(x,y) in enumerate(P): S.sprite(f'assets/plates/s02/crow{int(p*8+i*2)%3}.png',x,y,h=h*(.7+.6*rnd('bh',i)),flip=i%3==0,**k)
FLING=[dict(armL=-150,armR=140,legL=48,legR=-52,head=-14),dict(armL=-110,armR=165,legL=66,legR=-22,head=12),dict(armL=-170,armR=95,legL=20,legR=-70,head=-20)]
def thrown(S,P,x,y,h,t,rot,i=0,face='shock',**fx):
    """a person in the air: arms and legs flung, a new pose of three at every second beat; (x,y) = the middle of the body"""
    q=FLING[(int(step(t)*4)+i)%3]; ps={k:v for k,v in q.items() if k in P.parts}; 
    if 'up' in P.parts: ps.update(up=(-118,-150,-96)[(int(step(t)*4)+i)%3],fore=(-40,10,-70)[(int(step(t)*4)+i)%3])
    a=math.radians(rot); P.draw(x-.5*h*math.sin(a),y+.5*h*math.cos(a),h,t=t,pose=ps,face=face,rot=rot,seed=i,**{**dict(shadow=.5,shadow_off=(8,16),shadow_blur=12),**fx})
