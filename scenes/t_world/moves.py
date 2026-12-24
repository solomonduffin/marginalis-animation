"""Motion helpers for the world family. In a scene:
    import sys; sys.path.insert(0,'scenes/t_world'); from moves import bow, stride, flap, look
All take p=step(t). Combine with kit.motion.add(a,b)."""
import math
s=lambda p,r=1.,o=0.: math.sin(p*r*2*math.pi+o)
# lowered pose of every puppet: (pose, face). Angles in degrees; (deg,dx,dy) are in the puppet's own pixels
KNEEL={
 'oni':(dict(robe=(0,0,190),legL=(0,0,-150),legR=(0,0,-150),head=(7,0,70),jaw=-3,sleeve=8,hand=(-20,0,0)),'down'),
 'red_one':(dict(body=(-8,0,70),head=(-9,0,20),legF=(24,0,-60),legB=(-10,0,-50),tail=-24),'down'),
 'cloak_one':(dict(body=(0,0,150),hood=(-24,-20,60),clawL=(10,0,-110),foot=(0,30,-130),clawR=30,train=(0,0,-120)),'down'),
 'div':(dict(torso=(-3,0,150),head=(-9,-10,60),legL=(16,0,-120),legR=(-14,20,-120)),'down'),
 'persian_wings':(dict(head=(0,0,36),wingL=-22,wingR=22,tipL=-22,tipR=22),'down'),
 'elephant_blue':(dict(torso=(14,0,110),head=20,trunk=16,armA=-14,armB=-14,legL=(34,0,-70),legR=(-44,0,-20),wingA=-30,wingB=-30),'down'),
 'elephant_pink':(dict(torso=(-14,0,110),head=-20,trunk=-16,armA=14,armB=14,legL=(44,0,-20),legR=(-34,0,-70),wingA=20,wingB=34),'down'),
 'lord_plain':(dict(torso=(-7,0,100),head=-14,shield=-8,armR=14,legL=(24,0,-60),legR=(-46,0,-40)),'down'),
 'lord_jaguar':(dict(torso=(-7,0,100),head=-12,shield=-8,armR=14,legL=(24,0,-60),legR=(-46,0,-40)),'down'),
 'lord_feather':(dict(torso=(-7,0,100),head=-12,shield=-8,armR=14,legL=(24,0,-60),legR=(-46,0,-40)),'down'),
 'nasca_dancer':(dict(torso=(5,0,150),head=12,armL=8,armR=-6,legL=(18,0,-120),legR=(-10,0,-120),tail=-8,tailtip=14),'down'),
}
def _sc(v,u): return tuple(x*u for x in v[:3]) if isinstance(v,tuple) else v*u
def bow(name,u):
    """(pose, face) at u=0..1 of the way down to the kneel. Eyes lower at .35."""
    q,f=KNEEL[name]; return {k:_sc(v,u) for k,v in q.items()},(f if u>.35 else None)
ACT={
 'oni':[({},'calm'),(dict(robe=5,legL=14,legR=-12,head=-7,sleeve=-16,hand=26,jaw=(6,0,26)),'happy'),(dict(robe=-4,head=6,legL=-12,legR=14,sleeve=14,hand=-22),'shock')],
 'red_one':[({},'calm'),(dict(body=5,head=9,legF=20,legB=-18,tail=18),'happy'),(dict(body=-4,head=-8,legF=-22,legB=20,tail=-18),'shock')],
 'cloak_one':[({},'calm'),(dict(hood=10,clawL=14,foot=-16,clawR=-22,train=10),'peek'),(dict(body=4,hood=-14,clawL=-14,foot=16,clawR=24,train=-14),'shock')],
 'div':[({},'calm'),(dict(torso=3,head=8,legL=-13,legR=11),'right'),(dict(torso=-3,head=-8,legL=11,legR=-11),'shock')],
 'persian_wings':[({},'calm'),(dict(wingL=16,wingR=-16,tipL=20,tipR=-20,head=5),'left'),(dict(wingL=-14,wingR=14,tipL=-24,tipR=24,head=-5),'shock')],
 'elephant_blue':[({},'calm'),(dict(head=-12,trunk=-30,armA=-26,armB=16,legL=20,legR=-18,wingA=18,wingB=-10),'happy'),(dict(head=8,trunk=16,armA=22,armB=-20,legL=-16,legR=18,wingA=-16,wingB=14),'shock')],
 'elephant_pink':[({},'calm'),(dict(head=12,trunk=30,armA=26,armB=-16,legL=-18,legR=18,wingA=-14,wingB=12),'happy'),(dict(head=-8,trunk=-16,armA=-22,armB=20,legL=16,legR=-16,wingA=16,wingB=-14),'shock')],
}
W_=[({},'calm'),(dict(torso=-3,head=7,shield=12,armR=-14,legL=16,legR=-14),'up'),(dict(torso=3,head=-7,shield=-10,armR=12,legL=-14,legR=16),'shock')]
for n in ('lord_plain','lord_jaguar','lord_feather'): ACT[n]=W_
ACT['nasca_dancer']=[({},'calm'),(dict(head=-9,armL=16,armR=-20,legL=14,legR=-12,tail=9,tailtip=16),'right'),(dict(torso=3,head=10,armL=-14,armR=12,legL=-12,legR=12,tail=-8,tailtip=-18),'shock')]
