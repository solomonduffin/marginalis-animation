"""s16, version 2: THE FOOL. Every pose, face and time of him in one list (kit.acting.beats: move, arrive, hold). Screen seconds.
He is never flipped: the hand with the Compass is always on the side of what he looks at. `look` 1: his head looks to the right (mirrored), -1: to the left.
`ca` is the angle of the Compass on the SCREEN (0: legs hang straight down, -90: legs to the right); `hand` where the Compass hand is (screen, close shot only: solved by ik())."""
import math,numpy as np,tl
from kit.acting import beats
from kit.motion import add
S0=tl.S0
PLACE=(-455.,985.,1150.)      # close shot: his feet are below the picture
# ------------------------------------------------------------------ the times
WON,SEEN,GREY,LIT,CRY=4.75,14.875,19.125,20.75,21.375
HIN,HARR=23.0,24.0            # the great hand comes in, stands still
LOOKH,LOOKC,LOOKM=24.0,25.5,26.625
OUT,LAY,OFF=27.75,28.75,29.5
SHUT0,SHUT1=30.625,31.5        # the great hand closes
GLOW=31.625; CALM=32.125
L=dict(legL=3,legR=-3)
SAD0 =dict(L,armL=3,foreL=6,armR=-3,foreR=-10,torso=5,head=21,crest=10)                          # everything hangs
WOND =dict(L,armL=16,foreL=10,armR=-14,foreR=-30,torso=-7,head=-15,crest=-6)                      # the head goes up, the chest opens
WOND2=dict(L,armL=62,foreLo=62,armR=-14,foreR=-30,torso=-9,head=-18,crest=-8)                     # an open hand goes out to it
SHOCK=dict(armL=78,foreLo=58,armR=-66,foreR=-48,torso=-13,head=-6,crest=-16,legL=16,legR=-14)      # he starts back
TEE  =dict(armL=88,foreLo=4,armR=-88,foreR=-6,torso=0,head=-4,crest=-4,legL=15,legR=-15)          # held in the lines, arms and legs apart
OWN  =dict(L,armL=12,foreLo=122,armR=-6,foreR=-14,torso=-4,head=-21,crest=8)                     # his own hand before his eyes
SEES =dict(L,armL=10,foreL=-88,armR=-10,foreR=-22,torso=-3,head=-15,crest=-6,root=(0,-30,0))                      # up to her; the fist lies on his heart
TOH  =dict(L,armL=9,foreL=-80,torso=2,head=13,crest=4,root=(0,-44,0))
TOC  =dict(L,armL=9,foreL=-80,torso=5,head=22,crest=8)
TOM  =dict(L,armL=9,foreL=-80,torso=-3,head=-15,crest=-6)
HOLD =dict(L,armL=8,foreL=-60,torso=8,head=6,crest=2,root=(0,84,0))
LAID =dict(L,armL=8,foreL=-50,torso=13,head=15,crest=4,root=(0,112,6))
FREE =dict(L,armL=8,foreL=-40,armR=-8,foreRo=-108,torso=0,head=14,crest=2,root=(0,-44,0))
REST =dict(L,armL=8,foreL=-40,armR=-8,foreRo=-106,torso=-3,head=-13,crest=-4,root=(0,-44,0))
B=[dict(t=0,     pose=SAD0, face='sad',swap=dict(eyes='down'),look=1,ca=4,show=''),
   dict(t=WON,   pose=WOND, face='wonder',swap=dict(eyes='up'),look=1,ca=-12,mv=4,show=''),
   dict(t=8.0,   pose=WOND2,face='wonder',swap=dict(eyes='up'),look=1,ca=-12,mv=4,show='openL'),
   dict(t=11.5,  pose=WOND, face='wonder',swap=dict(eyes='up'),look=1,ca=-12,mv=4,show=''),
   dict(t=SEEN,  pose=SHOCK,face='shock',look=1,ca=-30,mv=2,show='openL'),
   dict(t=17.125,pose=TEE,  face='shock',look=1,ca=-42,mv=3,show='openL'),
   dict(t=GREY,  pose=OWN,  face='sad',swap=dict(eyes='down'),look=-1,ca=6,mv=3,show='openL'),
   dict(t=CRY,   pose=SEES, face='cry',swap=dict(eyes='up'),look=1,ca=26,hand=(-348.,196.),mv=4,show=''),
   dict(t=LOOKH, pose=TOH,  face='sad',swap=dict(eyes='left'),look=1,ca=30,hand=(-374.,200.),mv=3,show=''),
   dict(t=LOOKC, pose=TOC,  face='sad',swap=dict(eyes='down'),look=1,ca=6,hand=(-262.,44.),mv=4,show=''),
   dict(t=LOOKM, pose=TOM,  face='sad',swap=dict(eyes='up'),look=1,ca=6,hand=(-272.,70.),mv=3,show=''),
   dict(t=OUT,   pose=HOLD, face='sad',swap=dict(eyes='down'),look=1,ca=-62,hand=(-62.,80.),mv=4,show=''),
   dict(t=LAY,   pose=LAID, face='sad',swap=dict(eyes='down'),look=1,ca=-86,hand=(-10.,196.),mv=3,show=''),
   dict(t=OFF,   pose=FREE, face='sad',swap=dict(eyes='down'),look=1,ca=-86,mv=5,ant=False,show=''),
   dict(t=CALM,  pose=REST, face='calm',swap=dict(eyes='up'),look=1,ca=-86,mv=4,show='')]
