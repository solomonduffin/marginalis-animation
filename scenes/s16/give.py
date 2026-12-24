"""THE GIVING, the acting. Close shot, 20.125 to 25.875 s (screen clock). He is only a drawing now. Unflipped rig, so his right hand, the one with the Compass, is on the side of the eye; the head is mirrored: he looks to the right.
Everything here is a function of the pose clock (8 a second), except the Compass once it is in the air."""
import math,numpy as np,tl
from kit.motion import keys,pick,dangle,add,smooth
PLACE=(-450.,860.,960.)      # his feet are below the picture: head to knees
LAY=22.375      # the fist opens, the Compass lies on the palm
B=dict(armL=12,foreL=6,legL=2,legR=-2)
# head: angle, 0,0, mirrored
def H(a): return (a,0,0,-1,1)
LOOK =dict(B,armR=-34,foreR=-104,h_compass=96,torso=6,head=20)                      # he looks at the Compass
LOOK2=dict(LOOK,head=23,torso=7,foreR=-100,root=(0,0,4))
UPm  =dict(B,armR=-28,foreR=-104,h_compass=96,torso=0,head=4)
UP   =dict(B,armR=-24,foreR=-92,h_compass=88,torso=-8,head=-19)                       # he looks up at the eye
DRAW =dict(B,armR=-6,foreR=-128,h_compass=116,torso=-4,head=14,root=(0,-6,6))           # the breath before: it comes to his chest
HUG  =dict(B,armR=-2,foreR=-134,h_compass=122,armL=-34,foreL=-78,torso=5,head=24,root=(0,-3,5))      # he does not want to: he holds it to his heart
OPEN =dict(B,armR=-16,foreRo=-74,torso=-2,head=12,root=(0,-3,4))                       # the fist is a hand: it opens, close to him
GIVEo=dict(B,armR=-84,foreRo=-22,torso=9,head=-6,root=(0,10,0))
GIVE =dict(B,armR=-76,foreRo=-28,torso=6,head=-9,root=(0,5,0))                        # held out on the open hand
LET  =dict(B,armR=-82,foreRo=-30,torso=4,head=-14,root=(0,3,0))                       # the weight is gone
CALM =dict(B,armR=-74,foreRo=-24,torso=2,head=-10,root=(0,0,0))
K=[(19.625,LOOK),(20.25,LOOK),(20.375,LOOK2),(20.75,LOOK2),(20.875,UPm),(21.0,UP),(21.625,UP),(21.75,HUG),(22.25,HUG),(22.375,OPEN),(22.625,OPEN),(22.75,GIVEo),(22.875,GIVE),(23.5,GIVE),(23.75,LET),(24.375,LET),(24.75,CALM),(26.,CALM)]
def pose(p):
    ks=sorted({k for _,d in K for k in d}); f=lambda d,k:np.array((lambda v:(v if isinstance(v,tuple) else (v,0,0)))(d.get(k,0)),float)
    o={k:tuple(float(x) for x in keys(p,[(t,f(d,k)) for t,d in K],smooth)) for k in ks}; o={k:(v if any(v[1:]) else v[0]) for k,v in o.items()}; h=o['head']; o['head']=H(h[0] if isinstance(h,tuple) else h); fr=o.get('foreRo',0.); o['foreRo']=0.; o=add(o,dangle(p,.16)); o['foreRo']=(fr,0,0,-1,1); return o      # the forearm is mirrored: thumb up, the palm is a cradle
def lean(p): return 0.
def face(p):
    f=pick(p,[(0,'sad'),(20.875,'wonder'),(21.75,'sad'),(22.375,'worry'),(24.25,'calm')]); sw={}
    if p<20.875: sw={'eyes':'down'}
    if 21.75<=p<22.375: sw={'eyes':'closed'}
    if 21.0<=p<21.75: sw={'eyes':'up'}
    if 22.375<=p<22.75: sw={'eyes':'down','brows':'sad','mouth':'flat'}
    if 22.75<=p<23.625: sw={'eyes':'up','brows':'up','mouth':'flat'}      # brave, and not sure
    if 23.625<=p<24.25: sw={'eyes':'up','brows':'up','mouth':'o'}          # it goes
    if any(a<=p<a+.125 for a in(20.375,24.875)): sw={'eyes':'closed'}
    return f,sw
HOLLOW=(210.,540.)
def palm(M): return (M['foreRo']@np.array([*HOLLOW,1.]))[:2]
_g={}
def at_rest(P):
    """where the hollow of the hand is in the pose GIVE"""
    if 'g' not in _g: _g['g']=palm(P.solve(*PLACE,pose(23.),False,0,1.,0,5,0))
    return _g['g']
def compass_matrix(s,size,P,M):
    """on the palm it moves with the hand (8 poses a second); in the air it is smooth"""
    w,h=size; x,y,a=tl.comp_path(max(s,tl.LEAVE)); q=at_rest(P)
    if s<tl.LEAVE: x,y=palm(M)+np.array([-19.,-50.])
    else: k=max(0.,1-(s-tl.LEAVE)/.45); x+=(q[0]-19-tl.PALM[0])*k; y+=(q[1]-50-tl.PALM[1])*k
    k=.86*PLACE[2]/3130*1.06; r=math.radians(a); c,q=math.cos(r)*k,math.sin(r)*k; px,py=w*.42,h*.45; return np.array([[c,-q,x-(c*px-q*py)],[q,c,y-(q*px+c*py)],[0,0,1.]])
