"""quick look at poses and places without the GPU (no light, no shaders): python scenes/s04/cpuview.py OUT.jpg t1,t2,... [cols]"""
import sys,os,contextlib,math; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s04')]; sys.dont_write_bytecode=True
import numpy as np,cv2; cv2.setNumThreads(4)
import scene as m
W,H,K=960,540,.5; TX={}
class Tx:
    def __init__(s,p): s.p=p; s.a=None; s.size=cv2.imread(p,-1).shape[1::-1] if not p in TX else TX[p].size
class S:
    def __init__(s): s.post={}; s.cam=[0,0,0,1.,0.]; s.T=0; s.md='over'; s.o=None
    def tex(s,p,key=None):
        if isinstance(p,Tx): return p
        p=os.path.normpath(p)
        if p not in TX: a=cv2.imread(p,-1); t=Tx.__new__(Tx); t.size=a.shape[1::-1]; q=min(1.,1100/max(a.shape[:2])); a=cv2.resize(a,None,fx=q,fy=q,interpolation=cv2.INTER_AREA) if q<1 else a; a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)]) if a.shape[2]==3 else a; a=a.astype(np.float32)/255; a[...,:3]*=a[...,3:]; t.a=a; t.q=(a.shape[1]/t.size[0],a.shape[0]/t.size[1]); TX[p]=t
        return TX[p]
    def begin(s,t): s.T=t; s.o=np.zeros((H,W,3),np.float32); s.cam=[0,0,0,1.,0.]
    def camera(s,x=0,y=0,z=0,zoom=1,rot=0): s.cam=[x,y,z,zoom,rot]
    def f(s,z): return (1600+z)/max(60.,1600+z-s.cam[2])*s.cam[3]
    def g(s,z): return 1600/max(60.,1600+z-s.cam[2])*s.cam[3]
    def project(s,x,y,z=0): f,g=s.f(z),s.g(z); return x*f-s.cam[0]*g,y*f-s.cam[1]*g
    def sprite(s,img,x=0,y=0,scale=None,w=None,h=None,rot=0,anchor=(.5,.5),flip=False,z=0,sx=1,sy=1,**fx):
        t=s.tex(img); tw,th=t.size; g=scale if scale is not None else (w/tw if w else (h/th if h else 1.)); r=math.radians(rot); c,q=math.cos(r),math.sin(r); a=g*sx*(-1 if flip else 1); b=g*sy; ax,ay=anchor[0]*tw,anchor[1]*th
        s.sprite_m(t,np.array([[c*a,-q*b,x-(c*a*ax-q*b*ay)],[q*a,c*b,y-(q*a*ax+c*b*ay)],[0,0,1.]]),z=z,**fx)
    def sprite_m(s,img,M,z=0,opacity=1.,tint=(1,1,1),blend='over',screen=False,mask=None,emit=0.,**k):
        t=s.tex(img); f=1. if screen else s.f(z); g=s.g(z); cx,cy=(0,0) if screen else s.cam[:2]; C=np.array([[K*f,0,W/2-cx*g*K],[0,K*f,H/2-cy*g*K],[0,0,1.]])
        if not screen and 1600+z-s.cam[2]<=60: return
        if blend=='add': return
        A=(C@M@np.diag([1/t.q[0],1/t.q[1],1.]))[:2]
        if abs(A[0,0]*A[1,1]-A[0,1]*A[1,0])<1e-5: return
        r=cv2.warpAffine(t.a,A,(W,H),flags=cv2.INTER_AREA); al=r[...,3:]*opacity; c=r[...,:3]*np.clip(np.array(tint[::-1])*1.1,.18,1.2)*opacity
        s.o=s.o*(1-al)+c if s.md=='over' else s.o*(1-al)+s.o*c*2.5
    def points(s,xy,size,color=(1,1,1,1),rot=0,img=None,z=0,blend='over',screen=False): pass
    @contextlib.contextmanager
    def group(s,mask=None,blend='over',keep=False,**k):
        o,mm=s.o,s.md; s.md='mul' if blend=='mul' else s.md
        if keep: s.o=s.o.copy()
        yield {'tex':None}
        s.md=mm
        if keep: s.o=o
    def __getattr__(s,k):
        if k in('floor','fpx','PC','PT','last','LN','nofig','RP','PR','A0','edge','S','lift'): raise AttributeError(k)
        return lambda *a,**q:None
def ring(S,cx,cy,r,pr=1.,k=1.,head=0.,z=0,a0=0.,px=None,dr=1.): x,y=S.project(cx,cy,z); f=S.f(z); a=-math.degrees(a0); cv2.ellipse(S.o,(int(x*K+W/2),int(y*K+H/2)),(int(r*f*K),)*2,0,a,a-dr*360*min(1,pr),(.5,.85,1.),2,cv2.LINE_AA)
def star(S,x,y,s,k,z=0): x,y=S.project(x,y,z); cv2.circle(S.o,(int(x*K+W/2),int(y*K+H/2)),int(2+3*k),(.4,.8,1.),-1,cv2.LINE_AA)
def daylight(S,fn,*a,**k): return fn()
if __name__=='__main__':
    m.ring,m.star,m.daylight,m.solid=ring,star,daylight,lambda *a:None; s=S(); m.setup(s); ts=[float(v) for v in sys.argv[2].split(',')]; c=int(sys.argv[3]) if len(sys.argv)>3 else 4; I=[]
    for t in ts: s.begin(t); m.draw(s,t); q=(np.clip(s.o,0,1)*255).astype(np.uint8); q=cv2.resize(q,(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{t:.3f}',(6,20),0,.6,(255,255,255),1,cv2.LINE_AA); I.append(q)
    I+=[np.zeros_like(I[0])]*(-len(I)%c); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)])); print('ok')
