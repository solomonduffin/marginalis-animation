"""The dog: the thread of the scene. It is after a white butterfly from the first moment. The butterfly leads it into the sheep and settles on the poet's hat; then something larger and whiter flutters down.
It bursts out of the near grass at 0.5 and thinks four times: 2.875 the sheep / 5.625 the page (ears up, a long held beat) / 6.5 crouch, wiggle, pounce / 9.25 it stops beyond the pig with its prize and watches what it has done, until the Fool jumps out."""
from kit import *; import math, json, numpy as np
D='assets/cut/s02/dog4/'; J=json.load(open(D+'poses.json')); SC=.33; sin=math.sin; X0=J['cx']; G=J['ground']; MW,MH=J['size']; P2='assets/plates/s02/'
IN=.5; SHEEP=2.875; SCARE=3.375; SPOT=5.625; CROUCH=6.5; LEAP=6.875; GRAB=7.0; OFF=7.375; HITS=8.25; REST=9.25; FLEE=11.375
_K=[(IN,-650),(IN+.125,-560),(IN+.25,-470),(IN+.375,-395),(SHEEP,640),(SHEEP+.25,682),(SCARE-.125,682),(SCARE+.125,800),(SPOT,1590),(SPOT+.25,1632),(CROUCH,1632),(LEAP,1622),(GRAB,1738),(OFF,1744),(HITS-.125,2322),(HITS,2412),(HITS+.125,2444),(HITS+.25,2620),(REST,3385),(REST+.25,3432),(FLEE,3432),(FLEE+.125,3520),(FLEE+1.375,5000)]
def x(p): return keys(p,_K,ease=lambda u:u)
def y(p): return keys(p,[(IN,540),(IN+.125,478),(IN+.25,452),(IN+.375,456),(2.2,456),(SHEEP,440),(SPOT,430),(OFF,430),(HITS,428),(HITS+.65,436),(FLEE,434),(FLEE+1.4,436)],ease=lambda u:u)
def size(p): return keys(p,[(0,.42),(2.2,.42),(SHEEP,.385),(SCARE+.5,.36),(SPOT,.33),(99,.33)],ease=lambda u:u)      # nearer to us on the field, a little further off on the meadow
def pose(p):
    n=int(round(p*8))
    if p<IN+.25: return 'leap'
    if SHEEP<=p<SHEEP+.25: return 'skid'
    if SHEEP+.25<=p<SCARE-.125: return 'alert'
    if SCARE-.125<=p<SCARE: return 'crouch'
    if SCARE<=p<SCARE+.125: return 'leap'
    if SPOT<=p<SPOT+.25: return 'skid'
    if SPOT+.25<=p<CROUCH: return 'alert'
    if CROUCH<=p<LEAP: return 'crouch'
    if LEAP<=p<GRAB: return 'leap'
    if GRAB<=p<GRAB+.25: return 'grab'
    if GRAB+.25<=p<OFF: return 'tugA' if n%2 else 'tugB'
    if HITS<=p<HITS+.25: return 'skid'
    if REST<=p<REST+.25: return 'skid'
    if REST+.25<=p<FLEE: return 'alert'
    return ('l' if SCARE+.25<=p<SCARE+.75 else 'g')+str(n%6)
def back(p): return REST+.25<=p<FLEE-.125          # stands and looks back at the builders
def holds(p): return p>=GRAB
def draw(S,t,z=0):
    p=step(t); 
    if p<IN or p>FLEE+1.6: return
    SC=size(p)
    X,Y=x(p),y(p); sun=1-ramp(p,3.,4.6)
    if abs(X-S.cam[0])>1200: return
    n=pose(p); q=J['poses'][n]; air=q['air']; lift=6 if n in('g0','l0') else 0; wig=(1.6 if int(p*8)%2 else -1.6) if n=='crouch' else 0
    if sun>0 and p>IN+.2: glow(S,X+40,Y-30,sun); dust(S,p,X,Y,sun)
    w=230 if n[1:]=='0' or n=='leap' else 150 if n[1:]in('2','3') else 190; k=.46*(1-.6*min(1,air/45)); S.points([[X,Y+2],[X,Y+1]],[[w*(1-.25*min(1,air/45)),20],[w*.6,10]],[(.07,.05,.05,k*.8),(.06,.04,.04,k)],z=z)
    S.sprite(D+n+'.png',X,Y-lift,scale=SC,anchor=(X0/MW,G/MH),flip=back(p),rot=wig,z=z,tint=(1+.10*sun,1+.08*sun,1+.04*sun),contrast=1+.10*sun,edge=.85,shadow=.40,shadow_blur=7,shadow_off=(3,5))
    if holds(p):
        mx,my=q['mouth']; run=p>=OFF and not REST+.25<=p<FLEE; f=-1 if back(p) else 1; a=(24+16*sin(p*23) if run else (4+3*sin(p*2.6))*f if p>=OFF else 52 if n=='grab' else (30 if n=='tugA' else -26)); S.sprite(P2+'page.png',X+f*(mx-X0)*SC,Y-lift+(my-G)*SC-2,h=66,anchor=(.5,.05),rot=a,z=z,shadow=.35,shadow_blur=5,shadow_off=(3,4),wave=(4,46,p*19,1))

