"""The valley as a sheet of paper in space. 1 unit = 100 px of the picture at the focus plane. Blender axes: x right, y away, z up; the camera of the first picture stands at (0,-16,0) and looks along +y with F = 16.
Every picture point (lx,ly) of s02 (centre origin, y down) lies at depth d on its ray, so any relief looks exactly like the painting until something moves."""
import numpy as np
FOC=16.; D0,D1=12.,23.; Z0,SL=-6.2015,.5115           # the ground rises away from us like a stage: depth 12 (below the frame) to 23
CA=1/np.sqrt(1+SL*SL); SA=SL*CA; LV=(D1-D0)/CA         # length of the sheet from front to back: 12.36
HIT=.25; GO=.5; DUR=4.5                                # the blow; two poses of nothing; the wave starts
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
