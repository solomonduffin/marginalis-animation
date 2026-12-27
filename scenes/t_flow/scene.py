"""Test of kit/flow.py. 0-3 burst | 3-6 a stream that parts round him | 6-9 wide land by night | 9-12 the same crowd by day"""
import sys,os,math; sys.path.insert(0,'scenes/s02')
from kit import *
from kit.flow import *
from kit.tear import tear
import numpy as np, valley
DUR=12.; HP='assets/plates/hell3/'; import json
LAY=[(e['file'],e['at'],e['size']) for e in json.load(open(HP+'layers.json'))]
def setup(S):
    S.march=cast(S,kind='march',n=44,seed=3,sharp=800); S.march2=cast(S,kind='march',n=40,seed=8,without=S.march,sharp=800); S.fly=cast(S,kind='fly',n=45,seed=5); S.wild=cast(S,kind='wild',n=120,seed=6); S.lens=cast(S,kind='wild',n=60,seed=4,sharp=1300); S.small=cast(S,kind='wild',n=60,size='far',seed=2); S.near=cast(S,names='vigne_wing jp_ibaraki_flying red_shaggy mouse_moth div_spotted kk_ringstaff_bird stove_cap'.split(),size='near')
    S.fool=Puppet(S,'assets/cut/fool/motley'); S.V=valley.load(S)
C0=(924,418); K=1.32
def P(px,py): return (px-C0[0])*K,(py-C0[1])*K
ZL={'sky.jpg':6000,'far.png':2600,'mid_rock.png':1500,'mid_house.png':1500,'near_left.png':300,'near_wall.png':450,'near_right.png':300}
def land(S,names,L=None,**k):
    for f,at,sz in LAY:
        if f in names: S.sprite(HP+f,(at[0]/4-C0[0])*K,(at[1]/4-C0[1])*K,w=sz[0]/4*K,anchor=(0,0),z=ZL[f],**{**dict(bright=1.45,contrast=1.05,sat=1.12),**k})
