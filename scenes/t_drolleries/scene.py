"""The refugees of the margin: 0-1 and 1-2 rest poses, 2-4 and 4-6 acting poses, 6-9 the snail close up, 9-15 parade."""
from kit import *
import os,sys; sys.path.insert(0,'scenes/t_drolleries'); import moves as dm
DUR=15.
PG=[[('snail',-590,-40,330,0),('hellmouth',30,-30,480,0),('rabbit',400,-50,400,0),('rabbit_horn',600,-50,400,0),('rabbit_spear',830,-50,400,0),
     ('snail_knight',-600,500,430,0),('dog',-60,490,460,0),('pig',190,490,460,0),('cat',430,490,460,0),('bull',710,490,470,0)],
    [('wolf',-780,-50,460,0),('elephant',-530,-50,440,0),('cock',-240,-50,340,0),('neck',40,-50,440,0),('hood',290,-50,400,0),('sheep',520,-50,440,0),('knight',850,-50,330,0),
     ('centaur',-650,480,400,0),('boar',-60,480,270,0),('snailman',560,480,330,0)]]
A=dict(snail=(dict(neck=10,head=8,eyeL=-10,eyeR=12),'patient'),hellmouth=(dict(head=-20,legL=18,legR=-16,legL2=-16,legR2=14,demon=(0,0,-14)),'angry'),rabbit=(dict(legL=8,legR=-8),'front'),rabbit_horn=(dict(head=-10,armR=-10,legR=-12),'happy'),rabbit_spear=(dict(armR=8,legL=14,legR=-12,earL=12),'angry'),snail_knight=(dict(neck=-8,head=-6,rider=-6,lance=-8,riderhead=6),'angry'),dog=(dm.play(.3,'dog'),'happy'),pig=(dm.play(.1,'pig'),'blink'),cat=(dm.play(.35,'cat'),'us'),bull=(dm.play(.1,'bull'),'shock'),
 wolf=(dict(armR=-16,head=-6,earL=12),'smug'),elephant=(dict(trunk=22,armR=-6,legL=12,legR=-10),'happy'),cock=(dict(wing=34,head=-10,lamp=18,legL=14),'shock'),neck=(dict(neckB=-14,neckA=-12,head=14,legL=10),'us'),hood=(dict(horn=14,head=-8,legL=10,legR=-10),'calm'),sheep=(dm.play(.12,'sheep'),'happy'),knight=(dict(lance=8,head=8,legL=8),'shock'),centaur=(dict(torso=-7,legF=8,legB=-8,root=-6),'calm'),boar=(dict(head=4,legL=12,legR=-8,tail=20),'angry'),snailman=(dict(head=5,armL=10,armR=-8),'calm'))
B=dict(snail=(dm.snail_hide(1),'blink'),hellmouth=(dict(head=8,legL=-16,legR=18,legL2=16,legR2=-16,woman=(0,0,-16)),'shock'),rabbit=(dict(armR=14,earL=0),'front_shock'),rabbit_horn=(dict(armR=20),'front_angry'),rabbit_spear=(dict(armR=-10,legL=-12,legR=12),'front'),snail_knight=(dict(neck=12,head=10,rider=8,lance=6,shield=-8),'shock'),dog=(dm.beast_walk(.55),'us'),pig=(dm.beast_walk(.2),'shock'),cat=(dm.beast_walk(.2),'smug'),bull=(dm.beast_walk(.55),'angry'),
 wolf=(dm.beast_walk(.2),'angry'),elephant=(dm.beast_walk(.55),'sad'),cock=(dm.beast_walk(.2),'us'),neck=(dict(neckB=16,neckA=14,head=-20),'shock'),hood=(dm.beast_walk(.2),'us'),sheep=(dm.beast_walk(.55),'shock'),knight=(dict(lance=-10,shield=6,legR=10),'angry'),centaur=(dm.gallop(.45),'calm'),boar=(dm.gallop(.15),'shock'),snailman=(dict(head=-6,armL=-10,armR=8),'calm'))
def setup(S):
    S.bg=S.tex('research/raw/book/vellum_ljs225_endleaf.jpg'); S.pp={n:Puppet(S,'assets/cut/cast/'+n) for g in PG for n,*_ in g if os.path.exists('assets/cut/cast/'+n+'/rig.json')}
def draw(S,t):
    S.sprite(S.bg,0,0,w=2600); k=dict(shadow=.38,rim=.35,shadow_off=(4,7),shadow_blur=8); p=step(t)
    if t<6:
        for i,(n,x,y,h,f) in enumerate(PG[int(t)%2]):
            if n in S.pp: q,fc=({},'calm') if t<2 else (A if t<4 else B)[n]; S.pp[n].draw(x,y,h,t=t,pose=q,face=fc,seed=i,**k)
    elif t<7: S.pp['snail'].draw(330,430,880,t=t,pose=dict(neck=4,head=2),face='patient',**k)
    elif t<8: S.pp['snail'].draw(560,760,1250,t=t,face='us',**k)
    elif t<9: S.pp['snail'].draw(-60,680,1900,t=t,face='calm',**k)
    else:
        u=p-9
        S.pp['hellmouth'].draw(760-u*150,60,460,t=t,pose=add(dm.trot(u),dm.chomp(u,1.)),face='us',seed=3,**k)
        S.pp['snail'].draw(-300-dm.snail_x(u),60,220,t=t,pose=dm.snail_crawl(u),face='patient',seed=4,**k)
        for i,(n,w) in enumerate((('dog','dog'),('pig','pig'),('cat','cat'),('sheep','sheep'),('bull','bull'),('rabbit_horn','rabbit_horn'))): S.pp[n].draw(-950+i*300+u*90,500,330,t=t,pose=add(dm.play(u+i*.1,w),dict(legL=12*math.sin(6.28*1.25*u),legR=-12*math.sin(6.28*1.25*u))),face='calm',seed=10+i,**k)
        S.pp['rabbit'].draw(-700+u*170,30,280,t=t,pose=dm.hop(u),seed=20,**k); S.pp['snail_knight'].draw(560-dm.snail_x(u,1.1,70),500,300,t=t,pose=dm.charge(u),face='angry',seed=21,**k)
import math
