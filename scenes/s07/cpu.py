"""Layout check without the GPU: python scenes/s07/cpu.py out.jpg 0.9,3.7,...   960x540, no shadows, no post."""
import sys,os,math,contextlib,time; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path.insert(0,R)
import numpy as np,cv2; from PIL import Image,ImageDraw; Image.MAX_IMAGE_PIXELS=None; cv2.setNumThreads(3)
import kit.engine as E
_C={}
class T:
    def __init__(s,a): s.a=a; s.size=(a.shape[1],a.shape[0]); s.mip=[a]
    def lod(s,k):
        i=0
        while k<.6 and i<5:
            if len(s.mip)<=i+1: b=s.mip[i]; s.mip.append(cv2.resize(b,(max(1,b.shape[1]//2),max(1,b.shape[0]//2)),interpolation=cv2.INTER_AREA))
            k*=2; i+=1
        return s.mip[i],i
class S_(E.Stage):
    def __init__(s): s.ss=.5; s.w,s.h=1920,1080; s.RW,s.RH=960,540; s.post={}; s.shake=(0,0); s._d2={}; s.reset(); s.F=np.zeros((540,960,3),np.float32)
    def begin(s,t,bg=(0,0,0)): s.reset(); s.T=t; s.F[:]=0
    def tex(s,img,key=None):
        if isinstance(img,T): return img
        k=os.path.normpath(img) if isinstance(img,str) else (key or id(img))
        if k not in _C:
            a=np.asarray((Image.open(img) if isinstance(img,str) else img if isinstance(img,Image.Image) else Image.fromarray(img)).convert('RGBA')).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; _C[k]=T(a)
        return _C[k]
    def sprite_m(s,img,M,z=0,opacity=1.,tint=(1,1,1),add=(0,0,0),bright=1.,flat=0.,flatcol=(0,0,0),blend='over',crop=(0,0,1,1),screen=False,shadow=0,**k):
        t=s.tex(img); C=s.cammat(z,screen)
        if C is None or opacity<=0: return
        A=C@M; tw,th=t.size; q=np.array([[crop[i]*tw,crop[j]*th,1] for i in(0,2) for j in(1,3)]).T; p=(A@q)[:2]; x0,y0=np.floor(p.min(1)).astype(int); x1,y1=np.ceil(p.max(1)).astype(int)+1; x0,y0,x1,y1=max(0,x0),max(0,y0),min(960,x1),min(540,y1)
        if x1<=x0 or y1<=y0: return
        sc=math.sqrt(abs(np.linalg.det(A[:2,:2]))); a,i=t.lod(sc); f=t.size[0]/a.shape[1]; g=t.size[1]/a.shape[0]; cx0,cy0,cx1,cy1=int(crop[0]*a.shape[1]),int(crop[1]*a.shape[0]),max(1,int(round(crop[2]*a.shape[1]))),max(1,int(round(crop[3]*a.shape[0]))); a=a[cy0:max(cy1,cy0+1),cx0:max(cx1,cx0+1)]
        B=A@np.diag([f,g,1.])@np.array([[1,0,cx0],[0,1,cy0],[0,0,1.]]); B=B[:2].copy(); B[:,2]-=[x0,y0]; w=cv2.warpAffine(a,B,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR); al=w[...,3:]*opacity; c=w[...,:3]*np.array(tint)*bright*opacity+np.array(add)*al; c=c*(1-flat)+np.array(flatcol)*flat*al
        R=s.F[y0:y1,x0:x1]
        if blend=='add': R+=c
        else: R*=1-al; R+=c
    def points(s,xy,size,color=(1,1,1,1),rot=0,img=None,z=0,**k):
        C=s.cammat(z); xy=np.asarray(xy,float).reshape(-1,2); q=xy@C[:2,:2].T+C[:2,2]; sz=np.asarray(size,float); sz=np.broadcast_to(sz.reshape(-1,1) if sz.ndim==1 else sz,(len(xy),2)); col=np.broadcast_to(np.asarray(color,float),(len(xy),4))
        for (x,y),(a,b),c in zip(q,sz,col):
            if not(-200<x<1160 and -200<y<740): continue
            m=np.zeros((540,960),np.uint8); cv2.ellipse(m,(int(x),int(y)),(max(1,int(a/5)),max(1,int(b/5))),0,0,360,255,-1); m=(m[...,None]/255.)*c[3]*.7; s.F*=1-m; s.F+=m*c[:3]
    def draw2d(s,fn,key=None,opacity=1.,**k): s.F*=1-opacity; s.F+=np.array((.03,.035,.06))*opacity
    def shader(s,*a,**k): pass
    def mesh(s,*a,**k): pass
    @contextlib.contextmanager
    def group(s,**k): yield dict(tex=None)
def run(ts):
    import importlib.util as u; sp=u.spec_from_file_location('sc','scenes/s07/scene.py'); m=u.module_from_spec(sp); sp.loader.exec_module(m); S=S_(); t0=time.time(); m.setup(S); print('setup',round(time.time()-t0,1)); out=[]
    for t in ts: t0=time.time(); S.begin(t); m.draw(S,t); out.append(Image.fromarray((np.clip(S.F,0,1)*255).astype(np.uint8))); print(t,round(time.time()-t0,2))
    return out
if __name__=='__main__':
    ts=[float(v) for v in sys.argv[2].split(',')]; ims=run(ts); c=min(len(ims),int(sys.argv[3]) if len(sys.argv)>3 else 2); r=(len(ims)+c-1)//c; O=Image.new('RGB',(c*964,r*560),(20,20,20)); d=ImageDraw.Draw(O)
    for i,(t,im) in enumerate(zip(ts,ims)): O.paste(im,(i%c*964,i//c*560+18)); d.text((i%c*964+4,i//c*560+3),f'{t:.2f}',fill=(255,255,255))
    O.save(sys.argv[1],quality=88); print(O.size)
