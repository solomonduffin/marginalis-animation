"""s16, after the first viewing of the whole film (29 s): THE FOOL. Every pose, face and time of him in one list (kit.acting.beats: move, arrive, hold). Screen seconds.
He is never flipped: the hand with the Compass is always on the side of what he looks at. `look` 1: his head looks to the right (mirrored), -1: to the left.
`ca` is the angle of the Compass on the SCREEN (0: legs hang straight down, -90: legs to the right); `hand` where the Compass hand is (screen, close shot only: solved by ik())."""
import math,numpy as np,tl
from kit.acting import beats
from kit.motion import add
S0=tl.S0
CORNER=(-640.,318.,330.)      # the wide shot: feet, height; he hangs on his scrap of the valley, a good quarter of the picture high
PLACE=(-440.,985.,1150.)      # last close shot: his feet are below the picture
# ------------------------------------------------------------------ the times
TOIT,WON,WINGS=1.0,2.875,5.75                    # he turns to it, sad | the rings have reached him: wonder | the ball bursts into wings, he leans back
SEEN,TEE0=8.75,9.75
MS=(9.95,10.15,10.6,10.65,11.1,11.15,11.6)       # the ray reaches him | circle | triangle | square
SW0,SW1,SW2=11.85,13.2,14.1                      # the line of light goes down him (he is bare above it) | reaches the ground | the ground is gone
GREY=14.0; LIT,CRY=15.25,15.75
HIN,HARR=17.25,18.0            # the being's arm lifts its open hand, it stands still
LOOKH,LOOKC,LOOKM=18.0,19.25,20.25
OUT,LAY,OFF=21.25,22.25,23.0
SHUT0,SHUT1=23.75,24.75        # the great hand closes
GLOW=25.0; CALM=25.5
L=dict(legL=11,shinL=-4,legR=-9,shinR=4)
SAD0 =dict(L,armL=3,foreL=6,armR=-3,foreR=-10,torso=5,head=21,crest=10)                          # everything hangs
SADR=dict(L,armL=-64,foreLo=-34,armR=6,foreR=0,torso=8,head=10,crest=8)                        # an open hand goes out to it
WOND =dict(L,armL=6,foreL=10,armR=-14,foreR=-30,torso=-7,head=-15,crest=-6)
GIVEW=dict(L,armL=-66,foreLo=-52,armR=-4,foreR=-14,torso=-6,head=-14,crest=-6)                   # his head goes up, his open hand stays out to it
SHOCK=dict(armL=78,foreLo=58,armR=-66,foreR=-48,torso=-13,head=-6,crest=-16,legL=20,legR=-18)      # he starts back
TEE  =dict(armL=88,foreLo=4,armR=-88,foreR=-6,torso=0,head=-4,crest=-4,legL=17,legR=-17)          # held in the lines, arms and legs apart
OWN  =dict(L,armL=-66,foreLo=-54,armR=22,foreR=8,torso=3,head=15,crest=8)                       # his own hand before his eyes
SEES =dict(L,armL=10,foreL=-88,armR=-10,foreR=-22,torso=-3,head=-15,crest=-6)                      # up to her; the fist lies on his heart
TOH  =dict(L,armL=9,foreL=-80,torso=2,head=13,crest=4)
TOC  =dict(L,armL=9,foreL=-80,torso=5,head=22,crest=8)
TOM  =dict(L,armL=9,foreL=-80,torso=-3,head=-15,crest=-6)
HOLD =dict(L,armL=8,foreL=-60,torso=10,head=4,crest=2,root=(0,44,0))
LAID =dict(L,armL=8,foreL=-50,torso=17,head=10,crest=4,root=(0,64,4))
FREE =dict(L,armL=8,foreL=-40,armR=44,foreRo=-146,torso=0,head=13,crest=2,root=(0,-24,0))
REST =dict(L,armL=8,foreL=-40,armR=-34,foreRo=-92,torso=-4,head=-14,crest=-4,root=(0,-24,0))
UP,DN=dict(eyes='up'),dict(eyes='down')
B=[dict(t=0,     pose=SAD0, face='sad',swap=DN,look=-1,ca=4,show=''),
   dict(t=TOIT,  pose=SADR, face='sad',look=1,ca=0,mv=5,show='openL'),
   dict(t=WON,   pose=GIVEW,face='wonder',swap=UP,look=1,ca=-6,mv=4,show='openL'),
   dict(t=WINGS, pose=WOND, face='wonder',swap=UP,look=1,ca=-12,mv=4,show=''),
   dict(t=SEEN,  pose=SHOCK,face='shock',look=1,ca=-30,mv=2,show='openL'),
   dict(t=TEE0,  pose=TEE,  face='shock',look=1,ca=-42,mv=3,show='openL'),
   dict(t=GREY,  pose=OWN,  face='sad',swap=DN,look=1,ca=6,mv=4,show='openL'),
   dict(t=CRY,   pose=SEES, face='cry',swap=UP,look=1,ca=8,hand=(-326.,150.),mv=4,show=''),
   dict(t=LOOKH, pose=TOH,  face='sad',swap=dict(eyes='left'),look=1,ca=8,hand=(-330.,156.),mv=3,show=''),
   dict(t=LOOKC, pose=TOC,  face='sad',swap=DN,look=1,ca=8,hand=(-236.,112.),mv=4,show=''),
   dict(t=LOOKM, pose=TOM,  face='sad',swap=UP,look=1,ca=8,hand=(-272.,70.),mv=3,show=''),
   dict(t=OUT,   pose=HOLD, face='sad',swap=DN,look=1,ca=-14,hand=(40.,70.),mv=5,show=''),
   dict(t=LAY,   pose=LAID, face='sad',swap=DN,look=1,ca=-50,hand=(92.,150.),mv=4,show=''),
   dict(t=OFF,   pose=FREE, face='sad',swap=DN,look=1,ca=-50,mv=5,ant=False,show=''),
   dict(t=CALM,  pose=REST, face='calm',swap=UP,look=1,ca=-50,mv=5,show='')]
