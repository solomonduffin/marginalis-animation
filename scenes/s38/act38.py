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
OPEN=[(.25,1.35),(1.75,2.55)]; SHUT=(7.45,7.95)
def doors(t): return ease(t,*OPEN[0]),ease(t,*OPEN[1])*(1-ease(t,*SHUT))
def light(t):
    """front of the rings of each door, and the end that runs after them when the right door shuts"""
    return dict(f1=max(-.4,(t-.40)*3.4-.2),f2=max(-.4,(t-1.90)*4.2-.2),tail=max(-.6,(t-7.50)*11.-.5),ph=t*SPEED/LAM)
def level(x,y,t):
    """brightness of the floor at a place, 0..1"""
    L=light(t); d1,d2=r(x,y,-1),r(x,y,1); st=lambda q:min(1,max(0,q/.5)); a=st(L['f1']-d1); b=st(L['f2']-d2)*st(d2-L['tail']); return (a*a+b*b+2*a*b*math.cos(2*math.pi*(d1-d2)/LAM))/4
# ---- lens: t, place, looks at, mm
CAM=[(0,(0,-.75,1.08),(0,3.,.76),38),(3.,(0,-.62,1.10),(0,3.,.76),38),(5.05,(0,-4.75,1.72),(0,1.,.625),39),(7.9,(0,-4.62,1.70),(0,1.,.625),39),(9.,(0,-4.0,1.55),(0,1.,.60),39)]
def cam(t):
    for a,b in zip(CAM,CAM[1:]):
        if t<=b[0]: u=ease(t,a[0],b[0]); return [tuple(p+(q-p)*u for p,q in zip(a[i],b[i])) for i in(1,2)]+[a[3]+(b[3]-a[3])*u]
    return list(CAM[-1][1:])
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
B0=P(hips=(0,0,0),head=(0,-6,0)); LEFT=P(hips=(0,0,8),torso=(-3,-2,16),head=(-4,-6,34),armL=(20,10,0),foreL=(-6,40,0),armR=(-14,0,0),tasL=8,tasR=10,crest=-8)
RIGHT=P(hips=(0,0,-8),torso=(3,-2,-16),head=(4,-6,-34),armR=(-20,10,0),foreR=(6,40,0),armL=(14,0,0),tasL=-8,tasR=-10,crest=8)
# the seven. LOOK: turned to the others; BOW: a courtier's bow, each a little different
LOOK=[P(hips=(0,0,0),torso=(4,6,4),head=(-3,-2,10),armL=(16,30,0),foreL=(0,76,0),tasL=8,tasR=6,crest=-6),P(torso=(-2,2,0),head=(5,-4,6),armR=(-26,24,0),foreR=(-16,64,0),tasL=6,tasR=6),P(torso=(3,-4,6),head=(-5,-5,14),armL=(30,10,0),foreL=(20,60,0),armR=(-26,14,0),foreR=(-10,50,0),tasL=12,tasR=-12,crest=-8)]
BOW=[P(hips=(0,8,0),torso=(0,56,0),head=(0,16,0),armL=(10,16,0),foreL=(-46,86,0),armR=(-38,-34,0),foreR=(-14,8,0),legL=(-4,-8,0),legR=(5,20,0),shinL=(0,-14,0),crest=16,tasL=10,tasR=10),
 P(hips=(0,6,0),torso=(0,46,0),head=(0,20,0),armL=(16,30,0),foreL=(-30,60,0),armR=(-16,30,0),foreR=(30,60,0),legL=(-4,-4,0),legR=(4,-4,0),crest=16,tasL=8,tasR=8),
 P(hips=(0,8,0),torso=(0,40,0),head=(0,12,0),armL=(8,20,0),foreL=(-40,92,0),armR=(-46,-20,0),foreR=(-20,14,0),legL=(-5,14,0),legR=(5,-10,0),shinR=(0,-16,0),crest=14,tasL=8,tasR=8)]
