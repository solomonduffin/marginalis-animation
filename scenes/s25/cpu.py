"""layout check without the GPU queue. python scenes/s25/cpu.py 2.5 4.6 ...  -> one sheet in the scratch folder. No light, no holes: positions and drawings only."""
import sys,os,time; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s25')
import numpy as np,cv2,contextlib,math
from PIL import Image,ImageDraw
from kit.engine import Stage,F
SP=os.environ.get('SP','C:/Users/Solomon/AppData/Local/Temp/claude/s/680452973034/scratchpad/'); K=float(os.environ.get('CK','.5')); W,H=int(1920*K),int(1080*K)
class T: 
    def __init__(s,a): s.a=a; s.size=(a.shape[1],a.shape[0]); s.m={}
    def build_mipmaps(s): pass
class St:
    _tearkit=dict(sdf=None,vel=None,prog={}); cpu=True; ss=K; RW,RH=W,H; w,h=1920,1080
    cammat=Stage.cammat; project=Stage.project; camera=Stage.camera; sprite=Stage.sprite; reset=Stage.reset
    def __init__(s): s.c={}; s.reset()
    def tex(s,p,key=None):
        if isinstance(p,T): return p
        k=p if isinstance(p,str) else (key or id(p))
        if k not in s.c:
            a=np.asarray(Image.open(p).convert('RGBA') if isinstance(p,str) else p).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; s.c[k]=T(a)
        return s.c[k]
    def begin(s,t): s.reset(); s.T=t; s.f=np.zeros((H,W,4),np.float32); s.f[...,3]=1
    def sprite_m(s,img,M,z=0,opacity=1.,tint=(1,1,1),bright=1.,add=(0,0,0),flat=0.,flatcol=(0,0,0),blend='over',screen=False,mask=None,sharp=0,**k):
        if opacity<=0: return
        cr=k.get('crop'); t=s.tex(img); C=s.cammat(z,screen)
        if C is None: return
        A=C@M; sc=math.hypot(A[0,0],A[1,0]); lv=1
        while sc*lv<.5 and lv<16: lv*=2
        if lv>1:
            if lv not in t.m: t.m[lv]=cv2.resize(t.a,None,fx=1/lv,fy=1/lv,interpolation=cv2.INTER_AREA)
            a=t.m[lv]; A=A@np.diag([t.a.shape[1]/a.shape[1],t.a.shape[0]/a.shape[0],1.])
        else: a=t.a
        P=A[:2]@np.array([[0,a.shape[1],0,a.shape[1]],[0,0,a.shape[0],a.shape[0]],[1,1,1,1.]]); x0,y0=np.maximum(np.floor(P.min(1)).astype(int),0); x1,y1=np.ceil(P.max(1)).astype(int)+1; x1=min(x1,W); y1=min(y1,H)
        if x1<=x0 or y1<=y0: return
        B=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@A; w=cv2.warpAffine(a,B[:2],(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR,borderValue=0)
        if sharp>0: w=cv2.GaussianBlur(w,(0,0),2**sharp*.5)
        al=w[...,3:]; c=w[...,:3]*np.array(tint,np.float32)*bright; c=c*(1-flat)+np.array(flatcol,np.float32)*al*flat; m=opacity*(mask.a[y0:y1,x0:x1,3:] if mask is not None else 1); q=np.concatenate([c,al],-1)*m; r=s.f[y0:y1,x0:x1]; s.f[y0:y1,x0:x1]=q+r*(1-q[...,3:]) if blend=='over' else r+q
    @contextlib.contextmanager
    def group(s,mask=None,invert=False,opacity=1.,tint=(1,1,1),blend='over',keep=False):
        p=s.f; s.f=np.zeros((H,W,4),np.float32); g={}; yield g
        g['tex']=T(s.f); s.f=p
        if not keep: s.layer(g,mask=mask,invert=invert,opacity=opacity,tint=tint,blend=blend)
    def layer(s,g,mask=None,invert=False,opacity=1.,tint=(1,1,1),blend='over'):
        a=(g['tex'] if isinstance(g,dict) else g).a; m=1. if mask is None else mask.a[...,3:]; m=(1-m if invert else m)*opacity; q=a*m; q=np.concatenate([q[...,:3]*np.array(tint,np.float32),q[...,3:]],-1); s.f=q+s.f*(1-q[...,3:]) if blend=='over' else s.f+q
    def layer_sprite(s,g,x=0,y=0,w=1920,mask=None,opacity=1,flat=0,flatcol=(0,0,0),sharp=0,**k):
        a=(g['tex'] if isinstance(g,dict) else g).a; b=cv2.warpAffine(a,np.float32([[1,0,x*K],[0,1,y*K]]),(W,H)); b=cv2.GaussianBlur(b,(0,0),2**max(sharp,0)*.5); q=np.concatenate([b[...,:3]*(1-flat)+np.array(flatcol,np.float32)*b[...,3:]*flat,b[...,3:]],-1)*opacity*(mask.a[...,3:] if mask is not None else 1); s.f=q+s.f*(1-q[...,3:])
    def fill(s,c,a=1.): s.f=np.concatenate([np.broadcast_to(np.array(c,np.float32)*a,(H,W,3)),np.full((H,W,1),a,np.float32)],-1)+s.f*(1-a)
    def disc(s,x,y,r,c,a=1.):
        p=s.project(x,y); q=s.project(x+r,y); R=math.hypot(q[0]-p[0],q[1]-p[1])*K; m=np.zeros((H,W),np.uint8); cv2.circle(m,(int(p[0]*K+W/2),int(p[1]*K+H/2)),int(R),255,-1,cv2.LINE_AA); m=(m/255.*a)[...,None].astype(np.float32); s.f=np.concatenate([np.array(c,np.float32)*m,m],-1)+s.f*(1-m)
    def polymask(s,q): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(np.asarray(q)*K+[W/2,H/2]).astype(np.int32)],255,cv2.LINE_AA); a=np.zeros((H,W,4),np.float32); a[...,:]=(m/255.)[...,None]; return dict(tex=T(a))
    def points(s,*a,**k): pass
    def mesh(s,img,pts,shade=None,z=0,uv=None,opacity=1,tint=(1,1,1),**k):
        C=s.cammat(z); q=np.asarray(pts,float); r,c=q.shape[:2]; P=(q.reshape(-1,2)@C[:2,:2].T+C[:2,2]).reshape(r,c,2).astype(np.float32); t=s.tex(img).a; h,w=t.shape[:2]; uv=np.stack(np.meshgrid(np.linspace(0,1,c),np.linspace(0,1,r)),-1) if uv is None else np.asarray(uv,float); U=(uv*[w,h]).astype(np.float32)
        for i in range(r-1):
            for j in range(c-1):
                d=np.float32([P[i,j],P[i,j+1],P[i+1,j+1],P[i+1,j]]); u=np.float32([U[i,j],U[i,j+1],U[i+1,j+1],U[i+1,j]]); x0,y0=np.maximum(np.floor(d.min(0)).astype(int),0); x1,y1=np.ceil(d.max(0)).astype(int)+1; x1=min(x1,W); y1=min(y1,H)
                if x1<=x0 or y1<=y0 or abs(cv2.contourArea(d))<.5 or abs(cv2.contourArea(u))<.5: continue
                M=cv2.getPerspectiveTransform(u,d-np.float32([x0,y0])); o=cv2.warpPerspective(t,M,(int(x1-x0),int(y1-y0))); m=np.zeros(o.shape[:2],np.uint8); cv2.fillConvexPoly(m,np.round(d-[x0,y0]).astype(np.int32),1); o=o*m[...,None]*opacity; o[...,:3]*=np.array(tint,np.float32)*float(shade[i,j] if shade is not None else 1); f=s.f[y0:y1,x0:x1]; s.f[y0:y1,x0:x1]=o+f*(1-o[...,3:])
    def shader(s,*a,**k): pass
    def draw2d(s,*a,**k): pass
