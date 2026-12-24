"""s15: takes the little snaps out of the solved fold, then makes every facet rigid again. python scenes/s15/smooth.py in.npz out.npz [sigma seconds]"""
import sys; a=sys.argv; IN,OUT,SG_=a[1],a[2],float(a[3]) if len(a)>3 else .3; sys.argv=['sim']; sys.path.insert(0,'scenes/s15')
from sim import *; from scipy.ndimage import gaussian_filter1d
D=np.load(IN); V=D['V'].astype(float); ts=D['t']; fps=round(1/(ts[1]-ts[0])); M0=np.zeros((N,N)); T_.mat(M0); Q_.mat(M0)
for rnd,(sg,w) in enumerate(((SG_,.05),(SG_*.45,.12))):
    S=gaussian_filter1d(V,sg*fps,axis=0,mode='nearest'); k0=int(7.1*fps); f=ss(ts,7.0,8.2)[:,None,None,None]; S=S*f+V*(1-f); Mi=np.linalg.inv(M0+w*np.eye(N)); O=V.copy()
    for n in range(k0,len(ts)):
        X=S[n].reshape(-1,3).copy(); b=w*X; fl=-60*float(ss(ts[n],14.7,16.5))
        for it in range(90):
            Rr=b.copy(); T_.rhs(X,Rr); Q_.rhs(X,Rr); X=X+1.4*(Mi@Rr-X) if it<80 else Mi@Rr; X[:,2]=np.maximum(X[:,2],fl)
        O[n]=X.reshape(NI,NJ,3)
    V=O
d=np.linalg.norm(np.diff(V,axis=0),axis=-1).reshape(len(V)-1,-1); acc=np.linalg.norm(np.diff(V,n=2,axis=0),axis=-1).reshape(len(V)-2,-1)
for k in range(84,240,6): print('%.2f move %.2f jerk %.2f strain %.3f %.4f'%(ts[k],d[k].max(),acc[min(k,len(acc)-1)].max(),*strain(V[k])))
np.savez_compressed(OUT,V=V.astype('f4'),t=ts,uv=D['uv'],quads=D['quads'],tris=D['tris'])
