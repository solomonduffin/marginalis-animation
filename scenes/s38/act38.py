"""s38 the clock: everything that moves. Figures: act(n), n = pose (8 a second). Light, doors, lens: smooth, by t."""
import math,numpy as np
DUR=9.; DX,DY=1.60,4.2; W,HD=.36,1.0                       # doors at x=+-DX in the wall y=DY, half width, height where the arch begins
LAM=.40; SPEED=1.05                                        # length of a wave; how fast the swell runs
ease=lambda t,a,b:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
r=lambda x,y,sg:np.hypot(x-sg*DX,y-DY)
def bright(k,y): g=np.linspace(-3,3,60001); return float(g[np.argmin(np.abs(r(g,y,-1)-r(g,y,1)-k*LAM))])
SPOT=[(bright(k,-.55+.40*abs(k)),-.55+.40*abs(k)) for k in range(-3,4)]          # where the rings strengthen each other: computed, not chosen
START=(0.,1.0)          # near the lens: his face tells that he cannot choose
# ---- light
OPEN=[(.12,.70),(1.0,1.50)]; SHUT=(7.18,7.40); IN=4.30          # IN: he is through both doors, they flash and one great swell goes out
PV=6.4; AMP=.0125          # speed of that swell, height of the waves
SWEEP=((7.40,7.56,7.94,8.15),(-.6,3.55,4.95,10.))          # when the door is shut the end of its rings runs away from it: (seconds),(distance from the right door). Slow where the six stand, so that one sees them go out one after the other
def doors(t): return ease(t,*OPEN[0]),ease(t,*OPEN[1])*(1-ease(t,*SHUT))
def light(t):
    """front of the rings of each door, the end that runs after them when the right door shuts, the great swell"""
    return dict(f1=max(-.4,(t-.25)*4.2-.2),f2=max(-.4,(t-1.10)*4.6-.2),tail=float(np.interp(t,*SWEEP)),ph=t*SPEED/LAM,pr=(t-IN)*PV-.2 if t>IN-.1 else -3.)
def calm(t): return 1-.30*ease(t,3.0,3.5)-.10*ease(t,4.6,5.1)+.12*ease(t,7.6,8.2)          # the floor steps back when they stand on it
def flash(t): return ease(t,IN-.10,IN+.06)*(1-ease(t,IN+.15,IN+.75))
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
CAM=[(0,(0,-.62,1.06),(0,1.0,.825),34),(2.8,(0,-.46,1.03),(0,1.0,.815),34),(4.55,(0,-3.98,1.62),(0,1.,.60),39),(5.9,(0,-3.80,1.55),(0,.9,.60),39),(7.1,(0,-2.95,1.22),(0,.2,.66),39),(7.9,(0,-2.50,1.06),(0,-.2,.72),39),(9.,(0,-2.05,.90),(0,-.4,.755),39)]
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
def run(p):
    """long leaps, one a pose"""
    s=1 if int(p)%2 else -1; return dict(hips=(1.5*s,8,-6*s),torso=(-1.5*s,12,9*s),head=(0,-10,-4*s),legL=(0,42*s,0),legR=(0,-42*s,0),shinL=(0,-(8 if s>0 else 46),0),shinR=(0,-(46 if s>0 else 8),0),armL=(16,-44*s,0),armR=(-16,44*s,0),foreL=(0,56,0),foreR=(0,56,0),crest=10*s,tasL=18*s,tasR=-18*s)
