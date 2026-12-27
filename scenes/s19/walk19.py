"""The way of the snail out of the page and round on the table (version 3, round 1), pure functions of the OLD clock (scene.OT turns film time into it). One body for both snails: the paper one (margin.py bends the puppet along it) and the living one (book3d19.py, mode s19snail, bends the 3D model along it), so that they lie exactly on each other while the edge of the leaf turns one into the other.
Local places of the body: pixels of the drawing. fwd = (1127 - px) forward from the foot point, up = (685 - py)."""
import math,numpy as np
import path as PT, clock19 as CK, pull19 as QP
KT=1.079779; K_=1.685e-4; CRAWL=4.75; REST=6.; LIVE=6.; W0,W1=6.5,10.; TJ=QP.TJ; HEND=557.5          # it starts down; stands on the wood; from here on it moves smoothly, 24 pictures a second; it walks round
PXA=1127.; PXH=230.; PXS=1150.          # foot point; from here forward (the head) the body does not bend; where the shell sits
def bk(x,y): return np.array([.7112+x*KT/2320,.0172414-(y-40.)*KT/2320])          # page units -> table (book units)
def tab(a): return np.array([(a[0]-.7112)*2320/KT,40.+(.0172414-a[1])*2320/KT])
by=lambda x:1022-20*math.sin((x+500)/330.)+.000045*x*x
PG=[(560,by(560)+4),(430,by(430)+4),(320,by(320)+4),(205,1020),(140,1040),(96,1085),(74,1150),(60,1230),(34,1310),(-20,1362),(-100,1384),(-190,1390),(-300,1392),(-420,1394),(-560,1395)]          # along the branch, down the foot of the page, over the edge, and level on the wood: the whole body lies there before it looks back
_e=np.array([math.cos(math.radians(31)),math.sin(math.radians(31))]); END=np.array([.55-1.10*_e[0]+.80*_e[1],-1.10*_e[1]-.80*_e[0]])+.0291*_e          # where the modelled snail stands (book3d19.SNP)
WX=[(W0,.5893),(7.,.520),(7.5,.355),(8.,.17),(8.5,.07),(9.,.015),(9.4,-.005),(TJ-.04,float(END[0]))]; WY=[(W0,-.6116),(7.,-.627),(7.5,-.668),(8.,-.722),(8.5,-.815),(9.,-.960),(9.4,-1.09),(TJ-.04,float(END[1]))]          # where it stands and when: always in the picture of the moving camera (pull19.py)
def _spl(Q,n=40):
    P=np.array(Q,float); q=[P[0]*2-P[1],*P,P[-1]*2-P[-2]]; o=[]
    for i in range(len(P)-1):
        a,b,c,d=q[i:i+4]; u=np.linspace(0,1,n,endpoint=i==len(P)-2)[:,None]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    o=np.vstack(o); return np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))],o
CL,CP=_spl([bk(*p) for p in PG]); d_=np.gradient(CP,axis=0); TH=np.unwrap(np.arctan2(d_[:,1],d_[:,0])); TH+=2*math.pi*round((math.pi-TH[60])/(2*math.pi))
_k=np.ones(25)/25; TH=np.convolve(np.r_[[TH[0]]*12,TH,[TH[-1]]*12],_k,'valid')
def _near(p): i=int(np.argmin(np.hypot(*(CP-np.asarray(p)).T))); return float(CL[i])
L0=_near(bk(205,1019)); L1=_near(bk(-262,1391))
def step8(t): return math.floor(t*8+1e-4)/8
def clk(t): return step8(t) if t<LIVE else t
def length(t): return L0+(L1-L0)*float(np.interp(t,[CRAWL-.125,CRAWL,CRAWL+.125,CRAWL+.25,REST-.25,REST-.125,REST],[0,.045,.12,.215,.90,.97,1.]))
def head(t):
    """its heading on the table: along the foot of the book, a little towards us, then round, away from us, until it looks at the book"""
    return math.radians(PT.spline(t,[(W0,184.),(7.6,196.),(8.5,206.),(8.9,196.),(9.62,31.),(12.,31.)]))
