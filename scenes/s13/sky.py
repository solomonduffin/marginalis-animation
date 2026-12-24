"""The blue heaven as painted strokes. Everything is a function of the sky clock tau: strokes ride precomputed streamlines of one steady flow, so frames can be drawn in any order. Smooth 24."""
import numpy as np,cv2,math,os,pickle,hashlib
from kit import *
CODE=open(os.path.abspath(__file__),'rb').read()   # read at import, so the cache always belongs to the code that made it
U=540.; X0,X1,Y0,Y1=-3.1,3.1,-2.1,2.1; G=.0125
class Flow:
    def __init__(s,seed=3):
        r=np.random.RandomState(seed); s.nx,s.ny=int((X1-X0)/G),int((Y1-Y0)/G); x=X0+(np.arange(s.nx)+.5)*G; y=Y0+(np.arange(s.ny)+.5)*G; X,Y=np.meshgrid(x,y); vx=np.zeros_like(X); vy=np.zeros_like(X)
        for cx,cy,rad,k in ((0,0,1.05,1.25),(-1.45,-.55,.62,-1.),(1.55,.52,.72,-1.),(1.30,-.95,.45,.95),(-1.25,1.0,.55,.9),(-2.6,.2,.6,1.),(2.7,-.4,.6,1.),(.15,1.75,.55,-.9),(-.2,-1.75,.5,-.8)):
            dx,dy=X-cx,Y-cy; g=np.exp(-(dx*dx+dy*dy)/(rad*rad))*k*2.9/rad; vx-=dy*g; vy+=dx*g
        n=cv2.GaussianBlur(r.normal(0,1,X.shape),(0,0),30)*30*.030+cv2.GaussianBlur(r.normal(0,1,X.shape),(0,0),13)*13*.0065; vx+=np.gradient(n,axis=0)/G; vy-=np.gradient(n,axis=1)/G; vx+=.42; vy+=-.16
        m=np.hypot(vx,vy)+1e-6; s.sp=(m/(m+.55)).astype(np.float32); s.dx=(vx/m).astype(np.float32); s.dy=(vy/m).astype(np.float32); s.X,s.Y=X,Y
        s.tex=None
    def at(s,p):
        """flow at points (N,2) in units: unit direction * calm speed"""
        u=((p[:,0]-X0)/G-.5).astype(np.float32)[None]; v=((p[:,1]-Y0)/G-.5).astype(np.float32)[None]; f=lambda a: cv2.remap(a,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[0]
        dx,dy,sp=f(s.dx),f(s.dy),f(s.sp); m=np.hypot(dx,dy)+1e-6; return np.stack([dx/m*sp,dy/m*sp],1)
    def smear(s,img,L,n=60):
        """line integral convolution of a picture along the flow, L = length in units"""
        o=img.astype(np.float32).copy(); w=1.; gx,gy=np.meshgrid(np.arange(s.nx,dtype=np.float32),np.arange(s.ny,dtype=np.float32)); h=L/n/G
        for sg in(1,-1):
            x,y=gx.copy(),gy.copy()
            for i in range(n):
                dx=cv2.remap(s.dx,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); dy=cv2.remap(s.dy,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); x+=sg*h*dx; y+=sg*h*dy; k=1-i/n; o+=k*cv2.remap(img.astype(np.float32),x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
                if sg==1: w+=2*k
        return o/w
    def paths(s,p,length,K=14):
        """streamlines through p (N,2): (N,K,2), arc about `length` units, starting upstream"""
        N=len(p); L=np.broadcast_to(np.asarray(length,float),(N,)); h=(L/(K-1))[:,None]; q=p.copy()
        for i in range((K-1)//2):
            for _ in range(3): q=q-h/3*s.at(q)
        out=np.zeros((N,K,2),np.float32); out[:,0]=q
        for i in range(1,K):
            for _ in range(3): q=q+h/3*s.at(q)
            out[:,i]=q
        return out
def bend(p):
    """radius of curvature in px along streamlines p (N,K,2): (N,K), the tightest of each sample and its neighbours"""
    d=np.diff(p,axis=1); st=np.hypot(d[...,0],d[...,1])+1e-6; a=np.arctan2(d[...,1],d[...,0]); da=np.abs((np.diff(a,axis=1)+np.pi)%(2*np.pi)-np.pi); k=np.pad(da/((st[:,1:]+st[:,:-1])/2),((0,0),(1,1)),mode='edge'); k=np.maximum(k,np.maximum(np.pad(k,((0,0),(1,0)),mode='edge')[:,:-1],np.pad(k,((0,0),(0,1)),mode='edge')[:,1:])); return (U/np.maximum(k,1e-3)).astype(np.float32)
def fit(L,W,R,k=.68):
    """a straight stroke may not be longer than its curve allows, or it cuts across the little whirlpools like a scratch"""
    l=np.minimum(L,np.maximum(k*R,16.)); return l,W*(l/np.maximum(L,1e-3))**.35
def nz(a): return (a-a.mean())/(a.std()+1e-9)
def brush(seed,w=320,h=48,bend=0.):
    """one loaded brush stroke: bristle streaks, dry ragged ends, a ridge of paint on the upper edge"""
    r=np.random.RandomState(seed); H=h+int(abs(bend)*2)+8; y,x=np.mgrid[0:H,0:w].astype(np.float32); u=x/w; c=H/2+bend*(1-4*(u-.5)**2)*(-1)+bend*.5; v=(y-c)/(h/2-2)
    b=cv2.GaussianBlur(r.normal(0,1,(256,8)).astype(np.float32),(0,0),sigmaX=2.5,sigmaY=3.); b=nz(cv2.resize(b,(w,256),interpolation=cv2.INTER_CUBIC)); fine=nz(cv2.resize(cv2.GaussianBlur(r.normal(0,1,(256,20)).astype(np.float32),(0,0),sigmaX=1.5,sigmaY=.9),(w,256),interpolation=cv2.INTER_CUBIC))
    iv=np.clip((v*.5+.5)*255,0,255).astype(np.float32); B=cv2.remap(b,x,iv,cv2.INTER_LINEAR); Fi=cv2.remap(fine,x,iv,cv2.INTER_LINEAR)
    st=.06+.05*B; en=.80+.09*B+.05*Fi; body=np.clip((u-st)/.05,0,1)*np.clip((en-u)/.10,0,1); wid=np.clip((1-np.abs(v)*(1+.5*np.clip((u-.6)/.4,0,1)))/.22,0,1); dry=np.clip(1.15-.9*np.clip(Fi-.2,0,2)*np.clip((u-.35)/.5,0,1),0,1); a=body*wid*dry
    l=np.clip(.86+.10*B+.10*Fi+.16*np.clip(-v,0,1)-.14*np.clip(v,0,1),.35,1.25)/1.25; return np.dstack([l*255]*3+[a*255]).clip(0,255).astype(np.uint8)
PAL=np.array([[0,.022,.036,.135],[.18,.036,.066,.235],[.36,.055,.115,.40],[.52,.085,.20,.60],[.68,.17,.36,.78],[.82,.40,.62,.92],[.93,.74,.86,.98],[1.,.98,.98,.96]])
def lapis(v): v=np.clip(v,0,1); return np.stack([np.interp(v,PAL[:,0],PAL[:,i]) for i in(1,2,3)],-1)
class Sky:
    def __init__(s,S,quality=1.):
        # the slow part (streamlines, washes) is kept in a small cache next to this file, keyed by the code itself
        here=os.path.dirname(os.path.abspath(__file__)); k=hashlib.md5(CODE+str(quality).encode()).hexdigest()[:12]; c=os.path.join(here,'build',f'sky_{k}.pkl')
        if os.path.exists(c): s.__dict__.update(pickle.load(open(c,'rb')))
        else:
            s.S=S; s.make(S,quality); [os.remove(os.path.join(here,'build',f)) for f in os.listdir(os.path.join(here,'build')) if f.startswith('sky_')]
            pickle.dump({a:b for a,b in s.__dict__.items() if a not in('S','br','star','ground','F')},open(c+'.tmp','wb')); os.replace(c+'.tmp',c)
        s.S=S; s.br=[S.tex(b,key=f's13brush{i}') for i,b in enumerate(s.brushes)]; s.star=S.tex('assets/cut/s13/parts/star.png'); s.ground=S.tex(s.wash,key='s13ground')
    def make(s,S,quality):
        F=s.F=Flow(); r=np.random.RandomState(8); sh=(F.ny,F.nx); noi=lambda k: nz(cv2.GaussianBlur(r.normal(0,1,sh).astype(np.float32),(0,0),k)); big=noi(46)
        b1=nz(F.smear(noi(4.2),.85)); b2=nz(F.smear(noi(1.7),.55)); b3=nz(F.smear(noi(9.),1.1)); s.V=(.375+.085*b1+.06*b2+.10*b3+.055*big-.30*np.clip(.55-F.sp,0,1)).astype(np.float32)
        s.brushes=[brush(i,bend=(0,0,9,-9,16,-16)[i%6]) for i in range(12)]
        # washes: the painted ground below the strokes
        f=lapis(s.V*.92-.02+.018*nz(r.normal(0,1,sh))); s.wash=np.dstack([np.clip(f*255,0,255),np.full(sh,255)]).astype(np.uint8)
        s.L=[]; n=lambda a:int(a*quality)
        #            count  len px     width px   life  travel  dv(noise)  alpha  bias
        for nn,l,w,life,trav,dv,al,bias,key in ((n(2600),(150,300),(20,44),15.,.34,.045,.80,-.03,1),(n(9000),(70,170),(7,15),11.,.27,.075,.85,.00,2),(n(15000),(36,100),(2.6,5.5),8.,.20,.115,.85,.035,3),(n(1500),(110,250),(7,14),12.,.30,.06,.75,.17,4)):
            q=np.random.RandomState(100+key); p=np.stack([q.uniform(X0+.2,X1-.2,nn),q.uniform(Y0+.15,Y1-.15,nn)],1); pa=F.paths(p,trav); mid=p; V=s.val(mid)+q.normal(0,dv,nn)+bias; hot=q.uniform(0,1,nn); V=np.where(hot>.965,V+.20,V); V=np.where((key==4)&(V<.60),-1,V)
            col=lapis(V); g=(q.uniform(0,1,nn)>(.985 if key==3 else .997))&(V>.34); col[g]=np.array([1.25,.86,.34])*q.uniform(.7,1.1,(g.sum(),1)); col*=q.uniform(.90,1.10,(nn,1)); col[:,0]*=q.uniform(.85,1.25,nn)
            sc=q.uniform(0,1,nn)**1.6; L=(l[0]+(l[1]-l[0])*sc); W=(w[0]+(w[1]-w[0])*q.uniform(0,1,nn)); W[g]*=.62; L[g]*=1.35
            ok=V>-.5; L[~ok]=0; W[~ok]=0; V=np.where(ok,V,0); s.L.append(dict(hz=q.uniform(0,1,nn),p=pa,mid=p,col=col,L=L,W=W,life=life*q.uniform(.8,1.25,nn),ph=q.uniform(0,1,nn),al=al*q.uniform(.7,1,nn),tx=q.randint(0,12,nn),V=V,gold=g))
        q=np.random.RandomState(77); nn=430; p=np.stack([q.uniform(X0+.3,X1-.3,nn),q.uniform(Y0+.2,Y1-.2,nn)],1); g=q.uniform(0,1,nn)>.86; col=np.where(g[:,None],np.array([1.30,.90,.36]),lapis(q.uniform(.60,.90,nn))); s.N=dict(p=F.paths(p,.95,K=18),col=col*q.uniform(.75,1.1,(nn,1)),L=q.uniform(110,330,nn)*np.where(g,.55,1),W=np.where(g,q.uniform(2.5,5,nn),q.uniform(6,13,nn)),life=q.uniform(8,13,nn),ph=q.uniform(0,1,nn),al=np.where(g,.85,.42),tx=q.choice([2,3,4,5,8,9,10,11],nn))
        q=np.random.RandomState(55); N=620; p=[]
        while len(p)<N:
            c=q.uniform((X0+.2,Y0+.2),(X1-.2,Y1-.2))
            if all((c[0]-o[0])**2+(c[1]-o[1])**2>.0062 for o in p): p.append(c)
        for l in [*s.L,s.N]: l['R']=bend(l['p'])
        s.sp=np.array(p); s.spath=F.paths(s.sp,1.5,K=40); s.ssz=9+17*q.uniform(0,1,N)**2.4; s.sph=q.uniform(0,6.28,N); s.srot=q.uniform(-25,25,N)
        # start each star at its own place: the path is centred on it
    def val(s,p): u=((p[:,0]-X0)/G-.5).astype(np.float32)[None]; v=((p[:,1]-Y0)/G-.5).astype(np.float32)[None]; return cv2.remap(s.V,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[0]
    def draw(s,tau,wake,cam=(0,0),zoom=1.,calm=(0,0,0,0),dark=0.,stars=1.,warm=0.,wc=(0,0),t=0.,rings=()):
        """tau: sky clock; wake 0..1 strokes appear; cam: stage units the sky has slid; calm=(x,y,radius,amount) in screen units; warm: orange light from the centre"""
        S=s.S; z=zoom; c=np.array(cam,float); flat=np.array([.063,.122,.361])
        S.shader('vec4 image(vec2 p){ return vec4(.063,.122,.361,1.);}')
        w=(X1-X0)*U*z; S.sprite(s.ground,-c[0]*z+(X0+X1)/2*U*z,-c[1]*z,w=w,screen=True,opacity=wake,sharp=0.)
        for i,l in enumerate(s.L):
            a=(tau/l['life']+l['ph'])%1.; K=l['p'].shape[1]; f=a*(K-1); j=np.minimum(f.astype(int),K-2); fr=(f-j)[:,None]; n=np.arange(len(a)); P0,P1=l['p'][n,j],l['p'][n,j+1]; P=P0+(P1-P0)*fr; j2=np.clip(j+1,1,K-2); d=l['p'][n,j2+1]-l['p'][n,j2-1]; d0=l['p'][n,np.maximum(j2-2,0)+1]-l['p'][n,np.maximum(j2-2,0)]; d=d+(d0-d)*0
            xy=(P*U-c)*z; m=(np.abs(xy[:,0])<1000+l['L']*.5*z)&(np.abs(xy[:,1])<580+l['L']*.5*z); 
            e=np.sin(np.pi*a)**.6*l['al']*wake; col=l['col']
            if calm[3]>0:
                r=np.hypot((xy[:,0]-calm[0])/1.25,xy[:,1]-calm[1]); k=np.clip(1.25-r/calm[2],0,1); k=k*k*(3-2*k)*calm[3]; deep=lapis(np.clip(.15+(l['V']-.36)*.42,0.02,.45)); col=col*(1-k[:,None])+deep*k[:,None]
            if rings and i in(1,2): # the currents gather into thin pale circles between the rings of angels, like the spheres of heaven
                r=np.hypot(xy[:,0]-wc[0],xy[:,1]-wc[1]); wob=(l['hz']-.5)
                for Rr,ww,am in rings:
                    k=np.clip(1.25-np.abs(r-Rr+wob*ww*.7)/ww,0,1)*am; k=k*k*(3-2*k); gd=(l['hz']*7.3)%1>.80; pale=np.where(gd[:,None],np.array([1.25,.86,.34]),np.array([.44,.66,.95])*(.72+.5*((l['hz']*13.7)%1))[:,None]); col=col*(1-.86*k[:,None])+pale*.86*k[:,None]
                    dk=np.exp(-((r-Rr)/(ww*4.2))**2)*(1-k)*am*.42; col=col*(1-dk[:,None])
            if warm>0:
                r=np.hypot(xy[:,0]-wc[0],xy[:,1]-wc[1]); k=np.exp(-np.maximum(r-290*z**.0,0)/150.)*warm; k2=np.clip((k-.10-.62*l['hz'])/.16,0,1)[:,None]; lv=np.clip((l['V']-.10)*2.1,0.05,1.15)[:,None]; em=np.stack([np.interp(lv[:,0],(0,.45,.8,1.2),c) for c in((.16,.66,1.15,1.45),(.03,.17,.52,1.0),(.02,.03,.08,.42))],1); col=col*(1-.45*k[:,None])*(1-k2)+em*k2
            col=col*(1-dark); C=np.concatenate([col*1.2,e[:,None]],1); an=np.degrees(np.arctan2(d[:,1],d[:,0]))
            LL,WW=fit(l['L'],l['W'],l['R'][n,j]*(1-fr[:,0])+l['R'][n,j+1]*fr[:,0],k=.90 if i==0 else .72)
            for b in range(12):
                q=np.flatnonzero(m&(l['tx']==b)); th=s.br[b].size[1]/s.br[b].size[0]
                if len(q): S.points(xy[q],np.stack([LL[q]*z,WW[q]*z/th*(1.6 if b%6>1 else 1.)],1),C[q],rot=an[q],img=s.br[b],screen=True)
        if stars>0:
            K=s.spath.shape[1]; f=np.full(len(s.sp),(K-1)//2+tau/26.*(K-1)/1.5*.62); j=np.minimum(f.astype(int),K-2); fr=(f-j)[:,None]; P=s.spath[:,j[0]]*(1-fr)+s.spath[:,j[0]+1]*fr; xy=(P*U-c*1.12)*z; tw=.78+.32*np.sin(t*1.7+s.sph)*np.sin(t*.63+s.sph*3); sz=s.ssz*z**.7
            m=(np.abs(xy[:,0])<1000)&(np.abs(xy[:,1])<570); xy,tw,sz,ro=xy[m],tw[m],sz[m],s.srot[m]
            if calm[3]>0: tw=tw*(1-.55*calm[3]*np.clip(1.2-np.hypot((xy[:,0]-calm[0])/1.25,xy[:,1]-calm[1])/calm[2],0,1))
            S.points(xy,sz*2.6,np.stack([.9*tw,.62*tw,.22*tw,.16*stars+0*tw],1),screen=True,blend='add')
            S.points(xy,sz*.42,np.stack([1.5*tw,1.15*tw,.6*tw,stars+0*tw],1),screen=True)
            S.points(xy,sz*1.9,np.stack([1.7*tw,1.32*tw,.70*tw,stars+0*tw],1),rot=ro,img=s.star,screen=True)

    def near(s,tau,wake,cam=(0,0),zoom=1.,calm=(0,0,0,0),t=0.):
        """the nearer current: few, long, light strokes and threads of gold that pass between the far rings and the near one, quicker and with more parallax"""
        S=s.S; l=s.N; z=zoom; c=np.array(cam,float); a=(tau/l['life']+l['ph'])%1.; K=l['p'].shape[1]; f=a*(K-1); j=np.minimum(f.astype(int),K-2); fr=(f-j)[:,None]; n=np.arange(len(a)); P=l['p'][n,j]*(1-fr)+l['p'][n,j+1]*fr; j2=np.clip(j,1,K-3); d=(l['p'][n,j2+1]-l['p'][n,j2-1])*(1-fr)+(l['p'][n,j2+2]-l['p'][n,j2])*fr; xy=(P*U-c)*z; e=np.sin(np.pi*a)**.8*l['al']*wake
        if calm[3]>0: r=np.hypot((xy[:,0]-calm[0])/1.25,xy[:,1]-calm[1]); e=e*(1-calm[3]*np.clip((1.6-r/calm[2])/.5,0,1))
        C=np.concatenate([l['col'],e[:,None]],1); an=np.degrees(np.arctan2(d[:,1],d[:,0])); m=(np.abs(xy[:,0])<1200)&(np.abs(xy[:,1])<760)&(e>.01); LL,WW=fit(l['L'],l['W'],l['R'][n,j]*(1-fr[:,0])+l['R'][n,j+1]*fr[:,0])
        for b in range(12):
            q=np.flatnonzero(m&(l['tx']==b)); th=s.brushes[b].shape[0]/s.brushes[b].shape[1]
            if len(q): S.points(xy[q],np.stack([LL[q]*z,WW[q]*z/th*(1.6 if b%6>1 else 1.)],1),C[q],rot=an[q],img=s.br[b],screen=True)
