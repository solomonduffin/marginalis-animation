"""s18 version 2: the wind, the great ones who go home into the violet light, the little angel who stays. Page units.
 draw(S,t,p,inside): inside=True is called behind the torn edge (kit/tear.py, between), False in front of the page. Every one comes, hangs over the tear for a good second, goes in and gets small."""
import math,sys
from kit import *
from kit.motion import clamp,smooth
import numpy as np
import kit.page as KP
from timing import *
sys.path.insert(0,'scenes/s12'); sys.path.insert(0,'scenes/s13')
A='assets/cut/s18/'; VIO=(.62,.44,1.05)
def setup(S):
    from form import Form
    from angels import Angels
    import importlib.util; sp=importlib.util.spec_from_file_location('dm18g','scenes/t_drolleries/moves.py'); S.dm=importlib.util.module_from_spec(sp); sp.loader.exec_module(S.dm)
    S.form=Form(S); S.an=Angels(S); S.hell=Puppet(S,'assets/cut/cast/hellmouth'); [S.tex(A+n+'.png') for n in('giant_hand0','giant_hand1','giant_hand2','pyr_a','pyr_c','pyr_d','pyr_f','geometer')]
def row(p,R):
    """the last row that has begun: R=[(time, values...)]; None before the first"""
    q=[r for r in R if p>=r[0]-1e-6]; return q[-1][1:] if q else None
def deep(k): return dict(tint=tuple(lerp(1.,v,k) for v in VIO),bright=1.-.25*k)          # the deeper, the more violet
def flat(S,g,**fx): c=S.cam; S.layer_sprite(g,c[0],c[1],w=1920/c[3],**fx)          # a kept group as one sheet of paper, with its shadow
SH=dict(shadow=.42,shadow_off=(26,44),shadow_blur=26)
# ---------------------------------------------------------------- the hellmouth: x, y of the feet, height, turn, squash, how deep (-1 = still on the page)
H_=HELL
HM=[(H_,1080,500,620,0,1.,-1),(H_+.125,980,500,620,0,1.,-1),(H_+.25,860,500,620,0,1.,-1),(H_+.375,750,500,620,0,1.,-1),(H_+.5,660,500,620,0,1.,-1),(H_+.625,600,500,620,0,1.,-1),(H_+1.25,605,504,620,2,.88,-1),(H_+1.375,400,330,480,-10,1.06,-1),(H_+1.5,200,262,420,-20,1.03,-1),(H_+1.625,80,262,360,-14,1.,.25),(H_+1.75,40,250,250,-8,1.,.55),(H_+1.875,20,220,140,0,1.,.8),(H_+2.,10,190,60,0,1.,1.),(H_+2.125,0,0,0,0,1.,2.)]
def hell(S,p,ins):
    v=row(p,HM)
    if not v or v[5]>=2 or (v[5]>=0)!=ins: return
    x,y,h,r,sq,d=v; walk=p<H_+.7; q=S.dm.trot(p) if walk else dict(head=-14+3*math.sin(p*4),demon=(3,0,-6),woman=(-3,0,-4)) if p<H_+1.25 else dict(head=8,legL=22,legR=-22,legL2=-20,legR2=20,demon=(4,0,-20),woman=(-5,0,-16),manR=(3,0,-12)); fx=deep(d) if d>=0 else dict(shadow=.40,shadow_off=(8,14),shadow_blur=14,rim=.2)
    S.hell.draw(x,y,h,t=p,pose=q,face='calm' if walk else 'us' if p<H_+1.25 else 'shock',rot=r,squash=sq,seed=4,**fx)
# ---------------------------------------------------------------- the Form: x, y of the heart, stage units per scan pixel, arms open 0..1, deep
F_=FORM
FO=[(F_,0,-760,.162,1.,-1),(F_+.125,0,-520,.162,1.,-1),(F_+.25,0,-320,.162,1.,-1),(F_+.375,0,-170,.162,1.,-1),(F_+.5,0,-80,.162,1.,-1),(F_+.625,0,-50,.162,1.,-1),(F_+1.125,0,-40,.162,.72,-1),(F_+1.25,0,-10,.146,.40,-1),(F_+1.375,0,40,.140,.12,-1),(F_+1.5,0,82,.128,0.,-1),(F_+1.625,0,88,.105,0.,.2),(F_+1.75,0,100,.070,0.,.55),(F_+1.875,0,120,.036,0.,.85),(F_+2.,0,130,0,0,2.)]
def form(S,p,ins):
    v=row(p,FO)
    if not v or v[4]>=2 or (v[4]>=0)!=ins: return
    x,y,k,o,d=v; F=S.form; fx=deep(d) if d>=0 else {}
    with S.group(keep=True) as g:
        if o>0: F.wheel(x,y,k,o*1.2,0.,.08,.55,dict(bright=1.12,sat=1.15,**fx),dict(bright=1.02))
        F.body(x,y,k,**fx); F.part('breast',x,y-F.YH*k,k,**fx); F.part('hair',x,y-F.YH*k,k,**fx); F.heads(x,y,k,lambda r:1.,fx)
    flat(S,g,**(SH if d<0 else {}))
