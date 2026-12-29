"""s16, after the first viewing of the whole film (29 s): THE FOOL. Every pose, face and time of him in one list (kit.acting.beats: move, arrive, hold). Screen seconds.
He is never flipped: the hand with the Compass is always on the side of what he looks at. `look` 1: his head looks to the right (mirrored), -1: to the left.
`ca` is the angle of the Compass on the SCREEN (0: legs hang straight down, -90: legs to the right); `hand` where the Compass hand is (screen, close shot only: solved by ik())."""
import math,numpy as np,tl
from kit.acting import beats
from kit.motion import add
S0=tl.S0
CORNER=(-672.,272.,425.)      # the wide shot: feet, height; he hangs on his scrap of the valley, two fifths of the picture high, near us
ISL=(.70,.455)                # where his feet are on the scrap of land: on the open hill, clear of the castle
PLACE=(-440.,985.,1150.)      # last close shot: his feet are below the picture
# ------------------------------------------------------------------ the times
TOIT,WON,WINGS=1.75,3.0,6.375                    # he turns to it, sad | the rings have reached him: wonder | the ball bursts into wings, he leans back
SEEN,TEE0=9.25,10.25
MS=(10.55,10.75,11.2,11.25,11.7,11.75,12.2)      # the ray reaches him | circle | triangle | square
SW0,SW1,SW2=12.4,13.7,14.5                       # the line of light goes down him (he is bare above it) | reaches the ground | the ground is gone
GREY,TURN=15.0,15.875; LIT,CRY=16.5,17.0         # (close, S0) he brings his own bare hand before his eyes | turns it over | she lights up | cry
HIN,HARR=18.5,19.25            # the being's arm lifts its open hand, it stands still
LOOKH,LOOKC,LOOKM=19.25,20.25,21.125
OUT,LAY,OFF,AWAY=22.0,22.875,23.625,24.125       # holds it out | lays it in | opens his fingers: the hand lies open over it, held | takes the empty hand away
SHUT0,SHUT1=24.5,25.375        # the great hand closes
GLOW=25.5; SPARK,THERE=25.75,26.5; CALM=26.625       # she glows and smiles | a spark of her light goes to his empty hand | calm: he looks at it in his palm
BREAST=27.5; IN0,IN1=27.875,28.125                       # he lays the hand on his breast | the spark goes in: the seam of the jacket lights up from behind (last order)
L=dict(legL=11,shinL=-4,legR=-9,shinR=4)
SAD0 =dict(L,armL=3,foreL=6,armR=-3,foreR=-10,torso=5,head=21,crest=10)                          # everything hangs
SADR=dict(L,armL=-64,foreLo=-34,armR=6,foreR=0,torso=8,head=10,crest=8)                        # an open hand goes out to it
WOND =dict(L,armL=6,foreL=10,armR=-14,foreR=-30,torso=-7,head=-15,crest=-6)
GIVEW=dict(L,armL=-66,foreLo=-52,armR=-4,foreR=-14,torso=-6,head=-14,crest=-6)                   # his head goes up, his open hand stays out to it
SHOCK=dict(armL=78,foreLo=58,armR=-66,foreR=-48,torso=-13,head=-6,crest=-16,legL=7,legR=-19)      # he starts back
TEE  =dict(armL=88,foreLo=4,armR=-88,foreR=-6,torso=0,head=-4,crest=-4,legL=7,legR=-19)          # held in the lines, arms and legs apart
OWN  =dict(L,armL=34,foreLo=112,armR=2,foreR=-6,torso=-3,head=8,crest=6)                       # version 3: his own hand, open, out to the left where it stands alone before the dark; his last colour lies in it
OWN2 =dict(L,armL=30,foreLo=104,armR=2,foreR=-6,torso=-2,head=12,crest=8)                      # it runs out: the hand is empty
SEES =dict(L,armL=10,foreL=-60,torso=-4,head=-16,crest=-6)                                         # up to her
TOH  =dict(L,armL=9,foreL=-70,torso=3,head=17,crest=5)
TOC  =dict(L,armL=9,foreL=-70,torso=-2,head=2,crest=2)
TOM  =dict(L,armL=9,foreL=-70,torso=-6,head=-18,crest=-6)
HOLD =dict(L,armL=8,foreL=-60,torso=10,head=4,crest=2,root=(0,80,0))
LAID =dict(L,armL=8,foreL=-50,torso=17,head=10,crest=4,root=(0,112,4))
OPEN =dict(L,armL=8,foreL=-50,torso=16,head=11,crest=4,root=(0,108,4))                               # his fingers are open, the hand still over it
FREE =dict(L,armL=8,foreL=-40,armR=-20,foreRo=-62,torso=1,head=12,crest=2,root=(0,-24,0))
REST =dict(L,armL=8,foreL=-40,armR=-26,foreRo=-70,torso=-4,head=-15,crest=-4,root=(0,-24,0))
GOT  =dict(L,armL=8,foreL=-40,armR=-22,foreRo=-72,torso=3,head=14,crest=4,root=(0,-24,0))            # he looks at what he has got
HEART=dict(L,armL=8,foreL=-40,armR=-20,foreRo=60,torso=-1,head=13,crest=2,root=(0,-24,0))             # the hand on his breast (palm: where, in the pixels of his torso)
UP,DN=dict(eyes='up'),dict(eyes='down'); GO=dict(eyes='soft',brows='let',mouth='flat'); GD={**GO,'eyes':'down'}      # near_face.py: his face has let go | the same, eyes down
SHADE=dict(armL=40,foreLo=22,armR=-30,foreR=-34,torso=-7,head=-8,crest=-14,earL=-10,earR=10,legL=7,legR=-15)      # version 3: how his shadow stands on the vellum (render_fool.py, P2: the same in wood)
B=[dict(t=0,     pose=SHADE,face='wonder',swap=dict(eyes='right'),look=1,ca=-18,show='openL'),
   dict(t=GREY,  pose=OWN,  face='sad',swap=DN,look=-1,ca=6,mv=4,ant=False,show='openL'),
   dict(t=TURN,  pose=OWN2, face='sad',swap=DN,look=-1,ca=6,mv=2,show='openL'),
   dict(t=CRY,   pose=SEES, face='cry',swap=UP,look=1,ca=4,hand=(-262.,196.),mv=4,show=''),
   dict(t=LOOKH, pose=TOH,  face='sad',swap=DN,look=1,ca=4,hand=(-300.,200.),mv=3,show=''),
   dict(t=LOOKC, pose=TOM,  face='sad',swap=GO,look=1,ca=4,hand=(-262.,150.),mv=4,show=''),      # (not seen before the close view is over: NB)
   dict(t=OUT,   pose=HOLD, face='sad',swap=GD,look=1,ca=80,gy=800.,hand=(20.,70.),mv=5,show=''),
   dict(t=LAY,   pose=LAID, face='sad',swap=GD,look=1,ca=102,fl=.48,gy=800.,hand=(66.,206.),mv=4,show=''),
   dict(t=OFF,   pose=OPEN, face='sad',swap=GD,look=1,ca=102,fl=.48,gy=800.,hand=(54.,168.),mv=2,ant=False,show=''),
   dict(t=AWAY,  pose=FREE, face='sad',swap=GD,look=1,ca=102,fl=.48,gy=800.,mv=4,ant=False,show=''),
   dict(t=CALM,  pose=GOT,  face='calm',swap=dict(eyes='down',mouth='smile',brows='up'),look=1,ca=102,fl=.48,gy=800.,mv=3,show=''),
   dict(t=BREAST,pose=HEART,face='calm',swap=dict(eyes='down',mouth='smile',brows='up'),look=1,ca=102,fl=.48,gy=800.,palm=(372.,400.),mv=4,ant=False,show='')]
