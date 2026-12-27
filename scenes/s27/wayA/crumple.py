"""Shot 2c of s27, way A, for a scene:
    sys.path.insert(0,'scenes/s27/wayA'); import crumple
    def setup(S): crumple.setup(S)
    def draw(S,t): crumple.draw(S,t)          # t = seconds in the shot, 0..4.5
The land is made in Blender (world.py) from a solved sheet of paper (sim.py); this file only lays the frames down, puts the first picture of s02 before them and adds sparks and shreds near the lens.
Draw your own things in front afterwards: geo.project(points,t) gives their place on the stage."""
import os,sys,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *; import numpy as np, geo
DIR='out/frames3d/s27A/film2/'; N=108; PRE='assets/plates/s27/wayA_'
def setup(S):
    S.cA=[S.tex(DIR+f'{i:05d}.png') if os.path.exists(DIR+f'{i:05d}.png') else None for i in range(N+1)]; S.cA0=S.tex(PRE+'first.png') if os.path.exists(PRE+'first.png') else S.cA[0]; r=np.random.RandomState(5); n=420
    S.cAs=dict(u=r.uniform(-16,14,n),v=r.uniform(-1,13,n),z=r.uniform(-1,9,n),p=r.rand(n),w=r.uniform(1.6,4.,n),s=r.uniform(2.,7.,n)**1.0,a=r.uniform(0,6.28,n))
def land(S,t):
    if t<geo.HIT-1e-6: S.sprite(S.cA0,0,0,w=1920,screen=True); return
    i=int(min(N,max(0,round(t*24)))); f=S.cA[i] or next(S.cA[j] for j in range(i,-1,-1) if S.cA[j]); S.sprite(f,0,0,w=1920,screen=True)
def sparks(S,t):
    """fire comes with the brown land: sparks over its edge, blown to the right"""
    k=ramp(t,.7,1.6); q=S.cAs
    if k<=0: return
    life=(q['p']+t*.55*q['w']/2.5)%1; x=q['u']+hx(t)-6+life*5.; P=np.stack([x,q['v']-4,q['z']*.6-3+life*q['w']*2.2+.4*np.sin(t*5+q['a'])],1); s,d=geo.project(P,t); ok=(d>4)&(x<hx(t)+9); a=np.sin(life*np.pi)*k; sz=q['s']*24/np.maximum(d,4)
    S.points(s[ok],np.stack([sz*1.9,sz*.75],1)[ok],np.stack([1.9*a,.75*a+.15*life*a,.16*a,a],1)[ok],rot=(-35+30*np.sin(q['a']+t*3))[ok],blend='add',screen=True)
def hx(t): return float(np.interp(t,HXT,HXV))
_q=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fold.npz')); HXV=_q['V'][:,_q['P'][:,0]<geo.U0+.01,0].mean(1); HXT=np.arange(len(HXV))/24.
def draw(S,t): 
    land(S,t); sparks(S,t); k=ramp(t,.7,3.6)      # the first picture has the grade of s02; it grows darker and warmer while the brown land comes
    S.post.update(paper=.30,vig=.26+.08*k,sat=1.,contrast=1.04+.02*k,gain=(1.025+.06*k,1.-.005*k,.955-.06*k),bloom=.45)
_P,_T,_V=_q['P'].astype(float),_q['T'],_q['V']; _TR=_P[_T]
def spot(lx,ly,t):
    """A foot that stands at (lx,ly) in the first picture (s02 units, centre origin, y down, on the ground: ly 60..700): where it is at time t.
    Returns x, y on the stage, size factor against the first picture, tilt of the ground there in degrees (clockwise), and whether it faces us. For small figures or devils drawn by the engine on top of the land; call it with step(t)."""
    u,v=geo.on_ground(lx,ly); u=float(np.clip(u,geo.U0+.1,geo.U1-.1)); v=float(np.clip(v,.9,geo.LV-.05)); p=np.array([u,v]); a,b=_TR[:,1]-_TR[:,0],_TR[:,2]-_TR[:,0]; d=p-_TR[:,0]; D=a[:,0]*b[:,1]-a[:,1]*b[:,0]; m=(d[:,0]*b[:,1]-d[:,1]*b[:,0])/D; n=(a[:,0]*d[:,1]-a[:,1]*d[:,0])/D; k=int(np.argmax(np.minimum(np.minimum(m,n),1-m-n))); w=np.array([1-m[k]-n[k],m[k],n[k]])
    f=min(max(t*24,0),len(_V)-1); i=int(f); X=(_V[i]*(1-f+i)+_V[min(i+1,len(_V)-1)]*(f-i))[_T[k]]; q=w@X; N=np.cross(X[1]-X[0],X[2]-X[0]); s,z=geo.project(q,t); r=geo.cam(t)[5]; return float(s[0]),float(s[1]),geo.depth(ly)/float(z),float(np.degrees(np.arctan2(N[0],abs(N[2])+1e-6))+r)*.8,bool(N[2]>0)
