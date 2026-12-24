"""s07 bake helpers: stone, mortar and wood in the manner of Getty Ms. 33, with the pigment of the scan itself."""
import os,sys,math,numpy as np,cv2
cv2.setNumThreads(4)
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
C='assets/cut/s07/'; PL='assets/plates/s07/'; K=1.5
_src={}
def src(p):
    if p not in _src: _src[p]=cv2.cvtColor(cv2.imread('research/raw/'+p),cv2.COLOR_BGR2RGB).astype(np.float32)/255
    return _src[p]
def crop(p,x0,y0,x1,y1): return src(p)[y0:y1,x0:x1].copy()
def rgba(p): return cv2.cvtColor(cv2.imread(p,-1),cv2.COLOR_BGRA2RGBA).astype(np.float32)/255
def wr(p,rgb,a=None):
    o=np.clip(rgb,0,1)[...,::-1] if a is None else np.dstack([np.clip(rgb,0,1)[...,::-1],np.clip(a,0,1)]); cv2.imwrite(p,(o*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,3] if p.endswith('png') else [cv2.IMWRITE_JPEG_QUALITY,94]); print(p,o.shape)
def ss(a,b,x): u=np.clip((x-a)/(b-a),0,1); return u*u*(3-2*u)
def blur(a,s): return cv2.GaussianBlur(a,(0,0),s)
def noise(h,w,cx,cy,seed):
    r=np.random.RandomState(seed); n=r.rand(int(h/cy)+4,int(w/cx)+4).astype(np.float32); o=cv2.resize(n,(int((int(w/cx)+4)*cx),int((int(h/cy)+4)*cy)),interpolation=cv2.INTER_CUBIC); y,x=int(cy*.7),int(cx*.7); return o[y:y+h,x:x+w]
def fbm(h,w,cell,seed,o=4,ay=1.): return sum(noise(h,w,max(1.6,cell/2**i),max(1.6,cell*ay/2**i),seed+i*31)*.5**i for i in range(o))/sum(.5**i for i in range(o))
def quilt(h,w,patches,seed,n=None,flip=True):
    """cover h x w with feathered copies of small clean scan patches"""
    r=np.random.RandomState(seed); out=np.zeros((h,w,3),np.float32); W=np.full((h,w,1),1e-6,np.float32); ps=[p for p in patches]
    ph,pw=ps[0].shape[:2]; st=(int(ph*.5),int(pw*.5))
    for y in range(-ph//2,h,st[0]):
        for x in range(-pw//2,w,st[1]):
            p=ps[r.randint(len(ps))]; p=p[:,::-1] if flip and r.rand()<.5 else p; p=p[::-1] if flip and r.rand()<.5 else p
            qh,qw=p.shape[:2]; yy=y+r.randint(-10,10); xx=x+r.randint(-10,10); m=np.minimum(np.minimum(np.arange(qh)+1,qh-np.arange(qh))[:,None]/(qh*.35),np.minimum(np.arange(qw)+1,qw-np.arange(qw))[None]/(qw*.35)).clip(0,1).astype(np.float32); m=(m*m)[...,None]
            y0,y1,x0,x1=max(0,yy),min(h,yy+qh),max(0,xx),min(w,xx+qw)
            if y1<=y0 or x1<=x0: continue
            s=(slice(y0-yy,y1-yy),slice(x0-xx,x1-xx)); out[y0:y1,x0:x1]+=p[s]*m[s]; W[y0:y1,x0:x1]+=m[s]
    return out/W
def stroke(mask,pts,w,seed=0,jit=1.2,soft=1.):
    """a hand-drawn line on a float mask: wobble and changing width. pts in px"""
    r=np.random.RandomState(abs(int(seed))%(1<<31)); pts=np.array(pts,np.float32); d=np.hypot(*(pts[1:]-pts[:-1]).T); L=np.concatenate([[0],np.cumsum(d)]); n=max(3,int(L[-1]/14)); u=np.linspace(0,L[-1],n); x=np.interp(u,L,pts[:,0]); y=np.interp(u,L,pts[:,1])
    f=lambda:np.interp(np.arange(n),np.arange(0,n+6,5),r.randn(len(np.arange(0,n+6,5)))); x=x+f()*jit; y=y+f()*jit; ww=w*(1+.22*f()); ww[0]*=1.15; pad=int(w*2+4); H,W=mask.shape
    x0,x1,y0,y1=int(max(0,x.min()-pad)),int(min(W,x.max()+pad)),int(max(0,y.min()-pad)),int(min(H,y.max()+pad))
    if x1<=x0 or y1<=y0: return
    z=np.zeros((y1-y0,x1-x0),np.uint8)
    for i in range(n-1): cv2.line(z,(int((x[i]-x0)*8),int((y[i]-y0)*8)),(int((x[i+1]-x0)*8),int((y[i+1]-y0)*8)),255,max(1,int(round((ww[i]+ww[i+1])/2))),cv2.LINE_AA,3)
    mask[y0:y1,x0:x1]=np.maximum(mask[y0:y1,x0:x1],z.astype(np.float32)/255)
def over(dst,rgb,a): a=a[...,None] if a.ndim==2 else a; dst*=1-a; dst+=np.asarray(rgb,np.float32)*a
def warpq(img,quad,h,w,srcq=None,flags=cv2.INTER_AREA):
    ih,iw=img.shape[:2]; s=np.float32([[0,0],[iw,0],[iw,ih],[0,ih]] if srcq is None else srcq); M=cv2.getPerspectiveTransform(s,np.float32(quad)); return cv2.warpPerspective(img,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def polym(h,w,pts,soft=.8):
    z=np.zeros((h,w),np.uint8); cv2.fillPoly(z,[np.round(np.array(pts)*8).astype(np.int32)],255,cv2.LINE_AA,3); z=z.astype(np.float32)/255; return blur(z,soft) if soft else z
