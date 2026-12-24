"""Fill a hole with the painting's own strokes: patch matching (Wexler / Barnes), last pass copies single source pixels, so nothing gets soft.
fill(img, hole, init, src=None, lab=None) -> img.  init = a rough fill (LaMa) that gives the large shapes. src: where strokes may be taken from. lab: int map, a target only takes from the same label."""
import numpy as np,cv2,numba as nb
@nb.njit(fastmath=True)
def dist(A,y,x,v,u,r,best):
    s=0.
    for j in range(-r,r+1):
        for i in range(-r,r+1):
            for c in range(3): d=A[y+j,x+i,c]-A[v+j,u+i,c]; s+=d*d
        if s>best: return s
    return s
@nb.njit(parallel=True,fastmath=True)
def match(A,T,ok,lab,N,D,r,it,H,W,seed,maxr):
    ty,tx=T[:,0],T[:,1]; n=len(ty)
    for k in range(it):
        fw=(k%2==0); d=-1 if fw else 1
        # rows in parallel bands
        nb_=16
        for b in nb.prange(nb_):
            np.random.seed(seed*1000+k*50+b); lo=n*b//nb_; hi=n*(b+1)//nb_; rg=range(lo,hi) if fw else range(hi-1,lo-1,-1)
            for q in rg:
                y,x=ty[q],tx[q]; bv,bu,bd=N[y,x,0],N[y,x,1],1e18
                if bv>=0: bd=dist(A,y,x,bv,bu,r,1e18)
                for m in range(2):
                    yy,xx=(y+d,x) if m else (y,x+d)
                    if yy<0 or xx<0 or yy>=H or xx>=W or N[yy,xx,0]<0: continue
                    v,u=N[yy,xx,0]-(yy-y),N[yy,xx,1]-(xx-x)
                    if v<r or u<r or v>=H-r or u>=W-r or not ok[v,u] or lab[v,u]!=lab[y,x]: continue
                    e=dist(A,y,x,v,u,r,bd)
                    if e<bd: bd,bv,bu=e,v,u
                R=maxr
                while R>=1:
                    for z in range(2 if R>8 else 1):
                        cv_,cu=(bv,bu) if bv>=0 else (y,x)
                        v=cv_+np.random.randint(-R,R+1); u=cu+np.random.randint(-R,R+1)
                        if v<r or u<r or v>=H-r or u>=W-r or not ok[v,u] or lab[v,u]!=lab[y,x]: continue
                        e=dist(A,y,x,v,u,r,bd)
                        if e<bd: bd,bv,bu=e,v,u
                    R//=2
                N[y,x,0]=bv; N[y,x,1]=bu; D[y,x]=bd
@nb.njit(parallel=True,fastmath=True)
def vote(A,B,T,N,D,hole,r,H,W,sg):
    n=len(T)
    for q in nb.prange(n):
        y,x=T[q,0],T[q,1]
        if not hole[y,x]: continue
        s0=s1=s2=w=0.
        for j in range(-r,r+1):
            for i in range(-r,r+1):
                yy,xx=y+j,x+i
                if yy<0 or xx<0 or yy>=H or xx>=W or N[yy,xx,0]<0: continue
                v,u=N[yy,xx,0]-j,N[yy,xx,1]-i
                if v<0 or u<0 or v>=H or u>=W: continue
                k=np.exp(-D[yy,xx]/sg)+1e-9; s0+=k*B[v,u,0]; s1+=k*B[v,u,1]; s2+=k*B[v,u,2]; w+=k
        if w>0: A[y,x,0]=s0/w; A[y,x,1]=s1/w; A[y,x,2]=s2/w
