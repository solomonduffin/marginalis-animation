"""The end: the row turns over the valley like the pages of a book and takes the valley with it: its first leaf holds the right edge of the sheet (scene.py, leafpage). Second 0 = PAGE of scene.py. Same camera as reader.py."""
from rrig import *
H=6.3; NL=17; STEP=112.; T1=1.12
def head(t): u=min(1.,max(0.,t/T1)); return 2090-(2090+330+STEP*NL)*(.70*u+.30*u*u*(3-2*u))
def yaw(x): return 8+74*math.tanh((x-960)/960.*1.15)
def leaves(t):
    """one row in good order, as high as the picture; every leaf turns over as it passes the middle"""
    out=[]; hd=head(t)
    for i in range(NL):
        x=hd+STEP*i
        if not -520<x<2440: continue
        k=(x-960)/960.; a=(3,4,7,9,8,10,5,11,6,12)[i%10]; out.append(dict(c=world(x,540+(26*math.sin(i*.55-t*5) if i else 0.),13.2+.5*k*k),B=basis(yaw(x),5*math.sin(i*.42-t*4) if i else 0.),k=i%3,a=a,b=a,m=0.,h=H,th=.03,bend=.07*math.cos(k*1.4)))
    return out
