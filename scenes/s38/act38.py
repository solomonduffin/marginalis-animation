"""s38 the clock: everything that moves. Figures: act(n), n = pose (8 a second). Light, doors, lens: smooth, by t."""
import math,numpy as np
DUR=9.; DX,DY=1.60,4.2; W,HD=.36,1.0                       # doors at x=+-DX in the wall y=DY, half width, height where the arch begins
LAM=.46; SPEED=1.05                                        # length of a wave; how fast the swell runs
ease=lambda t,a,b:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
r=lambda x,y,sg:np.hypot(x-sg*DX,y-DY)
def bright(k,y): g=np.linspace(-3,3,60001); return float(g[np.argmin(np.abs(r(g,y,-1)-r(g,y,1)-k*LAM))])
SPOT=[(bright(k,-.55+.40*abs(k)),-.55+.40*abs(k)) for k in range(-3,4)]          # where the rings strengthen each other: computed, not chosen
START=(0.,1.0)          # near the lens: his face tells that he cannot choose
# ---- light
OPEN=[(.42,.95),(1.10,1.60)]; SHUT=(6.98,7.50); IN=4.35; MEET=4.65          # IN: the two lines leave their doors, each with a great swell; MEET: they touch
AMP=.0125          # height of the waves
PULSE=((4.30,4.35,4.65,5.05,5.7),(-3.,-.2,1.6,5.0,10.))          # how far that swell has run from each door
SWEEP=((7.46,7.60,7.94,8.15),(-.6,3.35,4.95,10.))          # when the door is shut the end of its rings runs away from it: (seconds),(distance from the right door). Slow where the six kneel, so that one sees them go out one after the other
def doors(t): return ease(t,*OPEN[0]),ease(t,*OPEN[1])*(1-ease(t,*SHUT))
def light(t):
    """front of the rings of each door, the end that runs after them when the right door shuts, the great swell"""
    return dict(f1=max(-.4,(t-.55)*4.2-.2),f2=max(-.4,(t-1.20)*4.6-.2),tail=float(np.interp(t,*SWEEP)),ph=t*SPEED/LAM,pr=float(np.interp(t,*PULSE)))
def quiet(t): return .25+.30*ease(t,2.9,3.4)+.30*ease(t,4.35,4.8)-.60*ease(t,7.6,8.2)          # 1: the engraved net melts into one tone, so that the figures are louder than their floor
def calm(t): return .72-.28*ease(t,1.5,2.0)-.12*ease(t,2.9,3.4)+.68*ease(t,4.5,4.9)-.40*ease(t,7.6,8.2)          # how strongly the floor glows: in the seven roads most
def gather(t): return ease(t,4.14,4.27)*(1-.94*ease(t,4.45,4.95))          # the gold of the doors goes into the two lines and comes back
def flash(t): return ease(t,MEET-.06,MEET+.05)*(1-ease(t,MEET+.10,MEET+.55))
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
CAM=[(0,(0,-.62,1.06),(0,1.0,.85),34),(2.5,(0,-.52,1.04),(0,1.0,.85),34),(4.15,(0,-4.40,1.72),(0,1.,.60),39),(5.9,(0,-4.22,1.60),(0,.8,.60),39),(7.1,(0,-3.86,1.46),(0,.4,.60),39),(7.9,(0,-3.62,1.38),(0,.2,.63),39),(9.,(0,-2.05,.90),(0,-.4,.755),39)]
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
B0=P(head=(0,2,0)); LEFT=P(hips=(-3,0,-4),torso=(-4,-4,-6),head=(-3,-8,-16),armL=(86,6,0),foreL=(10,6,0),armR=(-18,10,0),foreR=(-10,40,0),legL=(-6,8,0),legR=(7,-8,0),tasL=12,tasR=10,crest=-10); RIGHT=mir(LEFT)
def both(sg):
    """both arms up, one finger to each door; he looks at one of them and leans to it"""
    return P(hips=(sg*3,0,sg*2),torso=(sg*4,-6,sg*4),head=(sg*7,-6,sg*30),armL=(112-sg*8,10,0),foreL=(18,8,0),armR=(-112-sg*8,10,0),foreR=(-18,8,0),legL=(-15,0,0),legR=(15,0,0),tasL=-sg*18,tasR=-sg*18,crest=-sg*10)
TURN=P(hips=(0,5,0),torso=(0,8,0),head=(0,-4,0),legL=(0,20,0),legR=(0,-18,0),shinL=(0,-6,0),shinR=(0,-16,0),armL=(8,-22,0),armR=(-8,26,0),foreL=(0,24,0),foreR=(0,40,0),tasL=16,tasR=-16,crest=10)
def half(sg):
    """after the split: each keeps one door, and looks at the other"""
    q=P(hips=(-3,0,-2),torso=(-3,-3,2),head=(2,-2,44),armL=(108,10,0),foreL=(18,8,0),armR=(-26,34,0),foreR=(-14,70,0),legL=(-8,0,0),legR=(8,0,0),tasL=16,tasR=16,crest=-10); return q if sg<0 else mir(q)
