from kit import *
from kit.page import *
DUR=20.
def setup(S): S.bg=S.tex('research/raw/book/table_wood_worn.jpg'); S.old=S.tex('research/raw/book/page_landscape_james_acanthus.jpg')
def draw(S,t):
    S.sprite(S.bg,0,0,w=2400,bright=.5); f=t%1
    if t<1: page(S,'ivy',0,-PAGE_DY*.4655,.4655,shadow=.5)
    elif t<2: page(S,'full',0,-PAGE_DY*.4655,.4655,shadow=.5)
    elif t<3: page(S,'full',900,-560,1.,shadow=.5)
    elif t<4: page(S,'ivy',900,-560,1.,shadow=.5)
    elif t<5:                       # holes at many sizes
        page(S,'bare',0,0,1.05)
        for i,(x,y,r,q) in enumerate([(-820,-380,14,0),(-700,-380,40,0),(-520,-380,40,.5),(-300,-360,90,0),(20,-330,120,.3),(420,-300,150,.6),(-600,200,260,1.),(150,240,200,.45)]): hole(S,x,y,r,t,q,seed=i+3)
        hole(S,650,200,230,t,1.,light=(.93,.89,1.),seed=22)
    elif t<6: page(S,'bare',0,0,1.05); hole(S,0,0,900*.5,t,1.,light=(.93,.89,1.),seed=5)
    elif t<7: page(S,'bare',0,0,1.05); hole(S,0,0,900,t,1.,seed=5)
    elif t<8:                       # mending
        page(S,'bare',0,0,1.05)
        for i,(x,y,sl,k) in enumerate([(-600,-260,.5,0),(0,-260,1,0),(600,-260,1,.42),(-600,220,1,.75),(0,220,1,1)]):
            hole(S,x,y,190,t,.8,seed=5,slit=sl,ang=-20)
            if k: e=seam(S,seam_points(x,y,190,-20),k)
        thread(S,[(330,330),(480,260),(560,330),(500,400),(440,330),(620,220),(800,300),(900,200)])
        dimple(S,700,430,120,1)
    elif t<9: page(S,'ivy',0,-PAGE_DY*.4655,.4655,shadow=.5,suck=(100,60,f)); hole(S,100,60,60+260*f,t,f,light=(.93,.89,1.))
    elif t<10: page(S,'full',0,-PAGE_DY*.4655,.4655,shadow=.5,k=f)
