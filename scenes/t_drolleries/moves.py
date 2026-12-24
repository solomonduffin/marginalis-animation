"""Moves for the drolleries. In any scene:
    import sys; sys.path.insert(0,'scenes/t_drolleries'); import moves as dm
Always give them stepped time: p=step(t). They return a pose dict: P.draw(...,pose=dm.trot(p)). Combine with kit.motion.add.
Every beast of this group has one-piece legs, so the kit's walk() works too but looks too wide: use beast_walk."""
import math
S=math.sin; TAU=2*math.pi
def snail_crawl(t,rate=.45,amp=1.):
    """neck stretches out, holds, the shell catches up with a small rock. Move x with snail_x so the foot does not slide."""
    u=(t*rate)%1; k=_reach(u)*amp
    return dict(neck=(-5*k,-34*k,10*k,1+.10*k,1-.05*k),head=(4*k,-22*k,0),shell=(-3.2*S(TAU*u)*amp,0,0),foot=(0,0,0,1+.035*k,1-.02*k),eyeL=9*S(TAU*u+.6)*amp,eyeR=-8*S(TAU*u+1.5)*amp,feelL=14*S(TAU*u*2),feelR=-12*S(TAU*u*2+1))
def _reach(u): return (u/.45)**2*(3-2*u/.45) if u<.45 else 1. if u<.6 else 1-((u-.6)/.4)**2*(3-2*(u-.6)/.4)
def snail_x(t,rate=.45,stride=60):
    """distance covered (always positive): it only moves while the shell catches up"""
    n=math.floor(t*rate); u=(t*rate)%1; return stride*(n+(0 if u<.6 else ((u-.6)/.4)**2*(3-2*(u-.6)/.4)))
def snail_hide(k):
    """k 0..1: pulls its head in under the shell. Use with face='blink'."""
    return dict(neck=(-6*k,120*k,34*k,1-.42*k,1-.10*k),head=(-4*k,90*k,30*k,1-.2*k,1-.2*k),eyeL=(-10*k,0,0,1,1-.75*k),eyeR=(10*k,0,0,1,1-.75*k),shell=(0,0,14*k))
def hop(t,rate=1.6,height=70,amp=1.):
    """rabbits, cock, neck, hood. Two feet together, ears late."""
    u=(t*rate)%1; j=S(math.pi*min(1,u/.7)) if u<.7 else 0; l=S(TAU*(t-.125)*rate)
    return dict(root=(5*j*amp,0,-height*j,1+.05*(u>=.7),1-.07*(u>=.7)),legL=-20*j*amp,legR=22*j*amp,armR=-10*j*amp,armL=-8*j*amp,head=-5*j*amp,earL=16*l*amp,earR=-13*l*amp,tail=14*l*amp,wing=24*j*amp,lamp=18*l,horn=4*l)
def beast_walk(t,rate=1.25,amp=1.):
    """stiff processional walk for all the W.102 beasts, neck and hood"""
    a=S(TAU*t*rate); l=S(TAU*(t-.125)*rate)
    return dict(root=(2.4*a*amp,0,-7*abs(a)*amp),legL=15*a*amp,legR=-14*a*amp,head=4*l*amp,tail=12*l*amp,earL=9*l*amp,earR=-8*l*amp,trunk=9*l*amp,lamp=14*l*amp,neckA=4*l*amp,neckB=-3*l*amp,armR=2*l*amp,armL=-2*l*amp,horn=2*l*amp,bellR=10*l*amp,staff=0)
def trot(t,rate=2.2,amp=1.):
    """the hellmouth on its four chicken legs; the passengers bounce one step late, each on its own beat"""
    a=S(TAU*t*rate); b=S(TAU*(t-.125)*rate); c=S(TAU*(t-.25)*rate)
    return dict(root=(2.6*a*amp,0,-16*abs(a)*amp),legL=20*a*amp,legR=-20*a*amp,legL2=-18*a*amp,legR2=18*a*amp,head=-3+3*b*amp,flames=4*c*amp,demon=(2*b,0,-14*abs(b)*amp),woman=(3*c,0,-10*abs(c)*amp),manR=(-3*b,0,-12*abs(a)*amp))
def gallop(t,rate=1.8,amp=1.):
    """centaur and boar"""
    a=S(TAU*t*rate); b=S(TAU*(t-.125)*rate); return dict(root=(6*a*amp,0,-26*max(0,a)*amp),legF=(5+6*a)*amp,legB=-10*a*amp,legL=14*a*amp,legR=-10*b*amp,torso=-4*b*amp,tail=(5+7*b)*amp,armR=4*a*amp,armL=-3*b*amp)
def play(t,who='dog',rate=2.,amp=1.):
    """who: dog pig cat bull sheep rabbit_horn hood. Foot taps, instrument works, head keeps time."""
    a=S(TAU*t*rate); h=S(TAU*t*rate/2); hit=max(0,a)**.5*(1 if a>0 else 0)
    o=dict(root=(1.6*h*amp,0,-4*abs(h)),legR=-5*hit*amp,tail=8*h*amp,head=3*h*amp)
    if who in('dog','pig'): o.update(armR=(-4+4*a*amp,0,0,1+.02*a,1-.03*a),head=(3*h-2)*amp)
    if who=='cat': o.update(armR=(-13+15*hit)*amp,drum=-3*hit*amp,head=5*h*amp)
    if who in('bull','rabbit_horn'): o.update(head=(-7+3*a)*amp,horn=(0,0,0,1+.05*hit,1+.10*hit),armR=(-5+2*a)*amp,earL=8*h,earR=-8*h)
    if who=='sheep': o.update(armR=13*a*amp,bellR=-22*S(TAU*(t-.125)*rate),armL=-13*h*amp,head=5*h*amp)
    if who=='hood': o.update(horn=9*a*amp,head=4*h*amp)
    return o
def chomp(t,rate=1.6,amp=1.):
    """hellmouth: opens slowly, snaps fast, passengers duck. A bite lands at u=.70 of each cycle."""
    u=(t*rate)%1; k=-8+0*u if u<.05 else (9*(u/.6) if u<.6 else -30 if u<.85 else -12)
    d=(18 if u>=.6 and u<.85 else 0); return dict(head=k*amp,demon=(0,0,d),woman=(0,0,d*.8),manR=(6 if d else 0,0,d*1.4),flames=3*S(TAU*t*1.3),root=(0,0,5 if d else 0))
def charge(t,rate=1.1,amp=1.):
    """snail_knight: a cavalry charge at snail speed"""
    o=snail_crawl(t,rate,amp); a=S(TAU*t*rate); b=S(TAU*(t-.125)*rate); o.update(rider=(4*b*amp,0,-6*abs(b)*amp),lance=3*a*amp,riderhead=-5*b*amp,shield=3*b*amp); return o

# ---- the shell filling the frame (end of s10, start of s11). snail_shell.png is the same shell at twice the size, 3122 px wide, sharp up to w=3100 and beyond.
SHELL='assets/cut/cast/snail_shell.png'; SHELL_ANCHOR=(1986/3123,1715/2693)
def shell_fill(S,w=3600,rot=0,x=0,y=0,**fx):
    """draws the big shell with the centre of its spiral exactly at (x,y). w=3600 covers a 1920x1080 frame."""
    S.sprite(SHELL,x,y,w=w,anchor=SHELL_ANCHOR,rot=rot,**fx)
def spiral_offset(height):
    """where the spiral centre is, seen from the snail's feet (facing left), for a snail drawn at this height"""
    s=height/1540.; return 310*s,-684*s