READY=[False]
def rotation(M): return math.degrees(math.atan2(M[1,0],M[0,0]))
def fist(P,M): return (M['foreR']@np.array([*P.parts['handR']['at'],1.]))[:2]
def ik(P,pose,target):
    """the two joints of the Compass arm that bring the fist to a point of the screen"""
    q=np.array([-30.,-60.]); f=lambda q:fist(P,P.solve(*PLACE,{**pose,'armR':q[0],'foreR':q[1]},False,0,1.,0,5,0))-np.array(target)
    for _ in range(60):
        e=f(q); J=np.stack([(f(q+d)-e)/1. for d in(np.array([1.,0]),np.array([0,1.]))],1); s=np.linalg.solve(J.T@J+2.*np.eye(2),-J.T@e); q=q+np.clip(s,-12,12)
        q=np.array([min(20,max(-125,q[0])),min(10,max(-150,q[1]))])
        if np.hypot(*e)<.3: break
    return dict(armR=float(q[0]),foreR=float(q[1])),float(np.hypot(*f(q)))
def ready(P):
    if READY[0]: return
    READY[0]=True
    for b in B:
        if 'hand' in b: a,e=ik(P,b['pose'],b['hand']); b['pose']={**b['pose'],**a,'foreRo':a['foreR']-46.}; b['err']=e; del b['hand']
def state(t,P,place=PLACE,rot=0.):
    """pose, face, swap, what is shown"""
    ready(P); p=math.floor(t*8+1e-6)/8; a=beats(t,B,blink=False); pose=dict(a['pose']); lk=a_look(t); h=pose.get('head',0.); pose['head']=((h[0] if isinstance(h,tuple) else h),0,0,-lk,1)
    if 'foreRo' in pose: f=pose['foreRo']; pose['foreRo']=((f[0] if isinstance(f,tuple) else f),0,0,-1,1)      # thumb up
    M=P.solve(*place,pose,False,rot,1.,0,5,t); now=rotation(M['h_compass']); pose['h_compass']=pose.get('h_compass',0.)+a['ca']-now
    sw=dict(a['swap'])
    if any(abs(p-b)<.01 for b in BLINK): sw['eyes']='closed'
    return dict(pose=pose,face=a['face'],swap=sw,show=(a['show'],) if a['show'] else (),i=a['i'])
BLINK=(3.0,7.25,10.25,13.25,24.75,29.0,31.0)
def a_look(t):
    p=math.floor(t*8+1e-6)/8; v=1
    for b in B:
        if p>=b['t']+.125-1e-6 or b['t']==0: v=b['look']
    return v
def has(t): return math.floor(t*8+1e-6)/8<OFF      # he still holds it
