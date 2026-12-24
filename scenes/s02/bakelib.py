"""Small layer-baking helpers for painted landscapes: seam-cut stitching (no visible joins), sky keying, soft polygons, colour matching.
Everything works on float32 RGB 0..255 plus a float mask 0..1. Reusable by other scenes: from bakelib import *  (put scenes/s02 on sys.path)."""
import os,sys,numpy as np,cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); _C={}
def src(p,box=None,scale=1.,flip=False):
    if p not in _C: _C[p]=np.asarray(Image.open(p).convert('RGBA'))
    a=_C[p]; x0,y0,x1,y1=box or (0,0,a.shape[1],a.shape[0]); a=a[y0:y1,x0:x1].astype(np.float32)
    if scale!=1: a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA if scale<1 else cv2.INTER_CUBIC); a[...,:3]=np.where(a[...,3:]>1,a[...,:3]*255/np.maximum(a[...,3:],1),a[...,:3])
    return (a[:,::-1] if flip else a).copy()
def seam(A,B,ov):
    """join B to the right of A; the last ov columns of A overlap the first ov of B. Cuts along the path where they differ least."""
    a,b=A[:,-ov:,:3],B[:,:ov,:3]; e=((cv2.GaussianBlur(a,(0,0),1.5)-cv2.GaussianBlur(b,(0,0),1.5))**2).sum(-1); h,w=e.shape; D=e.copy()
    for y in range(1,h):
        p=np.pad(D[y-1],1,constant_values=1e12); D[y]+=np.minimum(np.minimum(p[:-2],p[1:-1]),p[2:])
    x=int(D[-1].argmin()); cut=np.zeros(h,int)
    for y in range(h-1,-1,-1):
        cut[y]=x
        if y: lo=max(0,x-1); x=lo+int(D[y-1,lo:min(w,x+2)].argmin())
    m=np.clip((np.arange(w)[None]-cut[:,None])/4.+.5,0,1)[...,None]; mid=A[:,-ov:]*(1-m)+B[:,:ov]*m
    return np.concatenate([A[:,:-ov],mid,B[:,ov:]],1)
def tone(A,ref,k=1.,rows=False):
    """match mean and spread of A to ref (tuple mean,std or array). rows=True matches row by row (keeps the vertical light of a landscape)"""
    r=ref; m=A[...,:3]
    if rows: am,rm=[cv2.GaussianBlur(q[...,:3].mean(1,keepdims=True),(1,0),sigmaX=1,sigmaY=40) for q in(A,r)]; o=m-am+rm
    else: am,as_=m.reshape(-1,3).mean(0),m.reshape(-1,3).std(0); rm,rs=(r if isinstance(r,tuple) else (r[...,:3].reshape(-1,3).mean(0),r[...,:3].reshape(-1,3).std(0))); o=(m-am)*(np.array(rs)/np.maximum(as_,1))+np.array(rm)
    B=A.copy(); B[...,:3]=np.clip(m*(1-k)+o*k,0,255); return B
def blendto(A,B,ov,reach=500):
    """shift B's colours row by row to agree with A at the join, fading out over 'reach' px"""
    d=cv2.GaussianBlur((A[:,-ov:,:3]-B[:,:ov,:3]).mean(1)[:,None],(1,0),sigmaX=1,sigmaY=30); f=(1-ramp(B.shape[1],0,min(reach,B.shape[1])))[None,:,None]; o=B.copy(); o[...,:3]=np.clip(B[...,:3]+d*f,0,255); return o