class _V:
    def __init__(s,pa): s.p=np.array(pa,float)
    def tip(s,k): n=len(s.p)-1; x=min(k,.9999)*n; i=int(x); a=s.p[i]+(s.p[i+1]-s.p[i])*(x-i); return a[0],a[1],0
    def draw(s,k,x=0,y=0,sc=1,**q):
        S=St.cur
        for u in np.linspace(0,k,int(22*k)+1): a=s.tip(u); S.disc(a[0]*sc+x,a[1]*sc+y,16,(.8,.65,.2))
def main(ts,name='cpu',c=3,w=720):
    import importlib; sc=importlib.import_module('scene'); S=St(); St.cur=S; sc.setup(S); h=int(w*9/16); ts=[float(x) for x in ts]; o=Image.new('RGB',(c*w,((len(ts)+c-1)//c)*h)); d=ImageDraw.Draw(o)
    for i,t in enumerate(ts):
        S.begin(t); sc.draw(S,t); im=Image.fromarray((np.clip(S.f[...,:3],0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS); o.paste(im,((i%c)*w,(i//c)*h)); d.text(((i%c)*w+6,(i//c)*h+4),f'{t:.3f}',fill='#ff0')
    o.save('out/frames/s25/cpu_'+name+'.jpg',quality=88); print('out/frames/s25/cpu_'+name+'.jpg')
if __name__=='__main__':
    t0=time.time(); a=sys.argv[1:]; n='cpu'
    if a[0].startswith('-n'): n=a[0][2:]; a=a[1:]
    if a[0]=='strip': a=[float(a[1])+i/8 for i in range(int(a[2]))]; main(a,n,4,540)
    else: main(a,n)
    print(f'{time.time()-t0:.1f}s')
