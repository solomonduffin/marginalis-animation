"""python scenes/s15/check.py file.npz t,t,..   counts places where the paper passes through itself"""
import numpy as np,sys
D=np.load(sys.argv[1]); T=D['tris']; V=D['V']; ts=D['t']
E=np.array(sorted({tuple(sorted((t[a],t[(a+1)%3]))) for t in T for a in range(3)}))
def hits(X):
    a,b=X[E[:,0]],X[E[:,1]]; d=b-a; v0,e1,e2=X[T[:,0]],X[T[:,1]]-X[T[:,0]],X[T[:,2]]-X[T[:,0]]; out=[]
    for k in range(len(E)):
        h=np.cross(d[k],e2); det=(e1*h).sum(1); ok=np.abs(det)>1e-9; f=np.where(ok,1/np.where(ok,det,1),0); s=a[k]-v0; u=f*(s*h).sum(1); q=np.cross(s,e1); v=f*(q@d[k]); w=f*(e2*q).sum(1)
        m=ok&(u>.03)&(v>.03)&(u+v<.97)&(w>.03)&(w<.97)&~((T==E[k,0])|(T==E[k,1])).any(1)
        for j in np.where(m)[0]: out.append((k,j))
    return out
for t in [float(x) for x in sys.argv[2].split(',')]:
    X=V[np.argmin(abs(ts-t))].reshape(-1,3).astype(float); h=hits(X); far=sum(1 for k,j in h if max(abs(E[k][0]//29-T[j][0]//29),abs(E[k][0]%29-T[j][0]%29))>3); print(t,'crossings',len(h),'of which between far parts',far)
