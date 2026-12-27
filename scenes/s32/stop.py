"""s32, 7a and 7b: everything stops, the faces change, the chain folds itself up (clap, clap, clap), the last one hides behind him.
The page, the garlands and the first picture are scenes/s31/lastpage.py (LP)."""
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','s31'))
from kit import *
from kit.flow import *
from kit import flow as FL, gags, chaosfool as CF, paperdevil as PD, tear as TR
import lastpage as LP
import numpy as np, skia
F0=float(__import__('re').search(r'(?m)^DUR=([\d.]+)',open('scenes/s31/scene.py',encoding='utf8').read())[1]); NEAR=1.625; FEAR=2.0; FOLD=2.625; LAND=FOLD+1.25; TURN=4.375; B0=5.
def setup(S):
    LP.setup(S); gags.setup(S,'goose nest broom door queue sow')
def dawn(S,k):
    """a gold light from above and behind: something is coming"""
    if k>0: S.shader('uniform float k; vec4 image(vec2 p){ float d=length((p-vec2(0.,1.5))*vec2(.55,1.)); float a=exp(-d*d*1.1)*k; return vec4(vec3(1.20,.62,.14)*a,0.); }',dict(k=float(k)),blend='add')
STARX,STARY=858.,-190.; HIT=.75
def small7a(S,t,p):
    """the only ones who still move: a star, the broom, the goose, the egg, a card (chaos_plan K1 to K4). Screen places"""
    S.camera(0,0,0,1); kw=dict(bright=1.12); im='assets/cut/s13/parts/star.png'
    if t<HIT:
        u=prog(t,.125,HIT); at=lambda u:(lerp(520,STARX,u),lerp(-640,STARY,max(0,u)**2)); S.points([at(max(0,u-.02*i)) for i in range(1,14)],np.array([34-2.4*i for i in range(1,14)]),(1.5,.95,.3,.55),blend='add'); S.points([at(u)],np.array([92.]),(1.9,1.5,.8,1.),rot=300*u,img=S.tex(im))
    elif p<1.375: S.points([(STARX,STARY)],np.array([80.]),(1.8,1.4,.7,1.),rot=300+pick(p-HIT,[(0,0),(.125,14),(.25,5)]),img=S.tex(im))
    bs=pick(p,[(0,'wait'),(.75,'look'),(.875,'left'),(1.125,'right'),(1.375,'under')]); gags.broom(S,lerp(1060,900,prog(p,.25,.7)),-96,176,t,bs,u=clamp((p-1.375)/.25) if bs=='under' else None,flip=True,**kw)
    gags.goose(S,1040-330*p,534,150,t,'walk',flip=True,**kw); gags.nest(S,lerp(-1030,-872,smooth(prog(p,.05,.45))),66,104,t,'crack',u=clamp((p-.125)/1.1),**kw)
    if t<1.25: gags.card(S,-872+14*math.sin(p*2),lerp(-600,-190,prog(t,0,1.25)),64,t,i=1,**kw)
    else: S.sprite('assets/cut/s18/card1.png',-876,-186,h=64,rot=84,sy=.55,shadow=.4)
def still(S,t):
    LP.last(S,t+F0); small7a(S,t,step(t))
ROWS=((0,170,440,12,.66,.30),(0,330,560,9,.84,.13),(0,640,740,8,1.,0.))      # shift, ground, height, number, bright, haze
def faces(S,t):
    """near: he among them. All grin; then all at once are afraid and look past him. Nothing else moves"""
    p=step(t); fear=p>=FEAR; j=pick(p-FEAR,[(-9,0.),(0,1.),(.125,-.4),(.25,0.)]); S.camera(lerp(-6,6,prog(t,NEAR,FOLD)),0,0,lerp(1.,1.045,prog(t,NEAR,FOLD))); f='fear' if fear else 'glee'
    S.sprite(S.lp_page,0,80,w=3300*1.5,tint=(.6,.5,.45),sat=.7); T=TR.tear(S,0,-140,560,t+F0,grow=.8,reach=2.4,ring=0.,arc=0.,amb=(.7,.55,.48),white=.05)
    def row(i):
        sx,y,h,n,br,hz=ROWS[i]; PD.row(S,sx,y-26*j*(1,.8,1.2)[i],h,n,LP.END,act='stop',face=f,fold=15,bright=br*(1. if fear else 1.04),flat=hz,flatcol=(.36,.22,.40),wrong=3 if i==2 else None,shadow=.5)
    with S.group(keep=True) as g:
        row(0); row(1)
        CF.fool(S,0,640,980,LP.END+(p-NEAR)*.001,'WRAPPED','shock',look=None if p<FEAR+.25 else 'up',rot=0,q=dict(head=-4 if p<FEAR+.25 else 6),shake=0,wind=.1)
        row(2)
    TR.lit(S,g,T,k=.8,amb=(1.06,1.03,1.02),rim=5.,dark=.10); dawn(S,.35*smooth(prog(t,FEAR,FOLD))); LP.post(S)
