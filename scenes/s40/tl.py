"""s40: one clock for the glass house (r40.py, Blender) and the white rings (rings.py, scene.py). state(t) -> everything that moves. It goes on after 13 s, so that s16 can go on from the last picture.
TWO TIMES. The clock below still runs from 0 to 13; the FILM is 11.25 s long: up to F0 both are the same, then the clock springs over the CUT of 1.75 s (the second turn of the window, thrown out on 29 December). clock(film second) -> t. Nothing jumps in the picture: turned by 72 degrees the cell is the same cell, so the window goes on turning as state(t)['tha'] and the rings, which must arrive at 300 degrees at 13, are counted as 'th' = tha + 72.
s16 has baked t = 13.0 to 14.6 from this file (scenes/s16/bake_rings40.py): whoever changes state(t) for t >= 13 must run that again. Everything before 13 is free."""
import numpy as np
DUR=13.; LENS=45.        # DUR: the end of the CLOCK (s16 counts from it)
CUT=1.75; F0=7.875; FILM=DUR-CUT
def clock(f): return f if f<=F0+1e-6 else f+CUT
R0,R1=10.3,11.35      # the beams grow into whole circles
B1=11.45              # last second of the Blender frames; from here only the drawn rings
def ss(a,b,x): u=min(1.,max(0.,(x-a)/(b-a))); return u*u*(3-2*u)
def spl(K):
    """smooth curve through keys that never overshoots (monotone cubic)"""
    T=np.array([k[0] for k in K],float); V=np.array([k[1] for k in K],float); h=np.diff(T); d=np.diff(V)/h; m=np.zeros(len(T)); m[0],m[-1]=d[0],d[-1]
    for i in range(1,len(T)-1):
        if d[i-1]*d[i]>0: a,b=2*h[i]+h[i-1],h[i]+2*h[i-1]; m[i]=(a+b)/(a/d[i-1]+b/d[i])
    def f(t):
        if t<=T[0]: return V[0]+m[0]*(t-T[0])
        if t>=T[-1]: return V[-1]+m[-1]*(t-T[-1])
        i=int(np.searchsorted(T,t,side='right'))-1; u=(t-T[i])/h[i]; return V[i]*(1+2*u)*(1-u)**2+V[i+1]*u*u*(3-2*u)+h[i]*(m[i]*u*(1-u)**2+m[i+1]*u*u*(u-1))
    return f
TH=spl([(0,76),(1.4,80),(2.3,90),(3.0,103),(3.6,118),(4.2,138),(4.9,150),(5.7,159),(6.3,165),(6.9,174),(7.6,184),(8.1,192),(8.6,205),(9.1,220),(9.6,238),(10.2,254),(11.5,277),(13,300)])
M0,M1=5.80,7.50      # the window comes through the last door of the red room into the room: the walls close behind it
G0,G1,GD=10.10,10.92,.38      # (clock) the forty rings grow one after another: the first begins at G0, the last at G1, the first ones with more room between them; each takes GD
_z=np.load('assets/plates/s40/rings_table.npz'); _sh,_po=_z['RSH'],_z['RPOS']; MAIN=np.where(_po<.02)[0]
# by fives: first those that are seen as whole round circles in the middle, last those so wide that they leave the picture; every five go round like a clock hand (made once from turning(10.6))
ORDER=np.array([618,597,609,641,653,72,77,92,99,84,415,421,384,364,378,552,550,526,510,530,897,919,941,935,913,438,434,414,409,429,697,699,693,684,689,65,59,74,86,80])
def grows(t):
    """how far every one of the 1200 is on its way from a beam to a whole circle: the forty one after another; the others are not seen then and are done when the drawn rings begin"""
    if t>=R1: return 1.
    g=np.full(1200,ss(R0,R1,t)); s0=G0+(np.arange(40)/39)**.6*(G1-G0); u=np.clip((t-s0)/GD,0,1); g[ORDER]=u*u*(3-2*u); return g
T1=12.5
def turning(t):
    """(th, tw) of the clock: the same as ever up to F0 and from T1 on (the white weave, the last picture, s16); between, one even turn from the one into the other"""
    if t<=F0 or t>=T1: th=float(TH(t)); return th,.30*th
    a=F0+CUT; h=T1-a; u=(t-a)/h; d0=(float(TH(F0))-float(TH(F0-.001)))/.001; d1=(float(TH(T1))-float(TH(T1-.001)))/.001
    H=lambda p,q,m,n: p*(1+2*u)*(1-u)**2+q*u*u*(3-2*u)+h*(m*u*(1-u)**2+n*u*u*(u-1))
    x=float(TH(F0)); y=float(TH(T1)); return H(x+72,y,d0,d1),H(.3*x,.3*y,.3*d0,.3*d1)
def state(t):
    th,tw=turning(t); late=t>F0+1e-6; tha=th-72 if late else th; b1=ss(.35,1.35,t)*(1-ss(1.65,2.8,t))          # the lens steps aside once, to see the depth
    az,el=np.radians(-34*b1),np.radians(10*b1); D=8.5-.5*ss(5.9,7.1,t)*(1-ss(9.9,11.3,t))-.9*ss(10.7,12.6,t)-1.4*ss(11.3,13.4,t); el=el+np.radians(44*ss(11.3,13.6,t))
    return dict(t=t,th=th,tw=tw,tha=tha,cam=(D*np.sin(az)*np.cos(el),-D*np.cos(az)*np.cos(el),D*np.sin(el)),to=(0.,0.,0.),flat=.035+.965*(.8*ss(.8,1.8,t)+.2*ss(2.0,3.0,t)),glass=1.,redglass=1.,grow=grows(t),hopf=[ss(11.1+.15*(3-k),11.95+.15*(3-k),t) for k in range(4)],thin=ss(10.35,11.2,t),dark=1. if late else 0.,lines=ss(10.95,11.3,t),
        morph=min(1.,max(0.,(t-M0)/(M1-M0))),sky=ss(6.75,7.35,t),near=1+.30*ss(3.0,4.7,t)*(1-ss(5.0,6.0,t)),lit=ss(160,172,tha)*(1-ss(204,226,tha)),iris=0.,few=ss(10.35,10.8,t),rim=1-ss(10.3,11.2,t),bars=1-ss(10.0,10.42,t))
