"""s38 the clock: everything that moves. Figures: act(n), n = pose (8 a second). Light, doors, lens: smooth, by t."""
import math,numpy as np
DUR=9.; DX,DY=1.60,4.2; W,HD=.36,1.0                       # doors at x=+-DX in the wall y=DY, half width, height where the arch begins
LAM=.40; SPEED=1.05                                        # length of a wave; how fast the swell runs
ease=lambda t,a,b:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
r=lambda x,y,sg:np.hypot(x-sg*DX,y-DY)
def bright(k,y): g=np.linspace(-3,3,60001); return float(g[np.argmin(np.abs(r(g,y,-1)-r(g,y,1)-k*LAM))])
SPOT=[(bright(k,-.55+.40*abs(k)),-.55+.40*abs(k)) for k in range(-3,4)]          # where the rings strengthen each other: computed, not chosen
START=(0.,2.55)
# ---- light
OPEN=[(.25,1.35),(1.75,2.55)]; SHUT=(7.1,7.55); IN=4.15          # IN: he is through both doors, they flash and one great swell goes out
PV=6.4; AMP=.0125          # speed of that swell, height of the waves
def doors(t): return ease(t,*OPEN[0]),ease(t,*OPEN[1])*(1-ease(t,*SHUT))
def light(t):
    """front of the rings of each door, the end that runs after them when the right door shuts, the great swell"""
    return dict(f1=max(-.4,(t-.40)*3.4-.2),f2=max(-.4,(t-1.90)*4.2-.2),tail=max(-.6,(t-7.42)*12.-.5),ph=t*SPEED/LAM,pr=(t-IN)*PV-.2 if t>IN-.1 else -3.)
def calm(t): return 1-.48*ease(t,4.75,5.2)          # the floor steps back when they stand on it
def flash(t): return ease(t,IN-.12,IN+.08)*(1-ease(t,IN+.15,IN+.75))
st=lambda q:np.clip(q/.5,0,1)
def ab(d1,d2,t): L=light(t); return st(L['f1']-d1),st(L['f2']-d2)*st(d2-L['tail'])
def level(x,y,t):
    """brightness of the floor at a place, 0..1"""
    d1,d2=r(x,y,-1),r(x,y,1); a,b=ab(d1,d2,t); return (a*a+b*b+2*a*b*np.cos(2*np.pi*(d1-d2)/LAM))/4
def height(x,y,t,slope=False):
    """the floor swells like water: height, and how much each place leans towards the doors"""
    L=light(t); h=0; q=0; k=2*np.pi/LAM; fade=np.clip((DY+.05-y)/.5,.25,1)
    for sg,e in zip((-1,1),ab(r(x,y,-1),r(x,y,1),t)):
        d=r(x,y,sg); A=AMP*fade*e*(1+1.5*np.exp(-((d-L['pr'])/.38)**2)); w=2*np.pi*(d/LAM-L['ph']); h=h+A*np.cos(w); q=q-A*k*np.sin(w)
    return (h,q) if slope else h
# ---- lens: t, place, looks at, mm. One curve without stops
CAM=[(0,(0,-.95,1.00),(0,3.,.80),38),(3.,(0,-.62,1.06),(0,3.,.78),38),(4.95,(0,-4.12,1.60),(0,1.,.62),39),(6.1,(0,-3.98,1.55),(0,.9,.62),39),(7.5,(0,-3.15,1.25),(0,.2,.63),39),(9.,(0,-2.05,.90),(0,-.4,.755),39)]
def _curve(T,Y,t):
    """goes through all keys, never beyond them"""
    T,Y=np.array(T,float),np.array(Y,float); D=np.diff(Y)/np.diff(T); m=np.zeros(len(T)); m[1:-1]=[0 if a*b<=0 else 2*a*b/(a+b) for a,b in zip(D,D[1:])]; m[-1]=D[-1]*.35
    i=min(max(int(np.searchsorted(T,t,'right'))-1,0),len(T)-2); h=T[i+1]-T[i]; u=(t-T[i])/h; return float(Y[i]*(1+2*u)*(1-u)**2+m[i]*h*u*(1-u)**2+Y[i+1]*u*u*(3-2*u)+m[i+1]*h*u*u*(u-1))