# before the doors, his face to us, the doors behind him. turn + : to screen left, to the left door
B0=P(head=(0,2,0)); LEFT=P(hips=(-3,0,6),torso=(-4,-4,10),head=(-3,-8,14),armL=(86,6,0),foreL=(10,6,0),armR=(-18,10,0),foreR=(-10,40,0),legL=(-6,8,0),legR=(7,-8,0),tasL=12,tasR=10,crest=-10); RIGHT=mir(LEFT)
WL=P(hips=(-4,0,6),torso=(-8,2,8),head=(-9,2,20),armL=(62,16,0),foreL=(30,20,0),armR=(-14,46,-30),foreR=(0,92,0),legL=(-10,4,0),shinL=(0,-12,0),legR=(10,0,0),tasL=14,tasR=14,crest=-12); WR=mir(WL)          # to this one? to that one?
BOTH=P(hips=(0,0,0),torso=(0,-10,0),head=(8,-10,0),armL=(98,4,0),foreL=(-4,4,0),armR=(-98,4,0),foreR=(4,4,0),legL=(-17,0,0),legR=(17,0,0),tasL=-18,tasR=18,crest=6)          # both! each arm pulls to its door
FIRST=[(0,B0,0,'calm',0),(.375,LEFT,58,'wonder',1),(1.25,RIGHT,-58,'wonder',2),(1.75,WL,14,'worry',1),(2.125,WR,-14,'worry',2),(2.5,BOTH,0,'worry',3)]
# the seven. LOOK: turned to the others; BOW: a courtier's bow, each a little different
LOOK=[P(hips=(0,0,0),torso=(4,6,4),head=(-3,-2,10),armL=(16,30,0),foreL=(0,76,0),tasL=8,tasR=6,crest=-6),P(torso=(-2,2,0),head=(5,-4,6),armR=(-26,24,0),foreR=(-16,64,0),tasL=6,tasR=6),P(torso=(3,-4,6),head=(-5,-5,14),armL=(30,10,0),foreL=(20,60,0),armR=(-26,14,0),foreR=(-10,50,0),tasL=12,tasR=-12,crest=-8)]
BOW=[P(hips=(0,14,0),torso=(-4,38,0),head=(0,-14,0),armL=(6,30,-20),foreL=(-30,96,0),armR=(-62,-20,0),foreR=(-14,10,0),legL=(-9,-20,0),legR=(9,16,0),shinR=(0,-6,0),shinL=(0,-6,0),crest=14,tasL=10,tasR=10),
 P(hips=(0,12,0),torso=(3,34,0),head=(0,-10,0),armL=(48,-10,0),foreL=(16,10,0),armR=(-8,34,20),foreR=(30,92,0),legL=(-10,16,0),legR=(9,-20,0),shinR=(0,-8,0),crest=14,tasL=8,tasR=8),
 P(hips=(0,12,0),torso=(0,30,0),head=(0,-12,0),armL=(8,24,-20),foreL=(-30,96,0),armR=(-56,-14,0),foreR=(-20,14,0),legL=(-9,18,0),legR=(9,-18,0),shinR=(0,-10,0),crest=14,tasL=8,tasR=8)]
STARE=P(hips=(-2,0,0),torso=(2,-7,0),head=(-3,-6,4),armL=(38,16,0),foreL=(24,46,0),armR=(-34,24,0),foreR=(-10,64,0),legL=(-8,6,0),shinL=(0,-10,0),legR=(8,-2,0),tasL=18,tasR=-18,crest=-8)
ME=P(hips=(2,0,-2),torso=(-3,3,-4),head=(9,8,-6),armL=(30,14,0),foreL=(24,46,0),armR=(-18,58,-50),foreR=(0,100,0),handR=(0,0,0),legL=(-6,0,0),legR=(6,4,0),tasL=-8,tasR=-10,crest=10)          # me? his hand lies on his breast (scenes/s37/reach37.py)
MEB=P(hips=(-2,0,3),torso=(3,-2,6),head=(-7,2,22),armL=(26,14,0),foreL=(18,40,0),armR=(-34,18,0),foreR=(74,96,0),legL=(-6,0,0),legR=(6,4,0),tasL=8,tasR=10,crest=-10)
HIS=P(hips=(0,8,0),torso=(0,58,0),head=(0,18,0),armL=(34,-30,0),foreL=(14,8,0),armR=(-10,16,0),foreR=(46,86,0),legL=(-6,18,0),legR=(6,-10,0),shinR=(0,-12,0),crest=16,tasL=10,tasR=10)
ALONE=P(hips=(1,0,1),torso=(-2,2,2),head=(-9,1,4),armL=(34,22,0),foreL=(26,62,0),armR=(-30,18,0),foreR=(-22,58,0),legL=(-6,0,0),legR=(6,3,0),tasL=8,tasR=8,crest=-8)
ALONE2={**ALONE,'head':(5,0,-28),'torso':(2,2,-6),'crest':8,'tasL':-8,'tasR':-8}
COME=[4.625,4.75,4.75,4.875,4.75,4.75,4.625]          # when each is a line of light in his place
GO=[None if k==3 else math.ceil(float(np.interp(r(x,y,1)+.12,SWEEP[1],SWEEP[0]))*8-.2)/8 for k,(x,y) in enumerate(SPOT)]          # the end of the rings runs under him: he goes out
OUT_T=4.28
def lines(t):
    """[(x,y,strength)] the lines of light, 24 a second: they rush out of the doors, three from each, and one from each door for the middle, where the two become one"""
    o=[]
    for i,(x,y) in enumerate(SPOT):
        for sg in((-1,1) if i==3 else (-1,) if i<3 else (1,)):
            a=OUT_T+.03*abs(abs(i-3)-3); b=COME[i]; u=(t-a)/(b-a)
            if u<0 or t>=b+.125-1e-6: continue
            u=min(1,u); u=1-(1-u)**1.7; o.append((sg*DX+(x-sg*DX)*u,DY-.12+(y-DY+.12)*u,1.))
        if GO[i] and GO[i]-1e-6<=t<GO[i]+.125-1e-6: o.append((x,y,1-(t-GO[i])*5))
    if 4.25-1e-6<=t<OUT_T+.03: o+=[(sg*DX,DY+.02,1.) for sg in(-1,1)]
    return o
