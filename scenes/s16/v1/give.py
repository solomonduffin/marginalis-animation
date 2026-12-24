"""THE GIVING, the acting. Close shot, 20.125 to 25.875 s (screen clock). He is only a drawing now. Unflipped rig, so his right hand, the one with the Compass, is on the side of the eye; the head is mirrored: he looks to the right.
Everything here is a function of the pose clock (8 a second), except the Compass once it is in the air."""
import math,numpy as np,tl
from kit.motion import keys,pick,dangle,add,smooth
PLACE=(-450.,860.,960.)      # his feet are below the picture: head to knees
LAY=23.5      # the fist opens, the Compass lies on the palm
B=dict(armL=12,foreL=6,legL=2,legR=-2)
# head: angle, 0,0, mirrored
def H(a): return (a,0,0,-1,1)
LOOK =dict(B,armR=-34,foreR=-104,h_compass=96,torso=6,head=20)                      # he looks at the Compass
LOOK2=dict(LOOK,head=23,torso=7,foreR=-100,root=(0,0,4))
UPm  =dict(B,armR=-28,foreR=-104,h_compass=96,torso=0,head=4)
UP   =dict(B,armR=-24,foreR=-92,h_compass=88,torso=-8,head=-19)                       # he looks up at the eye
DRAW =dict(B,armR=-6,foreR=-128,h_compass=116,torso=-4,head=14,root=(0,-6,6))           # the breath before: it comes to his chest
HUG  =dict(B,armR=-2,foreR=-134,h_compass=122,armL=-34,foreL=-78,torso=5,head=24,root=(0,-3,5))      # he does not want to: he holds it to his heart
HUG2 =dict(HUG,torso=1,head=-6)                                                    # once more he looks at his friend in the eye
OPEN =dict(B,armR=-16,foreRo=-74,torso=-2,head=12,root=(0,-3,4))                       # the fist is a hand: it opens, close to him
GIVEo=dict(B,armR=-84,foreRo=-22,torso=9,head=-6,root=(0,10,0))
GIVE =dict(B,armR=-76,foreRo=-28,torso=6,head=-9,root=(0,5,0))                        # held out on the open hand
LET  =dict(B,armR=-82,foreRo=-30,torso=4,head=-14,root=(0,3,0))                       # the weight is gone
CALM =dict(B,armR=-74,foreRo=-24,torso=2,head=-10,root=(0,0,0))
K=[(19.625,LOOK),(20.25,LOOK),(20.375,LOOK2),(20.75,LOOK2),(20.875,UPm),(21.0,UP),(22.25,UP),(22.375,HUG),(22.75,HUG),(22.875,HUG2),(23.125,HUG2),(23.25,HUG),(23.375,HUG),(23.5,OPEN),(23.5+1e-3,OPEN),(23.625,GIVEo),(23.75,GIVE),(24.25,GIVE),(24.5,LET),(25.125,LET),(25.5,CALM),(26.75,CALM)]
def pose(p):
    ks=sorted({k for _,d in K for k in d}); f=lambda d,k:np.array((lambda v:(v if isinstance(v,tuple) else (v,0,0)))(d.get(k,0)),float)
    o={k:tuple(float(x) for x in keys(p,[(t,f(d,k)) for t,d in K],smooth)) for k in ks}; o={k:(v if any(v[1:]) else v[0]) for k,v in o.items()}; h=o['head']; o['head']=H(h[0] if isinstance(h,tuple) else h); fr=o.get('foreRo',0.); o['foreRo']=0.; o=add(o,dangle(p,.16)); o['foreRo']=(fr,0,0,-1,1); return o      # the forearm is mirrored: thumb up, the palm is a cradle
def lean(p): return 0.
def face(p):
    f=pick(p,[(0,'sad'),(20.875,'wonder'),(21.75,'sad'),(23.5,'worry'),(25.,'calm')]); sw={}
    if p<20.875: sw={'eyes':'down'}
    if 21.875<=p<22.375: sw={'eyes':'up','brows':'sad','mouth':'o' if p<22.0 else 'wobble'}      # the eye has opened again and his friend stands in it
    if 22.375<=p<22.875 or 23.25<=p<23.5: sw={'eyes':'closed'}
    if 22.875<=p<23.25: sw={'eyes':'up','brows':'sad','mouth':'wobble'}      # and there she is, still
    if 21.0<=p<21.875: sw={'eyes':'up'}
    if 23.5<=p<23.625: sw={'eyes':'down','brows':'sad','mouth':'flat'}
    if 23.625<=p<24.375: sw={'eyes':'up','brows':'up','mouth':'flat'}      # brave, and not sure
    if 24.375<=p<25.: sw={'eyes':'up','brows':'up','mouth':'o'}          # it goes
    if any(a<=p<a+.125 for a in(20.375,25.625)): sw={'eyes':'closed'}
    return f,sw
HOLLOW=(210.,540.)
def palm(M): return (M['foreRo']@np.array([*HOLLOW,1.]))[:2]
_g={}
def at_rest(P):
    """where the hollow of the hand is in the pose GIVE"""
    if 'g' not in _g: _g['g']=palm(P.solve(*PLACE,pose(23.75),False,0,1.,0,5,0))
    return _g['g']
HINGE=(.40,.045)      # the round head of the Compass in its picture
def stand(p): return pick(p,[(0,-107.),(23.625,-142.),(23.75,-170.)])      # it lies on the palm; when he holds it out it rises on its round head, towards the eye: the hand below stays free to see
def hinge_off(size,a,k):
    r=math.radians(a); dx,dy=(HINGE[0]-.42)*size[0]*k,(HINGE[1]-.45)*size[1]*k; return np.array([math.cos(r)*dx-math.sin(r)*dy,math.sin(r)*dx+math.cos(r)*dy])
FLY=[(0.,(0.,0.,-170.)),(.45,(6.,-44.,-160.)),(1.0,(70.,-178.,-84.)),(1.55,(190.,-400.,-24.)),(2.05,(290.,-720.,-4.))]      # after it has left the hand: how far, which way up (the eye follows tl.comp_path, the same way)
def compass_matrix(s,size,P,M):
    """on the palm it moves with the hand (8 poses a second); in the air it is smooth"""
    w,h=size; k=.86*PLACE[2]/3130*1.06; p=math.floor(s*8+1e-6)/8; lift=np.array([4.,-20.])
    if s<tl.LEAVE: a=stand(p); x,y=palm(M)+lift-hinge_off(size,a,k)
    else: q=at_rest(P)+lift-hinge_off(size,stand(23.75),k); dx,dy,a=(float(v) for v in tl.spline(s-tl.LEAVE,FLY)); x,y=q[0]+dx,q[1]+dy
    r=math.radians(a); c,q=math.cos(r)*k,math.sin(r)*k; px,py=w*.42,h*.45; return np.array([[c,-q,x-(c*px-q*py)],[q,c,y-(q*px+c*py)],[0,0,1.]])
