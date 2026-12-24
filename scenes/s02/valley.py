"""The good valley (s02, 06, 15, 18). One painted set in planes, back to front.
    import sys; sys.path.insert(0,'scenes/s02'); import valley
    def setup(S): S.V=valley.load(S)
    def draw(S,t): S.camera(x=valley.pan(t)); valley.draw_valley(S,t,S.V, acts={'far':fn,'mid':fn,'river':fn,'field':fn,'stage':fn,'front':fn}, skip=('near_tree',))
The set is 3800 units of camera pan wide (camera x 0..3800): field and castle at 0..700, river 800..2100, village 2300..3300, dark trunk at the end.
acts: your own drawing functions, called fn(S,t) at that depth. skip: names of planes to leave out. fx={'castle':dict(tint=..)} restyles one plane.
The crooked house is not a plane. Half built: assets/plates/s02/house_half.png, finished: house_done.png (same size, same place):
    S.sprite(P+'house_done.png',3052,318,scale=.80,anchor=(.5,1))   from an act fn 'stage'; house() in zonec.py adds its shadows, ladder and timber.
s02 moves the cliff and the July hill to the right for the Fool's close look: see SET in scene.py if a shot must match it.
Every plane is one entry in PLANES, so a scene can move, bend or drop any of them (planes=my_dict)."""
from kit import *
import numpy as np, math
P='assets/plates/s02/'; K='assets/cut/s02/'; HAZE=(.80,.88,.93)
# name: (file, x, y_top, scale, z, haze, flip)      x = left edge as seen with the camera at 0
PLANES=dict(
 sky=(P+'sky2.png',-1010,-548,.80,9000,0,0),
 far=(P+'far3.png',-985,-362,.74,5200,.05,0),
 castle=(P+'castle.png',-1010,-520,.60,2600,.03,0),
 patmos=(P+'patmos.png',330,-440,.677,2200,.03,0),
 cliff=(P+'cliff2.png',1590,-500,.46,1900,.04,0),
 july=(P+'hill_c.png',1850,-190,.66,1500,.05,0),
 clump_far=(P+'clump_c.png',1150,-95,.27,1500,.05,0),
 water=(P+'water2.png',60,88,.90,450,0,0),
 bank=(P+'bank.png',520,38,.60,900,0,0),
 bank2=(P+'bank.png',130,128,.30,640,0,0),
 clump_b=(P+'clump_b.png',1560,-265,.43,850,.02,0),
 hedge=(P+'hedge2.png',-1000,-60,.50,700,.0,0),
 clump_a=(P+'clump_a.png',235,-170,.43,640,.0,0),
 field=(P+'field2.png',-1080,130,.86,300,0,0),
 meadow=(P+'meadow2.png',250,92,.92,0,0,0),
 near_tree=(P+'near_tree.png',2130,-560,.80,-350,0,1),
 near_branch=(P+'near_branch.png',900,-800,.92,-380,0,0),
 verge=(P+'verge.png',-1240,418,.80,-90,0,0),
 near_grass=(P+'near_grass.png',760,436,.86,-200,0,0),
 near_grass2=(P+'near_grass.png',2900,436,.86,-200,0,1),
 bush_a=(K+'tree_round.png',262,92,.40,655,.0,0),
 bush_b=(K+'tree_round.png',352,128,.24,650,.0,1),
 fg_hedge=(P+'fg_hedge.png',-1330,360,.80,-350,0,0),
)
ORDER=['sky','@sky','far','castle','patmos','cliff','@far','july','clump_far','water','clump_b','bank','hedge','bank2','clump_a','bush_a','bush_b','@river','@mid','field','@field','reeds','meadow','flowers','@stage','verge','near_grass','near_grass2','near_tree','near_branch','fg_hedge','@front']
def load(S): return {k:S.tex(v[0]) for k,v in PLANES.items()}
_V=[(0,0),(2.2,1.),(8.6,1.),(9.4,.78),(10.3,.78),(11.,1.22),(13.5,1.22),(14.7,.32),(16.6,.30),(17.6,1.15),(19,1.05)]
_T=np.linspace(0,19,1901); _S=np.array([keys(float(t),_V) for t in _T]); _C=np.concatenate([[0],np.cumsum((_S[1:]+_S[:-1])/2)]); _C*=3800/_C[-1]
def pan(t): return float(np.interp(t,_T,_C))
def plane(S,V,n,planes=PLANES,**fx):
    f,x,y,s,z,h,fl=planes[n]; d=dict(shadow=0 if z>1000 or z<0 else .30,shadow_off=(0,-4),shadow_blur=16,flat=h,flatcol=HAZE)
    if n=='water': d.update(shadow=0)
    S.sprite(V[n],x,y,scale=s,anchor=(1,0) if fl else (0,0),flip=bool(fl),z=z,**{**d,**fx})
_R=np.random.RandomState(21)
FL=[f'fl_{k}' for k in('w1','r1','b1','w2','r2','m1','w3','b2','w4','r3','w5','b3','r4','w6','w7','r5','w8','b4','r6','b5')]
def _flowers():
    out=[]
    for i in range(230):
        u=_R.rand()**.8; y=250+u*290; x=430+_R.rand()*4900; edge=560-430*min(1,max(0,(x-250)/700)); 
        if y<edge*.92+100 and x<1000: continue
        c=int((x//330+_R.randint(0,3))*7)%len(FL); out.append((y,x,FL[c],.20+.34*u,_R.rand()<.5,_R.uniform(-8,8)))
    ok={'fl_r2':'fl_r1','fl_m1':'fl_w8','fl_r3':'fl_r6','fl_r4':'fl_r5'}      # these four cuts are torn chips, not flowers
    return sorted((y,x,ok.get(n,n) if x>1500 else n,*q) for y,x,n,*q in out)
FLOW=_flowers()
_TX,_TY=zip(*[(0,560),(150,450),(420,270),(760,170),(1150,130),(1700,165),(2300,120),(2900,150),(3400,110),(4200,140),(5400,120)])
def meadow_y(x):
    """height of the meadow's edge under stage position x (z=0): put feet at least 12 below it"""
    return 92+.92*float(np.interp((x-250)/.92,_TX,_TY))
_E=np.random.RandomState(4); EDGE=[(x,_E.uniform(.075,.17),_E.rand()<.5,_E.uniform(-13,13)) for x in np.concatenate([_E.uniform(1030,1085,3),_E.uniform(1610,1690,4),[1760],_E.uniform(2440,2580,4),_E.uniform(560,620,3),[1905]])]
def reeds(S,t,cx):
    for i,(x,s,f,r) in enumerate(EDGE):
        if abs(x-cx)<1080: S.sprite(K+'reeds.png',x,meadow_y(x)+34,scale=s,flip=f,rot=r+1.6*math.sin(step(t)*1.6+i),anchor=(.8,1),shadow=.2,shadow_blur=5,shadow_off=(2,3),tint=(1.05,1.08,.8))
    for x,s,f in((455,.26,0),(560,.16,1),(1965,.15,0)):
        if abs(x-cx)<1080: S.sprite(K+'rock_near.png',x,meadow_y(x)+20,scale=s,flip=bool(f),anchor=(.5,1),shadow=.3,shadow_blur=7,shadow_off=(3,4))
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
        elif n=='reeds':
            if n not in skip: reeds(S,t,cx)
        elif n not in skip and n in planes: plane(S,V,n,planes,**fx.get(n,{}))