def him(S,x,y,h,t,pose,face='shock',**k): S.fool.draw(x,y,h,t=t,pose=add(dangle(t,1.6),pose),face=face,show=('crown','openL','openR','robe'),sleeves='front',seed=3,**{**dict(shadow=.5),**k})
def draw(S,t): (burst,part,wide,sunny)[min(3,int(t//3))](S,t%3)
# ----------------------------------------------------------------
def burst(S,t):
    S.camera(0,0,60*t,1.02,5-2*t); shake(S,t,[(0.,1.)],trem=5)
    L=night(amb=(.50,.44,.50),key=(.95,.78,.62),key2=(1.3,1.0,2.3),at2=(40,-40),r2=520)
    S.sprite('assets/plates/s10/sky2.jpg',0,0,w=2700,bright=.7); tear(S,40,-40,430,t,grow=1.,white=.05)
    rings(S,t,S.wild,40,-40,rate=85,life=2.0,light=L,seed=1,keep=(-60,60,215)); him(S,-60,330,470,t,dict(armL=78,foreLo=44,armR=-100,foreRo=-34,torso=-10,head=12),rot=-8)
    rings(S,t,S.lens,40,-40,rate=14,life=1.5,h=(20,1700),spread=(1.0,2.0),light=L,seed=4,keep=(-60,60,330),near=S.near,wipes=[(1.4,200,'vigne_wing'),(2.7,20,'red_shaggy')])
    S.post.update(**L.post)
def part(S,t):
    L=night(at2=(0,-300),key2=(1.0,.9,2.0),r2=420,dir=(-.5,-.8)); S.camera(0,-10+14*t,90*t,1.04,-2+1.2*t); land(S,('sky.jpg','far.png'),bright=1.2); 
    tear(S,60,-330,170,t,grow=.6); far(S,t,S.small,[P(300,400),P(700,440),P(1200,420),P(1600,460)],n=900,h=(20,40),rows=8,depth=150,z=1400,light=L); veil(S,t,-20,260,light=L,k=.6)
    stream(S,t,S.fly,[(60,-330,30,20),(-300,-420,120,60),(-760,-380,200,130),(-1300,-200,300,260)],dens=.8,air=True,light=L,seed=2); stream(S,t,S.fly,[(60,-330,30,20),(420,-430,120,60),(860,-330,200,140),(1400,-60,300,280)],dens=.8,air=True,light=L,seed=6)
    ln=[(60,-215,60,30),(90,-120,420,80),(0,60,1100,150),(0,330,1900,270),(0,760,2700,480)]; k=dict(dens=.8,speed=1.15,light=L,part=[(0,250,175)],split=250)
    stream(S,t,S.march,ln,half='back',**k); him(S,0,250,430,t,dict(armL=20,armR=-150,foreRo=-10,torso=-4,head=6),tint=(1.12,.98,.92)); veil(S,t,330,170,light=L,k=.35,seed=3); stream(S,t,S.march,ln,half='front',**k); S.post.update(**L.post)
ISL=[dict(id='dance',job='dance',x=P(690,565)[0],y=P(0,565)[1],h=92,n=8,z=450,thing='army_cauldron',big=1.5),dict(id='haul',job='haul',x=P(1010,690)[0],y=P(0,690)[1],h=135,n=6,z=350,thing='barrel_house',big=1.7,face=-1),
     dict(id='stack',job='stack',x=P(300,560)[0],y=P(0,610)[1],h=100,n=8,z=300),dict(id='lift',job='flyaway',x=P(560,330)[0],y=P(0,330)[1],h=80,n=5,z=1200,thing='barrel_house',big=2.,up=40)]
EV=[dict(id='R1',pic='kk_eye_giant',z=2600,path=[(0,P(1440,0)[0],P(0,300)[1],210,0),(3,P(1400,0)[0],P(0,280)[1],210,0)],gait='sit'),dict(id='R2',pic='kasa_oneleg_shut',z=0,path=[(0,-150,470,190,-6),(1,-60,480,190,4),(3,60,470,190,0)],gait='still',states=[(1.,'kasa_oneleg_open',dict(dh=.9))]),
    dict(id='R4',pic='griet',z=100,path=[(0,760,420,300,0),(3,500,430,310,0)],face=-1,gait='run')]
def wide(S,t):
    L=night(dir=(.6,-.7),key=(1.52,1.06,.70),amb=(.40,.31,.38)); S.camera(-90+75*t,14*t-10,330*t,1.05,1.5-t); tremor_=shake(S,t,trem=3)
    DK=dict(bright=1.18); land(S,('sky.jpg',),bright=1.3); far(S,t,S.small,('swarm',*P(620,120),420,130),n=260,h=(10,34),z=4000,light=L); land(S,('far.png',),**DK); events(S,t,EV,L,z=(2500,9999))
    far(S,t,S.small,[P(1130,170),P(1200,150),P(1290,128),P(1390,205),P(1500,222),P(1640,245)],n=900,h=(13,22),rows=7,depth=150,z=2500,light=L,seed=1); far(S,t,S.small,[P(180,385),P(300,372),P(480,340),P(640,330),P(900,345)],n=700,h=(14,26),rows=6,depth=70,z=2400,light=L,seed=2,move='march')
    veil(S,t,P(0,330)[1],200,light=L,k=.5)
    land(S,('mid_rock.png','mid_house.png'),**DK); far(S,t,S.small,[P(860,415),P(1200,410),P(1650,440)],n=700,h=(20,38),rows=6,depth=90,z=1400,light=L,seed=3,move='march',drift=-20)
    stream(S,t,S.fly,[(*P(1160,350),20,14,1500),(*P(900,220),120,40,1300),(*P(500,150),200,85,900),(*P(100,60),260,150,500)],dens=.9,air=True,light=L,seed=9); islands(S,t,ISL,S.march2,L,only=('lift',)); veil(S,t,P(0,450)[1],180,light=L,k=.45,seed=2)
    stream(S,t,S.march,[(*P(1190,395),40,26,1300),(*P(1330,430),110,44,1000),(*P(1290,520),150,64,700),(*P(1130,610),190,92,300),(*P(1010,760),300,140,0),(*P(800,930),420,220,0)],dens=1.,speed=3.2,light=L)
    land(S,('near_wall.png','near_left.png','near_right.png'),**DK); islands(S,t,ISL,S.march2,L,off=('lift',)); stream(S,t,S.march2,[(*P(1720,540),60,90,250),(*P(1500,660),110,130,150),(*P(1250,800),200,210,0),(*P(1000,960),200,240,0)],dens=.85,speed=2.3,light=L,seed=4); veil(S,t,P(0,800)[1],190,light=L,k=.5,seed=5)
    events(S,t,EV,L,z=(-9,2000)); stream(S,t,S.lens,[(-1500,960,60,430,-150),(0,880,60,430,-150),(1500,930,60,430,-150)],dens=.35,speed=1.1,light=L,seed=3,tint=(.42,.34,.36),shadow=0); S.post.update(**L.post)
def sunny(S,t):
    L=day(); S.camera(1250+60*t,0,120*t,1.03,0); cx=1250; sm=lambda pts:[(a+cx,b,*r) for a,b,*r in pts]
    def fr(S,_): far(S,t,S.small,sm([(-1000,-60),(-500,-75),(0,-60),(500,-70),(1100,-50)]),n=900,h=(16,30),rows=6,depth=100,z=1500,light=L,move='march'); far(S,t,S.small,('swarm',cx-300,-330,600,130),n=260,h=(10,34),z=4000,light=L)
    def mid(S,_): stream(S,t,S.fly,sm([(900,-420,20,14,1500),(400,-380,120,50,1300),(-200,-330,200,100,900),(-900,-420,260,170,500)]),dens=.9,air=True,light=L,seed=9); far(S,t,S.small,sm([(-1100,30),(0,10),(1100,40)]),n=500,h=(28,48),rows=5,depth=70,z=800,light=L,seed=3,move='march',drift=-20)
    def front(S,_):
        stream(S,t,S.march,sm([(1050,150,60,70,200),(500,190,130,95,100),(0,300,220,140,0),(-600,560,330,210,0),(-1000,900,420,260,0)]),dens=.8,speed=1.4,light=L); islands(S,t,[dict(id='dance',job='dance',x=cx-560,y=250,h=100,n=9,thing='army_cauldron',big=1.5),dict(id='haul',job='haul',x=cx+300,y=440,h=140,n=6,thing='barrel_house',big=1.6),dict(id='stack',job='stack',x=cx-850,y=430,h=150,n=8),dict(id='carry',job='carry',x=cx+700,y=330,h=105,n=7,thing='egg_giant',big=2.,face=-1)],S.march2,L)
        one(S,t,'griet',cx+560-90*t,560,330,gait='run',face=-1,light=L)
    valley.draw_valley(S,t,S.V,acts=dict(far=fr,mid=mid,front=front),skip=('near_tree',)); S.post.update(**L.post)
