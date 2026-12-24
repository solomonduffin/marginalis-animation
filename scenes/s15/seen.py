"""which self-crossings can the camera see? python scenes/s15/seen.py fold.npz t,t   (pierce points of edges through facets, then a depth test from the camera)"""
import sys,os; os.environ['FOLD']=sys.argv[1]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from geo import *
def hits(o,d,A,e1,e2):
    h=np.cross(d,e2); a=(e1*h).sum(-1); a=np.where(abs(a)<1e-12,1e-12,a); s=o-A; u=(s*h).sum(-1)/a; q=np.cross(s,e1); v=(d*q).sum(-1)/a; return u,v,(e2*q).sum(-1)/a
for t in [float(x) for x in sys.argv[2].split(',')]:
    X=ap(body(t),fold(t).reshape(-1,3)); A=X[TR[:,0]]; e1=X[TR[:,1]]-A; e2=X[TR[:,2]]-A; n=unit(np.cross(e1,e2)); E=np.unique(np.sort(np.concatenate([TR[:,[0,1]],TR[:,[1,2]],TR[:,[2,0]]]),1),axis=0); P=[]; W=[]
    for i,j in E:
        o=X[i]; d=X[j]-o; u,v,s=hits(o,d,A,e1,e2); own=(TR==i).any(1)|(TR==j).any(1); m=(~own)&(u>.02)&(v>.02)&(u+v<.98)&(s>.02)&(s<.98)
        for k in np.where(m)[0]: P.append(o+d*s[k]); W.append(min(s[k],1-s[k])*abs(d@n[k]))
    P=np.array(P).reshape(-1,3); W=np.array(W); c=cam(t)[0]; see=[]
    for p,w in zip(P,W):
        d=p-c; u,v,s=hits(c,d,A,e1,e2); see.append(not ((u>=0)&(v>=0)&(u+v<=1)&(s>.01)&(s<1-.12/np.linalg.norm(d))).any())
    see=np.array(see,bool); F=view(t)[4]; z=np.linalg.norm(c-X.mean(0)); print('%.1f edges through facets %d, deeper than .1: %d; seen by the camera %d, of these deeper than .1: %d; deepest seen %.2f units = %.0f px'%(t,len(P),(W>.1).sum(),see.sum(),(see&(W>.1)).sum(),W[see].max() if see.any() else 0,(W[see].max() if see.any() else 0)*F/z))
