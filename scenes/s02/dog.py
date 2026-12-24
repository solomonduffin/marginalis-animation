"""The dog: the thread of the scene. It scatters the sheep, spots the page, steals it, trips the builder and turns the Fool round.
It thinks three times: 5.4 the sheep (stop, look, leap) / 9.1 the page (ears up, a long held beat) / 9.75 crouch, wiggle, pounce."""
from kit import *; import math, json
D='assets/cut/s02/dog/'; J=json.load(open(D+'poses.json')); SC=.33; sin=math.sin; X0=J['cx']; G=J['ground']; MW,MH=J['size']; P2='assets/plates/s02/'
SHEEP=5.375; SCARE=6.0; SPOT=9.0; CROUCH=9.75; LEAP=10.0; GRAB=10.125; OFF=10.875
_K=[(.9,-1010),(SHEEP,640),(SHEEP+.25,682),(SCARE-.125,682),(SCARE+.125,800),(SPOT,1770),(SPOT+.25,1812),(CROUCH,1812),(LEAP,1800),(GRAB,2010),(OFF,2016),(11.5,2520),(12.25,3300),(12.875,3690),(13.5,4250),(14.5,5200)]
def x(p): return keys(p,_K,ease=lambda u:u)
def y(p): return keys(p,[(0,430),(OFF,430),(11.4,432),(13.,430),(14.5,436)],ease=lambda u:u)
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
    return ('l' if 6.375<=p<7. else 'g')+str(n%6)
def holds(p): return p>=GRAB
def draw(S,t,z=0):
    p=step(t); 
    if p<.9 or p>14.7: return
    X,Y=x(p),y(p)
    if abs(X-S.cam[0])>1200: return
    n=pose(p); q=J['poses'][n]; air=q['air']; lift=6 if n in('g0','l0') else 0; wig=(1.6 if int(p*8)%2 else -1.6) if n=='crouch' else 0
    w=230 if n[1:]=='0' or n=='leap' else 150 if n[1:]in('2','3') else 190; k=.46*(1-.6*min(1,air/45)); S.points([[X,Y+2],[X,Y+1]],[[w*(1-.25*min(1,air/45)),20],[w*.6,10]],[(.07,.05,.05,k*.8),(.06,.04,.04,k)],z=z)
    S.sprite(D+n+'.png',X,Y-lift,scale=SC,anchor=(X0/MW,G/MH),rot=wig,z=z,shadow=.36,shadow_blur=7,shadow_off=(3,5))
    if holds(p):
        mx,my=q['mouth']; run=p>=OFF; a=(24+16*sin(p*23) if run else 52 if n=='grab' else (30 if n=='tugA' else -26)); S.sprite(P2+'page.png',X+(mx-X0)*SC,Y-lift+(my-G)*SC-2,h=60,anchor=(.5,.05),rot=a,z=z,shadow=.35,shadow_blur=5,shadow_off=(3,4),wave=(4,46,p*19,1))
