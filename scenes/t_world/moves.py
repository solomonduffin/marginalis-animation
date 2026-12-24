"""Motion helpers for the world family (Japan, Persia, Mesoamerica, Ethiopia, the Andes).
In any scene:
    import sys; sys.path.insert(0,'scenes/t_world'); from moves import stride, flap, bow, look, Screenfold
    p=step(t)                                   # kit.motion.step: 8 poses a second
    S.a.draw(x,y,h,t=t,pose=stride('oni',p),face=look(p),seed=3)
    q,f=bow('oni',u); S.a.draw(x,y,h,t=t,pose=q,face=f)      # u 0..1: stop, kneel, eyes lowered (scene 12)
Join poses with kit.motion.add(a,b)."""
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
 'elephant_blue':[({},'calm'),(dict(head=-12,trunk=-30,armA=-26,armB=16,legL=20,legR=-18,wingA=16,wingB=13),'happy'),(dict(head=8,trunk=16,armA=22,armB=-20,legL=-16,legR=18,wingA=-14,wingB=-11),'shock')],
 'elephant_pink':[({},'calm'),(dict(head=12,trunk=30,armA=26,armB=-16,legL=-18,legR=18,wingA=-14,wingB=12),'happy'),(dict(head=-8,trunk=-16,armA=-22,armB=20,legL=16,legR=-16,wingA=16,wingB=-14),'shock')],
}
W_=[({},'calm'),(dict(torso=-3,head=7,shield=12,armR=-14,legL=16,legR=-14),'up'),(dict(torso=3,head=-7,shield=-10,armR=12,legL=-14,legR=16),'shock')]
for n in ('lord_plain','lord_jaguar','lord_feather'): ACT[n]=W_
ACT['nasca_dancer']=[({},'calm'),(dict(head=-9,armL=16,armR=-20,legL=14,legR=-12,tail=9,tailtip=16),'right'),(dict(torso=3,head=10,armL=-14,armR=12,legL=-12,legR=12,tail=-8,tailtip=-18),'shock')]

A_=[({},'calm'),(dict(wingL=14,wingR=-14,tipL=22,tipR=-22,head=4),'left'),(dict(wingL=-10,wingR=10,tipL=-20,tipR=20,head=-4),'wide')]
for n in ('ethiopian_green','ethiopian_halo'): ACT[n]=A_; KNEEL[n]=(dict(head=(0,0,40),wingL=-30,wingR=30,tipL=-26,tipR=26),'down')
ACT['mask_lady']=[({},'calm'),(dict(head=9,sleeve=-16,hand=16,drum=7,footL=12,footR=-10),'left'),(dict(head=-8,sleeve=14,hand=-18,drum=-7,footL=-10,footR=12),'shock')]
KNEEL['mask_lady']=(dict(body=(0,0,110),head=(-13,-10,50),sleeve=10,hand=-14,footL=(0,30,-110),footR=(0,-20,-110),drum=(-6,0,-40)),'down')
ACT['tengu_toy']=[({},'calm'),(dict(body=-4,head=5,toy=9,wing=16,fan=-14,armR=-16,legR=8,footL=12),'happy'),(dict(body=4,head=-6,toy=-10,wing=-10,fan=16,armR=14,legR=-10,footL=-14),'shock')]
KNEEL['tengu_toy']=(dict(body=(9,0,130),head=26,toy=-30,wing=-10,fan=20,armR=36,legR=(-40,-60,-60),footL=-12),'down')
ACT['rake_dog']=[({},'calm'),(dict(body=-4,head=9,arm=-14,legL=14,legR=8),'happy'),(dict(body=5,head=-10,arm=12,legL=-14,legR=-10),'shock')]
KNEEL['rake_dog']=(dict(body=(12,0,330),head=24,arm=16,legL=(-30,60,0),legR=(-74,0,-60)),'down')
ACT['paracas_flyer']=[({},'calm'),(dict(torso=3,head=-6,armR=-12,armL=12,fish=14,legL=14,legR=-12),'left'),(dict(torso=-3,head=6,armR=10,armL=-10,fish=-14,legL=-12,legR=12),'shock')]
KNEEL['paracas_flyer']=(dict(torso=(0,0,150),head=(8,0,50),armR=10,armL=-10,fish=-10,legL=(46,0,-90),legR=(-46,0,-90)),'down')
SIZE=dict(persian_wings=.5,ethiopian_green=.7,ethiopian_halo=.62,paracas_flyer=.9)
W3=dict(torso=(-8,0,190),head=-14,shield=(-6,0,-30),armR=18,legL=(10,-40,-170),legR=(-62,40,-120))
for n in ('lord_plain','lord_jaguar','lord_feather'): KNEEL[n]=(W3,'down')
KNEEL['elephant_blue']=(dict(torso=(20,0,90),head=20,trunk=14,armA=-20,armB=-20,legL=(4,0,-90),legR=(-50,0,-30),wingA=-34,wingB=-34),'down')
KNEEL['elephant_pink']=(dict(torso=(-20,0,90),head=-20,trunk=-14,armA=20,armB=20,legL=(50,0,-30),legR=(-4,0,-90),wingA=24,wingB=38),'down')
KNEEL['cloak_one'][0].update(body=(0,0,110)); KNEEL['red_one']=(dict(body=(-9,0,60),head=(-7,0,16),legF=(26,0,-56),legB=(-10,0,-46),tail=-24),'down')

