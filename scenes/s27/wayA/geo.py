"""The valley as a sheet of paper in space. 1 unit = 100 px of the picture at the focus plane. Blender axes: x right, y away, z up; the camera of the first picture stands at (0,-16,0) and looks along +y with F = 16.
Every picture point (lx,ly) of s02 (centre origin, y down) lies at depth d on its ray, so any relief looks exactly like the painting until something moves."""
import numpy as np
FOC=16.; D0,D1=12.,23.; Z0,SL=-6.2015,.5115           # the ground rises away from us like a stage: depth 12 (below the frame) to 23
CA=1/np.sqrt(1+SL*SL); SA=SL*CA; LV=(D1-D0)/CA         # length of the sheet from front to back: 12.36
HIT=.125; GO=.7; DUR=4.5                                # the blow; two poses of nothing; the wave starts
U0,U1=-15.,36.
def rest(u,v): u=np.asarray(u,float); v=np.asarray(v,float); return np.stack([u,D0-16+v*CA,Z0+v*SA],-1)
def pix(P): P=np.asarray(P,float); d=P[...,1]+16; return np.stack([P[...,0]/d*1600,-P[...,2]/d*1600],-1)
def depth(ly): return (-Z0+D0*SL)/(ly/1600+SL)         # where a foot at picture height ly stands on the ground
def on_ground(lx,ly): d=depth(ly); return lx/1600*d,(d-D0)/CA      # -> u,v
def front(t): return U0+44*(1-np.exp(-np.maximum(np.asarray(t,float)-GO,0)/1.9))
def when(u): return GO-1.9*np.log(np.clip(1-(np.asarray(u,float)-U0)/44,1e-3,1))
sm=lambda x,a=0.,b=1.: (lambda q:q*q*(3-2*q))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def kf(t,ks):
    T,V=zip(*ks); T=np.array(T,float); V=np.array(V,float); i=int(np.clip(np.searchsorted(T,t)-1,0,len(T)-2)); h=np.diff(T); d=np.diff(V)/h; m=np.zeros(len(T))
    for k in range(1,len(T)-1): m[k]=0 if d[k-1]*d[k]<=0 else 3*(h[k-1]+h[k])/((2*h[k]+h[k-1])/d[k-1]+(h[k]+2*h[k-1])/d[k])
    u=np.clip((t-T[i])/h[i],0,1); return float(V[i]*(1+2*u)*(1-u)**2+m[i]*h[i]*u*(1-u)**2+V[i+1]*u*u*(3-2*u)+m[i+1]*h[i]*u*u*(u-1))
def pose(t): return np.floor(np.asarray(t)*8+1e-6)/8     # the little figures keep 8 poses a second
# ---- camera: rides on the wave
CX=[(0,0),(.75,0),(1.15,.5),(1.6,3.8),(2.1,8.4),(2.7,12.8),(3.3,16.6),(3.9,19.),(4.5,19.6)]
CY=[(0,-16),(.75,-16),(1.45,-13.8),(2.7,-13.8),(3.4,-16.),(4.5,-20.)]
CZ=[(0,0),(.75,0),(1.4,-1.),(2.75,-1.),(3.45,1.6),(4.5,2.2)]
YAW=[(0,0),(.7,0),(1.4,-7),(2.2,-10),(3.0,2),(4.5,6)]      # degrees, + looks to the left
PIT=[(0,0),(.75,0),(1.5,2.),(2.7,3.),(3.45,-3.),(4.5,-4.8)]
ROLL=[(0,0),(.7,0),(1.3,3.5),(2.0,6),(2.6,5.),(3.2,1.5),(3.7,-1.),(4.5,-.5)]
def shake(t):
    """the blow: the whole picture jumps, three poses, dying away; then the ground trembles while the wave runs"""
    k=int(np.floor((t-HIT)*8+1e-6)); x,y,r=(0.,0.,0.) if not 0<=k<3 else ((.40,-.16,1.3),(-.24,.10,-.7),(0.,0.,0.))[k]
    a=.05*float(sm(t,GO+.05,GO+.3)*(1-sm(t,2.6,3.8))); f=int(t*24+.5); q=np.random.RandomState(f).uniform(-1,1,2); return x+a*q[0],y+a*q[1],r
def cam(t):
    s=shake(t); t=max(0.,t-(GO-.5))                       # the keys above count from a wave that starts at 0.5
    return kf(t,CX)+s[0],kf(t,CY),kf(t,CZ)+s[1],kf(t,YAW),kf(t,PIT),kf(t,ROLL)+s[2]
def project(P,t):
    """points in space -> stage pixels (1920 x 1080, centre origin, y down) and depth, for things the engine draws on top"""
    x,y,z,ya,pi,ro=cam(t); a,b,c=np.radians([ya,pi,ro]); Rz=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]); q=np.pi/2+b; Rx=np.array([[1,0,0],[0,np.cos(q),-np.sin(q)],[0,np.sin(q),np.cos(q)]]); Rr=np.array([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]])
    L=(np.asarray(P,float)-[x,y,z])@(Rz@Rx@Rr); d=np.maximum(-L[...,2],1e-3); return np.stack([L[...,0]/d*1600,-L[...,1]/d*1600],-1),-L[...,2]
