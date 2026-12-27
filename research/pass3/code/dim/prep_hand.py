"""an open right hand as one smooth body (capsules melted together), fingers up; sections at any height"""
import numpy as np; from skimage import measure
def cap(P,a,b,ra,rb): a,b=np.array(a,float),np.array(b,float); d=b-a; t=np.clip(((P-a)@d)/(d@d),0,1); return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
FN=[[(-.42,.02,1.00),(-.60,-.05,1.46),(-.68,-.13,1.76),(-.73,-.24,1.98),.135],[(-.15,.0,1.08),(-.22,-.10,1.64),(-.245,-.20,1.98),(-.25,-.32,2.24),.142],[(.12,.0,1.06),(.24,-.07,1.58),(.29,-.15,1.90),(.32,-.26,2.14),.137],[(.36,.03,.96),(.58,-.02,1.32),(.68,-.09,1.56),(.75,-.18,1.76),.118]]
TH=[(-.30,-.05,.30),(-.74,-.20,.70),(-1.02,-.30,1.10),(-1.16,-.36,1.44),.165]
def sdf(P):
    d=None
    # palm: flattened block of capsules
    for a,b,r1,r2 in(((-.30,.02,.32),(-.40,.02,1.02),.20,.165),((-.08,.03,.25),(-.14,.01,1.08),.21,.165),((.12,.03,.25),(.12,.01,1.05),.21,.16),((.26,.03,.30),(.34,.03,.96),.19,.145)): c=cap(P,a,b,r1,r2); d=c if d is None else smin(d,c,.10)
    d=smin(d,cap(P,(0,.05,.25),(.0,.10,-1.6),.27,.33),.22)
    hol=np.linalg.norm((P-np.array([-.02,-.33,.62]))/np.array([1,.8,1.2]),axis=-1)-.17; d=np.maximum(d,-hol+0) if False else d+.05*np.exp(-(np.linalg.norm((P-np.array([-.02,-.2,.66]))/np.array([1,1,1.3]),axis=-1)/.2)**2)
    for f in FN+[TH]:
        r=f[4]; c=cap(P,f[0],f[1],r*1.06,r*.98); c=smin(c,cap(P,f[1],f[2],r*.98,r*.9),.03); c=smin(c,cap(P,f[2],f[3],r*.9,r*.74),.03); d=smin(d,c,.07 if f is not TH else .13)
    return d
TILT=np.radians(16)
R=np.array([[1,0,0],[0,np.cos(TILT),-np.sin(TILT)],[0,np.sin(TILT),np.cos(TILT)]])
def world(P): return P@R.T
def section(z,xs,ys): X,Y=np.meshgrid(xs,ys); return sdf(np.stack([X,Y,np.full(X.shape,z)],-1)@R)
if __name__=='__main__':
    h=.018; g=[np.arange(*a,h) for a in((-1.5,1.05),(-.8,.75),(-1.5,2.55))]; P=np.stack(np.meshgrid(*g,indexing='ij'),-1).astype(np.float32); D=sdf(P); V,F,_,_=measure.marching_cubes(D,0.,spacing=(h,)*3); V+=[a[0] for a in g]; np.savez('out/check/dim/hand.npz',V=world(V),F=F); print(V.shape)
