"""The dog: the thread of the scene. It is after a white butterfly from the first moment. The butterfly leads it into the sheep and settles on the poet's hat; then something larger and whiter flutters down.
It thinks four times: 4.0 the sheep / 7.125 the page (ears up, a long held beat) / 8.0 crouch, wiggle, pounce / 10.75 it stops beyond the pig with its prize and watches what it has done, until the Fool jumps out."""
from kit import *; import math, json
D='assets/cut/s02/dog/'; J=json.load(open(D+'poses.json')); SC=.33; sin=math.sin; X0=J['cx']; G=J['ground']; MW,MH=J['size']; P2='assets/plates/s02/'
SHEEP=4.0; SCARE=4.5; SPOT=7.125; CROUCH=8.0; LEAP=8.375; GRAB=8.5; OFF=8.875; HITS=9.75; REST=10.75; FLEE=13.125
_K=[(.9,-1010),(SHEEP,640),(SHEEP+.25,682),(SCARE-.125,682),(SCARE+.125,800),(SPOT,1590),(SPOT+.25,1632),(CROUCH,1632),(LEAP,1622),(GRAB,1738),(OFF,1744),(HITS-.125,2322),(HITS,2412),(HITS+.125,2444),(HITS+.25,2620),(REST,3385),(REST+.25,3432),(FLEE,3432),(FLEE+.125,3520),(14.5,5000)]
def x(p): return keys(p,_K,ease=lambda u:u)
def y(p): return keys(p,[(0,430),(OFF,430),(9.75,428),(10.4,436),(13.,434),(14.5,436)],ease=lambda u:u)
def pose(p):
    n=int(round(p*8))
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
    if p<.9 or p>14.7: return
    X,Y=x(p),y(p)
    if abs(X-S.cam[0])>1200: return
    n=pose(p); q=J['poses'][n]; air=q['air']; lift=6 if n in('g0','l0') else 0; wig=(1.6 if int(p*8)%2 else -1.6) if n=='crouch' else 0
    w=230 if n[1:]=='0' or n=='leap' else 150 if n[1:]in('2','3') else 190; k=.46*(1-.6*min(1,air/45)); S.points([[X,Y+2],[X,Y+1]],[[w*(1-.25*min(1,air/45)),20],[w*.6,10]],[(.07,.05,.05,k*.8),(.06,.04,.04,k)],z=z)
    S.sprite(D+n+'.png',X,Y-lift,scale=SC,anchor=(X0/MW,G/MH),flip=back(p),rot=wig,z=z,shadow=.36,shadow_blur=7,shadow_off=(3,5))
    if holds(p):
        mx,my=q['mouth']; run=p>=OFF and not REST+.25<=p<FLEE; f=-1 if back(p) else 1; a=(24+16*sin(p*23) if run else (4+3*sin(p*2.6))*f if p>=OFF else 52 if n=='grab' else (30 if n=='tugA' else -26)); S.sprite(P2+'page.png',X+f*(mx-X0)*SC,Y-lift+(my-G)*SC-2,h=66,anchor=(.5,.05),rot=a,z=z,shadow=.35,shadow_blur=5,shadow_off=(3,4),wave=(4,46,p*19,1))

def butterfly(S,t):
    """the white butterfly: just out of the dog's reach all the way, then at rest on the poet's hat (scene.py gives the place)"""
    p=step(t)
    if p<.5: return
    n=int(round(p*8)); on=p>=SPOT-.25; u=ramp(p,SPOT-1.,SPOT-.25); hx,hy=S.perch; fx,fy=x(max(p,.9))+(p-.9 if p<.9 else 0)*530+196+26*sin(p*3.1),338-46*sin(p*2.3)-24*(n%3==0)+16*(n%3==1); X,Y=fx+(hx-fx)*u,fy+(hy-fy)*u
    if abs(X-S.cam[0])>1100: return
    f=(.92 if int(p*2)%3 else .66) if on else (1.,.42,.12,.55)[n%4]; ro=20 if on else 14+10*sin(p*4); k=.20-.07*u
    B='assets/cut/s02/bfly.png'; q=dict(scale=k,anchor=(.86,.84))
    if on: S.sprite(B,X,Y,sx=f*.95,rot=ro-24,tint=(.78,.78,.84),**q)          # at rest the wings are closed, one behind the other
    else: S.sprite(B,X,Y,sx=f*.8+.12,flip=True,rot=ro+16,tint=(.80,.80,.86),**q)
    S.sprite(B,X,Y,sx=max(.16,f),rot=ro-6,shadow=.35,shadow_blur=5,shadow_off=(4,8),**q); S.points([[X+1,Y-1]],[[5.5,17]],(.10,.08,.08,1.),rot=ro+34)