def cam(t):
    T=[c[0] for c in CAM]; return [tuple(_curve(T,[c[i][j] for c in CAM],t) for j in range(3)) for i in(1,2)]+[_curve(T,[c[3] for c in CAM],t)]
# ---- figures. pose angles: (picture plane, forward, twist)
def walk(p):
    s=math.sin(math.pi*p); c=math.cos(math.pi*p); up=max(0,c); un=max(0,-c)
    return dict(hips=(1.5*s,4,-5*s),torso=(-1.5*s,8,9*s),head=(2*c,-3,-4*s),legL=(0,30*s+12*up,0),legR=(0,-30*s+12*un,0),shinL=(0,-(8+36*up),0),shinR=(0,-(8+36*un),0),armL=(12,-30*s,0),armR=(-12,30*s,0),foreL=(0,30-10*s,0),foreR=(0,30+10*s,0),crest=9*c,tasL=14*c,tasR=-14*c)
STAND=dict(legL=(-5,0,0),legR=(5,0,0),armL=(12,4,0),armR=(-12,4,0),foreL=(-4,16,0),foreR=(4,16,0))
def P(**k): return {**STAND,**k}
def mir(p):
    """the same pose for the other side"""
    o={}
    for k,v in p.items():
        k2=k[:-1]+{'L':'R','R':'L'}[k[-1]] if k[-1] in 'LR' and k not in('compass',) else k; v=v if isinstance(v,tuple) else (v,0,0); o[k2]=(-v[0],v[1],-v[2])
    return o
# before the doors, his back to us (turn 180); torso and head twist: + is towards the left door
B0=P(hips=(0,0,0),head=(0,-6,0)); LEFT=P(hips=(-2,0,8),torso=(-3,-2,14),head=(-4,-4,34),armR=(-82,14,0),foreR=(-24,14,0),armL=(14,4,0),foreL=(-4,24,0),tasL=8,tasR=10,crest=-8)          # his ochre arm points at the left door
RIGHT=P(hips=(2,0,-8),torso=(3,-2,-14),head=(4,-4,-34),armL=(82,14,0),foreL=(24,14,0),armR=(-14,4,0),foreR=(4,24,0),tasL=-8,tasR=-10,crest=8)
FIRST=[(0,B0,180),(.625,LEFT,152),(2.0,RIGHT,208)]
# the seven. LOOK: turned to the others; BOW: a courtier's bow, each a little different
LOOK=[P(hips=(0,0,0),torso=(4,6,4),head=(-3,-2,10),armL=(16,30,0),foreL=(0,76,0),tasL=8,tasR=6,crest=-6),P(torso=(-2,2,0),head=(5,-4,6),armR=(-26,24,0),foreR=(-16,64,0),tasL=6,tasR=6),P(torso=(3,-4,6),head=(-5,-5,14),armL=(30,10,0),foreL=(20,60,0),armR=(-26,14,0),foreR=(-10,50,0),tasL=12,tasR=-12,crest=-8)]
BOW=[P(hips=(0,8,0),torso=(0,56,0),head=(0,16,0),armL=(10,16,0),foreL=(-46,86,0),armR=(-38,-34,0),foreR=(-14,8,0),legL=(-4,-8,0),legR=(5,20,0),shinL=(0,-14,0),crest=16,tasL=10,tasR=10),
 P(hips=(0,6,0),torso=(0,46,0),head=(0,20,0),armL=(16,30,0),foreL=(-30,60,0),armR=(-16,30,0),foreR=(30,60,0),legL=(-4,-4,0),legR=(4,-4,0),crest=16,tasL=8,tasR=8),
 P(hips=(0,8,0),torso=(0,40,0),head=(0,12,0),armL=(8,20,0),foreL=(-40,92,0),armR=(-46,-20,0),foreR=(-20,14,0),legL=(-5,14,0),legR=(5,-10,0),shinR=(0,-16,0),crest=14,tasL=8,tasR=8)]
