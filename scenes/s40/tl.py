"""s40: one clock for the glass house (r40.py, Blender) and the white rings (rings.py, scene.py). state(t) -> everything that moves. It goes on after 13 s, so that s16 can go on from the last picture.
s16 has baked t = 13.0 to 14.6 from this file (scenes/s16/bake_rings40.py): whoever changes state(t) for t >= 13 must run that again. Everything before 13 is free."""
import numpy as np
DUR=13.; LENS=45.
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
def state(t):
    th=float(TH(t)); b1=ss(.35,1.35,t)*(1-ss(1.65,2.8,t)); b2=ss(7.9,8.8,t)*(1-ss(9.05,10.05,t))          # the lens steps aside twice: to see the depth, and to see the red room behind the window
    az,el=np.radians(-34*b1+40*b2),np.radians(10*b1+12*b2); D=8.5-.5*ss(5.9,7.1,t)*(1-ss(7.9,8.9,t))-.9*ss(10.7,12.6,t)+1.7*b2-1.4*ss(11.3,13.4,t); el=el+np.radians(44*ss(11.3,13.6,t))
    return dict(t=t,th=th,tw=.30*th,cam=(D*np.sin(az)*np.cos(el),-D*np.cos(az)*np.cos(el),D*np.sin(el)),to=(0.,0.,0.),flat=.035+.965*(.8*ss(.8,1.8,t)+.2*ss(2.0,3.0,t)),glass=1.,redglass=1-ss(10.25,10.65,t),grow=ss(R0,R1,t),hopf=[ss(11.1+.15*(3-k),11.95+.15*(3-k),t) for k in range(4)],thin=ss(10.35,11.2,t),dark=ss(10.2,11.3,t),lines=ss(10.95,11.3,t),
        morph=min(1.,max(0.,(t-M0)/(M1-M0))),sky=ss(6.75,7.35,t)*(1-ss(7.95,8.55,t)),near=1+.30*ss(3.0,4.7,t)*(1-ss(5.0,6.0,t)),lit=ss(160,172,th)*(1-ss(204,226,th)),iris=ss(8.75,9.3,t)*(1-ss(10.0,10.6,t)),few=ss(10.35,10.8,t),rim=1-ss(10.3,11.2,t))
