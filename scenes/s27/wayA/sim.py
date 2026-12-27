"""The crumpling. An irregular crease pattern (long slopes that ride up, short steep ones that go under), led by a profile that keeps the length of the paper,
then every triangle is forced back to its true shape (projective dynamics, as in s15): that is what makes it paper and not rubber.
  .venv/Scripts/python.exe scenes/s27/wayA/sim.py   ->  scenes/s27/wayA/fold.npz"""
import os,sys,time; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import numpy as np; from geo import *; from scipy.spatial import Delaunay
R=np.random.RandomState(11); FPS=24
# ---- crease pattern: k even = slope that rises to the right, k odd = the short steep side
c=[U0-1.]; k=0; seg=[]
while c[-1]<U1+1:
    l=R.uniform(2.0,3.9) if k%2==0 else R.uniform(1.25,2.1); seg.append(l); c.append(c[-1]+l); k+=1
c=np.array(c); seg=np.array(seg); K=len(seg); VS=np.linspace(0,LV,15)
tilt=np.tan(np.radians(R.normal(13,5,len(c)))); kn=R.uniform(-.30,.30,(len(c),7)); kv=np.linspace(0,LV,7)
def crease(v):
    """u of every crease at depth v: (len(c),len(v)); oblique, broken lines"""
    v=np.asarray(v,float); q=c[:,None]+tilt[:,None]*(v[None]-LV/2)+np.stack([np.interp(v,kv,a) for a in kn]); return np.maximum.accumulate(q+np.arange(len(c))[:,None]*1e-6,0)
amp_n=R.uniform(.62,1.25,(K,5)); av=np.linspace(0,LV,5)
AMP=lambda v:np.stack([np.interp(v,av,a) for a in amp_n])
def guide(t,VV):
    """profile on a fine grid: (nu,nv,3) for the rows VV"""
    n=1100; U=np.linspace(U0-1,U1+1,n); du=U[1]-U[0]; C=crease(VV); A=AMP(VV); th=np.zeros((n,len(VV))); base=np.zeros_like(th); ft=front(t)
    for j,v in enumerate(VV):
        i=np.clip(np.searchsorted(C[:,j],U)-1,0,K-1); mid=(C[:-1,j]+C[1:,j])/2; pair=mid.copy(); pair[1::2]=mid[:-1:2][:len(pair[1::2])]      # both sides of one ridge rise together
        tau=t-when(pair); up=np.arange(K)%2==0; e=sm(tau,-.06,.20); top=sm(tau,.22,.62); wob=np.exp(-np.maximum(tau,0)/.35)*np.sin(np.maximum(tau,0)*13)*.12
        tall=np.where(up,np.radians(62),-np.radians(72)); lay=np.where(up,np.radians(34),-np.radians(112)); a=(tall*(1-top)+lay*top)*e*(1+wob)*np.clip(A[:,j],.62,1.12)
        a*=1-.75*sm(t*0+pair,18.,27.)     # the wave runs out
        th[:,j]=a[i]; x=ft-U; base[:,j]=1.5*np.exp(-((x-1.6)/2.6)**2)*sm(t,GO,GO+.25)*(1-.6*sm(t,2.2,4.))+.75*sm(x,2,7)*(1-.6*sm(U,14,24))
    dx=np.cos(th)*du; X=U1+1-np.cumsum(dx[::-1],0)[::-1]; Z=np.cumsum(np.sin(th)*du,0)
    w=int(5.2/du)|1; ker=np.hanning(w); ker/=ker.sum(); pad=np.pad(Z,((w//2,w//2),(0,0)),'edge'); Zs=np.stack([np.convolve(pad[:,j],ker,'valid') for j in range(Z.shape[1])],1); Z=Z-Zs+base
    return U,X,Z
# ---- vertices
P=[]
for k in range(len(c)):
    v=np.linspace(0,LV,13); v[1:-1]+=R.uniform(-.25,.25,11); P+=list(zip(crease(v)[k],v))
    if k<K and seg[k]>1.7:
        v=np.linspace(0,LV,11); v[1:-1]+=R.uniform(-.4,.4,9); a,b=crease(v)[k:k+2]; f=R.uniform(.35,.65,11); P+=list(zip(a+(b-a)*f,v))
P=np.array(P); P=P[(P[:,0]>U0)&(P[:,0]<U1)]; ev=np.linspace(0,LV,13); P=np.concatenate([P[(P[:,0]>U0+.4)&(P[:,0]<U1-.4)],np.stack([np.full(13,U0),ev],1),np.stack([np.full(13,U1),ev],1)])
T=Delaunay(P).simplices; q=P[T]; ar=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); T[ar<0]=T[ar<0][:,::-1]; T=T[np.abs(ar)>.02]; N=len(P)
def solve(iters=140,wg=.05):
    q=P[T]; q=q-q.mean(1,keepdims=True); Ci=np.linalg.inv(np.einsum('nki,nkj->nij',q,q)); L=np.eye(3)-1/3.; M=np.eye(N)*wg
    for a in range(3):
        for b in range(3): np.add.at(M,(T[:,a],T[:,b]),L[a,b])
    Mi=np.linalg.inv(M); out=[]; t0=time.time(); X=None; VV=VS
    for f in range(int(DUR*FPS)+1):
        t=f/FPS; U,GX,GZ=guide(t,VV); iu=(P[:,0]-U[0])/(U[1]-U[0]); i0=np.clip(iu.astype(int),0,len(U)-2); fu=iu-i0; iv=P[:,1]/LV*(len(VV)-1); j0=np.clip(iv.astype(int),0,len(VV)-2); fv=iv-j0
        S=lambda G:(G[i0,j0]*(1-fu)+G[i0+1,j0]*fu)*(1-fv)+(G[i0,j0+1]*(1-fu)+G[i0+1,j0+1]*fu)*fv
        r=rest(P[:,0],P[:,1]); g=r.copy(); g[:,0]=S(GX); g[:,2]+=S(GZ)
        if t<=GO: out.append(r); X=r.copy(); continue
        X=.35*X+.65*g if X is not None else g.copy()
        for it in range(iters):
            p=X[T]; F=np.einsum('nki,nkj->nij',p-p.mean(1,keepdims=True),q)@Ci; C=np.einsum('nki,nkj->nij',F,F); d=np.sqrt(np.maximum(C[:,0,0]*C[:,1,1]-C[:,0,1]**2,1e-12)); tr=np.sqrt(C[:,0,0]+C[:,1,1]+2*d); Q=F@np.linalg.inv((C+d[:,None,None]*np.eye(2))/tr[:,None,None]+1e-9*np.eye(2)); w=np.einsum('nij,nkj->nki',Q,q); B=wg*g
            for a in range(3):
                for b in range(3): B[:,b]+=np.bincount(T[:,a],w[:,a,b],N)
            X=Mi@B
        out.append(X.copy())
        if f%12==0: e=np.linalg.norm(X[T[:,0]]-X[T[:,1]],axis=1)/np.linalg.norm(P[T[:,0]]-P[T[:,1]],axis=1)-1; print(f'{t:.2f} left edge x {X[P[:,0]<U0+.01,0].mean():.2f} top {(X-r)[:,2].max():.2f} stretch {np.abs(e).mean():.3f} max {np.abs(e).max():.2f}  {time.time()-t0:.0f}s',flush=True)
    return np.array(out)
if __name__=='__main__':
    V=solve(); np.savez_compressed(os.path.join(H,'fold.npz'),V=V.astype('f4'),P=P.astype('f4'),T=T.astype('i4')); print(V.shape,len(T))
