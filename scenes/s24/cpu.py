"""quick look at s24 without the graphics card (poses, timing, light): python scenes/s24/cpu.py out.jpg 0,3.5,7 [cols] [cellwidth] [x0,y0,x1,y1]   or FROM:TO:FPS.   Built on scenes/s02/cpu.py"""
import os,sys,math,contextlib,importlib.util,numpy as np,cv2
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s24')]
q=importlib.util.spec_from_file_location('cpu02',os.path.join(R,'scenes','s02','cpu.py')); c2=importlib.util.module_from_spec(q); q.loader.exec_module(c2); sys.path[:0]=[os.path.join(R,'scenes','s24')]
from PIL import Image,ImageDraw
T=c2.T
class St(c2.CStage):
    edge=0.
    def tex(s,i,key=None):
        if isinstance(i,np.ndarray): a=i.astype(np.float32)/255; a[...,:3]*=a[...,3:]; return T(a)
        return super().tex(i)
    def project(s,x,y,z=0): v=s.cm(z)@np.array([x,y,1.]); return (v[0]-s.W/2)/s.k,(v[1]-s.H/2)/s.k
    shake=(0.,0.)
    def shk(s): return np.array([[1,0,s.shake[0]*s.k],[0,1,s.shake[1]*s.k],[0,0,1.]])
    def cm(s,z,screen=False): return np.array([[s.k,0,s.W/2],[0,s.k,s.H/2],[0,0,1.]]) if screen or getattr(s,'scr',False) else s.shk()@super().cm(z)
    @contextlib.contextmanager
    def group(s,keep=True): o=s.F; s.F=np.zeros((s.H,s.W,3),np.float32); g={}; yield g; g['tex']=s.F; s.F=o
    def mesh(s,img,pts,uv=None,screen=True,**k):
        t=s.tex(img); l=1 if s.k<.8 else 0; a=t.lod(l); H,W=a.shape[:2]; p=np.asarray(pts)*s.k+[s.W/2,s.H/2]; yy=np.arange(s.H)+.5; v=np.interp(yy,p[:,0,1],uv[:,0,1]); xl=np.interp(yy,p[:,0,1],p[:,0,0]); xr=np.interp(yy,p[:,0,1],p[:,-1,0]); X=((np.arange(s.W)+.5)[None]-xl[:,None])/(xr-xl)[:,None]*W-.5; s.over(cv2.remap(a,X.astype(np.float32),np.repeat((v*H-.5)[:,None],s.W,1).astype(np.float32),cv2.INTER_LINEAR))
    def points(s,xy,size,color=(1,1,1,1),rot=0,img=None,z=0,blend='over',screen=False,**k):
        xy=np.asarray(xy,float).reshape(-1,2); n=len(xy); s.scr=screen
        if img is not None:
            sz=np.broadcast_to(np.asarray(size,float),(n,)); ro=np.broadcast_to(np.asarray(rot,float),(n,)); o=s.F; m=blend=='mul'; s.F=np.ones_like(o) if m else o; [s.sprite(img,x,y,w=w,rot=r,z=z) for (x,y),w,r in zip(xy,sz,ro)]; s.F=o*s.F if m else s.F; s.scr=False; return
        C=s.cm(z); s.scr=False; q=xy@C[:2,:2].T+C[:2,2]; sz=np.broadcast_to(np.asarray(size,float).reshape(-1,1) if np.ndim(size)==1 else np.asarray(size,float),(n,2))*C[0,0]; col=np.broadcast_to(np.asarray(color,float),(n,4)); Y,X=np.mgrid[0:s.H,0:s.W]
        for a,b,c in zip(q,sz,col):
            d=np.hypot((X-a[0])/b[0],(Y-a[1])/b[1])*2; m=(np.exp(-d*d*4)*np.clip((1-d)/.2,0,1))[...,None].astype(np.float32)
            if blend=='mul': s.F[:]=s.F*(1-m*c[3]*(1-c[:3].astype(np.float32))); continue
            s.F[:]=s.F*(1-m*c[3]*(blend!='add'))+m*c[:3].astype(np.float32)*(c[3] if blend!='add' else 1.)
    def draw2d(s,fn,key=None,w=1920,h=1080,x=0,y=0,z=0,res=None,**fx):
        import skia; r=res or 1; a=np.zeros((int(h*r),int(w*r),4),np.uint8); f=skia.Surface(a); c=f.getCanvas(); c.translate(w*r/2,h*r/2); c.scale(r,r); fn(c); f.flushAndSubmit(); a=a[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else a; s.sprite(T(a.astype(np.float32)/255),x,y,scale=1/r,z=z,**fx)
    def shader(s,src,u,**kw):
        ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1)); c=u['A']; n=u['N']; k=u['k']; amt=u['amt']; uy=1-(np.arange(s.H)+.5)[:,None]/s.H; uy=np.repeat(uy,s.W,1); T_=1.02-amt
        sv=ss(T_-.045,T_+.075,n[...,0])*ss(.02,.08,n[...,0])*np.clip(n[...,2],0,1)*(amt>0); th=ss(T_-.02,T_+.30,n[...,0])[...,None]; sn=(np.array([.69,.765,.83])*(1-th)+np.array([.985,.985,.97])*th)*(.36+.70*n[...,1:2]); w=sv[...,None]*(.72+.28*th); c=c*(1-w)+sn*w; day=c; l=c@np.array([.299,.587,.114])
        g=np.exp(-((uy-u['hor'])/.13)**2)*ss(.05,.45,k)*(1-.35*ss(.55,1,k)); pale=ss(.45,.80,l)*ss(u['hor']-.17,u['hor']-.02,uy); mx=1-.38*k; m=l[...,None]*(1-mx)+c*mx; night=np.maximum(m,0)**1.12*np.array([.325,.440,.632])+np.array([.012,.020,.040]); night=night*(1+pale*(.80+.35*(1-ss(.42,1.,uy))-1))[...,None]
        o=c*(1-k)+night*k; w=(g*pale*.8)[...,None]; o=o*(1-w)+(o*np.array([1.30,1.02,.80])+np.array([.10,.035,0])*l[...,None])*w; s.F[:]=(o+day*u['Lm']).astype(np.float32)
def frames(ts,k):
    import scene; S=St(k); scene.setup(S)
    for t in ts: S.F=np.zeros((S.H,S.W,3),np.float32); S.T=t; scene.draw(S,t); yield t,Image.fromarray((np.clip(S.F,0,1)*255).astype(np.uint8))
if __name__=='__main__':
    a=sys.argv; ts=[float(q) for q in a[2].split(',')] if ':' not in a[2] else (lambda f,t,r:[f+i/r for i in range(int((t-f)*r+1e-6))])(*map(float,a[2].split(':'))); cols=int(a[3]) if len(a)>3 else 4; cw=int(a[4]) if len(a)>4 else 480; cr=tuple(map(int,a[5].split(','))) if len(a)>5 else None; k=max(1/3,cw/((cr[2]-cr[0]) if cr else 1920)); ims=[]
    for t,i in frames(ts,k):
        if cr: i=i.crop([int(q*k) for q in cr])
        i=i.resize((cw,int(i.height*cw/i.width)),3); ImageDraw.Draw(i).text((5,3),f'{t:.3f}',fill=(255,255,0)); ims.append(i)
    h=ims[0].height; S=Image.new('RGB',(cols*(cw+4),((len(ims)+cols-1)//cols)*(h+4)))
    for n,i in enumerate(ims): S.paste(i,((n%cols)*(cw+4),(n//cols)*(h+4)))
    S.save(a[1],quality=90); print(a[1],S.size)