# THE CLOSE VIEW (scene.near), in scene seconds: at the Compass | up at her | his face lets go: brows down, eyes soft
NB=[dict(t=0.,    pose={**TOC,'head':8},face='sad',swap=dict(eyes='down'),look=1,ca=8,hand=(-262.,122.),show=''),
    dict(t=18.5,  pose={**TOM,'head':-13,'torso':-3},face='sad',swap=dict(eyes='up'),look=1,ca=8,hand=(-262.,122.),mv=3,show=''),
    dict(t=19.25, pose={**TOM,'head':-7,'torso':-2},face='sad',swap=GO,look=1,ca=8,hand=(-262.,126.),mv=3,ant=False,show='')]
for _b in B+NB: _b.setdefault('fl',1.); _b.setdefault('gy',540.)      # fl: how flat the Compass lies, gy: how far down its leg he holds it
def shot(t):
    """which shot: where he stands (feet, height, tilt), is he bare, how wide is his scrap of land"""
    if t>=S0: return dict(name='G',place=(*PLACE,0.),bare=True)
    n='A' if t<tl.C1 else 'E'
    return dict(name=n,place=wide(t),bare=t>=SW1,island=0. if t>SW2 else .98)
def out_(p): return 1-(1-tl.cl((p-.125)/1.55))**2.3
def behind(t): return out_(math.floor(t*8+1e-6)/8)<.34      # he is still behind the ball
def wide(t):
    """feet, height, tilt. His scrap of the valley comes off the folded ball, from behind it, and drifts to us, into the lower left corner; when the camera goes in he is brought near"""
    p=math.floor(t*8+1e-6)/8; u=out_(p); e=1-tl.ramp(p,SEEN-.4,SEEN-.1); x0,y0,h0=CORNER; x0=x0*u-40*(1-u); y0=y0*u+62*(1-u)-46*math.sin(math.pi*u); h0=h0*(105/h0)**(1-u); y0+=e*u*(6*math.sin(p*1.5)+3*math.sin(p*2.6+1)); r=(2.0*math.sin(p*1.1)+1.*math.sin(p*2.3))*e*.8-14*math.sin(math.pi*u)
    k=tl.ramp(t,tl.GO0,tl.GO1); return x0+(MID[0]-x0)*k,y0+(MID[1]-y0)*k,h0*(MID[2]/h0)**k,r*(1-k)
