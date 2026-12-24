import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
from kit.page import *
from kit.page import A
from moves import *
DUR=20.
def setup(S): S.bg=S.tex('research/raw/book/table_wood_worn.jpg'); S.old=S.tex('research/raw/book/page_landscape_james_acanthus.jpg'); S.nob=S.tex('research/raw/book/page_noble_3r_calendar.jpg')
def draw(S,t):
    S.sprite(S.bg,0,0,w=2400,bright=.5); f=t%1; s=.4655; y=-PAGE_DY*s
    if t<1: page(S,'ivy',0,y,s,shadow=.5)
    elif t<2: page(S,'full',0,y,s,shadow=.5)
    elif t<3: page(S,'full',900,-560,1.,shadow=.5)
    elif t<4: page(S,'ivy',900,-560,1.,shadow=.5)
    elif t<5:                       # holes at many sizes
        page(S,'bare',0,0,1.05)
        for i,(x,y,r,q) in enumerate([(-820,-380,14,0),(-700,-380,40,0),(-520,-380,40,.5),(-300,-360,90,0),(20,-330,120,.3),(420,-300,150,.6),(-600,200,260,1.),(150,240,200,.45)]): hole(S,x,y,r,t,q,seed=i+3)
        hole(S,650,200,230,t,1.,light=(.93,.89,1.),seed=22)
    elif t<6: page(S,'ivy',0,0,1.05); hole(S,0,0,430,t,1.,light=(.93,.89,1.),seed=5); rays(S,0,0,430,k=.8)
    elif t<7: page(S,'bare',0,0,1.05); hole(S,0,0,900,t,1.,seed=5)
    elif t<8:                       # mending
        page(S,'bare',0,0,1.05)
        for i,(x,y,sl,k) in enumerate([(-600,-260,.5,0),(0,-260,.93,0),(600,-260,.94,.42),(-600,220,.96,.75),(0,220,1,1)]):
            hole(S,x,y,190,t,.8,seed=5,slit=sl,ang=-20)
            if k: e=seam(S,seam_points(x,y,190,-20),k)
        thread(S,[(330,330),(480,260),(560,330),(500,400),(440,330),(620,220),(800,300),(900,200)])
        dimple(S,700,430,120,1)
    elif t<9:                       # the border sucked away
        with S.group(keep=True) as g:
            S.sprite(S.bg,0,0,w=2400,bright=.5); page(S,'ivy',0,y,s,shadow=.5,suck=(100,60,f)); hole(S,100,60,60+260*f,t,f,light=(.93,.89,1.))
        buckle(S,g,100,60,f,t,60+260*f); rays(S,100,60,60+260*f,k=f)
    elif t<10: page(S,'full',0,y,s,shadow=.5,k=f,red=900)
    elif t<11:                      # beside the real thing
        S.sprite(S.old,-480,0,h=1500); 
        with S.group() as g: page(S,'full',1280,-330,.62)
    elif t<12:                      # perches
        V=page(S,'full',0,y,s,shadow=.5)
        for i in range(len(V.perches)): p=V.perch(i,0,y,s); S.points([(p['x'],p['y'])],22,(2,0,1,1) if p['kind']=='scroll' else (0,1.4,2,1))
    elif t<13: page(S,'bare',0,0,1.05); leaves(S,gust(S,f*5,46),shadow=.35); 
    elif t<14:                      # a free vine on bare skin, half grown and whole; sprigs
        page(S,'bare',0,0,1.05); V=vine(S,[(-900,330),(-560,120),(-160,300),(260,120),(620,300),(900,160)],keys(f,[(0,0.),(.9,1.)]),seed=6,width=380,red=500,rooms=3)
        for i,n in enumerate(('ivy_a','ivy_b','ivy_c','acanthus_a','acanthus_b')): S.sprite(A+f'sprig_{n}.png',-760+i*370,-300,h=300 if n[-1]!='c' else 200,shadow=.4)
        for q in V.perches:
            if q['k']<=f: pass
    elif t<15:                      # the hole in the bare page, wind in it
        with S.group(keep=True) as g: page(S,'bare',0,0,1.05); hole(S,-60,60,250,t,.9,seed=11)
        buckle(S,g,-60,60,.25,t,250,wind=.8); leaves(S,spiral_in(S,f,60,at=(-60,60),r=250))