def glow(S,X,Y,k):
    """the sun lies on the near strip of the field, where the dog runs: the soil is paler round it than anywhere else"""
    S.points([[X,Y],[X+10,Y+6]],[[900,250],[520,150]],[(.98,.80,.52,.17*k),(1.,.86,.62,.22*k)],z=0)
def dust(S,p,X,Y,k):
    """dry earth kicked up behind it"""
    q=[];c=[];w=[]
    for j in range(1,6):
        p0=p-j*.125
        if p0<IN+.25 or p0>SHEEP+.1: continue
        r=np.random.RandomState(int(round(p0*8))); a=j/6.
        for i in range(5): q.append([x(p0)-60+r.uniform(-34,34),y(p0)-4-r.uniform(4,34)*a*1.6]); s=r.uniform(14,34)*(.6+a); w.append([s*1.5,s]); c.append((.93,.78,.56,.42*(1-a)*k))
    if q: S.points(np.array(q),np.array(w),np.array(c),z=0)
# the butterfly has a lane of its own: low over the dark soil, up against the dark tree, past the painter's blue skirt, between the legs of the easel, over the river to the hat. Never across the horse, the sheep or the swans.
_BX=[(.125,-440),(.5,-325),(IN+.375,-160),(1.6,268),(2.2,540),(2.625,722),(SHEEP,800),(SHEEP+.25,852),(SCARE,884),(SCARE+.25,1030),(3.9,1150),(4.25,1262),(4.5,1392),(4.75,1520),(5.05,1690)]
_BY=[(.125,500),(.5,392),(IN+.375,384),(1.6,402),(2.2,394),(2.625,300),(SHEEP,150),(SHEEP+.25,108),(SCARE,112),(SCARE+.25,122),(3.9,176),(4.25,236),(4.5,232),(4.75,132),(5.05,84)]
def fly(p): e=lambda u:u; return keys(p,_BX,ease=e)+16*sin(p*3.1),keys(p,_BY,ease=e)-14*sin(p*5.3)-9*(int(p*8)%3==0)+7*(int(p*8)%3==1)
def low(p): return ramp(p,.5,.75)*(1-ramp(p,2.,2.3))      # under the white horse: down over the dark furrows, just above the grass, below every hoof
def butterfly(S,t,front=False):
    """the white butterfly: just out of the dog's reach all the way, then at rest on the poet's hat (scene.py gives the place)"""
    p=step(t)
    if p<.125 or front!=(IN<=p<2.25): return
    w=low(p); n=int(round(p*8)); on=p>=SPOT-.25; u=ramp(p,SPOT-.625,SPOT-.25); hx,hy=S.perch; fx,fy=fly(p); fy=fy*(1-w)+(431+6*sin(p*9))*w; X,Y=fx+(hx-fx)*u,fy+(hy-fy)*u
    if abs(X-S.cam[0])>1100: return
    f=(.92 if int(p*2)%3 else .66) if on else (1.,.62,.34,.70)[n%4]; ro=20 if on else 14+10*sin(p*4); k=.20-.07*u; k*=1+(.42-.14*w)*(1-ramp(p,3.2,4.8)); e=k/.20
    B='assets/cut/s02/bfly.png'; q=dict(scale=k,anchor=(.70,.835)); far=dict(tint=(.86,.86,.90))
    if on: S.sprite(B,X,Y,sx=f*.95,rot=ro-24,tint=(.78,.78,.84),**q)          # at rest the wings are closed, one behind the other
    else: S.sprite(B,X,Y,sx=f*.8+.12,flip=True,rot=ro+16,**far,**q)
    S.sprite(B,X,Y,sx=max(.16,f),rot=ro-6,shadow=.35,shadow_blur=5,shadow_off=(4,8),**q); S.points([[X+1,Y-1]],[[5.5*e,17*e]],(.10,.08,.08,1.),rot=ro+34)