MID=(-560.,398.,560.)      # his place in front of the eye: feet, height
def plate(t,near):
    """the plaster frame of this moment for t_look.py: file, (zoom, x, y)"""
    T=tl.W_(t); n=shot(t)['name']
    if n=='G': return near('hi',round(T*24)),(1.,0,0)
    if t>=tl.SCR0: return near('scr',round(t*24)) or near('q',round(T*240)),(1.,0,0)
    if T<8.7 and T>5.3: return None,(1.,0,0)
    return near('hi',round(T*24)),(1.,0,0)
# ------------------------------------------------------------------ what he holds
PALM=(196.,600.)      # the middle of his open left hand, in the pixels of foreL_open
GR=(510.,320.,19.8)      # wide shots: the right leg; close shot: GL, the left leg, so that the whole tool and its arc stand clear of his face and body
def GL(y): return 383.-380.*(y-56.)/1112.,y
GM=(203.,583.)      # places on the right leg and on the left leg of the Compass (its own pixels), and how far that leg leans
JT=(383.,56.); KP=.44           # its joint, and how large the single parts of assets/cut/fool/compass are in it
def rotation(M): return math.degrees(math.atan2(M[1,0],M[0,0]))
def fist(P,M): return (M['handR']@np.array([*P.parts['handR']['pivot'],1.]))[:2]
def compass_m(at,ang,scale,grip=GR,mir=1,fl=1.):
    """the Compass so that the grip on its leg lies at a point of the screen; ang: its angle; fl: 1 upright before us, less: it lies flat on a palm, seen from the side"""
    a=math.radians(ang); c,s=math.cos(a)*scale,math.sin(a)*scale; return np.array([[c*mir,-s,at[0]-(c*mir*grip[0]-s*grip[1])],[fl*s*mir,fl*c,at[1]-fl*(s*mir*grip[0]+c*grip[1])],[0,0,1.]])
def compass(P,M,a): return compass_m(fist(P,M),a['ca'],math.hypot(*M['h_compass'][:2,0]),GL(a['gy']) if a['g'] else GR,1,a['fl'])
def legs(M,sh):
    """the Compass in its single parts, sh: 0 open as always .. 1 folded together: (part, matrix)"""
    o=[]
    for n,p,r in(('legB',(78.,-52.),34.*sh),('legA',(871.,52.),-3.*sh),('joint',(144.,129.),0.)): o.append((n,M@compass_m(JT,r,KP,p)))
    return o
def ik(P,pose,target):
    """the two joints of the Compass arm that bring the fist to a point of the screen"""
    q=np.array([-30.,-60.]); f=lambda q:fist(P,P.solve(*PLACE,{**pose,'armR':q[0],'foreR':q[1]},False,0,1.,0,5,0))-np.array(target)
    for _ in range(60):
        e=f(q); J=np.stack([(f(q+d)-e)/1. for d in(np.array([1.,0]),np.array([0,1.]))],1); s=np.linalg.solve(J.T@J+2.*np.eye(2),-J.T@e); q=q+np.clip(s,-12,12)
        q=np.array([min(20,max(-125,q[0])),min(10,max(-150,q[1]))])
        if np.hypot(*e)<.3: break
    return dict(armR=float(q[0]),foreR=float(q[1])),float(np.hypot(*f(q)))
