"""s34: every time and every place, for Blender, the bake and the engine. Units: page 5.333 x 3, middle 0,0, x right, y up on the page, z out of the page. 360 px a unit when the page fills the picture."""
import math
import numpy as np
DUR=11.75; FPS=24
def ks(t,K,ease=True):
    """keys with smooth (monotone cubic) flow between them: K=[(t,v),...]"""
    from bisect import bisect_right
    T=[k[0] for k in K]; V=[float(k[1]) for k in K]
    if t<=T[0]: return V[0]
    if t>=T[-1]: return V[-1]
    n=len(T); d=[(V[i+1]-V[i])/(T[i+1]-T[i]) for i in range(n-1)]; m=[0.]*n
    for i in range(1,n-1): m[i]=0. if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i])*1.
    i=bisect_right(T,t)-1; h=T[i+1]-T[i]; u=(t-T[i])/h
    return (2*u**3-3*u**2+1)*V[i]+(u**3-2*u**2+u)*h*m[i]+(-2*u**3+3*u**2)*V[i+1]+(u**3-u**2)*h*m[i+1]
def sm(a,b,x): u=min(1.,max(0.,(x-a)/(b-a))); return u*u*(3-2*u)
def sm5(a,b,x): u=min(1.,max(0.,(x-a)/(b-a))); return u**3*(u*(6*u-15)+10)
# --- the hand -------------------------------------------------------------
SC=1.50; MIR=np.array([1,-1,1.]); TILT=math.radians(-9); OFF=np.array([.26,-.50,0.])
POSE=dict(curl=[(4,13,10),(-3,8,8),(4,12,11),(8,14,10)],fan=2.35,thumb=(33,-3,-6),tup=.18,tlen=1.25)
# height of the page in the hand's own measure (z of its rest pose): 2.36 above all finger tips; about 1.36 at the hold
LV=[(1.9,2.46),(2.0,2.36),(2.6,2.18),(3.05,2.06),(3.55,1.80),(4.0,1.715),(4.35,1.655),(4.55,1.61),(5.25,1.47),(5.75,1.42),(7.25,1.36),(8.6,1.36),(9.45,1.45),(9.75,1.50),(9.9,1.66),(10.05,1.95),(10.2,2.20),(10.35,2.40),(10.45,2.46)]
def level(t): return ks(t,LV)
def bump(t,a,b,c,d): return sm(a,b,t)*(1-sm(c,d,t))
def pinch(t):
    """0..1: index and thumb close like the fingers of somebody who feels a cloth"""
    return bump(t,7.6,8.15,8.5,8.95)
def rub(t): return .85*bump(t,8.0,8.2,8.45,8.85)      # one closing, a held touch, one letting go: no second wiggle
def curl(t,pin=True):
    """more or less bend than the rest pose, degrees, for the 5 fingers x 2 (root, middle joint)"""
    k,r=(pinch(t),rub(t)) if pin else (0.,0.); w=lambda d: bump(t,7.65+d,8.2+d,8.38+d,8.92)*(1. if pin else 0.); return [(2*k+4.5*r,14*k+5*r),(3*w(.05),9*w(.05)),(4*w(.12),11*w(.12)),(4*w(.2),13*w(.2)),(-3.*r,4*k-4*r)]
def side(t,pin=True):
    """degrees by which index, middle, ring, small, thumb lean to the side (towards the small finger is positive)"""
    k=pinch(t) if pin else 0.; return -15*k,-2.5*k,0.,0.,2.*sm(5.75,7.2,t)*(1-sm(8.6,9.45,t))+10.*k
def sway(t): on=sm(5.9,7.4,t)*(1-sm(8.55,9.55,t)); return on*.8*math.sin((t-6.)*1.2),on*.8*math.sin((t-5.6)*1.)     # degrees: lean sideways, forward
C0,C1=6.55,7.12                                 # the slices rise between these times
# --- the third dimension -------------------------------------------------
def clip(t):
    """what stands above this height is not seen: 0 = the page is all there is. The page tips with flat golden discs in it; only when the wrist is seen under it do the slices pile up, quickly, into fingers. Going away, they are flat again before the wrist leaves the picture"""
    if t<8.2: return 0. if t<C0 else 1.7*sm(C0,C1,t)
    return 1.7*(1-sm(8.68,9.12,t))