def shot(t):
    """which shot: where he stands (feet, height, tilt), is he bare, how wide is his scrap of land"""
    if t>=S0: return dict(name='G',place=(*PLACE,0.),bare=True)
    n='A' if t<tl.C1 else 'E'
    return dict(name=n,place=wide(t),bare=t>=SW1,island=0. if t>SW2 else .98)
def wide(t):
    """feet, height, tilt. He hangs in the lower left corner; when the camera goes in he is brought near"""
    p=math.floor(t*8+1e-6)/8; u=1-(1-tl.cl((p-.125)/1.9))**2.6; e=1-tl.ramp(p,SEEN-.4,SEEN-.1); x0,y0,h0=CORNER; x0-=(1-u)*330; y0+=(1-u)*70+e*(6*math.sin(p*1.5)+3*math.sin(p*2.6+1)); r=(2.0*math.sin(p*1.1)+1.*math.sin(p*2.3))*e*.8-(1-u)*9
    k=tl.ramp(t,tl.GO0,tl.GO1); return x0+(MID[0]-x0)*k,y0+(MID[1]-y0)*k,h0*(MID[2]/h0)**k,r*(1-k)
MID=(-560.,398.,560.)      # his place in front of the eye: feet, height
def plate(t,near):
    """the plaster frame of this moment for t_look.py: file, (zoom, x, y)"""
    T=tl.W_(t); n=shot(t)['name']
    if n=='G': return near('hi',round(T*24)),(1.,0,0)
    if tl.C0<=t<tl.C1: return near('clo',round((t-tl.C0)*24)),(1.,0,0)
    if n=='E' and t<tl.GO1+.2: return near('q',round(T*240)),(1.,0,0)
    if T<8.7 and T>5.3: return None,(1.,0,0)
    return near('hi',round(T*24)),(1.,0,0)
# ------------------------------------------------------------------ what he holds
PALM=(196.,600.)      # the middle of his open left hand, in the pixels of foreL_open
GR,GL=(510.,320.,19.8),(196.,540.,-19.4)      # in the last shot the Compass is turned over (mir), so that its arc lies on his side, clear of the waiting hand
MR=(272.,322.,-19.4); GM=(668.,760.,19.8)      # a place on the right leg and on the left leg of the Compass (its own pixels), and how far that leg leans
def rotation(M): return math.degrees(math.atan2(M[1,0],M[0,0]))
def fist(P,M): return (M['handR']@np.array([*P.parts['handR']['pivot'],1.]))[:2]
def compass_m(at,ang,scale,grip=GR,mir=1):
    """the Compass so that the grip on its leg lies at a point of the screen; ang: its angle"""
    a=math.radians(ang); c,s=math.cos(a)*scale,math.sin(a)*scale; return np.array([[c*mir,-s,at[0]-(c*mir*grip[0]-s*grip[1])],[s*mir,c,at[1]-(s*mir*grip[0]+c*grip[1])],[0,0,1.]])