def lit(X,Y,t,o):
    """how the floor shines apart from its waves: the seven roads flare up when they arrive and the rest steps back; two doors throw two shadows from each foot. o: figures of act()"""
    g=np.ones_like(X); e=ease(t,4.5,5.1)*(1-ease(t,7.5,8.0))
    if e>0:
        d=np.zeros_like(X)
        for i,(x,y) in enumerate(SPOT):
            c=ease(t,COME[i]-.1,COME[i]+.05)*(1. if GO[i] is None else 1-ease(t,GO[i]-.1,GO[i]+.1))
            if c<=0: continue
            K=(r(X,Y,-1)-r(X,Y,1))/LAM-(i-3); d=np.maximum(d,c*(1+.9*max(0,1-abs(t-COME[i]-.1)*3))*np.exp(-(K/.42)**2)*np.exp(-((Y-y)/.75)**2))
        g=g*(1-e)+e*(.42+1.15*d)
    D=doors(t)
    if t<3.6: g=g*(1-.62*(1-ease(t,3.1,3.6))*np.exp(-np.abs(X/.62)**3)*np.clip((Y-.2)/.6,0,1))          # behind him it is quieter
    for q in o.values():
        x,y,th=q['x'],q['y'],q['thick']
        if y>DY-.3: continue
        g=g*(1-.80*min(1,th+.3)*np.exp(-(((X-x)/.115)**2+((Y-y)/.085)**2)**1.4))
        for sg,k in zip((-1,1),D):
            if k<.02: continue
            vx,vy=x-sg*DX,y-DY; l=math.hypot(vx,vy); vx/=l; vy/=l; a=(X-x)*vx+(Y-y)*vy; b=(X-x)*-vy+(Y-y)*vx; w=(.055+.055*np.clip(a,0,1))*min(1,th+.25); g=g*(1-.72*k*np.exp(-(b/w)**4)*np.clip((a+.03)/.05,0,1)*np.clip((1.05-a)/.75,0,1))
    return g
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
SLAM=P(hips=(2,0,-6),torso=(4,-3,-14),head=(4,-4,-30),armL=(22,40,0),foreL=(10,72,0),armR=(-40,14,0),foreR=(-26,40,0),legL=(-8,0,0),legR=(7,4,0),tasL=-18,tasR=-18,crest=14)          # the door!
HERO=[(0,STARE,0,'shock'),(6.25,ME,0,'curious'),(7.375,SLAM,-10,'worry'),(8.125,ALONE,0,'worry')]
def hero(n):
    t=n/8; i=max(k for k,h in enumerate(HERO) if t>=h[0]); a,b=HERO[max(i-1,0)],HERO[i]; g=n-round(b[0]*8)
    if i and g<2 and abs(b[2]-a[2])>90: u=(.36,.74)[g]; return lerp(a[1],b[1],u),a[2]+(b[2]-a[2])*u,b[3] if g else a[3]
    if i and g==0: return lerp(a[1],b[1],.62),b[2],b[3]
    return b[1],b[2],b[3]