W3=dict(torso=(-10,0,190),head=-15,shield=(-4,0,-30),armR=20,legL=(12,-40,-170),legR=(-50,30,-30),apron=(6,0,0,1,.42))
for n in ('lord_plain','lord_jaguar','lord_feather'): KNEEL[n]=(W3,'down')
KNEEL['tengu_toy'][0].update(head=40,toy=-38)
def _sc(v,u):
    if not isinstance(v,tuple): return v*u
    return tuple(x*u for x in v[:3])+tuple(1+(x-1)*u for x in v[3:])

def sunrays(p,amp=1.,rate=.5):
    """the 18 snake rays of nasca_sun ripple round the face"""
    return {f'ray{i:02d}':9*amp*math.sin(2*math.pi*(p*rate-i/6)) for i in range(18)}
ACT['nasca_sun']=[({},'calm'),(sunrays(.3),'left'),(sunrays(1.2,1.3),'up')]
KNEEL['nasca_sun']=({**{f'ray{i:02d}':(-22 if 0<i<9 else 22 if 8<i<17 else 0) for i in range(18)}},'down')
ACT['nurikabe']=[({},'calm'),(dict(head=-4,body=2,legL=-10,legR=9,hind=12),'happy'),(dict(head=4,body=-2,legL=10,legR=-9,hind=-12),'shock')]
KNEEL['nurikabe']=(dict(body=(3,0,60),head=(6,0,60),legL=(16,-20,-60),legR=(-16,20,-60),hind=(0,0,-40)),'down')
SIZE.update(nurikabe=.62,nasca_sun=.8)
KNEEL['nurikabe']=(dict(body=(3,0,40),head=(6,0,14),legL=(14,-20,-40),legR=(-14,20,-40),hind=(0,0,-30)),'down')

def tailwave(p,amp=1.,rate=.45):
    """simurgh: long tail plumes follow the body, tips later. Add to flap()"""
    w=lambda a,o: a*amp*math.sin(2*math.pi*p*rate-o)
    return dict(tailA=w(7,0),tailA2=w(13,1.1),tailB=w(10,.6),tailC=w(7,.4),tailC2=w(14,1.5),legs=w(5,.8))
ACT['simurgh']=[({},'calm'),({**tailwave(.5),**dict(wingL=26,wingR=-24,head=-6)},'left'),({**tailwave(1.6),**dict(wingL=-22,wingR=20,head=8)},'shock')]
KNEEL['simurgh']=(dict(body=(-18,0,60),head=-26,wingL=-34,wingR=30,tailA=10,tailA2=22,tailB=12,tailC=14,tailC2=20),'down')
ACT['lantern']=[({},'calm'),(dict(body=8,hair=-12),'left'),(dict(body=-7,hair=13),'shock')]
KNEEL['lantern']=(dict(body=(12,0,60),hair=-14),'down')
ACT['borgia_earth']=[({},'calm'),(dict(torso=3,head=-6,armL=-16,armR=-12,legL=10,legR=8),'left'),(dict(torso=-3,head=6,armL=12,armR=16,legL=-8,legR=-10),'shock')]
KNEEL['borgia_earth']=(dict(torso=(0,0,120),head=(0,0,34),armL=-58,armR=58,legL=(24,0,-90),legR=(-24,0,-90)),'down')
SIZE.update(simurgh=.75,borgia_earth=.95)

KNEEL['simurgh']=(dict(body=(-10,0,60),head=-11,wingL=-20,wingR=22,tailA=8,tailA2=18,tailB=9,tailC=10,tailC2=14),'down')
KNEEL['borgia_earth']=(dict(torso=(0,0,70),head=(0,0,30),armL=-46,armR=46,legL=(6,0,-50),legR=(-6,0,-50)),'down')
SIZE['lantern']=.9
# who walks on what: (leg, other leg, body, head, things that lag behind)
LEGS=dict(oni=('legL','legR','robe','head',('sleeve','hand')),red_one=('legF','legB','body','head',('tail',)),cloak_one=('foot','clawL','body','hood',('train','clawR')),
 rake_dog=('legL','legR','body','head',('arm',)),mask_lady=('footL','footR','body','head',('sleeve','drum')),tengu_toy=('footL','legR','body','head',('fan','toy')),
 nurikabe=('legL','legR','body','head',('hind',)),div=('legL','legR','torso','head',('skirt',)),elephant_blue=('legL','legR','torso','head',('trunk','armA','armB')),
 elephant_pink=('legL','legR','torso','head',('trunk','armA','armB')),nasca_dancer=('legL','legR','torso','head',('tail','tailtip')),paracas_flyer=('legL','legR','torso','head',('fish','armR')),
 borgia_earth=('legL','legR','torso','head',('armL','armR')))