def ikp(P,pose,at):
    """the same for his open hand: the palm to a place on his own torso"""
    q=np.array([-20.,70.])
    def f(q): M=P.solve(*PLACE,{**pose,'armR':q[0],'foreRo':(q[1],0,0,-1,1)},False,0,1.,0,5,0); return ((M['foreRo']@np.array([205.,560.,1.]))-(M['torso']@np.array([*at,1.])))[:2]
    for _ in range(80):
        e=f(q); J=np.stack([(f(q+d)-e)/1. for d in(np.array([1.,0]),np.array([0,1.]))],1); q=q+np.clip(np.linalg.solve(J.T@J+2.*np.eye(2),-J.T@e),-12,12); q[0]=min(40,max(-90,q[0]))
        if np.hypot(*e)<.3: break
    return dict(armR=float(q[0]),foreRo=float(q[1])),float(np.hypot(*f(q)))
READY=[False]
def ready(P):
    if READY[0]: return
    READY[0]=True
    for b in B+NB:
        if 'palm' in b: a,e=ikp(P,b['pose'],b.pop('palm')); a['foreRo']-=360.; b['pose']={**b['pose'],**a}; b['err']=e      # minus a full turn: the hand goes UP and over to the breast, never down past his lap
        if 'hand' in b: a,e=ik(P,b['pose'],b['hand']); b['pose']={**b['pose'],**a,'foreRo':a['foreR']-10.}; b['err']=e; del b['hand']
def state(t,P,place=PLACE,rot=0.,L=None):
    """pose, face, swap, what is shown, the angle of the Compass"""
    ready(P); p=math.floor(t*8+1e-6)/8; L=L or B; a=beats(t,L,blink=False); pose=dict(a['pose']); lk=a_look(t,L); h=pose.get('head',0.); pose['head']=((h[0] if isinstance(h,tuple) else h),0,0,-lk,1)
    for n in('foreLo','foreRo'):
        if n in pose and lk==1 and not(n=='foreLo' and (SEEN<=p<GREY or p>=TURN+.125)): f=pose[n]; pose[n]=((f[0] if isinstance(f,tuple) else f),0,0,-1,1)      # thumb up
    M=P.solve(*place,pose,False,rot,1.,0,5,t); w=a['ca']+(19.4 if p>=S0-1e-6 else -19.8)-rotation(M['handR']); w=(w+90)%180-90; pose['handR']=pose.get('handR',0.)+max(-55,min(55,w))      # the fist lies round the leg, its fingers across it
    sw=dict(a['swap'])
    if any(abs(p-b)<.01 for b in BLINK): sw['eyes']='closed'
    return dict(pose=pose,face=a['face'],swap=sw,show=(a['show'],) if a['show'] else (),i=a['i'],ca=a['ca'],fl=a['fl'],gy=a['gy'],g=p>=S0-1e-6)
BLINK=()
def a_look(t,L=None):
    p=math.floor(t*8+1e-6)/8; v=1
    for b in L or B:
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
    """the Compass in the great palm: it lies flat where he let go of it; the fingers fold it shut where it lies; then the closing hand takes up the single rod. -> matrix, how far shut"""
    if _lay[0] is None: a=state(OFF-.02,P); M=P.solve(*PLACE,a['pose'],False,0.,1.,0,5,0); _lay[0]=(compass(P,M,a),math.hypot(*M['h_compass'][:2,0]),a['ca'],a['fl'])
    M,s,ca,fl=_lay[0]; k=tl.ramp(t,SHUT0+.30,SHUT0+.86); fold=tl.ramp(t,SHUT0+.02,SHUT0+.36); g=(M@np.array([GM[0],GM[1],1.]))[:2]; return compass_m(((g[0]+75.*fold)*(1-k)+GRIPAT[0]*k,g[1]*(1-k)+GRIPAT[1]*k),ca+(GRIPA-ca)*k,s,GM,1,fl+(1-fl)*k),fold
GRIPAT,GRIPA=(182.,226.),-25.  # where the leg lies in the closed hand, and how the Compass then hangs
# ------------------------------------------------------------------ the Marotte in the eye
SHE=(6.,470.,680.)             # her foot from the middle of the pupil, her height
def she_face(t): return dict(eyes='left',brows='sad',mouth='flat') if t<GLOW else dict(eyes='left',brows='calm',mouth='smile')
def eye(t):
    T=tl.W_(t); M=tl.ry(tl.tilt(T)*tl.D2R)@tl.eye_rot(T); R=tl.root(T); a=np.linspace(0,2*np.pi,48,endpoint=False); P=np.stack([.52*np.cos(a),a*0-.858,.52*np.sin(a)],-1); xy,_=tl.project(P@M.T+R,T); c=xy.mean(0); return c[0],c[1],np.ptp(xy[:,0])/2,np.ptp(xy[:,1])/2
