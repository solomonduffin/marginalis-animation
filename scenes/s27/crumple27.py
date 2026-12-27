"""s27, shot 2c: the good valley is hit by another painting and creases like paper. Grown out of wayB/crumple.py (the test the director chose); what is new: fewer and larger shards, the leading wave (wave27.py), stiff towers, thrown people with flung limbs, the last tower falls.
    S.cr=crumple27.Crumple(S); S.cr.draw(t), t 0 to 5 (the scene uses .35 to 4.85)"""
import os,sys,math; H_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'wayB'); R_=os.path.dirname(os.path.dirname(os.path.dirname(H_))); sys.path[:0]=[H_,os.path.join(R_,'scenes','s02')]
import numpy as np, moderngl
from kit import *
from kit.engine import F
import valley, paper3
from paper3 import Paper,Geo,sheet,tearmap
DUR=5.; HIT=False; P='assets/plates/s02/'; K='assets/cut/s02/'; O='assets/plates/s27/wayB_'; HAZE=(.80,.88,.93); sin=math.sin
def curve(K_):
    x,y=map(np.array,zip(*[(float(a),float(b)) for a,b in K_])); h=np.diff(x); d=np.diff(y)/h; m=np.zeros(len(x))
    for i in range(1,len(x)-1): m[i]=0 if d[i-1]*d[i]<=0 else 3*(h[i-1]+h[i])/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i])
    def f(t): i=int(np.clip(np.searchsorted(x,t)-1,0,len(h)-1)); u=min(1,max(0,(t-x[i])/h[i])); return float(y[i]*(1+2*u)*(1-u)**2+m[i]*h[i]*u*(1-u)**2+y[i+1]*u*u*(3-2*u)+m[i+1]*h[i]*u*u*(u-1))
    return f
# ---- the time law. HIT at 0, two poses of nothing, then the wave
NONE=.25
CREST=curve([(0,-1500),(NONE,-1420),(.55,-820),(.95,-150),(1.35,90),(2.0,130),(2.7,230),(3.05,560),(3.4,1250),(4.5,2600),(5.,2900)])      # where the crest stands on the screen (depth 0)
CAMX=curve([(0,0),(.70,0),(1.05,90),(1.5,430),(2.1,900),(2.65,1270),(3.1,1390),(3.7,1340),(4.5,1280)])
CAMY=curve([(0,0),(.7,0),(1.2,-95),(1.75,-20),(2.3,-90),(2.9,-15),(3.3,14),(4.5,0)]); ZOOM=curve([(0,1),(.6,1),(1.4,1.13),(2.5,1.12),(3.4,1.03),(4.5,1.0)]); ROLL=curve([(0,0),(.55,0),(1.2,-6),(1.75,-2.6),(2.35,-6),(2.95,-2.2),(3.35,1.2),(4.5,-.8)])
AMP=curve([(0,.8),(.6,.86),(1.3,1.),(2.7,1.),(3.3,.8),(4.5,.6)])          # how high the crest is
HELL=curve([(0,-900),(.85,-760),(1.5,-660),(2.1,-560),(2.7,-470),(3.2,-360),(3.8,-230),(4.15,-160),(4.5,60),(5.,420)])      # screen x of hell's torn edge
PULSE=curve([(0,0),(.9,0),(1.2,1),(3.0,1),(3.6,0),(4.5,0)])          # a second, lower swell runs behind the first: what is broken already heaves once more
SHOVE=curve([(0,0),(2.9,0),(3.3,60),(3.8,95),(4.2,110),(4.5,190),(5.,300)])          # hell leans on what is left
FIRE=curve([(0,.6),(.85,.7),(2.4,.8),(3.3,1.),(4.5,1.)])
LAND=None          # when the top of the castle comes down (set by scene.py)
def shake(t):
    """the blow: the whole picture jumps for three frames, then stands dead still until the wave comes in at 0.4 s. HIT=False if the blow is already in the shot before"""
    x,y=((0,0),(38,-9),(-24,7),(11,-3))[int(t*24+.01)] if HIT and t*24<3.99 else (0,0); d=t-LAND if LAND else -1; x+=26*math.exp(-d*9)*math.cos(d*46) if d>=0 else 0; y+=14*math.exp(-d*9)*math.sin(d*50) if d>=0 else 0; g=ramp(t,.42,.8)*(1-ramp(t,3.0,4.3)); p=int(t*24); return x+g*(rnd(p,1)-.5)*13,y+g*(rnd(p,2)-.5)*17
