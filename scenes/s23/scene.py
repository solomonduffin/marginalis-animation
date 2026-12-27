"""s23 November, the yard. The November page of the Spinola Hours, alive for eight and a half seconds.
Everybody works in his own rhythm. One event: three pigeons come down to pick in the straw beside the man in blue; his next blow is a hard one and falls right beside them: up they go, and all the others with them, once round the yard and home. Only the two men stop and look. Then they strike on; the white pigeon is in the straw again, and this time it stays.
This file is the timing; the picture itself is yard.py (s28 uses it too). What is heard is in NOTES.md."""
import os,math,importlib.util as iu
from kit import *
_s=iu.spec_from_file_location('yard23',os.path.join(os.path.dirname(os.path.abspath(__file__)),'yard.py')); Y=iu.module_from_spec(_s); _s.loader.exec_module(Y); nr=Y.nr
DUR=8.5; HARD=3.75
HITS=[(.75,'blue'),(1.5,'red'),(2.25,'blue'),(3.0,'red'),(3.75,'blue'),(6.25,'blue'),(7.0,'red'),(7.75,'blue')]
FLAX=[.375,1.625,2.875,5.125,6.375,7.625]; BARN=[1.0,2.75,4.5,6.125,8.0]; FEED=[1.125,4.875,7.375]          # her strokes, his strokes, when the basket goes over
def setup(S): Y.setup(S)
CYC=('hit','rest','rest','rest','lift1','lift2','high','high','high','high2','high2','down')          # twelve poses: down, held; up, held
def drawing(p,who):
    if who=='blue':
        if p>=6.25: return CYC[nr(p,6.25)%12]
        if p>=5.75: return ('lift2','high','high2','down')[nr(p,5.75)]          # he has seen enough
        if p>=HARD: m=nr(p,HARD); return 'hitH' if m<3 else 'look1' if m<4 else 'look2' if m<6 else 'look3'          # the hard one: held; then his face goes up after them, one hand on his hat
        if p>=3.125: return 'down' if nr(p,HARD)==-1 else 'up'          # he takes a longer breath and goes up on his toes
        n=nr(p,.75); return 'high' if n<-2 else 'high2' if n==-2 else CYC[n%12]
    if p>=6.25: return CYC[nr(p,7.0)%12]
    if p>=HARD+.1: m=nr(p,HARD); return 'high' if m<3 else 'down' if m<4 else 'look1' if m<5 else 'look2' if m<6 else 'look3' if m<17 else ('look1','lift1','lift2')[m-17]          # it catches him with the tool in the air; then he shows them to the other: there!
    n=nr(p,1.5); return 'rest' if n<-8 else CYC[n%12]
def stroke(p,H,seq,rest):
    """seq: {poses from the blow: drawing}"""
    for h in H:
        n=nr(p,h)
        if n in seq: return seq[n]
    return rest
def state(p):
    q=Y.still(); q['red'],q['blue']='red_'+drawing(p,'red'),'blue_'+drawing(p,'blue'); q['birds']=p
    q['straw']=[(i,w,nr(p,t0),t0==HARD) for i,(t0,w) in enumerate(HITS) if 0<=nr(p,t0)<16]; q['shine']=.22+sum((.34 if h else .20)*(1-n/5.) for _,_,n,h in q['straw'] if n<5)
    q['flax']=stroke(p,FLAX,{-2:'back',-1:'mid',0:'hit',1:'low',2:'hit',3:'low',4:'mid'},'up'); q['tow']=min([nr(p,h) for h in FLAX if nr(p,h)>=0] or [99])
    q['barn']=stroke(p,BARN,{-3:'back',-2:'back',-1:'mid',0:'hit',1:'hit',2:'low',3:'low',4:'mid'},'up')
    q['fed']=stroke(p,FEED,{-1:1,0:2,1:2,2:3,3:2,4:2,5:3,6:2,7:2,8:3,9:1},0); q['slop']=next((nr(p,h) for h in FEED if 0<=nr(p,h)<9),-1)
    k=nr(p,0); q['hogs']=((0,.5,1,.6,1,.3)[k%6],(1,.4,.8,0,0)[(k+3)%5]) if k else (0,0)
    q['pigD']=('h0','h0','h1','h1','h1','h0','h0','h2','h3','h2')[k//2%10]; q['pigB'],q['pigA']=piglets(p,k)
    q['pigC']=pigC(p,k); q['rummage']=nr(p,RUM) if p>=RUM else -1
    return q
GO=.875; RUM=2.25
def piglets(p,k):
    """the two small ones: they are running as we come (as painted), stop on the far side of the yard, root there, and start aside when the pigeons go up"""
    FAR=(118,-140); o=[]
    for d,n in((0,'pigB'),(1,'pigA')):
        a=nr(p,0)-d; b=nr(p,4.0)-d*2; u=min(1.,max(0.,a/7.)); v=min(1.,max(0.,b/8.)); w=u; run=0<=a<7 or 0<=b<8; x,y=FAR[0]*w-(150*w if d else 0)+(30+40*d)*v,FAR[1]*w+(26*w if d else 0)-14*math.sin(math.pi*w)
        dr=('g0','g1','g2')[(k+d)%3] if run and k else ('g0' if d==0 else 'g2') if k==0 else ('h0','h1','h2','h1','h2','h2','h1','h0','h0')[(k+1+4*d)//2%9]
        o.append((x,y,1-.13*w,False if not 0<=b<4 else True,dr))
    return o
def pigC(p,k):
    x,y,s,l,d=Y.still()['pigC']; n=nr(p,GO)
    if n<-2: return x,y,s,l,('h0','h0','h1','h2')[k//2%4]
    if n<0: return x,y,s,l,'hu'          # he has smelt something
    if n==0: return x,y,s,-.62,'hu'
    if n<11: u=(n-1)/9.; return x-154*u,y-185*u,s*(1-.215*u),True,f't{(n-1)%4}'
    return x-154,y-185,s*.785,True,('h1','h2','h2','h1','h2')[(n-11)%5]
def draw(S,t):
    p=step(t); e=ramp(t,.4,DUR-.4,ease=lambda u:u*u*(3-2*u)); S.camera(8*e,3*e,44*e); Y.look(S); Y.yard(S,**state(p))
