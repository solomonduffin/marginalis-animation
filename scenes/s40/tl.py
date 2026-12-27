"""s40: one clock for the glass house (r40.py, Blender) and the white rings (rings.py, scene.py). state(t) -> everything that moves. It goes on after 13 s, so that s16 can go on from the last picture."""
import numpy as np
DUR=13.; LENS=45.
R0,R1=10.4,11.7       # the beams grow into whole circles
B1=11.7               # last second of the Blender frames; from here only the drawn rings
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
TH=spl([(0,74),(1.5,79),(2.8,88),(4.3,111),(5.3,130),(6.2,146),(7.0,160),(7.7,174),(8.5,190),(9.2,206),(10.4,247),(11.5,277),(13,300)])
def state(t):
    th=float(TH(t)); k=1-ss(0,3.4,t); az,el=np.radians(-19*k),np.radians(9*k); D=7.6-1.3*ss(0,3.2,t)*0; til=np.radians(44*ss(11.3,13.6,t)); D=7.6-1.4*ss(11.3,13.4,t); el=el+til
    return dict(th=th,tw=.30*th,cam=(D*np.sin(az)*np.cos(el),-D*np.cos(az)*np.cos(el),D*np.sin(el)),to=(0.,0.,0.),glass=1-ss(10.2,11.1,t),grow=ss(R0,R1,t),hopf=[ss(11.4+.17*(3-k),12.25+.17*(3-k),t) for k in range(4)],thin=ss(10.4,11.5,t),dark=ss(10.45,11.7,t),white=ss(10.95,11.75,t),lines=ss(10.8,11.35,t))
