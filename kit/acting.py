"""Clear acting for paper puppets: move, arrive, HOLD. Still 8 poses a second, but far fewer different poses and faces.
    from kit.acting import beats
    B=[dict(t=0,  pose=dict(torso=4,head=-6),            face='worry'),
       dict(t=2.5,pose=dict(torso=-8,head=10,armL=60),   face='wonder', mv=4),
       dict(t=5,  pose=dict(torso=6,head=-4),            face='sad', x=-200)]
    a=beats(t,B); S.fool.draw(a['x'],Y,H,t=t,pose=a['pose'],face=a['face'],swap=a['swap'],...)
A beat begins at t with a small wind-up the other way, takes mv poses to arrive (default 3 = 0.375 s) and then stands still until the next beat.
pose: main joints. Any other number in the beat (x, y, h, rot, look ...) moves the same way; words (face, mface) and swap snap.
The face snaps on pose fs of the move (default 1: the face leads, the body follows; use fs=mv to let the body arrive first).
During a hold only the light things swing: tassels, ears, hem (soft=.5; soft=0 for a dead stop). blink=True adds one-pose blinks about every 3.5 s.
a['held'] = seconds since he arrived; a['i'] = number of the beat."""
import math
from .motion import step,_mix,add,dangle,rnd
MAIN=('root','torso','head','armL','armR','foreL','foreR','foreLo','foreRo','legL','legR','shinL','shinR','handL','handR','h_compass','m_stick','m_head','crest')
def _norm(b): return {**b,'pose':dict(b.get('pose') or {})}
def beats(t,B,mv=3,soft=.5,blink=False,seed=0):
    p=step(t); i=max([k for k,b in enumerate(B) if p>=b['t']-1e-6] or [0]); b=_norm(B[i]); a=_norm(B[i-1]) if i else b
    n=b.get('mv',mv); k=round((p-b['t'])*8)+1; u=1. if i==0 or k>=n else k/n
    e=1. if u>=1 else (-.10 if (k==1 and n>=3 and b.get('ant',True)) else u*u*(3-2*u))
    keys=[q for q in {**a,**b} if q not in('t','pose','face','mface','swap','mv','fs','ant','soft','show') and isinstance(b.get(q,a.get(q)),(int,float))]
    o={q:(a.get(q,b.get(q))+(b.get(q,a.get(q))-a.get(q,b.get(q)))*e) for q in keys}
    pose=_mix(a['pose'],b['pose'],e) if e<1 else dict(b['pose'])
    s=b.get('soft',soft); pose=add(pose,{q:v for q,v in dangle(t,s*(1. if u<1 else max(.35,1.-.35*(k-n)/8)),rate=.7,seed=seed).items()}) if s else pose
    src=b if (i==0 or k>=b.get('fs',1)) else a; face=src.get('face',a.get('face')); swap=dict(src.get('swap') or {})
    if blink and u>=1 and k-n>4 and (k+int(rnd('bl',seed,i)*28))%28==0: swap['eyes']='closed'
    return {**o,'pose':pose,'face':face,'mface':src.get('mface',a.get('mface')),'swap':swap,'show':src.get('show',a.get('show',())),'held':max(0.,(k-n)/8.) if u>=1 else 0.,'i':i}
