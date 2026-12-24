"""The wide shots of scene 14 were timed first; the shot on the tower top came later. tau(t) turns seconds of the film into seconds of the old timing.
Everything keyed in scene.py and paper.py by 'old' times goes through it; the moon, the draining of colour and the 8-pose clock use the real t."""
import numpy as np
CUT0,CUT1=8.625,14.5                                       # the shot on the tower top
_A=np.array([(0,1.0),(3.6,5.2),(4.6,6.5),(5.5,8.0),(5.8,8.35),(6.2,8.85),(8.05,11.35),(8.625,12.1)],float)
_B=np.array([(14.5,13.22),(14.75,13.42),(15.45,14.15),(15.7,14.35),(16.2,14.85),(16.5,15.1),(18.5,17.2),(21.,19.5)],float)
def _slopes(K):
    x,y=K.T; h=np.diff(x); d=np.diff(y)/h; m=np.empty(len(x)); m[0],m[-1]=d[0],d[-1]; m[1:-1]=2/(1/d[:-1]+1/d[1:]); return m      # monotone cubic: no jump of speed at the keys
_SA,_SB=_slopes(_A),_slopes(_B)
def creep(t):
    """the slow push towards his tower (seconds of the film): it starts while the view still draws back and never stops before the cut. 0..1"""
    if t>=CUT1-1e-6: return 0.
    x=max(0.,t-2.7); return min(1.,(x*x/2 if x<1. else x-.5)/4.3)
def tau(t):
    K,m=(_A,_SA) if t<CUT1-1e-6 else (_B,_SB); x,y=K.T; i=int(np.clip(np.searchsorted(x,t)-1,0,len(x)-2)); h=x[i+1]-x[i]; u=(t-x[i])/h
    if u<0 or u>1: return float(y[i if u<0 else i+1]+(t-x[i if u<0 else i+1])*m[i if u<0 else i+1])
    return float((2*u**3-3*u*u+1)*y[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*y[i+1]+(u**3-u*u)*h*m[i+1])