def act(n):
    """pose n -> {i: dict(x,y,turn,thick,pose,face,hands)} for the seven (3 = he)"""
    t=n/8; o={}; HN={0:('open','open'),1:('point','open'),2:('open','point'),3:('point','point')}
    if t<2.875:
        i=max(k for k,h in enumerate(FIRST) if t>=h[0]); u=.62 if i and n==round(FIRST[i][0]*8) else 1.; a,b=FIRST[max(i-1,0)],FIRST[i]; p=lerp(a[1],b[1],u)
        if i==5 and n==22: p={**p,'torso':(3,-14,0),'head':(-8,-12,0),'legL':(-20,0,0),'legR':(20,0,0)}          # it pulls
        o[3]=dict(x=START[0],y=START[1],turn=a[2]+(b[2]-a[2])*u,thick=1,pose=p,face=b[3],hands=HN[b[4]])
    elif t<4.25:
        g=n-23; u=[0,0,0,.10,.26,.43,.61,.80,1.,1.,1.][g]                    # 2.875 the second steps out from behind the first; 3.25 each runs to his door
        for i,sg in((3,-1),(4,1)):
            if g<3: w=(.16,.27,.34)[g]; q=dict(LEFT if sg<0 else RIGHT); q['hips']=(sg*(7,4,2)[g],0,q['hips'][2]); q['torso']=(sg*(10,6,3)[g],-4,q['torso'][2]); o[i]=dict(x=sg*w*(.8 if sg<0 else 1.1),y=START[1]+(.17 if sg>0 else -.03),turn=-sg*(18,34,58)[g],thick=1,pose=q,face='wonder',hands=HN[1 if sg<0 else 2])
            else: x=.34+(DX-.34)*min(1,u*1.12); y=START[1]+(DY-START[1])*u; k=u<1; o[i]=dict(x=sg*x,y=y+.04*(not k),turn=-sg*(140 if k else 172),thick=1,pose=run(g+(sg>0)) if k else P(armL=(26,0,0),armR=(-26,0,0),legL=(-9,0,0),legR=(9,0,0),head=(-sg*4,-6,0)),face='wonder',hands=('open','open'))
    if t>=4.5:
        for i in range(7):
            k=i-3; x,y=SPOT[i]; a=n-round(COME[i]*8); b=None if GO[i] is None else n-round(GO[i]*8)
            if a<=0 or(b is not None and b>=0): continue
            hx,hy=SPOT[3]; to=0 if k==0 else -math.degrees(math.atan2(hx-x,y-hy)); j=abs(k)-1                # to: he turns towards the one in the middle
            if k:
                L_=LOOK[j] if k<0 else mir(LOOK[j]); B_=BOW[j] if k<0 else mir(BOW[j]); m=n-round(T_BOW*8)-(j==2); ps=L_ if m<0 else lerp(L_,B_,.55) if m==0 else B_
                away=n<44 and j!=0; ps={**ps,'head':(ps['head'][0],ps['head'][1],(-1 if k<0 else 1)*(34 if j==1 else -20))} if away else ps          # first the neighbours look at each other, from 5.5 all at him
                turn=to*(.30 if n<44 else .62 if m<0 else .56); f=['curious','wonder','look'][j] if m<0 else ['calm','happy','calm'][j]; h=('open','open')
            else: ps,turn,f=hero(n); h=('open','open') if not 6.25<=t<7.375 else ('open','relaxed')
            th=1.; sd=1 if k<=0 else -1
            if a==1: turn,th=turn+52*sd,.10
            elif a==2: turn,th=turn+18*sd,.60
            if b==-1: turn,th=turn-56*sd,.10
            o[i]=dict(x=x,y=y,turn=turn,thick=th,pose=ps,face=f,hands=h)
    return o
