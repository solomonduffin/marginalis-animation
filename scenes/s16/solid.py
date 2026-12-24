"""The folded land's solid, from scene 15 (scenes/s15/fold.npz, last frame), and the clock by which its paint lets go. numpy only."""
import numpy as np, os
from tl import *
R_SOLID=.75; T0,T1=1.15,4.15
_z=None
def load():
    global _z
    if _z is None:
        z=np.load('scenes/s15/fold.npz'); V=z['V'][-1].reshape(-1,3).astype(float); q=z['quads']; c=(V.max(0)+V.min(0))/2; V=V-c; V*=R_SOLID/np.sqrt((V**2).sum(1)).max(); uv=z['uv']; uv=(uv-uv.min(0))/(uv.max(0)-uv.min(0)) if uv.max()>1.001 or uv.min()<-.001 else uv; _z=(V,q,uv)
    return _z
def turn(t): return rz(2*math.pi*ramp(t,-.1,4.75,0,1,s3))
def size(t): return 1-ramp(t,4.35,5.25)**1.0
def release_map(n=1024):
    """when each spot of paint lets go, 0..1, as an image over the sheet's own uv"""
    p='assets/plates/s16/release.npy'
    if os.path.exists(p): return np.load(p)
    from scipy import ndimage as nd
    rng=np.random.default_rng(16); m=sum(w*(lambda a:(a-a.mean())/a.std())(nd.gaussian_filter(rng.normal(size=(n,n)),s,mode='wrap')) for s,w in((90,1.),(34,.7),(12,.45),(4,.28),(1.2,.12))); o=np.argsort(np.argsort(m.ravel())).reshape(n,n)/(n*n-1.); os.makedirs('assets/plates/s16',exist_ok=True); np.save(p,o.astype('f4'))
    import cv2; cv2.imwrite('assets/plates/s16/release.png',(o*65535).astype(np.uint16)); return o
def rel_time(m): return T0+(T1-T0)*m**.72
