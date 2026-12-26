"""quick look without the GPU: python scenes/s21/cpu.py 0,2.5,5.5 [scale]   (no shadows, waves or final grade)"""
import os,sys; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s21')]
import numpy as np,cv2,skia,math,scene
from PIL import Image
cv2.setNumThreads(4); F_=1500.
class Post(dict):
    pass
class CPU:
    def __init__(s,ss): s.ss=ss; s.RW,s.RH=int(1920*ss),int(1080*ss); s.post=Post(); s.cam=(0,0,0,1,0); s.c={}
    def tex(s,f):
        if isinstance(f,np.ndarray): return f
        if f not in s.c: a=np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; s.c[f]=a
        return s.c[f]
    def camera(s,x=0,y=0,z=0,zoom=1,rot=0): s.cam=(x,y,z,zoom,rot)
    def cammat(s,z=0,screen=False):
        q=s.ss
        if screen: return np.array([[q,0,s.RW/2],[0,q,s.RH/2],[0,0,1.]])
        cx,cy,cz,zm,r=s.cam; f0=F_/(F_+z); f=F_/(F_+z-cz); return np.array([[zm*q*f/f0,0,s.RW/2-cx*f*q*zm],[0,zm*q*f/f0,s.RH/2-cy*f*q*zm],[0,0,1.]])
    def sprite_m(s,img,M,z=0,opacity=1.,screen=False,crop=(0,0,1,1),tint=(1,1,1),**k):
        a=s.tex(img); h,w=a.shape[:2]; A=(s.cammat(z,screen)@M)[:2]; c=a
        if crop!=(0,0,1,1): c=a.copy(); c[:, int(crop[2]*w):]=0; c[int(crop[3]*h):]=0
        sc=math.sqrt(abs(np.linalg.det(A[:,:2])))
        if sc<.6: k_=max(.05,sc*1.5); c=cv2.resize(c,None,fx=k_,fy=k_,interpolation=cv2.INTER_AREA); A=A@np.diag([w/c.shape[1],h/c.shape[0],1.])
        p=np.array([[0,0,1],[c.shape[1],0,1],[0,c.shape[0],1],[c.shape[1],c.shape[0],1.]])@A.T; x0,y0=np.maximum(np.floor(p.min(0)).astype(int)-1,0); x1,y1=np.ceil(p.max(0)).astype(int)+1; x1,y1=min(x1,s.RW),min(y1,s.RH)
        if x1<=x0 or y1<=y0: return
        A=A.copy(); A[:,2]-=(x0,y0); b=cv2.warpAffine(c,A,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)*opacity; b[...,:3]*=np.array(tint,np.float32); q=s.im[y0:y1,x0:x1]; q[...]=q*(1-b[...,3:])+b[...,:3]
    def mesh(s,img,P,uv=None,screen=True,opacity=1.,**k):
        a=s.tex(img); h,w=a.shape[:2]; X=P[...,0]*s.ss+s.RW/2; Y=P[...,1]*s.ss+s.RH/2; ys=np.arange(max(0,int(Y[0,0])),min(s.RH,int(Y[-1,0])+1)); x0=np.interp(ys,Y[:,0],X[:,0]); x1=np.interp(ys,Y[:,0],X[:,-1]); v=np.interp(ys,Y[:,0],uv[:,0,1])*h; xs=np.arange(s.RW)[None]; mx=((xs-x0[:,None])/(x1-x0)[:,None]*w-.5).astype(np.float32); my=np.repeat((v-.5)[:,None],s.RW,1).astype(np.float32); c=cv2.GaussianBlur(a,(0,0),.5/s.ss) if s.ss<1 else a; b=cv2.remap(c,mx,my,cv2.INTER_LINEAR)*opacity; q=s.im[ys[0]:ys[-1]+1]; q[...]=q*(1-b[...,3:])+b[...,:3]
    def draw2d(s,fn,key=None,x=0,y=0,z=0,screen=False,**k):
        a=np.zeros((s.RH,s.RW,4),np.uint8); sf=skia.Surface(a); c=sf.getCanvas(); c.translate(s.RW/2,s.RH/2); c.scale(s.ss,s.ss); fn(c); b=a.astype(np.float32)/255; b=b[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else b; b=b.copy(); b[...,:3]*=b[...,3:]
        C=s.cammat(z,screen); D=C@np.linalg.inv(s.cammat(0,True)); b=cv2.warpAffine(b,D[:2],(s.RW,s.RH),flags=cv2.INTER_LINEAR); s.im[...]=s.im*(1-b[...,3:])+b[...,:3]
    def group(s,opacity=1.,**k):
        import contextlib
        @contextlib.contextmanager
        def g():
            keep=s.im; s.im=keep.copy(); yield; s.im=keep*(1-opacity)+s.im*opacity
        return g()
    def frame(s,t):
        s.im=np.zeros((s.RH,s.RW,3),np.float32); s.post.clear(); scene.draw(s,t); a=s.im*np.array(s.post.get('gain',(1,1,1)),np.float32); return np.clip(a*255,0,255).astype(np.uint8)
if __name__=='__main__':
    ts=[float(v) for v in sys.argv[1].split(',')]; ss=float(sys.argv[2]) if len(sys.argv)>2 else 1.; S=CPU(ss); scene.setup(S)
    fr=[S.frame(t) for t in ts]
    if len(fr)==1 or ss>=1: [Image.fromarray(f).save(f'assets/cut/_inputs/s21/cpu_{t:.2f}.png') for t,f in zip(ts,fr)]
    else:
        n=int(sys.argv[3]) if len(sys.argv)>3 else 3
        while len(fr)%n: fr.append(np.zeros_like(fr[0]))
        for t,f in zip(ts,fr): cv2.putText(f,f'{t:.3f}',(8,22),0,.6,(255,255,0),2)
        Image.fromarray(np.concatenate([np.concatenate(fr[i:i+n],1) for i in range(0,len(fr),n)],0)).save('assets/cut/_inputs/s21/cpu_sheet.png')