def compass(P,M,a): return compass_m(fist(P,M),a['ca'],math.hypot(*M['h_compass'][:2,0]),*((MR,-1) if a['g'] else (GR,1)))
def ik(P,pose,target):
    """the two joints of the Compass arm that bring the fist to a point of the screen"""
    q=np.array([-30.,-60.]); f=lambda q:fist(P,P.solve(*PLACE,{**pose,'armR':q[0],'foreR':q[1]},False,0,1.,0,5,0))-np.array(target)
    for _ in range(60):
        e=f(q); J=np.stack([(f(q+d)-e)/1. for d in(np.array([1.,0]),np.array([0,1.]))],1); s=np.linalg.solve(J.T@J+2.*np.eye(2),-J.T@e); q=q+np.clip(s,-12,12)
        q=np.array([min(20,max(-125,q[0])),min(10,max(-150,q[1]))])
        if np.hypot(*e)<.3: break
    return dict(armR=float(q[0]),foreR=float(q[1])),float(np.hypot(*f(q)))
READY=[False]
def ready(P):
    if READY[0]: return
    READY[0]=True
    for b in B:
        if 'hand' in b: a,e=ik(P,b['pose'],b['hand']); b['pose']={**b['pose'],**a,'foreRo':a['foreR']-10.}; b['err']=e; del b['hand']
def state(t,P,place=PLACE,rot=0.):
    """pose, face, swap, what is shown, the angle of the Compass"""
    ready(P); p=math.floor(t*8+1e-6)/8; a=beats(t,B,blink=False); pose=dict(a['pose']); lk=a_look(t); h=pose.get('head',0.); pose['head']=((h[0] if isinstance(h,tuple) else h),0,0,-lk,1)
    for n in('foreLo','foreRo'):
        if n in pose and a_look(t)==1 and not(n=='foreLo' and SEEN<=p<GREY): f=pose[n]; pose[n]=((f[0] if isinstance(f,tuple) else f),0,0,-1,1)      # thumb up
    M=P.solve(*place,pose,False,rot,1.,0,5,t); w=a['ca']-19.8-rotation(M['handR']); w=(w+90)%180-90; pose['handR']=pose.get('handR',0.)+max(-55,min(55,w))      # the fist lies round the leg, its fingers across it
    sw=dict(a['swap'])
    if any(abs(p-b)<.01 for b in BLINK): sw['eyes']='closed'
    return dict(pose=pose,face=a['face'],swap=sw,show=(a['show'],) if a['show'] else (),i=a['i'],ca=a['ca'],g=p>=S0-1e-6)
BLINK=(1.875,4.75,7.25,19.875,23.5)
def a_look(t):
    p=math.floor(t*8+1e-6)/8; v=1
    for b in B:
        if p>=b['t']+.125-1e-6 or b['t']==0: v=b['look']
    return v
def has(t): return math.floor(t*8+1e-6)/8<OFF      # he still holds it
# ------------------------------------------------------------------ the great hand and what lies in it
def arm_at(t):
    """the being's arm: which plaster frames, which one. It hangs, lifts the open hand, waits, closes"""
    return ('swg',int(round(tl.cl((t-HIN)/(HARR-HIN))*tl.NSWG))) if t<HARR else ('arm',shut(t))
def shut(t):
    """frame of the closing hand, 0..24, even in time (the frames themselves are eased)"""
    u=tl.cl((t-SHUT0)/(SHUT1-SHUT0)); return int(round(24*(.3*u+.7*(.5-math.sin(math.asin(1-2*u)/3)))))
_lay=[None]
def laid(t,P):
    """the Compass in the great palm: it lies where he let go of it; the closing hand takes it by the leg and draws it in"""
    if _lay[0] is None: a=state(OFF-.02,P); M=P.solve(*PLACE,a['pose'],False,0.,1.,0,5,0); _lay[0]=(compass(P,M,a),math.hypot(*M['h_compass'][:2,0]))
    M,s=_lay[0]; k=tl.ramp(t,SHUT0+.1,SHUT0+.74); g=(M@np.array([GM[0],GM[1],1.]))[:2]; return compass_m((g[0]*(1-k)+GRIPAT[0]*k,g[1]*(1-k)+GRIPAT[1]*k),-50.+(GRIPA+50.)*k,s,GM,-1)
GRIPAT,GRIPA=(192.,284.),-28.  # where the leg lies in the closed hand, and how the Compass then hangs
# ------------------------------------------------------------------ the Marotte in the eye
SHE=(6.,470.,680.)             # her foot from the middle of the pupil, her height
def she_face(t): return dict(eyes='left',brows='sad',mouth='flat') if t<GLOW else dict(eyes='left',brows='calm',mouth='smile')
def eye(t):
    T=tl.W_(t); M=tl.ry(tl.tilt(T)*tl.D2R)@tl.eye_rot(T); R=tl.root(T); a=np.linspace(0,2*np.pi,48,endpoint=False); P=np.stack([.52*np.cos(a),a*0-.858,.52*np.sin(a)],-1); xy,_=tl.project(P@M.T+R,T); c=xy.mean(0); return c[0],c[1],np.ptp(xy[:,0])/2,np.ptp(xy[:,1])/2