def fill(img,hole,init=None,src=None,lab=None,r=4,levels=4,iters=(8,6,4,3),lo=1.,pad=260,crisp=True,seed=1):
    H0,W0=hole.shape; ys,xs=np.where(hole>0)
    if not len(ys): return img
    y0,y1,x0,x1=max(0,ys.min()-pad),min(H0,ys.max()+pad),max(0,xs.min()-pad),min(W0,xs.max()+pad)
    if src is not None: sy,sx=np.where(src>0); y0,y1,x0,x1=min(y0,sy.min()),max(y1,sy.max()+1),min(x0,sx.min()),max(x1,sx.max()+1)
    I=img[y0:y1,x0:x1].astype(np.float32); h=(hole[y0:y1,x0:x1]>0).astype(np.uint8); Q=(init if init is not None else img)[y0:y1,x0:x1].astype(np.float32); S=np.ones_like(h) if src is None else (src[y0:y1,x0:x1]>0).astype(np.uint8); Lb=np.zeros_like(h,np.int32) if lab is None else lab[y0:y1,x0:x1].astype(np.int32)
    I=np.where(h[...,None]>0,Q,I); N=None; prev=None
    for l in range(levels-1,-1,-1):
        f=2**l; sz=(max(8,h.shape[1]//f),max(8,h.shape[0]//f)); A=cv2.resize(I,sz,interpolation=cv2.INTER_AREA).copy(); hh=(cv2.resize(h.astype(np.float32),sz,interpolation=cv2.INTER_AREA)>.02).astype(np.uint8); ss=(cv2.resize(S.astype(np.float32),sz,interpolation=cv2.INTER_AREA)>.98); lb=cv2.resize(Lb,sz,interpolation=cv2.INTER_NEAREST)
        H,W=hh.shape; B0=A.copy(); ok=(cv2.dilate(hh,np.ones((2*r+1,)*2,np.uint8))==0)&ss
        if ok.sum()<50: continue
        if prev is not None: up=cv2.resize(prev,sz,interpolation=cv2.INTER_CUBIC); A[hh>0]=up[hh>0]
        tm=cv2.dilate(hh,np.ones((2*r+1,)*2,np.uint8)); tm[:r]=0; tm[-r:]=0; tm[:,:r]=0; tm[:,-r:]=0; T=np.argwhere(tm>0).astype(np.int64); NN=np.full((H,W,2),-1,np.int64); D=np.full((H,W),1e18)
        if N is not None:
            Y,X=T[:,0],T[:,1]; pY=np.minimum(Y//2,N.shape[0]-1); pX=np.minimum(X//2,N.shape[1]-1); v=N[pY,pX,0]*2+Y%2; u=N[pY,pX,1]*2+X%2; g=(N[pY,pX,0]>=0)&(v>=r)&(u>=r)&(v<H-r)&(u<W-r); v=np.clip(v,0,H-1); u=np.clip(u,0,W-1); g&=ok[v,u]&(lb[v,u]==lb[Y,X]); NN[Y[g],X[g],0]=v[g]; NN[Y[g],X[g],1]=u[g]
        rs=np.random.RandomState(seed); m=NN[T[:,0],T[:,1],0]<0
        for L in np.unique(lb[T[:,0],T[:,1]]):
            c=np.argwhere(ok&(lb==L)); c=c[(c[:,0]>=r)&(c[:,1]>=r)&(c[:,0]<H-r)&(c[:,1]<W-r)] if len(c) else c
            if not len(c): print('no source for label',L); continue
            k=m&(lb[T[:,0],T[:,1]]==L); NN[T[k,0],T[k,1]]=c[rs.randint(0,len(c),k.sum())]
        for e in range(iters[min(len(iters)-1,levels-1-l)]):
            match(A,T,ok,lb,NN,D,r,3 if e==0 else 2,H,W,seed*100+l*10+e,max(H,W) if e==0 else max(8,max(H,W)//4)); sg=max(1.,float(np.percentile(D[T[:,0],T[:,1]],60)))*.6; vote(A,B0,T,NN,D,hh,r,H,W,sg)
        prev=A; N=NN
    if crisp:
        Y,X=np.where(hh>0); v,u=N[Y,X,0],N[Y,X,1]; g=v>=0; C=A.copy(); C[Y[g],X[g]]=B0[v[g],u[g]]
        lf=lambda z:cv2.GaussianBlur(z,(0,0),5); C=C+(lf(A)-lf(C)); A=C
    a=cv2.GaussianBlur(h.astype(np.float32),(0,0),1.)[...,None]; a=np.maximum(a,h[...,None]); o=img.copy(); o[y0:y1,x0:x1]=np.clip(img[y0:y1,x0:x1]*(1-a)+np.where(h[...,None]>0,A,I)*a,0,255).astype(np.uint8); return o