# --- the camera: tilt 0 = straight from above ---------------------------------
FOC=44/36.                                    # focal length / width of the film
FULL=5.3334*FOC
T0,T1=5.85,9.7                                  # between them the picture is three-dimensional
CAM=dict(
 el=[(5.85,90),(6.55,50),(7.3,28),(8.5,29),(9.7,90)],            # height of the camera above the page in degrees
 az=[(5.85,0),(7.3,-3),(8.5,-1.5),(9.7,0)],
 dist=[(4.0,FULL),(4.6,FULL*.455),(5.85,FULL*.445),(6.55,FULL*1.12),(7.3,FULL*1.27),(8.5,FULL*1.24),(9.65,FULL),(10.3,FULL),(10.95,FULL*.60),(11.75,FULL*.595)],
 tx=[(4.0,0),(4.6,-1.46),(5.85,-1.45),(6.55,-.28),(7.3,-.02),(8.5,-.04),(9.65,0),(10.3,0),(10.95,-1.06),(11.75,-1.075)],
 ty=[(4.0,0),(4.6,.175),(5.85,.175),(6.55,-.10),(7.3,.0),(8.5,0),(9.65,0),(10.3,0),(10.95,.52),(11.75,.52)],
 tz=[(5.85,0),(6.55,-.24),(7.3,-.27),(8.5,-.25),(9.7,0)])
def cam(t):
    """eye, right, up, forward"""
    q={k:ks(t,v) for k,v in CAM.items()}
    if q['el']>89.99:                              # never past the edge of the page
        w=q['dist']/FULL; q['tx']=min(max(q['tx'],-2.66*(1-w)),2.66*(1-w)) if w<1 else 0.; q['ty']=min(max(q['ty'],-1.49*(1-w)),1.49*(1-w)) if w<1 else 0.
    e,a=math.radians(q['el']),math.radians(q['az']); f=-np.array([math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)]); r=np.array([math.cos(a),math.sin(a),0.]); u=np.cross(r,f); c=np.array([q['tx'],q['ty'],q['tz']])
    return c-f*q['dist'],r,u,f
def project(P,t):
    """world -> stage units (1920 x 1080, middle 0,0, y down), depth"""
    e,r,u,f=cam(t); D=np.asarray(P,float)-e; z=D@f; k=1920*FOC/z; return np.stack([D@r*k,-(D@u)*k],-1),z
DT,DI=(.26,.02),(-.16,.0)                    # how far thumb and index drag the cloth with them when they close (measured: handmesh.py)
def place(X,Y,t,C):
    """where the spot X,Y of the sheet lies in space. C: the holes [(x,y,half width,half height)] in the order thumb, index, middle, ring, small (handmesh rings(t))"""
    X=np.asarray(X,float); Y=np.asarray(Y,float); k=sm(5.85,7.2,t)*(1-sm(8.5,9.62,t)); wa=(t+1)*1.3; q=pinch(t); r=rub(t)
    Z=k*(.17*np.clip((abs(X)-1.7)/.97,0,1)**2*(X<0)+.07*np.clip((Y-.9)/.6,0,1)**2+.018*np.sin(X*2.6+Y*1.2+wa)-.10*np.clip((X-1.6)/1.07,0,1)**2+.03*np.clip((-Y-1.)/.5,0,1)**2*np.sin(X*1.7+wa*.8))
    col=sm(C0,7.1,t)*(1-sm(8.75,9.2,t))
    for i,(x,y,a,b) in enumerate(C):                       # the vellum is torn and pushed up in petals round every finger
        e=np.hypot((X-x)/a,(Y-y)/b); d=np.clip(e-1.03,0,9)*(a+b)/2; th=np.arctan2(Y-y,X-x); pet=.62+.38*np.cos(th*(5+i%3)+i*2.1)+.15*np.cos(th*9+i); Z=Z+col*np.where(e<1.03,.03+.03*pet,(.030+.045*pet)*np.exp(-(d/.085)**1.3)); Z=Z-col*.018*np.exp(-((d-.24)/.12)**2)*(e>1.03)
    U,V=X.copy(),Y.copy()
    if q>0 and len(C)>1:                                    # thumb and index take the cloth along; between them it stands up in a fold
        (x0,y0,a0,b0),(x1,y1,a1,b1)=C[:2]; w0=np.exp(-(np.hypot(X-x0,Y-y0)/.44)**4); w1=np.exp(-(np.hypot(X-x1,Y-y1)/.40)**4); U=U+q*(DT[0]*w0+DI[0]*w1); V=V+q*(DT[1]*w0+DI[1]*w1)+r*(.030*w1-.022*w0)
        cx,cy=(x0+a0+x1-a1)/2,(y0+y1)/2; f=X-cx-.05*(Y-cy)-.035*r*np.sin((Y-cy)*3); g=np.where(Y<cy,np.exp(-((Y-cy)/1.05)**2),np.exp(-((Y-cy)/.80)**2)); Z=Z+q*g*(.27*np.exp(-(f/.135)**2)-.045*np.exp(-((abs(f)-.36)/.15)**2))
    return U,V,Z
