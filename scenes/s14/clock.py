"""The wide shots of scene 14 were timed first; the shot on the tower top came later. tau(t) turns seconds of the film into seconds of the old timing.
Everything keyed in scene.py and paper.py by 'old' times goes through it; the moon, the draining of colour and the 8-pose clock use the real t."""
import numpy as np
CUT0,CUT1=8.625,14.5                                       # the shot on the tower top
_A=np.array([(0,1.0),(2.8,5.2),(4.6,6.6),(6.4,8.35),(6.8,8.8),(8.4,11.25),(8.625,11.55)],float)          # drawn back by 2.6 s; the giant wakes at 6.5 s and not before
_B=np.array([(14.5,13.22),(14.75,13.42),(15.45,14.15),(15.7,14.35),(16.2,14.85),(16.5,15.1),(18.5,17.2),(21.,19.5)],float)
def _slopes(K):
    x,y=K.T; h=np.diff(x); d=np.diff(y)/h; m=np.empty(len(x)); m[0],m[-1]=d[0],d[-1]; m[1:-1]=2/(1/d[:-1]+1/d[1:]); return m      # monotone cubic: no jump of speed at the keys
_SA,_SB=_slopes(_A),_slopes(_B)
PUSH=.693; ZP=12.                                          # the push doubles the tower; the paper stands 12 units away from the lens
def push_in(t):
    """the slow push towards his tower, from 2.3 s to the cut, one even speed: 0..1"""
    if t>=CUT1-1e-6: return 0.
    x=max(0.,t-2.3); return min(1.,(x*x/2.4 if x<1.2 else x-.6)/(CUT0-2.3-.6))
def near(t):
    """how much larger the paper is, how far the lens has gone forward (world units), and its way sideways and down in paper units"""
    c=push_in(t); z=float(np.exp(PUSH*c)); return z,ZP*(1-1/z),-164.-(-164.+50.*c)/z,159.-(159.-250.*c)/z
def tau(t):
    K,m=(_A,_SA) if t<CUT1-1e-6 else (_B,_SB); x,y=K.T; i=int(np.clip(np.searchsorted(x,t)-1,0,len(x)-2)); h=x[i+1]-x[i]; u=(t-x[i])/h
    if u<0 or u>1: return float(y[i if u<0 else i+1]+(t-x[i if u<0 else i+1])*m[i if u<0 else i+1])
    return float((2*u**3-3*u*u+1)*y[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*y[i+1]+(u**3-u*u)*h*m[i+1])
# ---- THE FILM'S CLOCK (24 December, 05:40, the director): the scene is 18 s long. Everything in this scene is still timed in the seconds of the 21 s version;
# old() turns seconds of the film into those: 2.0 s are gone between 2.4 and 4.6, 1.0 s between 15.0 and 17.6. Everything else runs at its own speed.
# VERSION 2 (24 December, 13:00): the scene is 25.5 s long. This clock only drives the two wide views: 0 to 5.5 and 22.5 to 25.5. Between them palm.py has its own times, in seconds of the film.
_F=np.array([(0,0.,1.),(2.4,2.5,1.2),(4.35,6.55,1.3),(5.5,7.35,.5),(22.5,17.8,.9),(25.1,20.6,1.),(25.5,21.,1.)],float); FILM=[0.]
def old(s): return round(_old(s),7)                        # rounded: the cuts must fall on the same frame everywhere
def _old(s):
    x,y,m=_F.T; i=int(np.clip(np.searchsorted(x,s,side='right')-1,0,len(x)-2)); h=x[i+1]-x[i]; u=(s-x[i])/h
    if u<0 or u>1: return float(y[i if u<0 else i+1]+s-x[i if u<0 else i+1])
    return float((2*u**3-3*u*u+1)*y[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*y[i+1]+(u**3-u*u)*h*m[i+1])
def step(t,fps=8):
    """8 poses a second of the FILM, also where the old clock runs faster"""
    import math
    f=lambda v:math.floor(v*fps+1e-6)/fps
    return old(f(FILM[0])) if abs(t-old(FILM[0]))<1e-6 else f(t)