STARE=P(hips=(-2,0,0),torso=(2,-7,0),head=(-3,-6,4),armL=(38,16,0),foreL=(24,46,0),armR=(-34,24,0),foreR=(-10,64,0),legL=(-8,6,0),shinL=(0,-10,0),legR=(8,-2,0),tasL=18,tasR=-18,crest=-8)
ME=P(hips=(2,0,-2),torso=(-3,3,-4),head=(9,8,-6),armL=(30,14,0),foreL=(24,46,0),armR=(-18,58,-50),foreR=(0,100,0),handR=(0,0,0),legL=(-6,0,0),legR=(6,4,0),tasL=-8,tasR=-10,crest=10)          # me? his hand lies on his breast (scenes/s37/reach37.py)
MEB=P(hips=(-2,0,3),torso=(3,-2,6),head=(-7,2,22),armL=(26,14,0),foreL=(18,40,0),armR=(-34,18,0),foreR=(74,96,0),legL=(-6,0,0),legR=(6,4,0),tasL=8,tasR=10,crest=-10)
HIS=P(hips=(0,8,0),torso=(0,58,0),head=(0,18,0),armL=(34,-30,0),foreL=(14,8,0),armR=(-10,16,0),foreR=(46,86,0),legL=(-6,18,0),legR=(6,-10,0),shinR=(0,-12,0),crest=16,tasL=10,tasR=10)
ALONE=P(hips=(1,0,1),torso=(-2,2,2),head=(-9,1,4),armL=(34,22,0),foreL=(26,62,0),armR=(-30,18,0),foreR=(-22,58,0),legL=(-6,0,0),legR=(6,3,0),tasL=8,tasR=8,crest=-8)
ALONE2={**ALONE,'head':(5,0,-28),'torso':(2,2,-6),'crest':8,'tasL':-8,'tasR':-8}
COME=[round((float(min(r(x,y,-1),r(x,y,1)))/PV+IN)*8)/8+.125*(k==3) for k,(x,y) in enumerate(SPOT)]; GO=[7.875,7.75,7.625,None,7.625,7.5,7.5]          # when each is a line of light
def lerp(a,b,u):
    v=lambda Q,k:(tuple(Q[k])+(0,)*3)[:3] if isinstance(Q.get(k,0),tuple) else (Q.get(k,0),0,0); return {k:tuple(x+(y-x)*u for x,y in zip(v(a,k),v(b,k))) for k in set(a)|set(b)}
def seq(n,L):
    """[(second, pose)]: arrives with one pose in between, then stands"""
    q=L[0][1]
    for t,p in L[1:]:
        m=round(t*8)
        if n==m: return lerp(q,p,.62)
        if n>m: q=p
    return q
T_BOW=5.875
# he, the one in the middle, who comes last: (second, pose, turn, face)
BEHIND=P(hips=(0,0,0),torso=(-3,-3,-14),head=(3,-3,-26),armL=(24,14,0),foreL=(14,40,0),armR=(-30,10,0),foreR=(-18,50,0),legL=(-6,6,0),legR=(6,-6,0),shinL=(0,-10,0),tasL=-16,tasR=-16,crest=10)
HERO=[(0,STARE,0,'shock'),(6.25,ME,0,'curious'),(6.875,BEHIND,-112,'curious'),(7.75,ALONE,0,'worry')]
def hero(n):
    t=n/8; i=max(k for k,h in enumerate(HERO) if t>=h[0]); a,b=HERO[max(i-1,0)],HERO[i]; g=n-round(b[0]*8)
    if i and g<2 and abs(b[2]-a[2])>90: u=(.36,.74)[g]; return lerp(a[1],b[1],u),a[2]+(b[2]-a[2])*u,b[3] if g else a[3]
    if i and g==0: return lerp(a[1],b[1],.62),b[2],b[3]
    return b[1],b[2],b[3]
