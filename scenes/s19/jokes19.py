"""s19 version 3: the running jokes on the last page while the snail does its work. They are the persons of kit/gags.py and kit/paperdevil.py and stand where scene 18 left them (scenes/s18/jokes18.py: page() for the border, front() for the foot of the page, star() for the table). Page units.
 front(): the paper devil whose smile somebody has turned round, hand in hand with the red child; the umbrella on the snail's tail. star(), star3(): what the one with the broom left behind. ring(): the border goes round in 4 s, 32 poses, and closes exactly."""
import math
from kit import *
import numpy as np
import path as PT, margin as MG, kit.puppet as KPU
_rn=KPU.rnds
TAU=2*math.pi; GAL='assets/cut/s10/star05.png'; PAINTC=(.13,.27,.60)
STAR=(1842.,352.); STARB=((STAR[0]*MG.KT/2320)+.7112,.0172414-(STAR[1]-40)*MG.KT/2320)          # beside the page (page units, as scene 18 puts it there); the same place on the table (book units)
# the umbrella that fears rain
UX=[(0,-338.),(1.125,-306.),(1.25,-250.),(1.375,-190.),(1.5,-178.)]; UR=[(0,0.),(1.125,-7.),(1.25,-5.),(1.375,-7.),(1.5,8.),(1.625,0.)]          # it rides on the tail for three poses, slips off behind and stands on the branch
CALM=1.75          # it opens its eye; it stays open and still (round 1: nobody knew why it folded up)
TIP=(-321.,850.); FLOOR=1014.          # the point of the brush while it is up; the branch
FALL=[0.,4.,18.,44.,80.]          # how deep a drop has fallen, pose by pose
A_,B_=0.,.75          # the drop that hits the umbrella; the one that grows at the brush and falls when the umbrella has gone
def drops(S,p):
    """two drops of blue paint from his brush. The first lands on the umbrella; the second falls where it stood a moment ago"""
    def drop(y,k=1.,long=1.): S.points([(TIP[0],y),(TIP[0],y-5*k*long)],[(17*k,18*k),(8*k,20*k*long)],(.13,.30,.68,.97))
    i=int(round((p-A_)*8)); j=int(round((p-B_)*8))
    if 0<=i<len(FALL): drop(TIP[1]+FALL[i])
    if 0<=j<8: drop(TIP[1]+(0.,2.,4.,8.,24.,58.,106.,154.)[j],(.55,.75,.95,1.,1.,1.,1.,1.)[j],1.+.12*max(0,j-3))
    if p>=B_+1.: S.points([(TIP[0],FLOOR-3),(TIP[0]-16,FLOOR-8),(TIP[0]+19,FLOOR-9)],[(29,12),(7,6),(6,5)],(.15,.33,.72,.95))          # a blue spot on the branch
def umbrella(S,G,p,l=0.):
    x=float(pick(p,UX)); r=float(pick(p,UR)); y=1004.
    k=1. if p<CALM else .25; q=8.+(p+l)%2 if p<CALM else 10.25+p%1.5; G.umbrella(S,x,y,112,q,'hold',rot=r-(1-k)*1.6*(1 if int(step(q)*8)%2 else -1))          # eye shut, it trembles; then it looks, nearly still
    if p>=A_+.625: a=math.radians(r); S.points([(x+5-math.sin(a)*66,y-67),(x+13-math.sin(a)*62,y-62)],[(17,7),(5,11)],(*PAINTC,.92))          # the paint it has caught
def front(S,X,t):
    """before the child is painted"""
    p=step(t+1e-4); J=X.JK; l=step(S.lag+1e-4); J.wronghome(S,p+l); (p>0 or l>=MG.UPAT+.125) and drops(S,p); umbrella(S,J.G,p,l)
def star(S): S.sprite(GAL,*STAR,w=52.,rot=17,bright=.62,shadow=.5,shadow_off=(3,5),shadow_blur=5)
def star3(S,P,t,size=88.):
    """the same star on the table of the 3D pictures: flat on the wood, in the light of the candle; it catches the light once, while nothing else moves"""
    w=size*MG.KT/2320/2; a=math.radians(-17); q=[]
    for v in(1,-1):
        for u in(-1,1): X=u*w*math.cos(a)-v*w*math.sin(a); Y=u*w*math.sin(a)+v*w*math.cos(a); q.append(PT.project(P,(STARB[0]+X,STARB[1]+Y,.004)))
    if any(z is None for z in q) or not -1000<q[0][0]<1000: return
    G=np.array([z[:2] for z in q],float).reshape(2,2,2); u=np.linspace(0,1,4); G=np.array([[(G[0,0]*(1-i)+G[0,1]*i)*(1-j)+(G[1,0]*(1-i)+G[1,1]*i)*j for i in u] for j in u]); g=math.exp(-((t-GLINT)/.16)**2); c=G.mean((0,1)); s=math.hypot(*(G[0,-1]-G[0,0]))
    S.mesh(GAL,G+np.array([2.6,3.4]),tint=(.02,.01,.01),opacity=.55); S.mesh(GAL,G+np.array([1.2,1.6]),tint=(.10,.06,.03)); S.mesh(GAL,G,tint=(.50+1.1*g,.35+.90*g,.19+.55*g),shade=np.linspace(1.35,.62,16).reshape(4,4))          # metal in the same low light as the wood: bright towards the candle, dark away from it
    if g>.02: S.points([c]*2,[(s*1.3,s*1.3),(s*3.2,s*3.2)],[(1.,.72,.36,.35*g),(1.,.62,.28,.14*g)],blend='add')
