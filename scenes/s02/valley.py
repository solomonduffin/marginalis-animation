"""The good valley (s02, 06, 15, 18). One painted set in planes, back to front.
    import sys; sys.path.insert(0,'scenes/s02'); import valley
    def setup(S): S.V=valley.load(S)
    def draw(S,t): S.camera(x=valley.pan(t)); valley.draw_valley(S,t,S.V, acts={'far':fn,'mid':fn,'river':fn,'field':fn,'stage':fn,'front':fn}, skip=('fg_tree',))
The set is 3800 units of camera pan wide (camera x 0..3800): field and castle at 0..700, river 800..2100, village 2300..3300, dark trunk at the end.
acts: your own drawing functions, called fn(S,t) at that depth. skip: names of planes to leave out. fx={'castle':dict(tint=..)} restyles one plane.
Every plane is one entry in PLANES, so a scene can move, bend or drop any of them (planes=my_dict)."""
from kit import *
import numpy as np
P='assets/plates/s02/'; K='assets/cut/s02/'; HAZE=(.80,.88,.93)
# name: (file, x, y_top, scale, z, haze, flip)      x = left edge as seen with the camera at 0
PLANES=dict(
 sky=(P+'sky2.png',-1010,-548,.80,9000,0,0),
 far=(P+'far2.png',-985,-362,.74,5200,.05,0),
 castle=(P+'castle.png',-1010,-520,.60,2600,.03,0),
 patmos=(P+'patmos.png',330,-440,.677,2200,.03,0),
 cliff=(P+'cliff.png',1560,-540,.46,1900,.04,0),
 july=(P+'july.png',1850,-190,.66,1500,.05,0),
 clump_far=(P+'clump.png',1180,-150,.30,1500,.05,0),
 water=(P+'water2.png',60,88,.90,450,0,0),
 bank=(P+'bank.png',560,40,.62,900,0,0),
 clump_b=(P+'clump.png',1530,-190,.42,800,.02,1),
 hedge=(P+'hedge2.png',-1000,-60,.50,700,.0,0),
 clump_a=(P+'clump.png',250,-150,.46,620,.0,0),
 field=(P+'field2.png',-1080,132,.76,300,0,0),
 meadow=(P+'meadow2.png',250,92,.92,0,0,0),
 fg_tree=(P+'fg_tree.png',1560,-600,.80,-350,0,1),
 fg_hedge=(P+'fg_hedge.png',-1330,360,.80,-350,0,0),
)
ORDER=['sky','@sky','far','castle','patmos','cliff','@far','july','clump_far','water','bank','clump_b','@river','hedge','clump_a','@mid','field','@field','meadow','flowers','@stage','fg_tree','fg_hedge','@front']
def load(S): return {k:S.tex(v[0]) for k,v in PLANES.items()}
_V=[(0,0),(2.2,1.),(13.4,1.),(14.7,.30),(16.6,.30),(17.7,1.45),(19,1.2)]
_T=np.linspace(0,19,1901); _S=np.array([keys(float(t),_V) for t in _T]); _C=np.concatenate([[0],np.cumsum((_S[1:]+_S[:-1])/2)]); _C*=3800/_C[-1]
def pan(t): return float(np.interp(t,_T,_C))
def plane(S,V,n,planes=PLANES,**fx):
    f,x,y,s,z,h,fl=planes[n]; d=dict(shadow=0 if z>1000 or z<0 else .30,shadow_off=(0,-4),shadow_blur=16,flat=h,flatcol=HAZE)
    if n=='water': d.update(shadow=0)
    if fl: x=x+V[n].size[0]*s if hasattr(V[n],'size') else x
    S.sprite(V[n],x,y,scale=s,anchor=(1,0) if fl else (0,0),flip=bool(fl),z=z,**{**d,**fx})
_R=np.random.RandomState(21)
FL=[f'fl_{k}' for k in('w1','r1','b1','w2','r2','m1','w3','b2','w4','r3','w5','b3','r4','w6','w7','r5','w8','b4','r6','b5')]
def _flowers():
    out=[]
    for i in range(230):
        u=_R.rand()**.8; y=250+u*290; x=430+_R.rand()*4900; edge=560-430*min(1,max(0,(x-250)/700)); 
        if y<edge*.92+100 and x<1000: continue
        c=int((x//330+_R.randint(0,3))*7)%len(FL); out.append((y,x,FL[c],.20+.34*u,_R.rand()<.5,_R.uniform(-8,8)))
    return sorted(out)
FLOW=_flowers()
def flowers(S,t,cx):
    for y,x,n,s,f,r in FLOW:
        if abs(x-cx)<1080: S.sprite(P+n+'.png',x,y,scale=s,flip=f,rot=r,anchor=(.5,1))
def draw_valley(S,t,V,acts={},skip=(),planes=PLANES,fx={}):
    cx=S.cam[0]
    for n in ORDER:
        if n[0]=='@':
            if acts.get(n[1:]): acts[n[1:]](S,t)
        elif n=='flowers':
            if n not in skip: flowers(S,t,cx)
        elif n not in skip and n in planes: plane(S,V,n,planes,**fx.get(n,{}))
