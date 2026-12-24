"""quick look without the GPU queue: cpu.py out.jpg t,t,t [--w 960] [--crop x0,y0,x1,y1 in 1080p pixels] [--cols 3]   (no shadows, no paper, no grade)"""
import sys,os,math,importlib.util,argparse,cv2,numpy as np,skia
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path.insert(0,'.'); cv2.setNumThreads(4)
F=1600.
class Post(dict): pass
class Fake:
    def __init__(s,w): s.ss=w/1920; s.RW,s.RH=w,int(w*9/16); s.T={}; s.post={}; s.cam=[0,0,0,1,0]; s.edge=0
    def tex(s,p,key=None):
        if not isinstance(p,str): return p
        if p not in s.T:
            a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32); a=np.dstack([a,np.full(a.shape[:2],255,np.float32)]) if a.shape[2]==3 else a; a[...,:3]*=a[...,3:]/255; s.T[p]=a
        return s.T[p]
    def camera(s,x=0,y=0,z=0,zoom=1,rot=0): s.cam=[x,y,z,zoom,rot]
    def cammat(s,z=0,screen=False):
        k=s.ss; cx,cy,cz,zm,_=s.cam; f0=F/(F+z); f=F/(F+z-cz); return np.array([[zm*k*f/f0,0,s.RW/2-cx*f*zm*k],[0,zm*k*f/f0,s.RH/2-cy*f*zm*k],[0,0,1.]])
    def sprite_m(s,img,M,z=0,opacity=1.,tint=(1,1,1),bright=1.,blend='over',**k):
        a=s.tex(img); m=s.cammat(z)@M; sc=math.sqrt(abs(np.linalg.det(m[:2,:2])))
        if sc<.6: q=max(.05,sc*1.5); a=cv2.resize(a,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); m=m@np.diag([1/q,1/q,1])
        c=m[:2,:2]@np.array([[0,a.shape[1],0,a.shape[1]],[0,0,a.shape[0],a.shape[0]]])+m[:2,2:]; x0,y0=np.floor(c.min(1)).astype(int)-1; x1,y1=np.ceil(c.max(1)).astype(int)+1; x0,y0=max(0,x0),max(0,y0); x1,y1=min(s.RW,x1),min(s.RH,y1)
        if x1<=x0 or y1<=y0: return
        m=m.copy(); m[0,2]-=x0; m[1,2]-=y0; b=cv2.warpAffine(a,m[:2],(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR)*opacity; b[...,:3]*=np.array(tint[::-1])*bright; r=s.fr[y0:y1,x0:x1]; r[:]=r*(1-b[...,3:]/255)+b[...,:3]
    def sprite(s,img,x=0,y=0,scale=None,w=None,h=None,rot=0,anchor=(.5,.5),flip=False,z=0,sx=1,sy=1,**fx):
        a=s.tex(img); th,tw=a.shape[:2]; k=scale if scale is not None else (w/tw if w else h/th); r=math.radians(rot); c,q=math.cos(r),math.sin(r); A=k*sx*(-1 if flip else 1); B=k*sy; ax,ay=anchor[0]*tw,anchor[1]*th; s.sprite_m(a,np.array([[c*A,-q*B,x-(c*A*ax-q*B*ay)],[q*A,c*B,y-(q*A*ax+c*B*ay)],[0,0,1.]]),z=z,**fx)
    def mesh(s,img,pts,shade=None,z=0,**k):
        a=s.tex(img)[...,:3]; C=s.cammat(z); p=pts@C[:2,:2].T+C[:2,2]; h,w=a.shape[:2]; r,c=p.shape[:2]; X=np.arange(s.RW); Y=np.arange(s.RH); py=p[:,0,1]; v=np.interp(Y,py,np.linspace(0,h-1,r)); xl=np.interp(Y,py,p[:,0,0]); xr=np.interp(Y,py,p[:,-1,0]); u=(X[None]-xl[:,None])/(xr-xl)[:,None]*(w-1); q=1/s.ss*.9; a2=cv2.GaussianBlur(a,(0,0),max(.1,q*.45)) if q>1.2 else a; o=cv2.remap(a2,u.astype(np.float32),np.repeat(v[:,None],s.RW,1).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
        if shade is not None: sh=cv2.remap(np.asarray(shade,np.float32),(u/(w-1)*(c-1)).astype(np.float32),np.repeat((v/(h-1)*(r-1))[:,None],s.RW,1).astype(np.float32),cv2.INTER_LINEAR); o=o*sh[...,None]
        s.fr[:]=o
    def draw2d(s,fn,key=None,w=1920,h=1080,x=0,y=0,z=0,**fx):
        r=max(1.,s.ss); a=np.zeros((int(h*r),int(w*r),4),np.uint8); f=skia.Surface(a); c=f.getCanvas(); c.translate(w*r/2,h*r/2); c.scale(r,r); fn(c); f.flushAndSubmit(); s.sprite(a.astype(np.float32),x,y,scale=1/r,z=z,**fx)
if __name__=='__main__':
    A=argparse.ArgumentParser(); A.add_argument('out'); A.add_argument('ts'); A.add_argument('--w',type=int,default=960); A.add_argument('--crop'); A.add_argument('--cols',type=int,default=2); o=A.parse_args()
    sp=importlib.util.spec_from_file_location('s22','scenes/s22/scene.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); S=Fake(o.w); m.setup(S); I=[]
    for t in [float(v) for v in o.ts.split(',')]:
        S.fr=np.zeros((S.RH,S.RW,3),np.float32); m.draw(S,t); f=np.clip(S.fr,0,255).astype(np.uint8)
        if o.crop: k=S.ss; x0,y0,x1,y1=[int(float(v)*k) for v in o.crop.split(',')]; f=f[y0:y1,x0:x1].copy()
        cv2.putText(f,f'{t:.3f}',(6,16),0,.5,(255,255,255),1,cv2.LINE_AA); I.append(f)
    n=o.cols; I+= [np.zeros_like(I[0])]*(-len(I)%n); cv2.imwrite(o.out,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,92])