def height(t):
    """size of the drawing (page units, whole rig 1540 px): it grows while it comes nearer to us, and is as large as the modelled one at the end"""
    a=208*(1+.26*PT.sm((t-5.)/1.)); return a+(HEND-a)*PT.sm(PT.pr(t,W0,9.4))
def scale(t): return height(t)*KT/(1540*2320*K_)
def roll(t):
    """how far it lies on its side for the eye that looks straight down (90: we see it from the side); it rights itself while the eye comes down. In radians"""
    return math.radians(90-34*PT.sm(PT.pr(t,5.875,7.3)) if t<7.5 else 56*(1-PT.sm(PT.pr(t,7.5,8.95))))
def spine(t):
    """middle line of the body: fwd (px) -> place on the table, direction. Returns arrays f, Q, T and the side it turns to us (1 before the turn, -1 after)"""
    l=length(min(t,W0)); s=scale(t)*K_; f=np.linspace(-1700,1950,147); g=np.minimum(f,PXA-PXH); t0=float(np.interp(l,CL,TH)); k=float(np.interp(t,[CRAWL-.125,CRAWL,CRAWL+.125,CRAWL+.25],[0.,.35,.72,1.])); m=math.radians(62); d=np.interp(l+g*s,CL,TH)-t0; d=k*m*np.tanh(d/m); th=t0+d; a=np.array([np.interp(l,CL,CP[:,i]) for i in(0,1)]); sd=1
    if t>W0:
        w=PT.sm(PT.pr(t,W0,7.3)); h=np.array([head(t+.16*v/1000.) for v in g]); th=th*(1-w)+h*w; a=np.array([PT.spline(t,WX),PT.spline(t,WY)]); sd=1 if head(t)>math.pi/2 else -1          # the front goes first, the tail follows
    st=np.stack([np.cos(th),np.sin(th)],1)*(f[1]-f[0])*s; c=np.vstack([[0,0],np.cumsum((st[1:]+st[:-1])/2,0)]); c=c-np.array([np.interp(0.,f,c[:,i]) for i in(0,1)])+a; return f,c,np.stack([np.cos(th),np.sin(th)],1),sd
def turned(t): return PT.sm(PT.pr(t,8.8,9.15))*(1-PT.sm(PT.pr(t,9.35,9.8)))
def reach(u): u%=1; return (u/.45)**2*(3-2*u/.45) if u<.45 else 1. if u<.6 else 1-((u-.6)/.4)**2*(3-2*(u-.6)/.4)
def hello(t): return PT.sm(PT.pr(t,5.8,6.08))*(1-PT.sm(PT.pr(t,6.42,6.75)))          # it lifts its head and looks up at the Fool
def life(t):
    """how the 3D model holds itself (book3d19.snailpose has the names), before the join"""
    go=1. if t<REST-.13 or W0<t<W1 else 0.; k=reach((t-CRAWL)*2)*go; w=math.sin(2*math.pi*2*(t-CRAWL)); h=hello(t); tn=turned(t); sd=spine(t)[3]; g=np.array([-.72*sd,-.10,.68]); g=g*(1-h)+np.array([-.22,.86,.46])*h; bl=6.62<=t<6.72 or 8.12<=t<8.22
    return dict(a=.06*k+.50*h+.03*math.sin(t*1.3),b=.22*tn*sd,f=.0055*k,d=0.,h1=1.,h2=1.,s=.05*w*go,c=t*9.*go,e=(.10*math.sin(t*2.1),-.09*math.sin(t*1.6+1)),g=g/np.linalg.norm(g),blink=bl)
TIMES=[4.875+i/8 for i in range(9)]+[k/24 for k in range(144,180)]+[QP.OTF[k]/24 for k in range(QP.SEG0,QP.SEG0+QP.SEGN)]
def key(t): return round(clk(t)*2400)          # the name of the file
# ---- from the edge of the leaf on: where paper turns to flesh. A line across the body, through the place where its way crosses the edge
ie=int(np.argmax([tab(c)[1]>=1240. and i>60 for i,c in enumerate(CP)])); EX_,EY_=tab(CP[ie])
def front(t):
    """x, y of the crossing, the direction in which it is flesh (page units, y down), and how far the line has moved back over the tail"""
    th=float(np.interp(length(t)-95*KT/2320,CL,TH)); th=th if t>CRAWL else TH[ie]; k=PT.sm(PT.pr(t,5.2,5.6)); th=TH[ie]*(1-k)+th*k; return EX_,EY_,math.cos(th),-math.sin(th),460*PT.sm(PT.pr(t,5.9,6.3))