FIRST=[(0,B0,0,'wonder',0),(.625,LEFT,32,'wonder',1),(1.375,RIGHT,-32,'wonder',2),(1.875,both(-1),0,'worry',3),(2.25,both(1),0,'worry',3)]
# the seven. LOOK: turned to the others; BOW: a courtier's bow, each a little different
LOOK=[P(hips=(0,0,0),torso=(4,6,4),head=(-3,-2,10),armL=(16,30,0),foreL=(0,76,0),tasL=8,tasR=6,crest=-6),P(torso=(-2,2,0),head=(5,-4,6),armR=(-26,24,0),foreR=(-16,64,0),tasL=6,tasR=6),P(torso=(3,-4,6),head=(-5,-5,14),armL=(30,10,0),foreL=(20,60,0),armR=(-26,14,0),foreR=(-10,50,0),tasL=12,tasR=-12,crest=-8)]
LOOK=[P(head=(-3,-2,4),armL=(16,30,0),foreL=(0,76,0),armR=(-34,34,0),foreR=(-10,50,0),tasL=8,tasR=6,crest=-6),P(torso=(-2,-4,0),head=(5,-6,0),armL=(46,24,0),foreL=(16,50,0),armR=(-14,20,0),foreR=(0,60,0),tasL=6,tasR=6),P(torso=(3,-4,2),head=(-5,-5,4),armL=(30,10,0),foreL=(20,60,0),armR=(-26,14,0),foreR=(-10,50,0),tasL=12,tasR=-12,crest=-8)]
def kneel(lean,nod,armL,foreL,armR,foreR,far):
    """down on one knee, towards the one he honours. far: which knee stays up"""
    u,d=('L','R') if far else ('R','L'); return {**P(hips=(0,0,0),torso=(0,lean,0),head=(0,nod,0),armL=armL,foreL=foreL,armR=armR,foreR=foreR,crest=12,tasL=8,tasR=8),'leg'+u:(0,122,0),'shin'+u:(0,-122,0),'leg'+d:(0,-4,0),'shin'+d:(0,-86,0)}
BOW=[kneel(20,8,(8,44,-20),(-30,98,0),(-20,-34,0),(-6,16,0),True),kneel(26,-2,(20,-36,0),(6,14,0),(-14,50,-40),(4,98,0),True),kneel(16,14,(8,44,-20),(-30,98,0),(-14,40,0),(0,40,0),True)]
STARE=P(hips=(-2,0,0),torso=(2,-7,0),head=(-3,-6,4),armL=(38,16,0),foreL=(24,46,0),armR=(-34,24,0),foreR=(-10,64,0),legL=(-8,6,0),shinL=(0,-10,0),legR=(8,-2,0),tasL=18,tasR=-18,crest=-8)
ME=P(hips=(2,0,-2),torso=(-3,3,-4),head=(7,1,-6),armL=(30,14,0),foreL=(24,46,0),armR=(-18,58,-50),foreR=(0,100,0),handR=(0,0,0),legL=(-6,0,0),legR=(6,4,0),tasL=-8,tasR=-10,crest=10)          # me? his hand lies on his breast (scenes/s37/reach37.py)
MEB=P(hips=(-2,0,3),torso=(3,-2,6),head=(-7,2,22),armL=(26,14,0),foreL=(18,40,0),armR=(-34,18,0),foreR=(74,96,0),legL=(-6,0,0),legR=(6,4,0),tasL=8,tasR=10,crest=-10)
HIS=P(hips=(0,8,0),torso=(0,58,0),head=(0,18,0),armL=(34,-30,0),foreL=(14,8,0),armR=(-10,16,0),foreR=(46,86,0),legL=(-6,18,0),legR=(6,-10,0),shinR=(0,-12,0),crest=16,tasL=10,tasR=10)
ALONE=P(hips=(1,0,1),torso=(-2,2,2),head=(-9,1,4),armL=(34,22,0),foreL=(26,62,0),armR=(-30,18,0),foreR=(-22,58,0),legL=(-6,0,0),legR=(6,3,0),tasL=8,tasR=8,crest=-8)
SEEK=mir(P(hips=(2,0,6),torso=(2,-4,16),head=(-4,-4,40),armL=(30,20,0),foreL=(22,58,0),armR=(-34,14,0),foreR=(-18,46,0),legL=(-7,0,0),legR=(7,3,0),tasL=-12,tasR=-12,crest=12))          # whom do they mean? is there somebody behind him?
COME=[5.0,5.0,5.0,5.125,5.0,5.0,5.0]          # when each is there in his road
GO=[7.875,7.875,7.875,None,7.75,7.625,7.625]          # the end of the rings runs under them, from the shut door outwards: they go out
Y0=DY-.45; ROAD=[(np.linspace(SPOT[i][1],Y0,50),np.array([bright(i-3,y) for y in np.linspace(SPOT[i][1],Y0,50)])) for i in range(7)]          # the bright roads from the wall to each place
def front(i,t):
    """how far the light has run down road i (y)"""
    u=min(1,max(0,(t-MEET)/(COME[i]-MEET))); return Y0+(SPOT[i][1]-Y0)*(1-(1-u)**1.35)