GLINT=8.62
# while the whole page stands each of the four large jokes does its one small thing, one after another (seconds after SHOW)
SHOW=5.125          # version 4: the second of the film at which the camera has the whole page and the four begin
SWING,GRIP,PEEP=.75,1.125,1.5; CHEW=('chewL','half','half','chewR','half','half','chewL'); WINK='assets/cut/s19/sun_wink.png'
SWG=(9.,16.,8.,-9.,-13.,-4.,4.); JOLT=((-8.,3.),(-15.,14.),(-15.,17.),(-6.,10.),(0.,3.))          # the lantern, pose by pose; the sow lifts her front, he bends down on her and holds on
def looks(X):
    """head: chews three times, its jaw goes down and up, then its mouth stays shut. Lantern: one wide swing that runs out. Sow: a jolt. Sun: opens one eye, looks, shuts it. Later in the scene they go on in their 4 s as scene 18 has them"""
    J=X.JK; he,la,su=J.bighead,J.lantern,J.offended; F=lambda S:step(getattr(S,'film',99.)-SHOW+1e-4); at=lambda f,a,q,z:q[int(round((f-a)*8))] if 0<=round((f-a)*8)<len(q) else z
    def head(S,x,y,p):
        f=F(S); n=at(f,0.,CHEW,'shut')
        if not 0<=f<2.: return he(S,x,y,p)
        o=S.sprite; S.sprite=lambda im,*a,**k:o(f'assets/cut/s28/lit/head_{n}.png',*a,**{**k,'anchor':(.5,.8*1454/1527 if n=='half' else .8)})          # the open picture is taller: its jaw hangs lower
        try: he(S,x,y,p)
        finally: del S.sprite
    def lantern(S,x,y,p):
        r=at(F(S),SWING,SWG,None)
        if r is None: return la(S,x,y,p)
        o=S.sprite; S.sprite=lambda im,*a,**k:o(im,*a,**{**k,'rot':r} if 'lantern' in str(im) else k)
        try: la(S,x,y,p)
        finally: del S.sprite
    def sun(S,x,y,h,t):
        f=F(S)
        if not 0<=f<2.5: return su(S,x,y,h,t)
        o=S.sprite; S.sprite=lambda im,*a,**k:o(im if 'sun2_a' not in str(im) else WINK if PEEP<=f<PEEP+.5 else 'assets/cut/s05/sun2_asleep.png',*a,**k)
        try: su(S,x,y,h,t)
        finally: del S.sprite
    J.bighead,J.lantern,J.offended=head,lantern,sun; K=J.KG; sow=K.sow
    def jolt(S,x,y,h,t,*a,**k):
        q=at(F(S),GRIP,JOLT,None)
        if q is None: return sow(S,x,y,h,t,*a,**k)
        P,R=K._P(S,K.A+'sow'),K._P(S,K.A+'rider'); fx=K._fx(h,dict(bright=k.get('bright',1.))); H=h*.98; o=dict(root=(q[0],0,0)); M=P.solve(x,y,H,o,flip=True,seed=4,t=t); P.draw(x,y,H,t=t,pose=o,flip=True,seed=4,**fx); sx,sy=P.point(M,'body',330,62); R.draw(sx,sy+h*1.02*.20,h*1.02,t=t,pose=dict(head=q[1]*.9),flip=True,rot=-q[0]*1.3-q[1]*.6,seed=4,**fx)
    J.page.__globals__['G'].over['sow']=jolt
def bake_wink():
    """the sun of scene 5 asleep, with one eye of the waking one -> WINK"""
    from PIL import Image,ImageDraw,ImageFilter; B='assets/cut/s05/sun2_%s.png'; a,b=[Image.open(B%n).convert('RGBA') for n in('asleep','awake')]; m=Image.new('L',a.size,0); ImageDraw.Draw(m).ellipse((585,415,810,600),fill=255); a.paste(b,(0,0),m.filter(ImageFilter.GaussianBlur(8))); a.save(WINK)
def ring(X,P0):
    """the finished page of scene 18: who breathes to a sine that does not fit into 4 s gets a clock that goes to and fro and is back after 32 poses; the others keep theirs. At the cut (P0) both clocks show the same time and run equally fast"""
    G=X.JK.G; w=lambda t:P0+.64*math.sin(TAU*(step(t)-P0)/4)
    class Ring:
        over={}
        def __getattr__(s,k):
            f=s.over.get(k) or getattr(G,k); return (lambda S,x,y,h,t,*a,**q:f(S,x,y,h,w(t),*a,**q)) if k in('longneck','knitter','sow') else f
    X.JK.KG=G; X.JK.page.__globals__['G']=Ring(); st,po=X.JK.stage,X.VA.poet; X.JK.stage=lambda S,p,vt:st(S,p,w(vt)); X.VA.poet=lambda N,t,*a,**q:po(N,w(t),*a,**q); v=X.VA.valley; re=v.reeds; v.reeds=lambda S,t,cx:re(S,w(t),cx)          # the goose and her family; the man in blue; the reeds
    looks(X)
    f=X.fullpage
    def full(S,t,*a,**q):
        KPU.rnds=lambda a_,b_,seed,k,*z:_rn(a_,b_,seed,round((k-P0)%4,3),*z)          # the small tremble of the hand, too, comes again after 32 poses
        try: return f(S,t,*a,**q)
        finally: KPU.rnds=_rn
    X.fullpage=full
