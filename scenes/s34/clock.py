"""s34: every time and every place, for Blender, the bake and the engine. Units: page 5.333 x 3, middle 0,0, x right, y up on the page, z out of the page. 360 px a unit when the page fills the picture."""
import math
import numpy as np
DUR=14.0; FPS=24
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
POSE=dict(curl=[(2,12,10),(-3,8,8),(4,13,12),(10,20,16)],fan=2.35,thumb=(33,-3,-6),tup=.18,tlen=1.25)
# height of the page in the hand's own measure (z of its rest pose): 2.36 above all finger tips; about 1.30 at the hold
TIPS=dict(middle=2.356,ring=2.154,index=2.092,small=1.645,thumb=1.543)
LV=[(2.0,2.44),(2.35,2.33),(3.3,2.20),(3.8,2.03),(4.4,1.78),(4.8,1.66),(5.35,1.615),(5.85,1.52),(6.7,1.42),(8.7,1.37),(11.0,1.37),(11.8,1.47),(12.25,1.66),(12.7,2.06),(12.95,2.30),(13.1,2.44)]
def level(t): return ks(t,LV)
def curl(t):
    """more or less bend than the rest pose, degrees, for the 5 fingers x 2 (root, middle joint): it feels the cloth, one finger after the other"""
    on=sm(7.2,8.4,t)*(1-sm(10.6,11.6,t)); o=[]
    for i,(ph,a,b) in enumerate(((.0,9,15),(.55,8,14),(1.1,10,15),(1.6,12,16),(-.6,5,9))):
        w=.5-.5*math.cos((t-7.5-ph*.55)*2*math.pi/2.35); o.append((on*(a*w-2),on*(b*w-3)))
    return o
def thumb(t):
    """degrees by which the thumb rights itself in the room"""
    return 7*sm(6.7,8.4,t)*(1-sm(10.8,11.8,t))+2.5*math.sin((t-8.2)*2.3)*sm(8.2,9.,t)*(1-sm(10.4,11.,t))
def sway(t): on=sm(7.,9.,t)*(1-sm(10.8,12.,t)); return on*2.2*math.sin((t-7.4)*1.5),on*1.5*math.sin((t-7.)*1.1)     # degrees: lean sideways, forward
# --- the third dimension -------------------------------------------------
def clip(t):
    """what stands above this height is not seen: 0 = the page is all there is. It rises, and slices pile up into fingers"""
    if t<9.6: return 0. if t<7.0 else 1.6*sm(7.0,8.75,t)
    return 1.6*(1-sm(10.75,12.0,t))
# --- the camera: tilt 0 = straight from above ---------------------------------
FOC=44/36.                                    # focal length / width of the film
FULL=5.3334*FOC
T0,T1=6.9,12.5                                  # between them the picture is three-dimensional
CAM=dict(
 el=[(6.9,90),(8.75,29),(10.6,32),(12.5,90)],            # height of the camera above the page in degrees
 az=[(6.9,0),(8.9,-7),(10.6,6),(12.5,0)],                # goes round to the right
 dist=[(4.5,FULL),(5.75,FULL*.485),(6.9,FULL*.47),(8.7,FULL*1.20),(10.6,FULL*.99),(12.6,FULL*.635),(14,FULL*.60)],
 tx=[(4.5,0),(5.75,-1.31),(6.9,-1.29),(8.75,-.03),(10.6,-.42),(12.6,-.99),(14,-1.06)],
 ty=[(4.5,0),(5.75,-.02),(6.9,0),(8.75,.0),(10.6,0),(12.6,-.20),(14,-.21)],
 tz=[(6.9,0),(8.75,-.13),(9.7,0),(10.6,.17),(12.5,0)])
def cam(t):
    """eye, right, up, forward"""
    q={k:ks(t,v) for k,v in CAM.items()}; e,a=math.radians(q['el']),math.radians(q['az']); f=-np.array([math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)]); r=np.array([math.cos(a),math.sin(a),0.]); u=np.cross(r,f); c=np.array([q['tx'],q['ty'],q['tz']])
    return c-f*q['dist'],r,u,f
def project(P,t):
    """world -> stage units (1920 x 1080, middle 0,0, y down), depth"""
    e,r,u,f=cam(t); D=np.asarray(P,float)-e; z=D@f; k=1920*FOC/z; return np.stack([D@r*k,-(D@u)*k],-1),z
def curlpage(X,Y,t):
    """the sheet is not quite flat, once one sees it from the side"""
    k=sm(7.,8.6,t)*(1-sm(10.8,12.2,t)); wa=t*1.3
    return k*(.17*np.clip((abs(X)-1.7)/.97,0,1)**2*(X<0)+.07*np.clip((Y-.9)/.6,0,1)**2+.018*np.sin(X*2.6+Y*1.2+wa)-.10*np.clip((X-1.6)/1.07,0,1)**2+.03*np.clip((-Y-1.)/.5,0,1)**2*np.sin(X*1.7+wa*.8))
