"""Timing helpers. Manuscript things use step(t) (8 poses a second). Cosmic things use t directly (24)."""
import math,random
import numpy as np
FPS=24; POSE=8
def step(t,fps=POSE): return math.floor(t*fps+1e-6)/fps
def clamp(x,a=0.,b=1.): return a if x<a else b if x>b else x
def lerp(a,b,u): return a+(b-a)*u
def prog(t,t0,t1): return clamp((t-t0)/max(1e-9,t1-t0))
def smooth(u): u=clamp(u); return u*u*(3-2*u)
def smoother(u): u=clamp(u); return u*u*u*(u*(u*6-15)+10)
def ease_in(u,p=2): return clamp(u)**p
def ease_out(u,p=2): return 1-(1-clamp(u))**p
def ease_io(u,p=2): u=clamp(u); return .5*(2*u)**p if u<.5 else 1-.5*(2-2*u)**p
def back_out(u,s=1.70158): u=clamp(u)-1; return u*u*((s+1)*u+s)+1
def elastic(u,f=3.,d=5.): u=clamp(u); return 1-math.exp(-d*u)*math.cos(f*2*math.pi*u) if u<1 else 1.
def bounce(u):
    u=clamp(u); n,d=7.5625,2.75
    if u<1/d: return n*u*u
    if u<2/d: u-=1.5/d; return n*u*u+.75
    if u<2.5/d: u-=2.25/d; return n*u*u+.9375
    u-=2.625/d; return n*u*u+.984375
def ramp(t,t0,t1,a=0.,b=1.,ease=smooth): return lerp(a,b,ease(prog(t,t0,t1)))
def _mix(a,b,u):
    if isinstance(a,dict) or isinstance(b,dict):
        a=a or {}; b=b or {}; return {k:_mix(a.get(k,0),b.get(k,0),u) for k in {**a,**b}}
    if isinstance(a,(tuple,list)) or isinstance(b,(tuple,list)):
        n=len(a) if isinstance(a,(tuple,list)) else len(b)
        if not isinstance(a,(tuple,list)): a=(a,)+(0,)*(n-1)
        if not isinstance(b,(tuple,list)): b=(b,)+(0,)*(n-1)
        return tuple(_mix(x,y,u) for x,y in zip(a,b))
    if isinstance(a,str) or isinstance(b,str) or a is None or b is None: return a if u<1 else b
    return a+(b-a)*u
def keys(t,ks,ease=smooth):
    """keys(t,[(time,value[,ease]),...]). Values: numbers, tuples, dicts of numbers, or strings (strings swap, never blend).
    The optional ease belongs to the move INTO that key. Use ease='hold' for a snap."""
    if t<=ks[0][0]: return ks[0][1]
    for a,b in zip(ks,ks[1:]):
        if t<b[0]:
            e=b[2] if len(b)>2 else ease
            if e=='hold': return a[1]
            return _mix(a[1],b[1],e(prog(t,a[0],b[0])))
    return ks[-1][1]
def pick(t,ks):
    """Snap to the latest value: pick(t,[(0,'calm'),(1.2,'shock')])"""
    v=ks[0][1]
    for k in ks:
        if t>=k[0]-1e-6: v=k[1]
    return v
def rnd(*key):
    """Stable random 0..1 for any key."""
    return random.Random(repr(key)).random()
def rnds(a,b,*key): return a+(b-a)*rnd(*key)
def noise1(x,seed=0):
    i=math.floor(x); f=x-i; return lerp(rnd('n',seed,i),rnd('n',seed,i+1),smooth(f))*2-1
def add(*poses):
    out={}
    for p in poses:
        for k,v in (p or {}).items():
            if k in out:
                a=out[k]; a=a if isinstance(a,tuple) else (a,); b=v if isinstance(v,tuple) else (v,)
                n=max(len(a),len(b)); a=a+(0,)*(n-len(a)); b=b+(0,)*(n-len(b)); out[k]=tuple(x+y for x,y in zip(a,b)) if n>1 else a[0]+b[0]
            else: out[k]=v
    return out
# ---- stock moves for the standard biped rig (head, torso, armL, foreL, armR, foreR, legL, shinL, legR, shinR, earL, earR) ----
def walk(t,rate=1.6,amp=1.,bob=6):
    p=t*rate*2*math.pi; s,c=math.sin(p),math.cos(p)
    return dict(legL=26*amp*s,legR=-26*amp*s,shinL=max(0,28*amp*-c),shinR=max(0,28*amp*c),armL=-22*amp*s,armR=22*amp*s,foreL=-12*amp-8*s,foreR=-12*amp+8*s,head=3*math.sin(2*p),earL=9*math.sin(2*p+.8),earR=9*math.sin(2*p+.3),root=(3*s*amp,0,-abs(c)*bob*amp))
def skip(t,rate=1.3,amp=1.):
    p=t*rate*2*math.pi; w=walk(t,rate,1.25*amp); w['root']=(6*math.sin(p),0,-abs(math.sin(p))*34*amp); w['armL']=-38*math.sin(p)*amp; w['armR']=38*math.sin(p)*amp; return w
def idle(t,amp=1.,seed=0): return dict(head=2.2*amp*math.sin(t*1.7+seed),torso=.9*amp*math.sin(t*1.1+seed*2),armL=2*amp*math.sin(t*1.3+seed),armR=-2*amp*math.sin(t*1.5+seed),earL=4*amp*math.sin(t*2.3+seed),earR=-4*amp*math.sin(t*2.1+seed))
def work(t,rate=.9,a0=-60,a1=35,part='armR',fore='foreR'):
    """Raise slowly, strike fast."""
    u=(t*rate)%1; v=ease_io(u/.65) if u<.65 else 1-ease_in((u-.65)/.12,2) if u<.77 else 0
    return {part:lerp(a1,a0,v),fore:lerp(-5,-30,v),'torso':lerp(5,-4,v),'head':lerp(4,-5,v)}

def dangle(t,amp=1.,rate=1.1,seed=0):
    """lagging swing for the Fool's tassels, ears and crest. Add to any pose: add(walk(p), dangle(t))"""
    import math
    T=math.floor(t*8+1e-6)/8; o={}
    for i,(k,a) in enumerate((('tasA',16),('tasB',16),('tasC',13),('tasD',13),('tasL',12),('tasR',12),('earL',5),('earR',7),('crest',6),('m_thread',14),('m_crest',5),('thread',14))): o[k]=amp*a*math.sin(2*math.pi*rate*(T-.125)+i*1.7+seed*2.3)
    return o
# The Fool lifted by the power (end of s04, start of s05): a dancer in a circle, never a cross. Add small sways and dangle() on top.
FLOAT=dict(torso=-7,head=10,armL=138,foreL=-22,armR=-104,foreR=-20,legL=34,shinL=-18,legR=-26,shinR=20,h_compass=50,crest=-16)