def flee(S,b):
    def fn(T):
        L=LP.hell(); FL.rings(S,b,S.lpS,LP.HX,LP.HY,rate=70,life=2.0,h=(14,70),spread=(1.1,2.6),black=(0,1),light=L,seed=9,keep=(LP.TX_,150,330),shadow=.3,stop=LP.END)
        for i,A in enumerate(LP.ARMS): FL.stream(S,b,S.lpC[i],A,rate=4.2,speed=2.3,air=True,light=L,seed=i+3,part=[(LP.TX_,200,430)],shadow=.6,edge=.2,stop=LP.END)
    return fn
def folds(S,t):
    p=step(t); c=PD.claps(p-FOLD,(60,24,8,1),every=.5); f=(c.open-1)/59.; e=smoother(prog(t,FOLD,4.1)); cam=(30,lerp(150,340,smoother(prog(t,LAND-.05,LAND+.4))),math.exp(lerp(math.log(.66),math.log(.98),e)),0.)
    b=LP.END+max(0.,p-FOLD-.25)*1.5; alone=p>=LAND-1e-6; n=lambda N:int(round(N*f)); g_=smooth(prog(t,3.2,B0)); fl=flee(S,b)
    def behind(T):
        if g_>0: S.points([(LP.HX,LP.HY-60)],np.array([[2100.,1700.]])*(.5+.5*g_),(1.05,.42,.02,.50*g_),blend='add')
        fl(T)
    if alone: kw=dict(lift=0,fool=False,tower_=0,rings_=0,frame=0,border=0)
    else: kw=dict(wrap=n(LP.N['wrap']),tower_=n(LP.N['tower']),rings_=f,frame=n(LP.N['frame']),border=n(LP.N['border']),fool=dict(look='up') if c.landed<1 else dict(pose='HEAD',look='up'))
    T=LP.scene(S,t+F0,LP.END,act='stop',face='fear',cam=cam,crowd=0,near=0,jokes=False,run=False,behind=behind,**kw)
    gags.door(S,800,880,185,t,'down',u=clamp((p-2.875)/1.6),flip=True); gags.queue(S,[(-420,868),(-880,850)],84,t,'turn',n=8,u=clamp((p-3.0)/1.4))
    if alone:
        x,y,h=LP.TX_,LP.FY,LP.FH; u=p-LAND; q=CF.play(t,[(0,'WRAPPED'),(LAND,'SPLIT',1),(LAND+.25,'LOOK'),(TURN,'BACK',1)])[0]; back=q.get('back',0); i=int(u*8+.01)
        with S.group(keep=True) as g:
            LP.tower(S,'back')
            CF.fool(S,x,y,h,t,{**q,'gap':.5},'shock' if u<.5 else 'wonder',look=None if back else 'up',comp='R')
            dx=[-300,-300,-300,-300,-270,-215,-165][min(i,6)]; dy=[24,24,24,24,26,28,28][min(i,6)]
            if i<6: PD.devil(S,x+dx,y+dy,LP.LH*1.15,t,act='stop' if i<2 else 'cower' if i<4 else 'walk',face='wrong' if i<2 else 'fear',flip=i>=4,fold=16)
            else: PD.devil(S,x-120+(4 if int(p*8)%2 else 0),y+30,LP.LH*1.15,t,act='cower',face='fear',rot=5,fold=18)
            LP.tower(S,'front')
        TR.lit(S,g,T,k=.8,amb=(1.08,1.04,1.02),rim=5.,dark=.10)
    S.shake=(c.shake[0]*.8,c.shake[1]*.8); dawn(S,lerp(.22,.60,g_))