for n in ('lord_plain','lord_jaguar','lord_feather'): LEGS[n]=('legL','legR','torso','head',('shield','armR'))
SWING=dict(cloak_one=12,mask_lady=10,nurikabe=8,rake_dog=11,tengu_toy=10,borgia_earth=6,paracas_flyer=12,nasca_dancer=12,div=11)
def stride(name,p,rate=1.,amp=1.):
    """dignified walk on the spot: legs scissor, body dips twice a step, head counters, the rest lags. rate = steps a second / 2"""
    a,b,body,head,lag=LEGS[name]; g=SWING.get(name,15)*amp; w=2*math.pi*p*rate
    q={a:g*math.sin(w),b:-g*math.sin(w),body:(1.6*amp*math.sin(w+.6),0,-14*amp*abs(math.cos(w))),head:-3.5*amp*math.sin(w+.2)}
    for i,k in enumerate(lag): q[k]=8*amp*math.sin(w-1.-.7*i)
    return q
WINGS=dict(persian_wings=((('wingL',1),('wingR',-1)),(('tipL',1),('tipR',-1))),ethiopian_green=((('wingL',1),('wingR',-1)),(('tipL',1),('tipR',-1))),ethiopian_halo=((('wingL',1),('wingR',-1)),(('tipL',1),('tipR',-1))),
 simurgh=((('wingL',1),('wingR',-1)),()),elephant_blue=((('wingA',1),('wingB',.8)),()),elephant_pink=((('wingA',-1),('wingB',.8)),()),tengu_toy=((('wing',1),),()))
def flap(name,p,rate=1.,amp=1.):
    """wing beat, tips one beat late; the whole figure should also rise and fall: y+=-18*sin(2*pi*p*rate)"""
    w=2*math.pi*p*rate; a,b=WINGS[name]; q={k:17*v*amp*math.sin(w) for k,v in a}; q.update({k:20*v*amp*math.sin(w-.9) for k,v in b}); return q
def look(p,order=('left','left','calm','right','right','calm','up','calm'),hold=.5):
    """a slow glance about; every face family has left, right, up"""
    return order[int(p/hold)%len(order)]
class Screenfold:
    """Five pages of the Borgia facsimile as one folded strip.  S.fold=Screenfold(S)  then  S.fold.draw(x,y,h,u)
    x,y = top left of the first panel, h = panel height, u = 0 (shut) .. 1 (open flat); each panel opens after the one before it."""
    def __init__(s,S,path='assets/cut/cast/screenfold'):
        s.S=S; s.p=[f'{path}/p{i}.png' for i in range(5)]
    def draw(s,x,y,h,u,z=0,slack=.12):
        import numpy as np
        w=h*1000/960; n=len(s.p); X,Y=x,y; out=[]
        for i,p in enumerate(s.p):
            v=min(1,max(0,u*n-i*.8)); v=v*v*(3-2*v)
            if i and v<=.01: break
            v=max(v,.0) if i else 1.; c=v*(1-slack*.12); d=(1-v)*.22*h+slack*.2*h*(1-.5*v); up=d if i%2 else -d
            if not i: up=0
            out.append((p,np.array([[[X,Y],[X+w*c,Y+up*.5]],[[X,Y+h],[X+w*c,Y+h+up*.5]]],float),1-.34*(1-v)*(1 if i%2 else .4)-(.07 if i%2 else 0))); X+=w*c; Y+=up*.5
        for o,al in ((4,.16),(8,.12),(13,.08)):                 # soft contact shadow
            for p,q,b in out:
                g=np.stack([np.linspace(q[0,0],q[0,1],3),np.linspace(q[1,0],q[1,1],3)])+np.array([o*.7,o]); s.S.mesh(p,g,np.zeros((2,3)),z=z,opacity=al)
        for p,q,b in reversed(out):
            g=np.stack([np.linspace(q[0,0],q[0,1],9),np.linspace(q[1,0],q[1,1],9)]); s.S.mesh(p,g,np.full((2,9),b),z=z)
        return X,Y

# rake_dog hops on one leg: arm, rake and raised knee are one piece with the body (the handle crosses the knee in the painting)
ACT['rake_dog']=[({},'calm'),(dict(body=(-6,0,-30),head=10,legR=10),'happy'),(dict(body=6,head=-10,legR=-9),'shock')]
KNEEL['rake_dog']=(dict(body=(10,0,200),head=22,legR=(-38,0,-190)),'down')
LEGS['rake_dog']=('legR','legR','body','head',())
