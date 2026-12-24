"""Motion helpers for the villagers (all rigs face RIGHT; flip=True faces left). Angles assume a villager rig.
   import sys; sys.path.insert(0,'scenes/t_villagers'); from moves import *
Give every move the STEPPED time p=step(t)."""
import math
def clampu(u): return 0. if u<0 else 1. if u>1 else u
def _own(P,o): return {k:v for k,v in o.items() if k in P.parts or k=='root'}
def _leg(P,n,fwd):
    """leg n so that it stands fwd degrees forward of straight down, whatever the painter drew"""
    return (P.rig.get('leg0',{}).get(n,0)-fwd,P.rig.get('hip',{}).get(n,0),0)
def KNEEL(P,height,u=1.):
    """Kneel on both knees. u 0 standing .. 1 down. Works for every rig; for a big slow shot of a gown use the painted kneeling twin P.rig['kneeler']"""
    r=P.rig.get('kneel') or {}; o={}
    for n in('shinL','shinR'):
        if n in r: o[n]=r[n]*u
    if o: o['root']=(0,0,r['drop']*height*u)
    elif 'hips' in P.parts and u>0: k=1-.36*u; w=1+.10*u; o=dict(root=(0,0,0,w,k),torso=(7*u,0,0,1/w,1/k))   # a gown sinks into its own folds
    elif u>0: o=dict(root=(7*u,0,0,1+.06*u,1-.2*u))
    return o
def VWALK(P,p,height,rate=1.4,amp=1.,ph=0.,arms=1.):
    """Walk to the right. The legs really pass each other. A gown rocks and hops instead of stepping. A spear stays upright."""
    a=p*rate*2*math.pi+ph; s,c=math.sin(a),math.cos(a); o=dict(head=3*math.sin(2*a),torso=1.5*s,tail=10*math.sin(a-.8))
    if 'legL' in P.parts: o.update(legL=_leg(P,'legL',2+22*amp*s),legR=_leg(P,'legR',2-22*amp*s),shinL=max(0,26*amp*c),shinR=max(0,-26*amp*c),root=(0,0,-abs(c)*.012*height*amp))
    else: o['root']=(3.2*s*amp,0,-abs(s)*.016*height*amp)
    k=arms*(.35 if 'spear' in P.parts else 0 if 'tool' in P.parts or 'load' in P.parts else 1); o.update(armL=11*s*k,armR=-11*s*k,foreL=6*s*k,foreR=-6*s*k)
    if 'spear' in P.parts: o['spear']=-(o['arm'+P.parts['spear']['parent'][-1]]+o['torso'])
    return _own(P,o)
def MARCH(P,p,height,rate=1.5,ph=0.):
    """Goose step, everybody the same: stiff knee, snap, hold. Same p and ph = perfect unison."""
    u=(p*rate+ph)%1; L=u<.5; k=(1. if (u%.5)<.3 else .3); o=dict(torso=-2,head=0,root=(0,0,-.012*height*k))
    if 'legL' in P.parts: up,dn=46*k-6,-6*k; o.update(legL=_leg(P,'legL',up if L else dn),legR=_leg(P,'legR',dn if L else up))
    else: o['root']=(4*k*(1 if L else -1),0,-.016*height*k)
    if 'tool' not in P.parts and 'load' not in P.parts: o.update(armL=8*k*(1 if L else -1),armR=-8*k*(1 if L else -1))
    if 'spear' in P.parts: o['spear']=-(o['arm'+P.parts['spear']['parent'][-1]]+o['torso'])
    return _own(P,o)
def CHEER(P,p,height,ph=0.,rate=1.7):
    """Arms up and hopping"""
    a=p*rate*2*math.pi+ph; h=max(0,math.sin(a)); w=12*math.sin(2*a); up=P.rig.get('up',{}); o={k:v+(w if 'fore' in k or k not in('armL','armR') else w*.5) for k,v in up.items()}; o.update(root=(2*math.sin(a),0,-.055*height*h),head=-8+4*math.sin(2*a),tail=18*math.sin(a),legL=6*h,legR=-8*h,shinR=14*h); return _own(P,o)
def POINT(P,p,ph=0.): o=dict(P.rig.get('point',{})); o['head']=o.get('head',0)-4; o['torso']=2+1.5*math.sin(p*3+ph); return _own(P,o)
def TREMBLE(P,p,ph=0.):
    k=int(round(p*8)); s=1 if k%2 else -1; return _own(P,dict(torso=5+1.2*s,head=7-2.4*s,armL=2.2*s,armR=-2.2*s,foreL=3*s,foreR=-3*s,tail=5*s,root=(0,1.3*s,0)))
def LOOKUP(P,p,ph=0.): return _own(P,dict(head=-15+1.5*math.sin(p*1.7+ph),torso=-5,tail=-8))
def IDLE(P,p,ph=0.): return _own(P,dict(head=3*math.sin(p*1.3+ph)+2*math.sin(p*.6+2*ph),torso=1.2*math.sin(p*.9+ph),armL=2*math.sin(p*1.1+ph),armR=-2*math.sin(p*1.2+ph),tail=4*math.sin(p*1.6+ph)))
def HAT_DROP(u,h=520,land=.55):
    """order_hat pose for the hat of Order falling onto a head, u 0..1 over about .6 s. draw with show=('order',)"""
    u=clampu(u); return (0,0,-h*(1-(u/land)**2)) if u<land else (0,0,0,1.06,.80) if u<land+.2 else (0,0,0)
def TIP_HAT(P,u):
    """lift the own hat (part 'hat') off the head and put it back, u 0..1"""
    s=math.sin(math.pi*clampu(u)); return _own(P,dict(hat=(-14*s,-30*s,-150*s),head=6*s,torso=3*s))
def WORK(P,p,kind,ph=0.):
    """kind: 'hod' (carry, bent), 'mason' (stirs the mortar), 'crank' (turns a wheel with both hands)"""
    a=(p*.9+ph)*2*math.pi; s,c=math.sin(a),math.cos(a)
    if kind=='mason': return _own(P,dict(torso=5+7*s,armL=5*c,armR=5*c,head=-3*s,root=(0,0,0)))
    if kind=='crank': return _own(P,dict(torso=5*c,armR=14*s,armL=14*s,head=4*c))
    return _own(P,dict(torso=4+2*s,head=-6+2*c))