def lines(t):
    """[(x,y,height,width,core)] the lines of light, 24 a second: one in each door; they run to each other along the foot of the wall; where they touch they are seven, and each runs down one bright road"""
    o=[]; e=1e-6
    if 4.25-e<=t<MEET-e:
        u=max(0,(t-IN)/(MEET-IN))**1.5
        for sg in(-1,1): o.append((sg*DX*(1-u),DY-.12-.33*min(1,u/.12),1.,1.+.8*(1-ease(t,4.25,4.4))+.8*u**4,1))
    for i,(x,y) in enumerate(SPOT):
        if MEET-e<=t<COME[i]-e: yy=front(i,t); o.append((float(np.interp(yy,*ROAD[i]))*min(1,(t-MEET+.02)/.15)**.6,yy,1.,1.+1.2*ease(t,COME[i]-.1,COME[i]),1))
        elif COME[i]-e<=t<COME[i]+.24: k=1-ease(t,COME[i],COME[i]+.24); o.append((x,y+.16,1.05*k+.01,2.4,0))          # his light stays behind him for a moment and sinks into the floor
        if GO[i]:
            if GO[i]-.13<t<GO[i]-e: o.append((x,y+.16,.76*ease(t,GO[i]-.13,GO[i])+.01,2.2,0))
            elif GO[i]-e<=t<GO[i]+.20: k=1-(t-GO[i])/.21; o.append((x,y,max(.05,.8*k),.4+1.2*k,1))
    return o
def lit(X,Y,t,o):
    """how the floor shines apart from its waves: the seven roads flare up when they arrive and the rest steps back; two doors throw two shadows from each foot. o: figures of act()"""
    g=np.ones_like(X); e=ease(t,4.40,4.70)*(1-ease(t,7.55,8.0))
    if e>0:
        d=np.zeros_like(X); K=(r(X,Y,-1)-r(X,Y,1))/LAM
        for i,(x,y) in enumerate(SPOT):
            c=1. if GO[i] is None else 1-ease(t,GO[i]-.1,GO[i]+.1)
            if c<=0 or t<MEET: continue
            f=front(i,t)-1.35*ease(t,COME[i],COME[i]+.25); fresh=np.exp(-((Y-f)/.5)**2)*(1-ease(t,COME[i],COME[i]+.4))
            d=np.maximum(d,c*(1+.8*fresh)*np.exp(-np.abs((K-(i-3))/.34)**3)*np.clip((Y-f)/(.35+.6*ease(t,COME[i],COME[i]+.25))+.4,0,1))
        g=g*(1-e)+e*(.10+1.25*d)
    D=doors(t)
    if t<3.2: g=g*(1-.62*(1-ease(t,2.7,3.2))*np.exp(-np.abs(X/.62)**3)*np.clip((Y-.2)/.6,0,1))          # behind him it is quieter
    for q in o.values():
        x,y,th=q['x'],q['y'],min(1,q['thick']+.2); kn=1. if q.get('low') else 0.          # one long shadow from each, away from the doors; the nearer door counts more
        if t<4.2: g=g*(1-.45*np.exp(-(((X-x)/.5)**2+((Y-y)/.6)**2)))          # quieter round the two who run
        if y>DY-.3: continue
        sx,sy=(.19,.13) if kn else (.155,.095); g=g*(1-.88*th*np.exp(-(((X-x)/sx)**2+((Y-y)/sy)**2)**1.4))
        w_=[k/((x-sg*DX)**2+(y-DY)**2) for sg,k in zip((-1,1),D)]; W2=sum(w_)
        if W2<1e-4: continue
        vx,vy=x-DX*(w_[1]-w_[0])/W2,y-DY; l=math.hypot(vx,vy); vx/=l; vy/=l; a=(X-x)*vx+(Y-y)*vy; b=(X-x)*-vy+(Y-y)*vx; L_=.75 if kn else 1.25
        w=(.092+.05*kn+.045*np.clip(a,0,1.3)); g=g*(1-.86*max(D)*th*np.exp(-(b/w)**4)*np.clip((a+.04)/.06,0,1)*np.clip((L_-a)/(.55*L_),0,1)**.7)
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
SLAM=P(hips=(2,0,6),torso=(4,-3,14),head=(4,-4,26),armL=(22,40,0),foreL=(10,72,0),armR=(-40,14,0),foreR=(-26,40,0),legL=(-8,0,0),legR=(7,4,0),tasL=-18,tasR=-18,crest=14)          # the door!
HERO=[(0,STARE,0,'shock'),(6.375,SEEK,8,'wonder'),(6.75,ME,0,'wonder'),(7.375,SLAM,-10,'worry'),(8.125,ALONE,0,'worry')]
def hero(n):
    t=n/8; i=max(k for k,h in enumerate(HERO) if t>=h[0]); a,b=HERO[max(i-1,0)],HERO[i]; g=n-round(b[0]*8)
    if i and g<2 and abs(b[2]-a[2])>90: u=(.36,.74)[g]; return lerp(a[1],b[1],u),a[2]+(b[2]-a[2])*u,b[3] if g else a[3]
    if i and g==0: return lerp(a[1],b[1],.62),b[2],b[3]
    return b[1],b[2],b[3]
