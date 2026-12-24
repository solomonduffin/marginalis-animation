"""Moves for the heaven-and-hell family. In a scene:
    from scenes.t_heavenhell.moves import *      # needs no setup; pure functions of t
Every pose helper returns a dict to pass as pose=, and mixes with others through add(...)."""
import math,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kit.motion import *
def flap(t,rate=1.1,amp=14,seed=0):
    """wings: slow lift, quick fall. Any angel, and the worrier. rate 2.5 = flutter, .5 = resting breath."""
    u=(t*rate+seed*.37)%1; a=amp*(smooth(u/.62) if u<.62 else 1-smooth((u-.62)/.38))-amp*.35
    return dict(wingL=a,wingR=-a,root=(0,0,-a*.5))
def tumble(t,t0,t1,a,b,height,turns=1.5,arc=-260,seed=0):
    """fall from a to b (points of the body's middle), turning. Returns keywords: P.draw(t=p,**tumble(...))"""
    u=clamp((t-t0)/max(1e-6,t1-t0)); r=360*turns*u; cx=lerp(a[0],b[0],u); cy=lerp(a[1],b[1],u*u)+arc*math.sin(math.pi*u)*(1-u*.4); q=math.radians(r); h=height*.5; k=22*(1 if u<1 else 0)
    f=lambda s,w: k*math.sin(t*w+s+seed)
    return dict(x=cx-h*math.sin(q),y=cy+h*math.cos(q),height=height,rot=r,seed=seed,pose=dict(armL=f(0,11),armR=f(2,10),foreL=f(1,13),foreR=f(3,12),legL=f(4,9)*.7,legR=f(5,9)*.7,head=f(6,7)*.5,wingL=f(1,15),wingR=f(3,15),tail=f(2,8)))
def argue(t,side=0,beat=1.5,seed=0,amp=1.):
    """two figures quarrel by turns: side 0 talks first, side 1 answers. Returns (pose, talking?).
    amp: 1 for sitter, giant, violet, trumpeter; .5 for sewer, helper; .3 for whome, worrier (their arms open at the shoulder beyond that)"""
    k=int(t/beat); talk=(k%2)==side; u=(t/beat)%1; e=amp*smooth(min(u/.15,(1-u)/.15,1)); j=math.sin(t*2*math.pi*2.6+seed)
    if talk: return dict(head=(5+5*j)*e,torso=3*e,armL=(16+7*j)*e,foreL=(-14*j)*e,armR=(-16-7*j)*e,foreR=(12*j)*e,arms=4*j*e),True
    return dict(head=-7*e,torso=-3*e,armL=-6*e,armR=6*e,root=(0,0,3*abs(j)*e*(rnd(k,seed)>.6))),False
def pull(t,rate=.8,amp=1.):
    """sewer or stocking hauling a thread or a rope: lean, heave, slip a little"""
    u=(t*rate)%1; h=smooth(u/.35)-smooth((u-.55)/.45)*(u>.55)
    return dict(torso=-8*h*amp,head=5*h*amp,armL=9*h*amp,foreL=-12*h*amp,armR=-8*h*amp,foreR=-10*h*amp,arms=6*h*amp,legs=2*h*amp)
def sew(t,rate=.9):
    """the sewer's near hand draws the needle up and away, the other holds the cloth"""
    u=(t*rate)%1; h=smooth(u/.6) if u<.6 else 1-smooth((u-.6)/.4)
    return dict(armR=-14*h,foreR=-38*h,armL=4*h,head=3*h,torso=1.5*h)
def offer(t,t0=0,dur=1.4):
    """the LITTLE ANGEL holds out its hand: shy half-reach, stop, then all the way"""
    a=keys(t,[(t0,0),(t0+dur*.35,.45),(t0+dur*.55,.4),(t0+dur,1)]); b=math.sin((t-t0)*1.6)*a
    return dict(armL=-52+52*a+1.5*b,foreL=-34+34*a+3*b,head=-3-6*a+1.2*b,wingL=5*a+2*b,wingR=-5*a-2*b)
def preen(t):
    """the SITTER arranging himself, hand on hip, chin up"""
    return dict(head=-6+3*math.sin(t*1.3),torso=1.5*math.sin(t*.9),armL=8+5*math.sin(t*1.1),foreL=-10+6*math.sin(t*1.7),armR=-8-4*math.sin(t*1.2),foreR=14+8*math.sin(t*2.1),shinL=3*math.sin(t*2.4))
# the golden angel's build, in its own units
_H,_HALF,_ARM,_TH,_UP,_OFF=1734.,193.5,568.,15.3,1383-185.,129.5
def hold_hands_ring(n,radius,t=0,cx=0,cy=0,turn=6.,height=None,heads='out',breath=.012,start=0.,rate=.9,fit=1.):
    """n GOLDEN ANGELS round a circle, hand meeting hand at `radius`. Returns a list of keyword dicts:
         for q in hold_hands_ring(24,430,t): P.draw(t=p,gild=1,**q)
    turn: degrees a second (negative = other way). heads 'out' (skirts taper to the centre) or 'in'.
    height: leave out for the natural fit, or give one and the arms bend up to meet (taller = arms higher).
    natural height = radius*sin(180/n)/.427: 12 at 430 -> 260, 24 at 430 -> 131, 48 at 860 -> 132."""
    R=radius*(1+breath*math.sin(t*2*math.pi*rate*.5)); half=radius*math.sin(math.pi/n); H=height or half/((_HALF+_ARM*math.cos(math.radians(_TH+4)))/_H)*fit; s=H/_H
    c=clamp((R*math.sin(math.pi/n)/s-_HALF)/_ARM,-1,1); th=math.degrees(math.acos(c)); d=th-_TH; up=(_UP+_ARM*math.sin(math.radians(th)))*s; g=1 if heads=='out' else -1; o=[]
    for i in range(n):
        f=start+turn*t+360*i/n; a=math.radians(f); r=f if g>0 else f+180; q=math.radians(r); k=R*math.cos(math.pi/n)-g*up
        w=flap(t,rate,10,seed=i%2*1.35); sw=4*math.sin(t*2*math.pi*rate*.5+math.pi*(i%2))
        o.append(dict(x=cx+math.sin(a)*k-math.cos(q)*_OFF*s,y=cy-math.cos(a)*k-math.sin(q)*_OFF*s,height=H,rot=r,seed=i,jitter=.25,pose=dict(armL=d,armR=-d,wingL=w['wingL'],wingR=w['wingR'],head=sw)))
    return o