def quilt(p,wins,y0,y1,width,ov=110,scale=1.,seed=1,mirror=True,match=True):
    """endless strip from clean column windows [(x0,x1),..] of a scan"""
    r=np.random.RandomState(seed); out=None; last=None; i=0
    while out is None or out.shape[1]<width:
        c=[k for k in range(len(wins)) if k!=last or len(wins)==1]; last=c[r.randint(len(c))]; x0,x1=wins[last]; w=x1-x0; q=int(w*r.uniform(.72,1.)); s=x0+r.randint(0,w-q+1); b=src(p,(s,y0,s+q,y1),scale,mirror and r.rand()<.5); o=min(int(ov*scale),b.shape[1]//2-2)
        if out is None: out=b
        else: b=tone(b,out[:,-max(o*2,40):],rows=True) if match else b; out=seam(out,b,o)
    return out[:,:int(width)]
def skykey(a,lo=14,hi=36,grow=0):
    """1 = not sky. Sky in these books is bluer than green; trees, stone, grass and earth are not."""
    g=cv2.GaussianBlur(a[...,:3],(0,0),1.3); d=g[...,2]-np.maximum(g[...,1],g[...,0]*.98); m=1-np.clip((d-lo)/(hi-lo),0,1); return m
def poly(shape,pts,f=0,off=(0,0)):
    z=np.zeros(shape[:2],np.uint8); cv2.fillPoly(z,[(np.array(pts,float)-off).round().astype(np.int32)],255,lineType=cv2.LINE_AA); z=z.astype(np.float32)/255; return cv2.GaussianBlur(z,(0,0),f) if f else z
def specks(m,n=120):
    """drop tiny islands"""
    b=(m>.35).astype(np.uint8); k,l,st,_=cv2.connectedComponentsWithStats(b); bad=np.isin(l,[i for i in range(1,k) if st[i,4]<n]); m=m.copy(); m[bad]=0; return m
def defringe(a,m,r=3):
    """push solid colour outwards under the soft edge, so no old sky shows"""
    k=(m>.9).astype(np.float32); rgb=a[...,:3]*k[...,None]; w=k.copy()
    for s in(r,r*3): b=cv2.GaussianBlur(rgb,(0,0),s); ww=cv2.GaussianBlur(w,(0,0),s); f=b/np.maximum(ww,1e-3)[...,None]; z=(w<.5)&(ww>.004); rgb[z]=f[z]; w[z]=1
    o=a.copy(); z=w>0; o[...,:3][z]=rgb[z]; return o
def grade(a,mul=(1,1,1),sat=1.,con=1.,lift=0.,gam=1.):
    a=a.copy(); c=a[...,:3]*np.array(mul,np.float32); l=(c@np.array([.299,.587,.114],np.float32))[...,None]; c=l+(c-l)*sat; c=(c-128)*con+128+lift
    if gam!=1: c=255*np.power(np.clip(c,0,255)/255,gam)
    a[...,:3]=np.clip(c,0,255); return a
def ramp(n,a,b): return np.clip((np.arange(n,dtype=np.float32)-a)/(b-a),0,1)
def save(p,a,m=None,scale=1.):
    if m is not None: a=np.dstack([a[...,:3],m*255])
    if a.shape[2]==3: a=np.dstack([a,np.full(a.shape[:2],255,np.float32)])
    if scale!=1: al=a[...,3:]/255; q=cv2.resize(np.dstack([a[...,:3]*al,a[...,3]]),None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA); a=np.dstack([q[...,:3]*255/np.maximum(q[...,3:],1),q[...,3]])
    os.makedirs(os.path.dirname(p),exist_ok=True); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(p,compress_level=3); print(p,a.shape[1],a.shape[0]); return a
def look(p,*items,H=700,bg=(150,120,150)):
    """check sheet on a loud ground"""
    ims=[Image.open(i).convert('RGBA') for i in items]; ims=[i.resize((max(1,int(i.size[0]*min(H/i.size[1],1900/i.size[0]))),max(1,int(i.size[1]*min(H/i.size[1],1900/i.size[0])))),Image.LANCZOS) for i in ims]; rows=[]; x=0; y=0; rh=0; pos=[]
    for i in ims:
        if x+i.size[0]>1920: x=0; y+=rh+6; rh=0
        pos.append((x,y)); x+=i.size[0]+6; rh=max(rh,i.size[1])
    S=Image.new('RGB',(1920,y+rh),bg)
    for i,q in zip(ims,pos): S.paste(i,q,i)
    S.save(p,quality=88)