WAVEK=curve([(0,0),(.4,0),(1.1,1.),(3.2,1.),(3.9,.85),(5.,.85)])
def f0(z): return F/(F+z)
def front(t,z): return CREST(t)+CAMX(t)*f0(z)-(.055*z if z<3000 else 165+.01*(z-3000))          # the crest in the coordinates of a sheet in depth z; the distance follows a little later
class Card:
    def __init__(c,name,tex,x,y,s,z,box,panel,row,shard,seed,rake=0.,up=.3,out=1.,H=200.,k=.55,ki=.75,rot=10.,rb=0.,amp=.6,flat=0.,flip=False,slant=.5,rows_cut=(),tears=None,like=None,tint=(1,1,1),sat=1.,crackk=1.,skew=0.,extra=0.,hinge={},tilt=23.,jagk=.22,stiff=0.,shm=(.20,1.42)):
        c.__dict__.update({a:b for a,b in locals().items() if a!='c'}); c.hell=None
        if like: c.g,c.dm,c.N0=like.g,like.dm,like.N0; c.a=like.a
        else:
            c.a=z if not rake else None; c.g=sheet(box,panel,row,shard,seed,slant=slant,rows_cut=rows_cut,tears=tears,jag=jagk)
        r=np.random.RandomState(seed+5); c.tw,c.th=tex.size; V=c.g.V; u=(V[:,0]-x)/(s*c.tw); c.UV=np.stack([1-u if flip else u,(V[:,1]-y)/(s*c.th)],1); c.panelh=panel*math.sqrt(max(.05,1-ki*ki)); c.late=None
    def world(c,x,y,v,out=0.):
        """rest pixels (x,y moved, v = its height at rest) -> world"""
        if c.rake: b=c.rake; ym=c.ym; a=c.z+b*ym*(F+c.z)/F; z=(a-b*v)/(1+b*v/F); m=(F+z)/F
        else: z=np.full(len(x),float(c.z)); m=(F+z)/F
        return np.stack([x*m,y*m,z-out*m],1)
    def deform(c,t,V=None,sh=None,sig=0.,jit=0.):
        g=c.g; own=V is None
        if own: V,sh,sig,jit=g.V,g.vs,g.sig,g.jit
        u,v=V[:,0],V[:,1]; ym=(c.box[1]+c.box[3])/2; X=front(t,c.z); q=g.rnd[sh]; us=g.sc[sh,0]; yb=g.sb[sh]
        d=X-u+c.skew*(v-ym)+22*np.sin(v*.013+c.seed); ds=X-us+30*(q[:,0]-.5); d=d*(1-c.stiff)+ds*c.stiff; A=AMP(t)
        D=lambda e:np.where(e>0,c.k*e+(1-c.k)*170*(1-np.exp(-np.maximum(e,0)/170)),e)
        E=lambda e,o=1.35:np.where(e<-70,0,np.where(e<110,o*np.clip((e+70)/180,0,1)**1.2,1+(o-1)*np.exp(-(np.maximum(e,110)-110)/260)))
        Ev=E(d); Es=E(ds,1.6); ki=1-(1-c.ki)*np.minimum(Ev,1.25); x=us+(ds-D(ds))*(ds>0)+(u-us)*ki
        C=lambda e,res:np.where(e<0,np.exp(np.minimum(e,0)/95),(1-res)*np.exp(-np.maximum(e,0)/240)+res)
        res=.06+.20*q[:,1]; wz=np.clip((ds+230)/150,0,1); B2=PULSE(t)*np.exp(-(ds-690-60*q[:,2])**2/2/125**2); dB=PULSE(t)*(np.exp(-(ds-600)**2/2/110**2)-np.exp(-(ds-800)**2/2/110**2)); lift=c.H*.34*B2+c.H*A*(.6*wz*C(ds,res)+(1-.6*wz)*C(d,res)); slip=np.floor(np.clip((ds-420-500*q[:,2])/60,0,2))/2; late=np.where(q[:,5]<.55,np.clip((t-3.35-1.05*q[:,2])/.09,0,1),0.); lift=lift*(1-.35*slip)-late*(9+14*q[:,1])*(own*1.); sv=SHOVE(t)*np.exp(-np.maximum(0,u-CAMX(t)*f0(c.z)+300)/700); hi=np.clip((yb-v)/320,0,1)
        x=x+c.H*.55*A*np.exp(-(d-20)**2/2/130**2)*(.35+.65*hi)+sv
        rr=c.rot*(q[:,3]*2-1)+c.rb; rs=rr*Es+(c.tilt*np.exp(-(ds+30)**2/2/95**2)-c.tilt*.75*np.exp(-(ds-190)**2/2/110**2))*A*wz+c.tilt*.5*dB+3*slip*(q[:,4]-.5)+late*4.5*(q[:,4]-.5); a=np.radians(rs); xs=us+(ds-D(ds))*(ds>0); px,py=x-xs,v-yb; co,si=np.cos(a),np.sin(a); x2=xs+co*px-si*py; y2=yb+si*px+co*py-lift
        h=c.amp*c.panelh*sig*np.minimum(Ev,1.4)
        if own: x2=x2+jit[:,0]*c.panel*.09*Ev; y2=y2+jit[:,1]*c.panel*.09*Ev-c.up*h
        out=c.out*h
        for s_,(yh,deg) in c.hinge.items():          # the piece above a line folds over towards us
            m=(sh==s_)&(v<yh)
            if np.any(m): b=np.radians(deg)*np.clip(Es[m],0,1.35); L=(yh-v[m]); y2=np.where(m,y2+(yh-v)*(1-math.cos(1)*0-np.cos(np.radians(deg)*np.clip(Es,0,1.35))),y2); out=np.where(m,out+(yh-v)*np.sin(np.radians(deg)*np.clip(Es,0,1.35)),out)
        if c.late and own and t>c.late[1]:          # the top of the keep breaks off, tips over to the right and falls behind the heap
            y2=np.where(sh==c.late[0],y2+9000,y2)          # from here on it is keepfall() in scene.py
        c.ym=ym; W=c.world(x2,y2,v,out); return W,Ev,Es,lift
    def ready(c,R):
        c.ym=(c.box[1]+c.box[3])/2
        if c.like: return
        c.dm=tearmap(R.c,c.g); V=c.g.V; W=c.world(V[:,0],V[:,1],V[:,1],0); A=W[c.g.T]; n=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; c.N0=n*np.where(n[:,2]>0,-1,1)[:,None]
    def draw(c,R,t,level):
        W,Ev,Es,lift=c.deform(t); order=-c.g.sc[c.g.sh,0]*10
        op=np.clip((Es-.12)*1.6,0,1); h=level+(-(W[:,2]-c.world(c.g.V[:,0],c.g.V[:,1],c.g.V[:,1])[:,2]))*.5+op*(10+14*c.g.rnd[c.g.vs,5])-c.g.sc[c.g.vs,0]*.01*op
        fr=FIRE(t); eb=0. if fr<=0 else fr*np.clip(1-(R.project(W)[:,0]-HELL(t)-60)/430,0,1)**1.3*op
        R.draw(c.tex,c.g,W,c.UV,tile=c.name=='sky',emb=eb,hgt=h,op=op,order=order,dm=c.dm,shmin=c.shm[0],shmax=c.shm[1],tint=c.tint,flat=c.flat,flatcol=HAZE,sat=c.sat,k=max(.55,min(1.,F/(F+c.z)*1.25)),N0=c.N0,crack=c.crackk)
