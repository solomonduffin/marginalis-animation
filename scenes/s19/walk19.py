"""The way of the snail out of the page and round on the table (version 3, round 1), pure functions of the OLD clock (scene.OT turns film time into it). One body for both snails: the paper one (margin.py bends the puppet along it) and the living one (book3d19.py, mode s19snail, bends the 3D model along it), so that they lie exactly on each other while the edge of the leaf turns one into the other.
Local places of the body: pixels of the drawing. fwd = (1127 - px) forward from the foot point, up = (685 - py)."""
import math,numpy as np
import path as PT, clock19 as CK, pull19 as QP
KT=1.079779; K_=1.685e-4; CRAWL=4.75; REST=6.; LIVE=6.; W0,W1=6.5,10.; TJ=QP.TJ; HEND=557.5          # it starts down; stands on the wood; from here on it moves smoothly, 24 pictures a second; it walks round
PXA=1127.; PXH=230.; PXS=1150.          # foot point; from here forward (the head) the body does not bend; where the shell sits
def bk(x,y): return np.array([.7112+x*KT/2320,.0172414-(y-40.)*KT/2320])          # page units -> table (book units)
def tab(a): return np.array([(a[0]-.7112)*2320/KT,40.+(.0172414-a[1])*2320/KT])
by=lambda x:1022-20*math.sin((x+500)/330.)+.000045*x*x
PG=[(560,by(560)+4),(430,by(430)+4),(320,by(320)+4),(205,1019),(122,1027),(54,1057),(8,1112),(-24,1182),(-58,1256),(-108,1326),(-182,1372),(-275,1390),(-372,1395)]          # along the branch, down the foot of the page, over the edge, level on the wood
_e=np.array([math.cos(math.radians(31)),math.sin(math.radians(31))]); END=np.array([.55-1.10*_e[0]+.80*_e[1],-1.10*_e[1]-.80*_e[0]])+.0291*_e          # where the modelled snail stands (book3d19.SNP)
WX=[(W0,.6265),(7.25,.545),(8.,.405),(8.6,.27),(9.,.17),(9.375,.075),(9.75,.035),(TJ-.04,float(END[0]))]; WY=[(W0,-.6025),(7.25,-.630),(8.,-.652),(8.6,-.652),(9.,-.668),(9.375,-.765),(9.75,-1.035),(TJ-.04,float(END[1]))]          # where it stands and when: always in the picture of the moving camera (pull19.py)
def _spl(Q,n=40):
    P=np.array(Q,float); q=[P[0]*2-P[1],*P,P[-1]*2-P[-2]]; o=[]
    for i in range(len(P)-1):
        a,b,c,d=q[i:i+4]; u=np.linspace(0,1,n,endpoint=i==len(P)-2)[:,None]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    o=np.vstack(o); return np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))],o
CL,CP=_spl([bk(*p) for p in PG]); d_=np.gradient(CP,axis=0); TH=np.unwrap(np.arctan2(d_[:,1],d_[:,0])); TH+=2*math.pi*round((math.pi-TH[60])/(2*math.pi))
_k=np.ones(25)/25; TH=np.convolve(np.r_[[TH[0]]*12,TH,[TH[-1]]*12],_k,'valid')
def _near(p): i=int(np.argmin(np.hypot(*(CP-np.asarray(p)).T))); return float(CL[i])
L0=_near(bk(205,1019)); L1=_near(bk(-182,1372))
def step8(t): return math.floor(t*8+1e-4)/8
def clk(t): return step8(t) if t<LIVE else t
def length(t): return L0+(L1-L0)*float(np.interp(t,[CRAWL-.125,CRAWL,CRAWL+.125,CRAWL+.25,REST-.25,REST-.125,REST],[0,.045,.12,.215,.90,.97,1.]))
def head(t):
    """its heading on the table: along the foot of the book, a little towards us, then round, away from us, until it looks at the book"""
    return math.radians(PT.spline(t,[(W0,184.),(7.6,196.),(8.5,206.),(8.9,196.),(9.62,31.),(12.,31.)]))
def height(t):
    """size of the drawing (page units, whole rig 1540 px): it grows while it comes nearer to us, and is as large as the modelled one at the end"""
    a=208*(1+.36*PT.sm((t-5.)/1.)); return a+(HEND-a)*PT.sm(PT.pr(t,W0,9.4))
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
    return dict(a=.06*k+.42*h+.03*math.sin(t*1.3),b=.22*tn*sd,f=.0055*k,d=0.,h1=1.,h2=1.,s=.05*w*go,c=t*9.*go,e=(.10*math.sin(t*2.1),-.09*math.sin(t*1.6+1)),g=g/np.linalg.norm(g),blink=bl)
TIMES=[4.875+i/8 for i in range(9)]+[k/24 for k in range(144,round(TJ*24))]
def key(t): return round(clk(t)*24)