# ---------------------------------------------------------------- the giant's hand (scene 14): x, y of its middle, width, turn, picture, deep
CL_=CLOSE1; W_=WIDE1
HA=[(CL_+.25+.125*i,lerp(-1500.,330.,i/14.),-292+6*math.sin(i*.45),760,-3,0,-1) for i in range(15)]+[(W_-.125,2000,0,10,0,0,-1),(W_,-60,-60,860,0,0,-1),(W_+.375,-30,-40,860,3,1,-1),(W_+.5,0,20,600,6,2,-1),(W_+.625,0,60,560,8,2,-1),(W_+.75,0,80,430,10,2,.2),(W_+.875,0,100,260,12,2,.55),(W_+1.,0,120,120,14,2,.85),(W_+1.125,0,0,0,0,0,2.)]
def hand(S,p,ins):
    v=row(p,HA)
    if not v or v[5]>=2 or (v[5]>=0)!=ins: return
    x,y,w,r,n,d=v; close=p<W_; fx=deep(d) if d>=0 else dict(shadow=.55,shadow_off=(40,250),shadow_blur=34) if close else SH
    S.sprite(A+f'giant_hand{n}.png',x,y,w=w,flip=True,rot=r,**fx)
# ---------------------------------------------------------------- the pyramids: in a row, one after the other, the point first
PY=[('pyr_c',0,430),('pyr_a',215,345),('pyr_f',400,285),('pyr_d',560,240)]
def pyramids(S,p,ins):
    if p<PYR-.01 or p>=PYRG+.2: return
    for j in range(3,-1,-1):
        n,dx,h=PY[j]; i=round((p-PYR)*8); f=round((p-(PYR+.5+.125*j))*8); X,Y=dx-120.,-250.+18*j
        if f<0: s=[620,330,120,20,0][min(i,4)]; x,y,k,d,r=X+s,Y-s*.45,1.,-1,-14*min(1,s/300.)
        else:
            z=[(.45,.93,-1),(.85,.70,-1),(1.,.45,.3),(1.,.22,.7),(1.,0.,2.)][min(f,4)]
            if z[2]>=2: continue
            u,k,d=z; x,y,r=lerp(X,0,u),lerp(Y,70,u),lerp(0,-6,u)
        if (d>=0)!=ins: continue
        S.sprite(A+n+'.png',x,y,h=h*k,rot=r,**(deep(d) if d>=0 else SH))
# ---------------------------------------------------------------- the white Geometer with the Compass, last
G_=GEO
GE=[(G_,0,-900,1120,-1),(G_+.125,0,-620,1120,-1),(G_+.25,0,-380,1120,-1),(G_+.375,0,-210,1120,-1),(G_+.5,0,-140,1120,-1),(G_+.625,0,-124,1120,-1),(G_+1.125,0,-100,1000,-1),(G_+1.25,0,10,740,-1),(G_+1.375,0,70,560,.12),(G_+1.5,0,90,390,.35),(G_+1.625,0,104,240,.6),(G_+1.75,0,120,110,.85),(G_+1.875,0,0,0,2.)]
def geometer(S,p,ins):
    v=row(p,GE)
    if not v or v[3]>=2 or (v[3]>=0)!=ins: return
    x,y,w,d=v; S.sprite(A+'geometer.png',x,y,w=w,**(deep(d*.7) if d>=0 else SH))
def draw(S,t,p,ins):
    if p<HELL or p>=ANGEL: return
    [f(S,p,ins) for f in(hell,form,hand,pyramids,geometer)]
# ---------------------------------------------------------------- the wind: the last leaves of the old border fly into the tear
R_=np.random.RandomState(8); LV=[(R_.uniform(.25,2.25),R_.uniform(0,2*math.pi),R_.uniform(760,1300),R_.uniform(110,190),int(R_.randint(0,5)),bool(R_.rand()<.5),R_.uniform(-1,1)) for _ in range(46)]
IVY=('ivy_gold','ivy_red','ivy_blue','ivy_gold','ivy_red')
def wind(S,t,p):
    if p>3.75: return
    rows=[]
    for i,(t0,a,r0,L,k,fl,sw) in enumerate(LV):
        u=(p-t0)/1.25
        if not 0<=u<1: continue
        N=KP.names(IVY[k]); r=r0*(1-u*u)+30; b=a+sw*.9*u*u; k_=clamp(r/330.); rows.append((N[i%len(N)],r*math.cos(b),80+r*math.sin(b)*.9,math.degrees(b)+180+40*math.sin(p*9+i),L*(.25+.75*k_),fl,1. if r>90 else .5))
    if rows: KP.leaves(S,rows,shadow=.35,off=(10,16),glint=.4)
# ---------------------------------------------------------------- the little angel
PALM=(-440.,196.)
AN=[(ANGEL,210,-150,10),(ANGEL+.125,90,-90,9),(ANGEL+.25,-30,-40,8),(ANGEL+.375,-130,-10,6),(ANGEL+.5,-205,6,3),(ANGEL+.625,-250,14,0),(ANGEL+.75,-262,12,-3)]
def angel(S,t,p,back=False):
    """she stops before him and holds out her hand once more, the palm up; he takes it; she stays"""
    v=row(p,AN)
    if not v: return
    x,y,r=v; off=p>=ANGEL+.625; fl=math.sin(p*7)*(1-.75*ramp(p,ANGEL+.5,ANGEL+1.)); y+=5*math.sin(p*2.2)
    tg=(PALM[0]+18,PALM[1]+10) if off else (x-90,y+120); S.an.draw(x,y,430.,r,look=0,hl=tg,hr=(x+46,y+150),head=-7 if off else 3,wing=9*fl,skirt=3*math.sin(p*3),hands=('hand_offer' if off else 'hand_a','hand_a'),hrot=(20 if off else 0,0),shadow=.34)