class Thing:
    """a cut-out that is thrown up when the crest reaches it, turns over in the air (8 poses), and comes down on the broken ground"""
    def __init__(c,name,tex,x,y,h,card,seed,fly=1.,flip=False,lead=60.,keep=False,w=None,ay=1.,spin=1.):
        c.__dict__.update({a:b for a,b in locals().items() if a!='c'}); r=np.random.RandomState(seed); c.r=r.rand(8); tw,th=tex.size; c.H=h; c.W=w or h*tw/th; c.g=sheet((-.5*c.W,-c.H*ay,.5*c.W,c.H*(1-ay)),max(c.W/3,30),c.H/2,9999,seed,slant=.2); V=c.g.V; u=V[:,0]/c.W+.5; c.UV=np.stack([1-u if flip else u,V[:,1]/c.H+ay],1); c.t0=None
    def when(c):
        for i in range(0,int(DUR*48)):
            if front(i/48,c.card.z)>c.x-c.lead: return i/48
        return 99.
    def draw(c,R,t,level):
        if c.t0 is None: c.t0=c.when(); c.cs=int(np.argmin(abs(c.card.g.sc[:,0]-c.x)+.4*abs(c.card.g.sc[:,1]-c.y)))
        p=step(t); q=p-step(c.t0); G,_,Es,_=c.card.deform(t if q<0 else p,np.array([[c.x,c.y]]),np.array([c.cs])); V=c.g.V; m=(F+c.card.z)/F; bend=0.
        if q<=0: a=0.; dx=dy=0.
        else:
            v0=(900+620*c.r[0])*c.fly; g=2700.; T=2*v0/g; u=min(q,T); dy=-(v0*u-.5*g*u*u); dx=(120+420*c.r[1])*c.fly*u; end=(c.r[2]*2-1)*75*c.spin; a=(c.r[3]*2-1)*280*c.spin*min(1,u/T)*(1-u/T*.0); a=end*(u/T)+math.copysign(140,end)*c.spin*sin(math.pi*u/T); bend=min(1,q/.25)*(.5+.5*sin(q*9)) if u<T else .55
        a=math.radians(a); co,si=math.cos(a),math.sin(a); cy=-c.H*(c.ay-.5); X=V[:,0]; Y=V[:,1]-cy*(q>0); W=np.stack([G[0,0]+(co*X-si*Y+dx)*m,G[0,1]+(si*X+co*Y+cy*(q>0)+dy)*m,G[0,2]-8-c.g.sig*c.W*.13*bend*m],1)
        R.draw(c.tex,c.g,W,c.UV,hgt=level+14+(60 if 0<q else 0)*(dy<-5)+c.g.sig*c.W*.05*bend,k=.7,tint=(1,1,1),crack=.6)
class Ribbon:
    """a strip torn out of the river (or a hedge) that stands up: folded stiffly, not flowing"""
    def __init__(c,name,tex,crop,width,length,seg,card,x,y,t0,seed,heads,side=1.,snap=None):
        c.__dict__.update({a:b for a,b in locals().items() if a!='c'}); n=int(length/seg)+1; s=np.linspace(0,length,n); c.b=None
        if snap: c.b=int(n*snap[1])+1; s=np.insert(s,c.b,s[c.b-1]); n+=1
        c.q0=s; r=np.random.RandomState(seed); V=[];T=[];
        for i,q in enumerate(s):
            for j in(0,1,2): V.append((q+(r.uniform(-.28,.28)*seg if 0<i<n-1 else 0),(j-1)*width/2))
        for i in range(n-1):
            if c.b and i==c.b-1: continue
            for j in(0,1): a=i*3+j; T+=[(a,a+3,a+1),(a+1,a+3,a+4)] if r.rand()<.5 else [(a,a+3,a+4),(a,a+4,a+1)]
        c.g=Geo(V,T,np.array([int(c.b is not None and t_[0]>=c.b*3) for t_ in T])); c.n=n; c.s=s; c.r=r.rand(n,4); u0,v0,u1,v1=crop; V=np.array(V); c.UV=np.stack([u0+(u1-u0)*V[:,0]/length,v0+(v1-v0)*(V[:,1]/width+.5)],1)
    def frame(c,t):
        """middle line and width direction of every joint, world units relative to its foot"""
        q=max(0.,t-c.t0); st=lambda a,b:min(1,max(0,(q-a)/b)); n=c.n; f=c.s/c.length
        ang=np.zeros(n)
        for i in range(n):
            gr=back_out(st(.02+.45*f[i],.38)) if q>0 else 0; th=np.interp(f[i],[h[0] for h in c.heads],[h[1] for h in c.heads]); fall=st(1.0+.3*(1-f[i]),1.2); ang[i]=th*gr*(1-.42*fall*f[i])+(c.r[i,0]-.5)*46*min(1,gr)+ (9*sin(q*7+f[i]*5))*gr*math.exp(-q*1.2)
        a=np.radians(ang); sg=np.diff(c.s,prepend=0); M=np.zeros((n,3)); M[:,0]=np.cumsum(np.cos(a)*sg)*c.side; M[:,1]=-np.cumsum(np.sin(a)*sg); tw=np.radians(np.clip(24+.40*np.abs(ang)+(c.r[:,1]-.5)*60*(ang!=0),12,86)); W=np.stack([np.sin(tw)*np.sin(a)*c.side,np.sin(tw)*np.cos(a),-np.cos(tw)],1); M[:,2]=-np.cumsum(np.abs(np.sin(a))*sg)*.10
        if c.b and q>c.snap[0]:
            z=q-c.snap[0]; k=c.b; w=math.radians(330*z); mid=M[k:].mean(0); co,si=math.cos(w),math.sin(w); D=M[k:]-mid; M[k:]=mid+np.stack([co*D[:,0]-si*D[:,1],si*D[:,0]+co*D[:,1],D[:,2]-90*z],1)+np.array([260*z,-520*z+1500*z*z,0]); w_=W[k:].copy(); W[k:,0]=co*w_[:,0]-si*w_[:,1]; W[k:,1]=si*w_[:,0]+co*w_[:,1]
            b=min(1.,z/.35); th=math.radians(58*b); co,si=math.cos(th)*1.,math.sin(th); D=M[:k].copy(); M[:k,0]=co*D[:,0]-si*D[:,1]; M[:k,1]=si*D[:,0]+co*D[:,1]; w_=W[:k].copy(); W[:k,0]=co*w_[:,0]-si*w_[:,1]; W[:k,1]=si*w_[:,0]+co*w_[:,1]
        return M,W
    def draw(c,R,t,level):
        if t<c.t0: return
        G,_,_,_=c.card.deform(t,np.array([[c.x,c.y]]),np.array([int(np.argmin(abs(c.card.g.sc[:,0]-c.x)))])); M,W=c.frame(t); m=(F+c.card.z)/F; o=min(1,(t-c.t0)/.12); Q=np.zeros((c.n*3,3))
        for j in(0,1,2): Q[j::3]=G[0]+(M+W*(j-1)*c.width/2*o)*m
        R.draw(c.tex,c.g,Q,c.UV,hgt=level+30-M[:,1].repeat(3)*.05,op=1.,dm=c.dm,k=.9,crack=1.,order=np.arange(len(c.g.T))*1.); c.M=G[0]+M*m; c.Wd=W
