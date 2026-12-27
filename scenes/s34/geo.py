"""carving tools: signed distances, inflating a drawing into a carving, chisel scoops. Units: 1 = height of the Fool. x right, y away from us, z up."""
import numpy as np
try:
    from scipy import ndimage as nd, sparse as sp
    from scipy.sparse.linalg import spsolve
    from skimage import measure
except ImportError: pass          # Blender has only numpy
f32=np.float32
def grid(lo,hi,h): return [np.arange(a,b+h,h,dtype=f32) for a,b in zip(lo,hi)]
def pts(g): return np.meshgrid(*g,indexing='ij',sparse=True)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def sph(P,c,r): return np.sqrt((P[0]-c[0])**2+(P[1]-c[1])**2+(P[2]-c[2])**2)-r
def ell(P,c,r): q=np.sqrt(sum(((P[i]-c[i])/r[i])**2 for i in range(3))); g=np.sqrt(sum(((P[i]-c[i])/r[i]**2)**2 for i in range(3)))+1e-6; return q*(q-1)/g
def cap(P,a,b,ra,rb):
    a=np.array(a,f32); d=np.array(b,f32)-a; t=np.clip(sum((P[i]-a[i])*d[i] for i in range(3))/float(d@d),0,1); return np.sqrt(sum((P[i]-a[i]-t*d[i])**2 for i in range(3)))-(ra+(rb-ra)*t)
def poisson(mask):
    """u with lap u=-2, 0 outside: sqrt(u) of a strip is a half circle"""
    m=np.pad(mask,1); idx=-np.ones(m.shape,int); idx[m]=np.arange(m.sum()); n=m.sum(); r=[];c=[]; I=idx[m]
    for d in((0,1),(0,-1),(1,0),(-1,0)): j=np.roll(idx,(-d[0],-d[1]),(0,1))[m]; k=j>=0; r.append(I[k]); c.append(j[k])
    r=np.concatenate(r); c=np.concatenate(c); A=sp.csc_matrix((np.concatenate([np.full(n,4.),np.full(len(r),-1.)]),(np.concatenate([I,r]),np.concatenate([I,c]))),(n,n)); u=np.zeros(m.shape); u[m]=spsolve(A,np.full(n,2.)); return u[1:-1,1:-1]
def scoops(u,v,su,sv,seed=0,jit=.35):
    """gouge marks: 0 in the bottom of a scoop, up to 1 on the ridges. u across, v along the grain"""
    rng=np.random.default_rng(seed); J=rng.uniform(-jit,jit,(64,64,2)); a=u/su; b=v/sv; ia=np.floor(a).astype(int); ib=np.floor(b).astype(int); d=np.full(np.broadcast(a,b).shape,9.,f32)
    for i in(-1,0,1):
        for j in(-1,0,1): A=ia+i; B=ib+j; q=J[A%64,B%64]; d=np.minimum(d,(a-A-.5-q[...,0]-.5*(B%2))**2+(b-B-.5-q[...,1])**2)
    return np.clip(d,0,1)
def march(F,g,step=1):
    V,T,_,_=measure.marching_cubes(F,0.,step_size=step); V=np.stack([np.interp(V[:,i],np.arange(len(g[i])),g[i]) for i in range(3)],1); return V.astype(f32),T.astype(np.int32)
def vnormals(V,F):
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; n=np.cross(b-a,c-a); N=np.zeros_like(V); [np.add.at(N,F[:,i],n) for i in range(3)]; return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def lownoise(P,scale,seed=0):
    """cheap smooth 3D noise in -1..1"""
    rng=np.random.default_rng(seed); s=0
    for k in range(7): d=rng.normal(size=3); d/=np.linalg.norm(d); s=s+np.sin((P@d)*scale*rng.uniform(.6,1.7)+rng.uniform(0,6.28))
    return s/3.2
