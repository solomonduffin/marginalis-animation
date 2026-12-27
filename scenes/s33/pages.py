"""The end: the leaves of the Reader turn over the valley like the pages of a book, one after the other, and the page goes with them. Second 0 = PAGE of scene.py. Same camera as reader.py."""
from rrig import *
H=6.3; NL=23; STEP=112.; T1=1.36
def leaves(t):
    """one row in good order, as high as the picture; every leaf turns over as it passes the middle"""
    out=[]; u=min(1.,max(0.,t/T1)); hd=2330-(2330+330+STEP*NL)*(.62*u+.38*u*u*(3-2*u))
    for i in range(NL):
        x=hd+STEP*i
        if not -520<x<2440: continue
        k=(x-960)/960.; a=(3,4,7,9,8,10,5,11,6,12)[i%10]; yaw=8+74*math.tanh(k*1.15); out.append(dict(c=world(x,540+26*math.sin(i*.55-t*5),13.2+.5*k*k),B=basis(yaw,5*math.sin(i*.42-t*4)),k=i%3,a=a,b=a,m=0.,h=H,th=.03,bend=.07*math.cos(k*1.4)))
    return out