def under_tex(S):
    """the bare page under the painted ground: old brown vellum, ruled, with ghosts of older ink"""
    from PIL import Image; import cv2
    v=np.asarray(Image.open(os.path.join(R_,'assets','tex','vellum_mul.png')).convert('L')).astype('f4')/255; v=np.tile(v,(math.ceil(435/v.shape[0]),math.ceil(4600/v.shape[1])))[:435,:4600]; v=v/v.mean(); r=np.random.RandomState(3); n=cv2.resize(r.rand(12,110).astype('f4'),(4600,435),interpolation=cv2.INTER_CUBIC); b=(np.array([.60,.45,.29])[None,None]*(.72+.5*n[...,None])*v[...,None]**1.5)
    l=np.zeros((435,4600),np.uint8)
    for y in range(24,435,34): cv2.line(l,(0,y),(4600,y+3),90,1,cv2.LINE_AA)
    b=b*(1-l[...,None]/255*.7); return premul_tex(S,np.dstack([b,np.ones((435,4600))]))
def premul_tex(S,a):
    a=np.clip(a,0,1); t=S._gl.texture((a.shape[1],a.shape[0]),4,np.ascontiguousarray((a*255+.5).astype(np.uint8)).tobytes()); t.build_mipmaps(); t.anisotropy=8.; t.repeat_x=t.repeat_y=False; return t
def grab(S,fn,cx=0.):
    """draws fn() alone at camera cx and returns the picture as premultiplied float (1080,1920,4)"""
    from PIL import Image
    S.camera(cx)
    with S.group(keep=True) as g: fn()
    a=np.frombuffer(g['fbo'].read(components=4,dtype='f2'),'f2').reshape(S.RH,S.RW,4)[::-1].astype('f4')
    if a.shape[:2]!=(1080,1920): import cv2; a=cv2.resize(a,(1920,1080),interpolation=cv2.INTER_AREA if S.ss>1 else cv2.INTER_LINEAR)
    return a
def cut(a,x0,x1):
    b=a.copy(); b[:,:x0]=0; b[:,x1:]=0; m=b[...,3]>.02; ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; y0,y1,xa,xb=ys[0],ys[-1]+1,xs[0],xs[-1]+1; return b[y0:y1,xa:xb],(xa-960,y0-540,xb-960,y1-540)