def act(n):
    """pose n -> {i: dict(x,y,turn,thick,pose,face,hands)} for the seven (3 = he)"""
    t=n/8; o={}; HN={0:('open','open'),1:('point','open'),2:('open','point'),3:('point','point')}
    if n<21:
        i=max(k for k,h in enumerate(FIRST) if t>=h[0]); u=.62 if i and n==round(FIRST[i][0]*8) else 1.; a,b=FIRST[max(i-1,0)],FIRST[i]
        o[3]=dict(x=START[0],y=START[1],turn=a[2]+(b[2]-a[2])*u,thick=1,pose=lerp(a[1],b[1],u),face=b[3],hands=HN[b[4]])
    elif n<34:
        g=n-21; u=[0,0,0,0,0,.05,.23,.45,.67,.87,1.,1.,1.][g]          # 2.625 the second steps out from behind the first, 2.875 they look at each other, 3.25 each turns and runs to his door, 3.875 in the door, 4.125 he turns edge-on
        for i,sg in((3,-1),(4,1)):
            if g<5: w=(.15,.29,.37,.37,.37)[g]; q=half(sg); q=lerp(both(1),q,.55) if g==0 else q; o[i]=dict(x=sg*w*(.8 if sg<0 and g==0 else 1.),y=START[1]+((.17 if sg>0 else -.03) if g<2 else .04),turn=0,thick=1,pose=q,face='worry' if g<1 else 'shock',hands=HN[1 if sg<0 else 2])
            elif g<10: o[i]=dict(x=sg*(.37+(DX-.37)*min(1,u*1.08)),y=START[1]+(DY-START[1])*u,turn=-sg*(92 if g==5 else 142),thick=1,pose=run(g+(sg>0)) if g>5 else TURN if sg<0 else mir(TURN),face='shock',hands=('open','open'))
            else: o[i]=dict(x=sg*DX,y=DY+.04,turn=-sg*(172 if g<12 else 97),thick=1 if g<12 else .5,pose=P(armL=(26,0,0),armR=(-26,0,0),legL=(-9,0,0),legR=(9,0,0),head=(-sg*4,-6,0)) if g<12 else P(armL=(4,0,0),armR=(-4,0,0)),face='shock',hands=('open','open'))
    if t>=5.0:
        for i in range(7):
            k=i-3; x,y=SPOT[i]; a=n-round(COME[i]*8); b=None if GO[i] is None else n-round(GO[i]*8)
            if a<0 or(b is not None and b>=0): continue
            hx,hy=SPOT[3]; to=0 if k==0 else -math.degrees(math.atan2(hx-x,y-hy)); j=abs(k)-1; low=False          # to: he turns towards the one in the middle
            if k:
                sd=-1 if k<0 else 1; L_=LOOK[j] if k<0 else mir(LOOK[j]); B_=BOW[j] if k<0 else mir(BOW[j]); m=n-round(T_BOW*8)-(2-j); low=m>=1
                ps=L_ if m<0 else {**lerp(L_,B_,.42)} if m==0 else B_
                turn=[to*.95,-sd*66,sd*58][j] if m<0 else to*.9          # first the two outer ones look at each other and the inner one at him; then, from the outside inwards, all go down before him
                f=['shock','curious','wonder'][j] if m<0 else ['calm','happy','calm'][j]; h=('open','open')
            else: ps,turn,f=hero(n); h=('open','open') if not 6.75<=t<7.375 else ('open','relaxed')
            o[i]=dict(x=x,y=y,turn=turn,thick=1.,pose=ps,face=f,hands=h,low=low)
    return o
