"""Where every leaf of the Reader is. numpy only: used by Blender (bl_reader.py) and by the film engine (comp.py).
Camera at the origin, looks along +Y, 50 mm on 36 mm: a point lands at px = 960+2667 x/y, 540-2667 z/y (1920 x 1080)."""
import numpy as np, math
F=2667.; H=5.2; Wd=H/2.5
def world(sx,sy,y): return np.array([(sx-960)/F*y,y,-(sy-540)/F*y])
def screen(p): p=np.asarray(p,float); return np.stack([960+F*p[...,0]/p[...,1],540-F*p[...,2]/p[...,1]],-1)
def ease(u): u=min(1.,max(0.,u)); return u*u*u*(u*(6*u-15)+10)
def keys(t,K):
    if t<=K[0][0]: return np.array(K[0][1],float)
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: return np.array(x,float)+(np.array(y,float)-np.array(x,float))*ease((t-a)/(b-a))
    return np.array(K[-1][1],float)
def spline(P,n):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.5)]; from_=np.linspace(0,d[-1],1500); m=np.zeros_like(P); m[1:-1]=((P[2:]-P[:-2]).T/(d[2:]-d[:-2])).T; m[0]=(P[1]-P[0])/(d[1]-d[0]); m[-1]=(P[-1]-P[-2])/(d[-1]-d[-2]); i=np.clip(np.searchsorted(d,from_,'right')-1,0,len(P)-2); h=(d[i+1]-d[i])[:,None]; s=((from_-d[i])[:,None])/h
    return (2*s**3-3*s**2+1)*P[i]+(s**3-2*s**2+s)*h*m[i]+(-2*s**3+3*s**2)*P[i+1]+(s**3-s**2)*h*m[i+1]
def rot(a,ang):
    a=a/np.linalg.norm(a); K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); return np.eye(3)+math.sin(ang)*K+(1-math.cos(ang))*K@K
def basis(yaw,roll,pitch=0.):
    """columns: width axis, long axis (up), normal. yaw 0 = face to the camera, 90 = edge on. roll turns it on the picture, pitch tips the top away"""
    B=np.array([[1,0,0],[0,0,-1],[0,1,0.]]).astype(float)      # w=+x, h=+z, n=-y
    B=np.stack([[1,0,0],[0,0,1],[0,-1,0]],1).astype(float); Y=rot(np.array([0,0,1.]),math.radians(yaw)); R=rot(np.array([0,1.,0]),math.radians(roll)); P=rot(np.array([1.,0,0]),math.radians(-pitch)); return R@P@Y@B