class Crumple:
    def __init__(s,S):
        import importlib.util
        s.S=S; s.R=Paper(S); T=lambda n:S.tex(n); pl=valley.PLANES; s.A=s.actors()
        def card(n,tex=None,**k): f,x,y,sc,z,h,fl=pl[n]; k.setdefault('flat',h); tex=T(tex or f); w=tex.size[0]*sc; return Card(n,tex,x-(w if fl else 0),y,sc,z,flip=bool(fl),**k)
        c={}
        c['sky']=card('sky',box=(-1010,-800,1750,-108),panel=210,row=170,shard=640,seed=3,up=.05,out=1.,H=30,k=.86,ki=.90,rot=3,tilt=3.,amp=.62,slant=2.2,rows_cut=(-330,),crackk=.9,shm=(.46,1.25))
        c['far']=card('far',box=(-985,-362,1900,300),panel=150,row=140,shard=420,seed=44,up=.25,H=170,tilt=10.,k=.72,ki=.84,rot=7,amp=.7,slant=.9)
        c['castle']=card('castle',box=(-1010,-520,-175,440),panel=165,row=170,shard=300,seed=25,up=.25,H=300,tilt=15.,k=.70,ki=.97,rot=3,rb=9,amp=.34,slant=.3,stiff=1.,tears=(-585,),rows_cut=(-150,),jagk=.12,shm=(.34,1.35))
        c['patmos']=card('patmos',box=(330,-440,1356,340),panel=128,row=120,shard=330,seed=6,up=.28,H=420,k=.68,ki=.84,rot=11,rb=5,amp=.62,slant=.7,tears=(690,1010))
        c['water']=card('water',box=(60,88,2700,358),panel=150,row=130,shard=560,seed=7,rake=.8,up=.8,out=.5,H=520,k=.64,ki=.78,rot=9,amp=.55)
        c['bank']=card('bank',box=(520,38,2700,188),panel=160,row=110,shard=600,seed=8,up=.5,H=540,k=.64,ki=.76,rot=13,amp=.55)
        c['clump_b']=card('clump_b',tex=P+'clump_b3.png',box=(1560,-265,2033,148),panel=130,row=120,shard=250,seed=18,up=.2,H=590,k=.64,ki=.8,rot=16,rb=8,amp=.6)
        c['hedge']=card('hedge',box=(-1000,-60,368,360),panel=165,row=150,shard=520,seed=9,rake=0,up=.5,H=560,k=.63,ki=.74,rot=13,amp=.6)
        c['bank2']=card('bank2',box=(130,128,1330,203),panel=150,row=75,shard=520,seed=10,up=.5,H=550,k=.64,ki=.76,rot=12,amp=.5)
        c['clump_a']=card('clump_a',box=(235,-170,665,183),panel=110,row=115,shard=230,seed=11,up=.2,H=600,k=.64,ki=.8,rot=14,rb=10,amp=.6)
        und=under_tex(S); c['under']=Card('under',und,-1300,365,1.,120.,box=(-1300,365,3300,800),panel=190,row=150,shard=760,seed=17,up=.7,out=.5,H=330,k=.64,ki=.8,rot=8,amp=.5,tilt=14.)
        c['field']=card('field',tex=P+'field3.png',box=(-1080,130,726,560),panel=165,row=150,shard=520,seed=12,rake=.9,up=.85,out=.35,H=640,k=.62,ki=.74,rot=12,amp=.55,rows_cut=(330,))
        c['meadow']=card('meadow',box=(250,92,3000,640),panel=185,row=170,shard=640,seed=13,rake=.6,up=.8,out=.4,H=670,k=.62,ki=.74,rot=12,amp=.55,rows_cut=(400,))
        c['verge']=card('verge',box=(-1240,418,680,640),panel=180,row=150,shard=620,seed=14,up=.5,H=560,k=.62,ki=.76,rot=14,amp=.6)
        c['near_grass']=card('near_grass',box=(760,436,2824,680),panel=180,row=150,shard=620,seed=15,up=.5,H=560,k=.62,ki=.76,rot=14,amp=.6)
        c['tree']=Card('tree',T(K+'tree_flora3.png'),*(lambda t:(2206-.62*680*t[0]/t[1],394-680,680/t[1]))(T(K+'tree_flora3.png').size),0,box=(2206-.62*680*T(K+'tree_flora3.png').size[0]/T(K+'tree_flora3.png').size[1],-286,2206+.38*680*T(K+'tree_flora3.png').size[0]/T(K+'tree_flora3.png').size[1],394),panel=150,row=170,shard=9999,seed=19,up=.1,H=640,k=.62,ki=.84,rot=0,rb=24,amp=.55)
        g=c['castle'].g; k_=g.ns//2; g.rnd[:k_]=g.rnd[k_:]; g.sc[:k_,0]=g.sc[k_:,0]; g.sb[:k_]=g.sb[k_:]; c['castle'].late=(0,3.95)          # upper and lower half move as one piece until then
        for k_ in c.values(): k_.ready(s.R)
        # what lies flat on the ground at rest goes with it: the furrow and the clods on the field, the flowers on the meadow
        a=s.A['earth']; b=premul_tex(S,a); c['furrow']=Card('furrow',b,-960,-540,1.,c['field'].z,box=c['field'].box,panel=165,row=150,shard=520,seed=12,rake=.9,up=.85,out=.35,H=640,k=.62,ki=.74,rot=12,amp=.55,like=c['field']); c['furrow'].ready(s.R)
        b=premul_tex(S,s.A['flowers']); f=c['meadow']; c['flowers']=Card('flowers',b,-960,-540,1.,f.z,box=f.box,panel=185,row=170,shard=640,seed=13,rake=.6,up=.8,out=.4,H=670,k=.62,ki=.74,rot=12,amp=.55,like=f); c['flowers'].ready(s.R)
        b=premul_tex(S,s.A['reeds']); c['reeds']=Card('reeds',b,-960,-540,1.,f.z,box=f.box,panel=185,row=170,shard=640,seed=13,rake=.6,up=.8,out=.4,H=670,k=.62,ki=.74,rot=12,amp=.55,like=f); c['reeds'].ready(s.R)
        s.c=c; s.th={}
        def thing(n,a,x0,x1,cd,seed,**k): im,(l,tp,r,b)=cut(a,x0,x1); s.th[n]=Thing(n,premul_tex(S,im),(l+r)/2,b,b-tp,c[cd],seed,**k)
        TM=s.A['team']; thing('man',TM,0,347,'field',21,fly=.95); thing('plough',TM,347,826,'field',22,fly=.62,spin=.55); thing('horse',TM,826,1300,'field',34,fly=.42,spin=.5); thing('sower',s.A['sower'],0,1920,'hedge',24,fly=1.05)
        for i,(a,b) in enumerate(s.A['sheep_x']): thing(f'sheep{i}',s.A[f'sheep{i}'],0,9999,'meadow',30+i,fly=.8+.1*i)
        for i in(0,1): thing(f'swan{i}',s.A[f'swan{i}'],0,1920,'water',40+i,fly=.7)
        tr=T(K+'tree_round.png'); tw,th=tr.size
        for n,x,y,k,fl,sd in(('bush_a',262,92,.40,False,51),('bush_b',352,128,.24,True,52)): s.th[n]=Thing(n,tr,x+k*tw/2,y+k*th,k*th,c['clump_a'],sd,fly=1.25,flip=fl)
        for i,(x,y,h,cd,fl) in enumerate(((1060,230,150,'meadow',0),(1330,215,190,'meadow',1),(1720,220,170,'meadow',0))): s.th[f'xb{i}']=Thing(f'xb{i}',tr,x,y,h,c[cd],60+i,fly=1.2,flip=bool(fl))
        # ribbons: the river stands up; two hedges snap
        def rib(n,*a,**k): r=Ribbon(n,*a,**k); r.dm=tearmap(S._gl,r.g,pad=1); s.th[n]=r
        rib('river',T(P+'water2.png'),(.24,.12,.60,.97),175,1500,92,c['water'],800,215,1.18,70,[(0,8),(.12,40),(.3,96),(.52,84),(.66,120),(.8,190),(1,262)])
        rib('hedge1',T(P+'hedge2.png'),(.30,.10,.66,.32),92,620,62,c['hedge'],-160,60,.80,71,[(0,20),(.4,75),(1,130)],snap=(.42,.45))
        rib('hedge2',T(P+'bank.png'),(.2,.05,.5,.6),70,560,60,c['bank'],1150,90,1.62,72,[(0,20),(.4,80),(1,150)],snap=(.50,.5))
        # hell
        t=T('assets/plates/s27/hell_back27.png'); w,h=t.size; s.hb=Geo; s.h={}
        for n,f,sc,z,box,sd,pn in(('back','assets/plates/s27/hell_back27.png',.80,2300,None,81,120),('prow','assets/plates/s27/hell_prow27.png',.98,150,None,82,115)):
            t=T(f); w,h=t.size[0]*sc,t.size[1]*sc; g=sheet((-w,-h/2,0,h/2),pn,115,9999,sd,slant=.6,coast=150 if n=='back' else 0); s.h[n]=dict(t=t,g=g,w=w,h=h,z=z,dm=tearmap(S._gl,g,pad=1,img=f),UV=np.stack([g.V[:,0]/w+1,g.V[:,1]/h+.5],1))
        s.order=['sky','far','HB','castle','patmos','haze','water','bank','clump_b','hedge','hedge2','bank2','clump_a','bush_b','bush_a','hedge1','swan0','swan1','sower','river','under','field','furrow','horse','plough','man','HP','xb2','tree','reeds','meadow','flowers','xb0','xb1',*[f'sheep{i}' for i in range(6)],'WAVE','verge','near_grass']
        s.bits(); q=np.zeros((24,24,4),np.uint8); import cv2; cv2.fillPoly(q,[np.array([(3,6),(13,2),(21,9),(18,20),(7,21)])],(255,255,255,255),cv2.LINE_AA); s.chip=S.tex(q,key='crB_chip')
    def actors(s):
        """the figures of the first picture of s02, each drawn alone by s02's own code"""
        import importlib.util; S=s.S; sp=importlib.util.spec_from_file_location('s02_scene',os.path.join(R_,'scenes','s02','scene.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); s.m=m; keep={k:getattr(S,k) for k in('V','perch') if hasattr(S,k)}; m.setup(S); s.V=dict(S.V); S.film=0.; S.edge=0.; A={}
        sprite,mesh,points,draw2d=S.sprite,S.mesh,S.points,S.draw2d; earth=lambda f:isinstance(f,str) and any(q in f for q in('earthbank','curl','furrow'))
        def only(e):
            S.sprite=lambda im,*a,**k:sprite(im,*a,**({**k,'shadow':0})) if earth(im)==e else None
            S.mesh=(lambda *a,**k:mesh(*a,**k)) if e else (lambda *a,**k:None); S.points=(lambda *a,**k:points(*a,**k)) if e else (lambda *a,**k:None)
        sm=S.sprite_m; nosh=lambda im,M,**k:sm(im,M,**{**k,'shadow':0})
        def hid(im,M,**k): return None
        try:
            S.sprite_m=nosh; only(False); A['team']=grab(S,lambda:m.team(S,0.)); A['sower']=grab(S,lambda:m.sower(S,0.)); only(True)
            pd=type(S.plough).draw; hold=(S.plough0,S.horse0); fake=lambda P:type('N',(),dict(draw=lambda q,*a,**k:None,h=P.h,solve=lambda q,*a,**k:P.solve(*a,**k),point=lambda q,*a,**k:P.point(*a,**k)))(); S.plough0,S.horse0=map(fake,hold); S.draw2d=lambda *a,**k:None
            A['earth']=grab(S,lambda:m.team(S,0.)); S.plough0,S.horse0=hold; S.draw2d=draw2d; S.points=lambda *a,**k:None; S.sprite=lambda im,*a,**k:sprite(im,*a,**{**k,'shadow':0})
            def field():                       # reeds stay out: they stand up
                valley.flowers(S,0.,S.cam[0])
            a=np.concatenate([grab(S,field,0.),grab(S,field,1920.)],1); A['flowers']=a; A['reeds']=np.concatenate([grab(S,lambda:valley.reeds(S,0.,S.cam[0]),0.),grab(S,lambda:valley.reeds(S,0.,S.cam[0]),1920.)],1); S.points=points; S.points=lambda *a,**k:None
            FX=dict(tint=(1.10,1.07,1.)); s.L=[]
            for i,(n,x,dy,h,f) in enumerate((('sheep1',800,120,88,0),('sheep2',905,152,102,1),('lamb1',842,172,60,0),('sheep3',985,122,96,0),('sheep1',1082,146,92,1),('lamb2',1010,176,58,1))):
                b=grab(S,lambda:S.sprite(m.C+'v2/'+n+'.png',x-600,valley.meadow_y(x)+dy,h=h,anchor=(.5,1),flip=bool(f),**FX)); A[f'sheep{i}']=np.concatenate([np.zeros((1080,600,4),'f4'),b],1)
            A['sheep_x']=[(0,0)]*6
            for i,(n,x0,y,k) in enumerate((('swan1',760,236,.50),('swan2',842,226,.44))): A[f'swan{i}']=grab(S,lambda:S.sprite(m.C+'v2/'+n+'.png',x0,y,scale=k,anchor=(.5,1),flip=i==1,z=400))
        finally:
            for k in('sprite','mesh','points','draw2d','sprite_m'): S.__dict__.pop(k,None)
        for k,v in keep.items(): setattr(S,k,v)
        return A
    def bits(s):
        """flying scraps: each a small torn piece of one of the sheets, three facets"""
        r=np.random.RandomState(8); s.B=[]; src=[('field',60),('meadow',46),('hedge',30),('water',26),('castle',24),('far',14),('patmos',16),('sky',12)]
        for n,m in src:
            c=s.c[n]; x0,y0,x1,y1=c.box; V=[];T=[];sh=[];q=[];lz=[]
            for i in range(m):
                x=r.uniform(max(x0,-900),x1); y=r.uniform(y0+.15*(y1-y0),y0+.85*(y1-y0)); z=4+22*r.rand()**2.4+(30*r.rand() if r.rand()<.07 else 0); a=np.sort((np.arange(5)+r.uniform(-.38,.38,5))*6.283/5); rad=z*r.uniform(.5,1.35,5); b=len(V); V+=[(x+u*math.cos(w)*1.25,y+u*math.sin(w)*.85) for u,w in zip(rad,a)]; T+=[(b,b+1,b+2),(b,b+2,b+3),(b,b+3,b+4)]; sh+=[i]*3; q.append((x,y,r.rand(8))); f=z*r.uniform(-.9,.9); lz+=[0,f,0,0,0] if r.rand()<.5 else [0,0,0,f*.5,f]
            g=Geo(V,T,sh); s.B.append(dict(c=c,g=g,r=np.array([w[2] for w in q]),xy=np.array([w[:2] for w in q]),UV=np.stack([(g.V[:,0]-c.x)/(c.s*c.tw),(g.V[:,1]-c.y)/(c.s*c.th)],1),lz=np.array(lz)))
    def scraps(s,t,n,level):
        for b in s.B:
            if b['c'].name!=n: continue
            c=b['c']; g=b['g']; r=b['r']; xy=b['xy']; X=front(t,c.z); ts=np.array([np.interp(x+40-60*q,s.fx[c.name],s.ft) for x,q in zip(xy[:,0],r[:,6])]); q=t-ts; on=(q>0)&(q<2.6)
            if not on.any(): continue
            v0=560+1150*r[:,0]**1.3; gr=1500+900*r[:,1]; dx=(150+720*r[:,2])*q*np.exp(-q*.4); dy=-(v0*q-.5*gr*q*q); m=(F+c.z)/F; i=g.vs; L=g.V-xy[i]; a=(r[i,3]-.5)*16*q[i]+r[i,4]*6; b1=q[i]*(5+9*r[i,5])+r[i,7]*6; co,si=np.cos(a),np.sin(a); x_=co*L[:,0]-si*L[:,1]; y_=si*L[:,0]+co*L[:,1]; cb,sb=np.cos(b1),np.sin(b1); ex=X-xy[i,0]; z0=c.world(xy[i,0],xy[i,1],xy[i,1])[:,2] if c.rake else np.full(len(i),float(c.z)); sc=np.where(on[i],np.minimum(1,q[i]*9)*np.minimum(1,(2.6-q[i])*3),0.)
            H=c.H*.8; Q=np.stack([(xy[i,0]+dx[i]+x_*sc)*m,(xy[i,1]-H*np.exp(-q[i]*2)*(q[i]>0)+dy[i]+y_*cb*sc)*m,z0-(y_*sb+b['lz'])*sc*m-60*r[i,2]*q[i]],1); s.R.draw(c.tex,g,Q,b['UV'],hgt=level+50,k=.6,crack=.9,rimedge=.42,flat=c.flat,flatcol=HAZE)
    def hell(s,t,n,level):
        h=s.h[n]; S=s.S; hx=HELL(t)
        if hx<-1250: return
        z=h['z']; f=f0(z); g=h['g']; V=g.V; x,y=V[:,0],V[:,1]; e=np.clip(1+x/520,0,1)**1.4; k=1-.30*e; bump=.5*sin(t*9)*max(0,1-abs(t-2.6)); j=g.jit
        if n=='back': X0=hx+250+CAMX(t)*f; Y0=-120+ramp(t,2.,3.4,-110,0); a=math.radians(ramp(t,2.,3.4,-9,-3.5)); H=30
        else: X0=min(hx,-240)+600+CAMX(t)*f; Y0=40+ramp(t,2.1,3.3,190,0); a=math.radians(ramp(t,2.1,3.5,-16,-5)); H=40
        lift=H*e*g.sig*1.0; X=x*k+j[:,0]*10*e; Y=y-lift*.5+j[:,1]*10*e-60*e*e; co,si=math.cos(a),math.sin(a); py=h['h']/2; xw=X0+co*X-si*(Y-py); yw=Y0+py+si*X+co*(Y-py); m=(F+z)/F; W=np.stack([xw*m,yw*m,z-1.1*H*2*g.sig*e*m],1)
        s.R.draw(h['t'],g,W,h['UV'],hgt=level+g.sig*22*e,op=1.,dm=h['dm'],k=1.1,rimk=1.2,ember=1.,order=V[g.T][:,:,0].mean(1)*0,vell=(.62,.47,.32),tint=(1.10,1.02,.94) if n=='back' else (1.06,1.0,.93))
    def at(s,card,x,y,t):
        """where the point (x,y) of a sheet (rest coordinates of scenes/s02, camera 0) is at time t, for S.sprite(..., x, y, z=z): (x, y, z)"""
        c=s.c[card]; i=int(np.argmin(abs(c.g.sc[:,0]-x)+.4*abs(c.g.sc[:,1]-y))); W=c.deform(t,np.array([[float(x),float(y)]]),np.array([i]))[0][0]; m=F/(F+W[2]); return W[0]*m,W[1]*m,W[2]
    def draw(s,t,acts={},hide=()):
        """acts: {'castle':fn} calls fn(R,t,level) right after that layer (names: self.order) and before the shadows: draw there with Thing or R.draw. hide: names to leave out"""
        S,R=s.S,s.R; t=max(0.,min(DUR,t)); S.edge=0.
        if not hasattr(s,'ft'): s.ft=np.linspace(0,DUR,181); s.fx={n:np.maximum.accumulate([front(a,c.z) for a in s.ft])+np.arange(181)*1e-4 for n,c in s.c.items()}
        S.camera(CAMX(t),CAMY(t),0,ZOOM(t),ROLL(t)); S.shake=shake(t); fr=FIRE(t)
        S.post.update(paper=.30,vig=.26+.12*fr,sat=1.,contrast=1.04,gain=(1.025+.02*fr,1.-.01*fr,.955-.05*fr),bloom=.4)
        S.shader('vec4 image(vec2 p){ float n=fbm(p*vec2(1.2,2.4)+3.); float l=smoothstep(.03,.0,abs(fract(p.y*7.)-.5)); vec3 c=vec3(.50,.385,.255)*(.62+.6*n)*(1.-.18*l); return vec4(c,1.); }')
        R.glow=(fr*.95,(1.25,.46,.12),HELL(t)+120,620.); R.begin()
        for i,n in enumerate(s.order):
            L=i*17.
            if n in hide: continue
            if n in s.c: s.c[n].draw(R,t,L); s.scraps(t,n,L)
            elif n in('swan0','swan1') and t>s.th['river'].t0+.2: pass
            elif n=='man' and s.th[n].t0 is not None and t>=.80-1e-6: pass
            elif n in s.th: s.th[n].draw(R,t,L)
            if n=='river' and t>s.th['river'].t0+.2: s.climb(t,L)
            if n=='HB': s.hell(t,'back',L)
            elif n=='WAVE' and getattr(s,'wave',None): s.wave.draw(t,CREST(t)+CAMX(t)+40,455,WAVEK(t),L,emb=fr,hx=HELL(t)+CAMX(t))
            elif n=='HP': s.hell(t,'prow',L)
            if n in acts: acts[n](R,t,L)
        R.end(ramp(t,.1,.6,.62,.92)); s.dust(t)
    def climb(s,t,L):
        """the two swans swim on, straight up the standing river, without hurry"""
        rb=s.th['river']; p=step(t); q=p-rb.t0; M,W=rb.frame(t); G=rb.M[0]-M[0]*(F+rb.card.z)/F; m=(F+rb.card.z)/F
        for i in(1,0):
            w=s.th[f'swan{i}']; k=(150+i*210+190*max(0,q-.3)); j=min(rb.n-2,int(np.searchsorted(rb.s,k))-1); u=(k-rb.s[j])/(rb.s[j+1]-rb.s[j]); c=M[j]*(1-u)+M[j+1]*u; d=M[j+1]-M[j]; d=d/np.linalg.norm(d[:2]); X=w.g.V[:,0]*(1.35 if i else -1.35); Y=w.g.V[:,1]*1.35+w.H*.62; up=np.array([d[1],-d[0]]); up=up if up[1]<0 or d[1]<0 else up; Q=np.stack([c[0]+d[0]*X-up[0]*(Y-6),c[1]+d[1]*X-up[1]*(Y-6),np.full(len(X),c[2]-30.)],1)
            s.R.draw(w.tex,w.g,G+Q*m,w.UV,hgt=L+95,k=.7,crack=.25,mirror=i==0)
    def dust(s,t):
        """flakes of paint and crumbs of earth off the crest, sparks off the burning edge"""
        S=s.S; r=np.random.RandomState(77); n=1500; b=r.uniform(.35,3.4,n); q=t-b; on=(q>0)&(q<1.3); b,q=b[on],q[on]; R1=r.rand(n,7)[on]
        if len(q):
            X=np.array([front(a,0) for a in b])-R1[:,0]*160; Y=430-760*R1[:,1]**.8; v=300+900*R1[:,2]; x=X+(80+620*R1[:,3])*q; y=Y-v*q+(900+500*R1[:,6])*q*q; col=np.array([(.30,.18,.10),(.36,.22,.12),(.78,.68,.50),(.36,.44,.18),(.22,.42,.55),(.70,.60,.42),(.24,.14,.08),(.50,.52,.22)])[(R1[:,4]*8).astype(int)]; z=2.5+8*R1[:,5]**3; S.points(np.stack([x,y],1),np.stack([z*(.4+.6*abs(np.sin(q*14+R1[:,0]*9))),z],1),np.concatenate([col,np.ones((len(q),1))],1),rot=q*600*(R1[:,2]-.5),img=s.chip)
        if t>2.4:
            n=130; a=r.rand(n,6); q=t-2.4; x=CAMX(t)*.8+(a[:,0]-.5)*2300+60*np.sin(q*2.2+a[:,1]*6); y=-900+1300*a[:,2]+q*(110+190*a[:,3]); z=3+9*a[:,4]**3; col=np.array([(.80,.70,.52),(.34,.21,.12),(.40,.50,.20),(.24,.45,.60)])[(a[:,5]*4).astype(int)]; S.points(np.stack([x,y],1),np.stack([z*(.3+.7*abs(np.sin(q*5+a[:,1]*9))),z],1),np.concatenate([col,np.full((n,1),min(1,q*2))],1),rot=q*160*(a[:,0]-.5),img=s.chip)
        f=FIRE(t)
        if f>0:
            n=260; ph=(t*(.35+.5*r.rand(n))+r.rand(n))%1; a=r.rand(n,4); hx=HELL(t); x=hx+250+(a[:,0]-.75)*420+ph*(120+260*a[:,1])+18*np.sin(ph*12+a[:,2]*6); y=480-1000*a[:,3]-ph*420; o=np.sin(ph*math.pi)*f*(a[:,2]>.25); S.points(np.stack([x,y],1),2.5+5*a[:,1]**2,np.stack([2.2*o,.85*o,.18*o,o],1),screen=True,blend='add')
