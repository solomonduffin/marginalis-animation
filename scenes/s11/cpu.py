"""quick look without the GPU queue: python scenes/s11/cpu.py [-nNAME] t t t | strip T0 N [STEP]. No shadows, no light shaders, no bloom. (Same idea as the other scenes' cpu.py.)"""
import sys,os,time; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s11')
import numpy as np,cv2,contextlib,math; cv2.setNumThreads(4)
from PIL import Image,ImageDraw
from kit.engine import Stage
SP=os.environ.get('S11SP','C:/Users/Solomon/AppData/Local/Temp/claude/s/680452973034/scratchpad/'); K=float(os.environ.get('K','.5')); W,H=int(1920*K),int(1080*K)
class T:
    def __init__(s,a): s.a=a; s.size=(a.shape[1],a.shape[0]); s.m={}
    def build_mipmaps(s): pass
class _Post:
    def update(s,**k): pass
class St:
    cpu=True; ss=K; RW,RH=W,H; w,h=1920,1080
    cammat=Stage.cammat; project=Stage.project; camera=Stage.camera; sprite=Stage.sprite; reset=Stage.reset
    def __init__(s): s.c={}; s.reset()
    def tex(s,p,key=None):
        if isinstance(p,T): return p
        k=p if isinstance(p,str) else (key or id(p))
        if k not in s.c:
            im=Image.open(p).convert('RGBA') if isinstance(p,str) else Image.fromarray(p); a=np.asarray(im).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; s.c[k]=T(a)
        return s.c[k]
    def begin(s,t): s.reset(); s.T=t; s.f=np.zeros((H,W,4),np.float32); s.f[...,3]=1
    def lv(s,t,sc):
        l=1
        while sc*l<.5 and l<32 and min(t.a.shape[:2])>=l*4: l*=2
        if l>1 and l not in t.m: t.m[l]=cv2.resize(t.a,None,fx=1/l,fy=1/l,interpolation=cv2.INTER_AREA)
        return t.a if l==1 else t.m[l]
    def sprite_m(s,img,M,z=0,opacity=1.,tint=(1,1,1),bright=1.,add=(0,0,0),flat=0.,flatcol=(0,0,0),blend='over',screen=False,mask=None,sharp=0,**k):
        if opacity<=0: return
        t=s.tex(img); C=s.cammat(z,screen)
        if C is None: return
        A=C@M; sc=math.hypot(A[0,0],A[1,0]); a=s.lv(t,sc)
        if a is not t.a: A=A@np.diag([t.a.shape[1]/a.shape[1],t.a.shape[0]/a.shape[0],1.])
        P=A[:2]@np.array([[0,a.shape[1],0,a.shape[1]],[0,0,a.shape[0],a.shape[0]],[1,1,1,1.]]); x0,y0=np.maximum(np.floor(P.min(1)).astype(int),0); x1,y1=np.ceil(P.max(1)).astype(int)+1; x1=min(x1,W); y1=min(y1,H)
        if x1<=x0 or y1<=y0: return
        B=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@A; w=cv2.warpAffine(a,B[:2],(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR,borderValue=0)
        al=w[...,3:]; c=w[...,:3]*np.array(tint,np.float32)*bright; c=c*(1-flat)+np.array(flatcol,np.float32)*al*flat; q=np.concatenate([c,al],-1)*opacity; r=s.f[y0:y1,x0:x1]; s.f[y0:y1,x0:x1]=q+r*(1-q[...,3:]) if blend=='over' else r+q
    @contextlib.contextmanager
    def group(s,mask=None,invert=False,opacity=1.,tint=(1,1,1),blend='over',keep=False):
        p=s.f; s.f=np.zeros((H,W,4),np.float32); g={}; yield g
        g['tex']=T(s.f); s.f=p
        if not keep: s.layer(g,opacity=opacity)
    def layer(s,g,opacity=1.,mask=None,**k):
        a=(g['tex'] if isinstance(g,dict) else g).a*opacity; a=a*mask.a[...,3:] if mask is not None else a; s.f=a+s.f*(1-a[...,3:])
    def points(s,xy,size,color=(1,1,1,1),rot=0,img=None,z=0,blend='over',screen=False):
        xy=np.asarray(xy,float).reshape(-1,2); n=len(xy); C=s.cammat(z,screen); q=xy@C[:2,:2].T+C[:2,2]; k=abs(C[0,0]); sz=np.asarray(size,float); sz=np.broadcast_to(sz.reshape(-1,1) if sz.ndim==1 else sz,(n,2))*k; col=np.broadcast_to(np.asarray(color,float),(n,4)).astype(np.float32)
        for (x,y),(w,h),c in zip(q,sz,col):
            x0,x1=max(0,int(x-w/2)),min(W,int(x+w/2)+1); y0,y1=max(0,int(y-h/2)),min(H,int(y+h/2)+1)
            if x1<=x0 or y1<=y0: continue
            yy,xx=np.mgrid[y0:y1,x0:x1]; d=np.hypot((xx-x)/(w/2),(yy-y)/(h/2)); a=(np.clip(1-d,0,1)**1.2)[...,None].astype(np.float32)
            r=s.f[y0:y1,x0:x1,:3]; r[:]=r+c[:3]*a*c[3] if blend=='add' else r*(1-a*c[3])+c[:3]*a*c[3]
    def mesh(s,img,pts,shade=None,z=0,uv=None,opacity=1,tint=(1,1,1),screen=False,**k):
        C=s.cammat(z,screen); q=np.asarray(pts,float); r,c=q.shape[:2]; P=(q.reshape(-1,2)@C[:2,:2].T+C[:2,2]).reshape(r,c,2); t=s.tex(img); a=s.lv(t,.3*K); h,w=a.shape[:2]
        for i in range(r-1):
            y0,y1=max(0,int(P[i,0,1])),min(H,int(P[i+1,0,1])+1)
            if y1<=y0: continue
            src=np.float32([[0,h*i/(r-1)],[w,h*i/(r-1)],[w,h*(i+1)/(r-1)]]); dst=np.float32([P[i,0],P[i,-1],P[i+1,-1]]); dst[:,1]-=y0; o=cv2.warpAffine(a,cv2.getAffineTransform(src,dst),(W,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); o[...,:3]*=np.array(tint,np.float32)*(cv2.resize(np.asarray(shade,np.float32)[i:i+2],(W,y1-y0))[...,None] if shade is not None else 1); s.f[y0:y1]=o+s.f[y0:y1]*(1-o[...,3:])
    def shader(s,src,u,blend='over',**k):
        if blend!='mul': return
        if 'd' in u and 'r' not in u:      # the evening of the insert
            yy,xx=np.mgrid[:H,:W]; l=np.hypot(((xx-W/2)/(H/2)-u['c'][0])*.8,-(yy-H/2)/(H/2)-u['c'][1]); q=np.clip((2.1-l)/1.85,0,1); q=(q*q*(3-2*q))[...,None]; m=np.array([.40,.17,.22])*(1-q)+np.array([1.12,.66,.42])*q; s.f[...,:3]*=(1+(m-1)*u['d']).astype(np.float32); return
        c=u['c']; yy,xx=np.mgrid[:H,:W]; px=(xx-W/2)/(H/2); py=-(yy-H/2)/(H/2); d=np.hypot((px-c[0])/1.25,py-c[1]); a=np.clip((u['r']*1.35-d)/(u['r']*.9),0,1); a=(a*a*(3-2*a))[...,None]; lo=1+(np.array([.50,.53,.70])-1)*u['k']; hi=1+(np.array([1.1,1.05,.96])-1)*u['k']; m=lo+(hi-lo)*a; s.f[...,:3]*=(m+(1-m)*u['d']).astype(np.float32)
    def draw2d(s,fn,key=None,w=1920,h=1080,x=0,y=0,z=0,res=None,**fx):
        import skia; r=res or 1; k=('d2',key,w,h)
        if key is None or k not in s.c:
            a=np.zeros((int(h*r),int(w*r),4),np.uint8); q=skia.Surface(a); c=q.getCanvas(); c.translate(w*r/2,h*r/2); c.scale(r,r); fn(c); del c; b=a.astype(np.float32)/255; b=b[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else b; s.c[k]=T(b.copy())
        s.sprite(s.c[k],x,y,w=w,z=z,**{a:b for a,b in fx.items() if a!='key'})
def _lv(S,rows,z=0,tint=(1,1,1),**k):
    if rows: S.points([(r[1],r[2]) for r in rows],[r[4]*1.1 for r in rows],[(.9*tint[0],.25*tint[1],.3*tint[2],1.) for r in rows],z=z)
def _tear(S,x,y,r,t,z=0,between=None,glow=1.,**k):
    g=glow(t) if callable(glow) else glow; S.points([[x,y]],[[r*5.2,r*5.2]],(.9,.85,.75,1.),z=z); S.points([[x,y]],[[r*4.2,r*4.2]],(.55*g+.02,.25*g,.95*g+.02,1.),z=z)
    if between: between()
    return type('Tear',(),dict(mask=None))()
def main(ts,name='cpu',c=3,w=720):
    import scene as sc; sc.leaves=_lv; sc.tear=_tear; sc.small=_tear; S=St(); S.post=_Post(); sc.setup(S); h=int(w*9/16); ts=[float(x) for x in ts]; o=Image.new('RGB',(c*w,((len(ts)+c-1)//c)*h)); d=ImageDraw.Draw(o)
    for i,t in enumerate(ts):
        S.begin(t); sc.draw(S,t); im=Image.fromarray((np.clip(S.f[...,:3],0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS); o.paste(im,((i%c)*w,(i//c)*h)); d.text(((i%c)*w+6,(i//c)*h+4),f'{t:.3f}',fill='#ff0')
    o.save(SP+name+'.jpg',quality=88); print(SP+name+'.jpg')
def crop(ts,name,b,w=640):
    import scene as sc; sc.leaves=_lv; sc.tear=_tear; sc.small=_tear; S=St(); S.ss=K; S.RW,S.RH=W,H; S.post=_Post(); sc.setup(S); ims=[]
    for t in ts: S.begin(float(t)); sc.draw(S,float(t)); im=Image.fromarray((np.clip(S.f[...,:3],0,1)*255).astype(np.uint8)).crop([int(v*K) for v in b]); im=im.resize((w,int(w*im.height/im.width)),Image.LANCZOS); ImageDraw.Draw(im).text((5,4),t,fill='#ff0'); ims.append(im)
    c=min(3,len(ims)); o=Image.new('RGB',(c*w,((len(ims)+c-1)//c)*ims[0].height)); [o.paste(q,((i%c)*w,(i//c)*ims[0].height)) for i,q in enumerate(ims)]; o.save(SP+name+'.jpg',quality=88); print(SP+name+'.jpg')
if __name__=='__main__':
    t0=time.time(); a=sys.argv[1:]; n='cpu'
    if a[0].startswith('-n'): n=a[0][2:]; a=a[1:]
    if a[0]=='strip': st=float(a[3]) if len(a)>3 else .125; a=[float(a[1])+i*st for i in range(int(a[2]))]; main(a,n,4,540)
    elif a[0]=='crop': K=1.5; W,H=int(1920*K),int(1080*K); x0,y0,x1,y1=[int(v) for v in a[1].split(',')]; crop(a[2:],n,(x0,y0,x1,y1))
    elif a[0]=='one': K=1.; main(a[1:],n,1,1600)
    else: main(a,n)
    print(f'{time.time()-t0:.1f}s')
