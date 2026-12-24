"""The folded land's solid, from scene 15 (scenes/s15/fold.npz, last frame), and the clock by which its paint lets go. numpy only."""
import numpy as np, os
from tl import *
R_SOLID=.75; T0,T1=1.15,4.15
_z=None
BAKED='assets/plates/s16/solid.npz'
def bake():
    """scene 15's last frame, as its last camera sees it (x right, y away, z up): the solid, and the axis it is already turning on"""
    import json
    D=np.load('scenes/s15/fold12.npz'); L=json.load(open('scenes/s15/last.json')); B=np.array(L['body']); p,tg=np.array(L['cam'][0]),np.array(L['cam'][1]); v=D['V'][-1].reshape(-1,3).astype(float)@B[:3,:3].T+B[:3,3]; f=tg-p; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); M=np.stack([r,f,u]); q=(v-p)@M.T; D0=np.linalg.norm(tg-p) if False else float(q[:,1].min()/2+q[:,1].max()/2); F=L['cam'][2]/36*1920
    k=(200/F)*1.0; dist=R_SOLID/k; V=(q-[0,D0,0])*(dist/D0); uv=D['uv']; uv=(uv-uv.min(0))/(uv.max(0)-uv.min(0)) if uv.max()>1.001 or uv.min()<-.001 else uv; np.savez(BAKED,V=V,q=D['quads'],tris=D['tris'],uv=uv,axis=M@B[:3,2],F=F,dist=dist); return D0
def load():
    global _z
    if _z is None: z=np.load(BAKED); _z=(z['V'],z['q'],z['uv']); 
    return _z
_ax=None
def frame():
    """matrix that takes z onto the solid's own axis"""
    global _ax
    if _ax is None: n=np.load(BAKED)['axis']; n=n/np.linalg.norm(n); a=np.cross([0,1.,0],n); a/=np.linalg.norm(a); _ax=np.stack([a,np.cross(n,a),n],1)
    return _ax
def angle(t): return -2*math.pi*ramp(t,-.1,4.75,0,1,s3)
def turn(t): Q=frame(); return Q@rz(angle(t))@Q.T
def size(t): return 1-ramp(t,4.35,5.25)**1.0
def release_map(n=1024):
    """when each spot of paint lets go, 0..1, as an image over the sheet's own uv"""
    p='assets/plates/s16/release.npy'
    if os.path.exists(p): return np.load(p)
    from scipy import ndimage as nd
    rng=np.random.default_rng(16); m=sum(w*(lambda a:(a-a.mean())/a.std())(nd.gaussian_filter(rng.normal(size=(n,n)),s,mode='wrap')) for s,w in((90,1.),(34,.7),(12,.45),(4,.28),(1.2,.12))); o=np.argsort(np.argsort(m.ravel())).reshape(n,n)/(n*n-1.); os.makedirs('assets/plates/s16',exist_ok=True); np.save(p,o.astype('f4'))
    import cv2; cv2.imwrite('assets/plates/s16/release.png',(o*65535).astype(np.uint16)); return o
def rel_time(m): return T0+(T1-T0)*m**.72

if __name__=='__main__': bake(); z=np.load(BAKED); print('axis',z['axis'],'dist',z['dist'],'F',z['F'],'R',np.linalg.norm(z['V'],axis=1).max()); release_map()
