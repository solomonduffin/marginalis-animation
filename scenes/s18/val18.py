"""the valley of scene 02 as one picture for the middle of the page: castle left, river, crooked house right. Uses s02's own planes, set and people, so its improvements arrive here too."""
import sys,importlib.util,math,copy
sys.path.insert(0,'scenes/s02')
from kit import *
from kit.puppet import mat
import numpy as np
import valley,zonec
def _load(name,path): sp=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
s02=_load('s02_scene','scenes/s02/scene.py'); s02.back=lambda t:0.          # no cloud over the flock here: the sheep are cream again
CX=2560.
class NS:
    """a private shelf for s02's puppets, in front of the real stage"""
    def __init__(s,S): object.__setattr__(s,'_S',S)
    def __getattr__(s,k): return getattr(object.__getattribute__(s,'_S'),k)
def setup(S):
    N=NS(S); s02.setup(N); N.poet=Puppet(S,'assets/cut/cast/poet_rig'); return N          # the man in blue of scene 08, who was turned to gold there
def planes():
    P=dict(valley.PLANES); g=lambda n,**k:P.__setitem__(n,tuple(k.get(a,v) for a,v in zip(('f','x','y','s','z','h','fl'),P[n])))
    g('castle',x=P['castle'][1]+1010.,y=P['castle'][2]-10); return P
PL=planes(); SKIP=('near_tree','near_branch','near_grass2','fg_hedge','cliff','patmos'); FX,FY,FH=-164.,372.,408.        # the poet's place in the picture
def pong(t,a=8.,n=2.): u=t%(2*n); return a+(u if u<n else 2*n-u)                                       # there and back, so that s02's people loop in 4 s
def at(N,fn,t,X,sx,z=0.): c=list(N._S.cam); N._S.camera(x=(X-sx)/(1600./(1600+z)) if z else X-sx); fn(N,t); N._S.cam=c
def poet(N,t,cx,k=1.,u=0.):
    """he comes straight from scene 08, a gold statue bent over his flower. k: 0 gold, 1 flesh again. u 0..1: the sniff. Then he looks up, pleased."""
    S=N; p=step(t); x,y,H=cx+FX,FY,FH; live=k>=.4; zonec.ground(S,x,y+1,150,18); w=math.sin(TAU*p/4) if live else 0.
    po=dict(torso=4+5*u+.6*w,head=9+10*u+1.6*w,armL=8+4*u,foreR=13-13*u+1.2*w); kw=dict(t=t if live else 0.,pose=po,seed=4,hide=('book',),jitter=1. if live else 0.)
    M=S.poet.draw(x,y,H,shadow=.42,shadow_blur=10,shadow_off=(5,8),**kw)
    if k<1:                                                             # the gold comes off him from the hat down, in scales
        yl=y-H-30+(H+60)*k; n=60; X=np.linspace(-260,260,n); e=np.array([9*math.sin(i*.55+p*3)+7*math.sin(i*1.7+p*5)+rnds(-5,5,'gl',i//2,int(p*8)) for i in range(n)]); sq=S.tex(np.full((4,4,4),255,np.uint8),'s18sq')
        with S.group(keep=True) as m: S.mesh(sq,np.stack([np.stack([x+X,yl+e*(k>0)],1),np.stack([x+X,np.full(n,y+60.)],1)]))
        S.poet.draw(x,y,H,gild=1.,contrast=1.25,bright=1.22,glint=.5,mask=m['tex'],shadow=0,rim=.4,**kw)
        if k>0:
            r=np.random.RandomState(int(p*8)); q=r.rand(34,4); S.points(np.stack([x-105+210*q[:,0],yl+110*q[:,1]**2-14],1),np.stack([5+9*q[:,2],3+6*q[:,3]],1),np.array([(1.5,1.08,.36,.95),(1.1,.78,.25,.9)])[(q[:,2]>.5).astype(int)],rot=q[:,3]*360)
    F=M['foreR']@mat(66,96,14,1,1)@mat(0,0,-4,.56,.56,372,640); S.sprite_m('assets/cut/s08/flower.png',F,shadow=.4,shadow_off=(4,6),rim=.25)
    return M
TAU=2*math.pi
def cream(S,t):
    """s02's flock, without the shadow that falls on it there"""
    r=s02.ramp; s02.ramp=lambda *a,**k:0.
    try: s02.flock(S,t)
    finally: s02.ramp=r
def acts(N,poet_k=1.,poet_u=0.,cx=None,people=True):
    cx=CX if cx is None else cx
    def river(S,t): 
        if people: at(S,s02.river_acts,pong(t,6.),1239,-606,430)
    def stage(S,t):
        zonec.house(S,t)
        for i in range(15):                                              # the grass has grown up along the foot of the wall: the house stands in the meadow, not on it
            u=i/14.; S.sprite(f'assets/plates/s02/tuft{i%3}.png',cx+150+366*u+rnds(-8,8,'tf',i),178+134*u**1.05+rnds(4,14,'tg',i),scale=rnds(.42,.60,'ts',i),anchor=(.5,.86),flip=bool(i%2),rot=6+rnds(-5,5,'tr',i),tint=(1.10,1.02,.86))
        if not people: return
        q=pong(t); c=list(N._S.cam)
        at(S,cream,q-4.,900,-470); at(S,s02.painter,pong(t,5.),1262,-800); N._S.cam=c; poet(S,t,cx,poet_k,poet_u); at(S,zonec.builders,q,2908,632); N._S.cam=c
    return dict(river=river,stage=stage)
def draw(N,t,ac=None,cx=CX):
    S=N; N._S.camera(x=cx); valley.draw_valley(S,t,S.V,acts=ac if ac is not None else acts(N,cx=cx),skip=SKIP,planes=PL)
