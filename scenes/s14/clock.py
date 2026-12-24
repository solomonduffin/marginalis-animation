"""The wide shots of scene 14 were timed first; the shot on the tower top came later. tau(t) turns seconds of the film into seconds of the old timing.
Everything keyed in scene.py and paper.py by 'old' times goes through it; the moon, the draining of colour and the 8-pose clock use the real t."""
import numpy as np
CUT0,CUT1=8.625,14.5                                       # the shot on the tower top
_A=np.array([(0,1.0),(2.8,5.2),(4.6,6.6),(6.4,8.35),(6.8,8.8),(8.4,11.25),(8.625,11.55)],float)          # drawn back by 2.6 s; the giant wakes at 6.5 s and not before
_B=np.array([(14.5,13.22),(14.75,13.42),(15.45,14.15),(15.7,14.35),(16.2,14.85),(16.5,15.6),(17.4,17.3),(18.5,18.1),(21.,19.5)],float)
def _slopes(K):
    x,y=K.T; h=np.diff(x); d=np.diff(y)/h; m=np.empty(len(x)); m[0],m[-1]=d[0],d[-1]; m[1:-1]=2/(1/d[:-1]+1/d[1:]); return m      # monotone cubic: no jump of speed at the keys
_SA,_SB=_slopes(_A),_slopes(_B)
PUSH=0.                                                  # version 3: a slow push that enlarges EVERYTHING alike (a tower that grows alone was read as being built)
A0=(0.,-330.)                                              # round this point the paper world shrinks into its place while we fly backwards: it was there before us
def push_in(t):
    """0..1 in seconds of the old clock: from 2.5 to the end of the first wide view"""
    if t>=CUT1-1e-6: return 0.
    x=max(0.,min(1.,(t-2.5)/3.9)); return x*x*(3-2*x)
def lens(t):
    """the push: zoom, and the point of the picture that comes to the middle: between his tower and the head of the giant"""
    c=push_in(t); return float(np.exp(PUSH*c)),110.*c,40.*c
def back(s,T=2.4,a=.12,b=.45):
    """the way back out of the sun, 0..1 in seconds of the FILM: soon at its speed, one even speed, a long slowing down"""
    u=min(1.,max(0.,s/T)); v=1/(1-a/2-b/2); return v*u*u/2/a if u<a else v*(u-a/2) if u<1-b else 1-v*(1-u)**2/2/b
def fly(t):
    """how much larger the paper world still is while we fly back (1: in its place)"""
    if t>=CUT1-1e-6: return 1.
    return float(np.exp(2.15*(1-back(FILM[0]))**1.35))
def near(t):
    """zoom and centre of the paper layer"""
    z,cx,cy=lens(t); f=fly(t); return z*f,A0[0]-(A0[0]-cx)/f,A0[1]-(A0[1]-cy)/f
def tau(t):
    K,m=(_A,_SA) if t<CUT1-1e-6 else (_B,_SB); x,y=K.T; i=int(np.clip(np.searchsorted(x,t)-1,0,len(x)-2)); h=x[i+1]-x[i]; u=(t-x[i])/h
    if u<0 or u>1: return float(y[i if u<0 else i+1]+(t-x[i if u<0 else i+1])*m[i if u<0 else i+1])
    return float((2*u**3-3*u*u+1)*y[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*y[i+1]+(u**3-u*u)*h*m[i+1])
# ---- THE FILM'S CLOCK (24 December, 05:40, the director): the scene is 18 s long. Everything in this scene is still timed in the seconds of the 21 s version;
# old() turns seconds of the film into those: 2.0 s are gone between 2.4 and 4.6, 1.0 s between 15.0 and 17.6. Everything else runs at its own speed.
# VERSION 4 (24 December, 14:40): 26 s, the longest the brief allows. This clock only drives the two wide views, 0 to W0 and W1 to DUR. Between them palm.py has its own times, in seconds of the film.
W0,W1,DUR=3.,19.25,22.                                   # end of the first wide view, beginning of the last, end
LUR=2.                                                     # he has fallen out of the sun with a piece of his tower: now it lands, wedged between two houses
_F=np.array([(0,0.,1.),(2.,2.3,1.3),(2.5,3.1,1.6),(W0,3.9,1.6),(W1,17.6,1.1),(DUR,21.,1.)],float); FILM=[0.]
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