def ground(t): return 1240.-520*PT.sm(PT.pr(t,5.95,6.45))          # above this line its shadow does not fall yet (there is the page)
# ---- the last part, on the table: from the join on. Table places as in book3d19.tb(), heading in degrees (0: along the foot of the closed book, 90: away from us)
A0=(-1.10,-.80,0.); A1=(-1.13,-.60,14.); A2=(-1.100,-.362,33.)          # where it watches; nearer, while the board falls; at the corner of the book, its mouth touches it (snailgeo.py kiss())
def _go(t,a,b): return PT.sm(PT.pr(t,a,b))
def stand(t):
    u=_go(t,10.35,11.35); w=_go(t,12.12,12.95); return tuple(a+(b-a)*u+(c-b)*w for a,b,c in zip(A0,A1,A2))
def late(t):
    """how it holds itself from the join on (old clock): it watches the board come over, ducks at the thud (11.5), comes up, goes to the book, lays its mouth to it with its eyes shut (13.0 to 13.65), looks at the candle, draws breath (14.12), blows (14.55), lies down"""
    g_=_go; i=g_(t,11.50,11.58); duck=i*(1-g_(t,11.88,12.16)); h1=1-i*(1-g_(t,11.92,12.10)); h2=1-i*(1-g_(t,12.0,12.2)); ki=g_(t,12.76,13.02)*(1-g_(t,13.66,13.86)); ca=g_(t,13.76,14.04); br=g_(t,14.12,14.42)*(1-g_(t,14.55,14.64)); bl=g_(t,14.55,14.65)*(1-.7*g_(t,14.98,15.2)); bed=g_(t,15.22,15.6); go=max(4*x*(1-x) for x in(PT.pr(t,10.35,11.35),PT.pr(t,12.12,12.95)))
    wt=g_(t,10.2,10.4)*(1-g_(t,11.2,11.45)); g=np.array([.80,-.02,.62]); mx=lambda a,b,u:a*(1-u)+np.array(b)*u; g=mx(g,[.62,.55,.55],wt); g=mx(g,[.55,.66,.52],ca); g=mx(g,[-.1,-.45,.9],bed); k=1-bed
    return dict(a=.03*math.sin(t*1.25)*(1-ki)*k+.10*wt+.05*ki+.24*ca*k+.17*br-.17*bl-.24*bed+.05*go*reach(t*2),b=(.10*math.sin(t*.7)*(1-g_(t,10.04,10.4))+.62*ca)*k,f=.050*ki-.050*br+.062*bl,d=max(duck,.5*bed),h1=h1*(1-.6*bed),h2=h2*(1-.6*bed),s=.05*br-.05*bl+.10*duck+.04*go*math.sin(t*12.6),c=t*9.*(1. if go>0 else 0.),e=(.05*math.sin(t*1.9)+.20*bl-.14*br+.10*ki,.05*math.sin(t*1.5+1)+.20*bl-.14*br+.10*ki),g=g/np.linalg.norm(g),blink=13.04<=t<13.68 or 10.95<=t<11.02 or t>15.4)
def lateframes():
    """film frame -> (file, old time of the room, old time of the snail). A picture that is the same as the one before is not made again; from 12.1 on, on twos where the room stands still"""
    o={}; seen={}
    for k in range(QP.SEG0+QP.SEGN,384):
        t=QP.OTF[k]/24; f=QP.frame(round(t*24)/24); q=t if t<13. else math.floor(t*12+1e-4)/12; q=min(q,15.65); y=(f,round(q,3)); seen.setdefault(y,k); o[k]=(seen[y],f/24,q)
    return o