def act(n):
    """pose n -> {i: dict(x,y,turn,thick,pose,face,hands)} for the seven (3 = he), and lines [(x,y)]"""
    t=n/8; o={}; lines=[]
    PO=('open','point'),('point','open')
    if t<2.75:
        i=max(k for k,h in enumerate(FIRST) if t>=h[0]); u=.62 if i and n==round(FIRST[i][0]*8) else 1.; a,b=FIRST[max(i-1,0)],FIRST[i]
        o[3]=dict(x=START[0],y=START[1],turn=a[2]+(b[2]-a[2])*u,thick=1,pose=lerp(a[1],b[1],u),face='look',hands=('open','open') if i==0 else PO[b[1] is RIGHT])
    elif t<4.5:
        g=n-22; u=[0,0,0,0,.08,.17,.27,.38,.5,.62,.75,.88,1.0,1.12][g]                    # 2.75 he wants both and comes apart; 3.25 he goes to both doors
        for i,sg in((3,-1),(4,1)):
            if g<4: w=(.35,.6,1.,1.08)[g]; q=dict(LEFT if sg<0 else RIGHT); q['torso']=(q['torso'][0]+sg*11*w,0,q['torso'][2]); q['hips']=(q['hips'][0]+sg*5*w,0,q['hips'][2]); o[i]=dict(x=sg*.155*w,y=START[1],turn=180+sg*28,thick=1,pose=q,face='look',hands=PO[sg>0])
            else: x=.15+(DX-.15)*min(u,1); y=START[1]+(DY-START[1])*u**1.15; o[i]=dict(x=sg*x,y=y+.05*(u>=1),turn=180+sg*(44 if u<.85 else 14),thick=1,pose=walk(g*.5+(.5 if sg>0 else 0)),face='look',hands=('open','open'))
            if g==12: o[i].update(turn=180+sg*72,thick=.05)          # in the light he is a line, then gone
            if u>1: o.pop(i)
    if t>=4.5:
        for i in range(7):
            k=i-3; x,y=SPOT[i]; a=n-round(COME[i]*8); b=None if GO[i] is None else n-round(GO[i]*8)
            if a<0 or(b is not None and b>0): continue
            if a==0 or b==0: lines.append((x,y)); continue
            hx,hy=SPOT[3]; to=0 if k==0 else -math.degrees(math.atan2(hx-x,y-hy)); j=abs(k)-1                # to: he turns towards the one in the middle
            if k:
                nb={0:-.42,1:.50,2:-.40}[j]                                                        # first each looks at a neighbour, not all at the same
                L_=LOOK[j] if k<0 else mir(LOOK[j]); B_=BOW[j] if k<0 else mir(BOW[j]); m=n-round(T_BOW*8)-(j==2); ps=L_ if m<0 else lerp(L_,B_,.55) if m==0 else B_
                turn=to*.55 if m<-2 else to*.80; f=['curious','wonder','look'][j] if m<0 else ['calm','happy','calm'][j]; h=('open','open')
            else: ps,turn,f=hero(n); h=('open','open') if not 6.25<=t<6.875 else ('open','relaxed')
            th=1.
            sd=1 if k<=0 else -1
            if a==1: turn,th=turn+72*sd,.05
            elif a==2: turn,th=turn+30*sd,.45
            if b==-1: turn,th=turn-72*sd,.05
            o[i]=dict(x=x,y=y,turn=turn,thick=th,pose=ps,face=f,hands=h)
    return o,lines