STARE=P(hips=(-2,0,0),torso=(2,-7,0),head=(-3,-6,4),armL=(38,16,0),foreL=(24,46,0),armR=(-34,24,0),foreR=(-10,64,0),legL=(-8,6,0),shinL=(0,-10,0),legR=(8,-2,0),tasL=18,tasR=-18,crest=-8)
ME=P(hips=(2,0,-3),torso=(-3,-2,-6),head=(9,2,-10),armL=(26,14,0),foreL=(18,40,0),armR=(-34,18,0),foreR=(74,96,0),legL=(-6,0,0),legR=(6,4,0),tasL=-8,tasR=-10,crest=10)
MEB=P(hips=(-2,0,3),torso=(3,-2,6),head=(-7,2,22),armL=(26,14,0),foreL=(18,40,0),armR=(-34,18,0),foreR=(74,96,0),legL=(-6,0,0),legR=(6,4,0),tasL=8,tasR=10,crest=-10)
HIS=P(hips=(0,8,0),torso=(0,58,0),head=(0,18,0),armL=(34,-30,0),foreL=(14,8,0),armR=(-10,16,0),foreR=(46,86,0),legL=(-6,18,0),legR=(6,-10,0),shinR=(0,-12,0),crest=16,tasL=10,tasR=10)
ALONE=P(hips=(1,0,2),torso=(-2,2,6),head=(-5,0,30),armL=(28,22,0),foreL=(20,56,0),armR=(-16,8,0),foreR=(4,34,0),legL=(-6,0,0),legR=(6,3,0),tasL=8,tasR=8,crest=-8)
ALONE2={**ALONE,'head':(5,0,-28),'torso':(2,2,-6),'crest':8,'tasL':-8,'tasR':-8}
COME=[4.875,4.75,4.625,4.5,4.625,4.75,4.875]; GO=[8.,8.,7.875,None,7.875,7.75,7.75]          # when each is a line of light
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
def act(n):
    """pose n -> {i: dict(x,y,turn,thick,pose,face,hands)} for the seven (3 = he), and lines [(x,y)]"""
    t=n/8; o={}; lines=[]
    if t<3.0:
        o[3]=dict(x=START[0],y=START[1],turn=180,thick=1,pose=seq(n,[(0,B0),(.75,LEFT),(2.125,RIGHT),(2.625,LEFT)]),face='look',hands=('open','open'))
    elif t<4.5:
        g=n-24; u=[0,.0,.09,.19,.30,.42,.54,.66,.78,.89,1.0,1.12][g]                    # 3.0 he leans to both sides, then he goes to both
        for i,sg in((3,-1),(4,1)):
            if g<2: q=LEFT if sg<0 else RIGHT; q={**q,'torso':(q['torso'][0]*(3+5*g),0,q['torso'][2]),'hips':(q['hips'][0]-3*sg*-1*g,0,q['hips'][2]),'head':(q['head'][0],-4,q['head'][2]*.7)}; o[i]=dict(x=sg*(.05+.10*g),y=START[1],turn=180+sg*10*g,thick=1,pose=q,face='look',hands=('open','open'))
            else: x=.15+(DX-.15)*min(u,1); y=START[1]+(DY-START[1])*u**1.15; o[i]=dict(x=sg*x,y=y+.05*(u>=1),turn=180+sg*(44 if u<.85 else 14),thick=1,pose=walk(g*.5+(.5 if sg>0 else 0)),face='look',hands=('open','open'))
            if u>1: o.pop(i)
    if t>=4.5:
        for i in range(7):
            k=i-3; x,y=SPOT[i]; a=n-round(COME[i]*8); b=None if GO[i] is None else n-round(GO[i]*8)
            if a<0 or(b is not None and b>0): continue
            if a==0 or b==0: lines.append((x,y)); continue
            hx,hy=SPOT[3]; to=0 if k==0 else -math.degrees(math.atan2(hx-x,y-hy)); j=abs(k)-1                # to: he turns towards the one in the middle
            if k:
                nb={0:-.42,1:.50,2:-.40}[j]                                                        # first each looks at a neighbour, not all at the same
                L_=LOOK[j] if k<0 else mir(LOOK[j]); B_=BOW[j] if k<0 else mir(BOW[j]); m=n-47; ps=L_ if m<0 else lerp(L_,B_,.55) if m==0 else B_
                turn=to*.55 if m<0 else to*.80; f=['curious','wonder','look'][j] if m<0 else ['calm','happy','calm'][j]; h=('open','open')
            else:
                ps=seq(n,[(0,STARE),(6.125,ME),(6.625,MEB),(7.125,HIS),(8.25,ALONE)]); f='shock' if t<6.125 else 'curious' if t<7.125 else 'happy' if t<8.25 else 'look'; turn=0; h=('open','open') if not 6.125<=t<7.125 else ('open','relaxed')
            th=1.
            if a==1: turn,th=turn+72,.05
            elif a==2: turn,th=turn+30,.45
            if b==-1: turn,th=turn-72,.05
            o[i]=dict(x=x,y=y,turn=turn,thick=th,pose=ps,face=f,hands=h)
    return o,lines
