"""s15: what the Fool does. fool(t) -> where he stands on screen, how big, pose, face; numpy only (used by scene.py and by the quick look without the GPU).
Angles: legs, arms: positive swings to screen left. He faces left, towards his valley."""
import math,numpy as np
from geo import *
from kit.motion import step,pick,dangle,add,skip
C=('compass','crown'); CO=('compass','crown','openL')
def P(dy=0,dx=0,**k): k['root']=(k.pop('rot',0),dx,dy); return k          # dx, dy in thousandths of his height
# ---- A: small on the plain
STAND=P(legL=6,shinL=-4,legR=-8,shinR=4,armL=14,foreL=-6,armR=-12,foreR=8,h_compass=25,head=-4,torso=-2)
GAZE =P(legL=6,shinL=-4,legR=-8,shinR=4,armL=8,foreL=0,armR=-10,foreR=8,h_compass=25,head=14,torso=5,crest=12)
SEE  =P(legL=8,shinL=-6,legR=-10,shinR=4,armL=-16,foreL=-12,armR=-24,foreR=6,h_compass=25,head=-12,torso=-7,crest=-20)
BACK =P(legL=26,shinL=-22,legR=-14,shinR=-6,armL=52,foreLo=48,armR=-52,foreR=-20,h_compass=30,head=10,torso=14,crest=22,dx=20)
LIFT =P(legL=48,shinL=-70,legR=2,shinR=-6,armL=66,foreLo=60,armR=-64,foreR=-22,h_compass=30,head=6,torso=12,crest=26,dy=-34)
LOOK =P(legL=14,shinL=-16,legR=-6,shinR=-14,armL=22,foreLo=6,armR=-24,foreR=10,h_compass=30,head=-16,torso=-17,crest=-16,dy=8)
JOY1 =P(legL=10,shinL=-10,legR=-14,shinR=8,armL=112,foreLo=34,armR=-112,foreR=-28,h_compass=70,head=8,torso=4,crest=18,dy=0)
JOY2 =P(legL=34,shinL=-52,legR=-22,shinR=-26,armL=132,foreLo=20,armR=-128,foreR=-20,h_compass=70,head=-6,torso=-3,crest=-14,dy=-62)
# ---- B: the Compass
REACH=P(legL=16,shinL=-12,legR=-12,shinR=2,armL=66,foreLo=22,armR=-22,foreR=6,h_compass=20,head=-10,torso=-15,crest=-12)
STEP1=P(legL=52,shinL=-58,legR=-4,shinR=0,armL=70,foreLo=30,armR=-34,foreR=0,h_compass=20,head=-12,torso=-6,crest=10)
STEP2=P(legL=60,shinL=-30,legR=-6,shinR=-2,armL=62,foreLo=34,armR=-40,foreR=-6,h_compass=20,head=-14,torso=-4,crest=-8)
STOP =P(legL=54,shinL=-40,legR=-4,shinR=0,armL=34,foreLo=26,armR=55.8,foreR=122.2,h_compass=-60,head=6,torso=3,crest=22)
THINK=P(legL=10,shinL=-8,legR=-10,shinR=4,armL=16,foreLo=10,armR=115,foreR=27.8,h_compass=-12,head=-8,torso=8,crest=4)
WIND =P(dy=120,dx=10,legL=46,shinL=-74,legR=8,shinR=-52,armL=40,foreLo=20,armR=-88,foreR=-46,h_compass=62,head=-12,torso=-4,crest=20)
SET  =P(dy=388,dx=-60,hips=-10,torso=-46,legL=34,shinL=-112,legR=2,shinR=-80,head=26,crest=-14,armR=118.7,foreR=29.7,h_compass=-95.5,armL=-23.9,foreLo=76.9)
JUMP =P(dy=-58,dx=74,legL=52,shinL=-64,legR=-26,shinR=-34,torso=20,head=-8,armL=108,foreLo=40,armR=-118,foreR=-34,h_compass=70,crest=30)
SHOCK=P(dx=108,legL=26,shinL=-10,legR=-22,shinR=-8,torso=17,head=-14,armL=92,foreLo=52,armR=-98,foreR=-40,h_compass=66,crest=26)
SHOC2=P(dx=108,legL=26,shinL=-10,legR=-22,shinR=-8,torso=13,head=-18,armL=86,foreLo=58,armR=-94,foreR=-44,h_compass=62,crest=18)
AFTER=P(dx=70,legL=30,shinL=-22,legR=-20,shinR=-10,torso=-16,head=-10,armL=74,foreLo=26,armR=-46,foreR=-10,h_compass=30,crest=-10)
# ---- C: after it
GRASP=P(legL=40,shinL=-30,legR=-34,shinR=-14,torso=-24,head=-4,armL=78,foreLo=16,armR=-58,foreR=-18,h_compass=24,crest=-18)
def RUN(k):
    a=[P(legL=58,shinL=-28,legR=-46,shinR=-34,armR=-70,foreR=-30,dy=-26),P(legL=34,shinL=-8,legR=-20,shinR=-86,armR=-50,foreR=-20,dy=4),P(legL=-4,shinL=-20,legR=30,shinR=-96,armR=-24,foreR=0,dy=10),
       P(legL=-46,shinL=-34,legR=58,shinR=-28,armR=-4,foreR=10,dy=-26),P(legL=-20,shinL=-86,legR=34,shinR=-8,armR=-24,foreR=0,dy=4),P(legL=30,shinL=-96,legR=-4,shinR=-20,armR=-50,foreR=-20,dy=10)][k%6]
    a=dict(a); a.update(armL=84-6*(k%3),foreLo=22+8*(k%2),torso=-20+4*(k%2),head=-2-5*(k%2),h_compass=20,crest=-16+16*(k%2)); return a
LEAP =P(legL=20,shinL=-50,legR=-54,shinR=-20,torso=-34,head=6,armL=118,foreLo=16,armR=60,foreR=40,h_compass=-30,crest=-24,dy=-90)
HOLD1=P(dy=395,dx=40,hips=-12,torso=-54,legL=36,shinL=-112,legR=0,shinR=-78,head=38,crest=12,armR=104.2,foreR=35.2,h_compass=-61.5,armL=0.4,foreLo=107.8)
HOLD2=P(dy=404,dx=46,hips=-14,torso=-60,legL=42,shinL=-114,legR=-4,shinR=-72,head=46,crest=-12,armR=92,foreR=67.3,h_compass=-67.5,armL=1.1,foreLo=123.5)
SIT  =P(dy=445,dx=10,legL=94,shinL=-88,legR=74,shinR=-82,torso=-8,head=-14,armL=22,foreLo=20,armR=-20,foreR=84,h_compass=-50,crest=-20)
SITD =P(dy=445,dx=10,legL=94,shinL=-88,legR=74,shinR=-82,torso=-15,head=-18,armL=30,foreLo=8,armR=-6,foreR=40,h_compass=-10,crest=-32)
FLOAT=P(dy=500,dx=60,hips=-40,torso=-38,legL=-34,shinL=-16,legR=-58,shinR=-14,head=40,crest=22,armR=165.9,foreR=28,h_compass=-84.5,armL=88.5,foreLo=82.2)
FLOA2=P(dy=490,dx=60,hips=-36,torso=-38,legL=-54,shinL=-20,legR=-40,shinR=-24,head=34,crest=-16,armR=154.7,foreR=27.3,h_compass=-74.5,armL=84.7,foreLo=74.6)
SINK1=P(dy=40,legL=14,shinL=-20,legR=-14,shinR=-20,torso=-6,head=12,armL=156,foreLo=14,armR=-128,foreR=-40,h_compass=60,crest=24)
SINK2=P(dy=40,legL=14,shinL=-20,legR=-14,shinR=-20,torso=2,head=-10,armL=144,foreLo=30,armR=-120,foreR=-46,h_compass=60,crest=-10)
LEFT1=P(legL=22,shinL=-20,legR=-20,shinR=-16,torso=12,head=-12,armL=104,foreLo=44,armR=-100,foreR=-36,h_compass=60,crest=26)
LEFT2=P(legL=14,shinL=-14,legR=-14,shinR=-6,torso=-14,head=-10,armL=74,foreLo=20,armR=-22,foreR=10,h_compass=25,crest=-16)
LEFT3=P(legL=10,shinL=-8,legR=-10,shinR=2,torso=-9,head=-16,armL=26,foreLo=10,armR=-12,foreR=10,h_compass=25,crest=-26)
A_=[(0,STAND,'calm',C),(1.0,GAZE,'wonder',C),(2.5,SEE,'curious',C),(3.0,BACK,'worry',CO),(3.5,LIFT,'shock',CO),(3.875,LOOK,'wonder',CO),(4.375,JOY1,'delight',CO),(4.5,JOY2,'delight',CO),(4.625,JOY2,'delight',CO),(4.75,JOY1,'delight',CO),(4.875,JOY1,'delight',CO)]
B_=[(5.0,REACH,'delight',CO),(5.375,STEP1,'happy',CO),(5.5,STEP2,'delight',CO),(5.875,STOP,'curious',CO),(6.125,THINK,'concentrate',CO),(6.5,WIND,'concentrate',CO),(6.625,SET,'concentrate',CO),(7.0,JUMP,'shock',CO),(7.125,SHOCK,'shock',CO),(7.25,SHOC2,'shock',CO),(7.375,SHOCK,'shock',CO),(7.5,SHOC2,'shock',CO),(7.625,AFTER,'worry',CO)]
RUN0,LEAPT,SEAT,DOWN,OFF,SHUT=8.5,10.25,10.5,11.875,13.875,15.75        # he runs; throws himself down; holds on; sits up and sees what he has done; it leaves the ground; it closes over him
GONE=17.75
def where(t):
    """his place on the paper (row, ridge) in shot C"""
    s=step(t); return keys(s,[(0,(1.7,13.)),(RUN0,(1.7,13.)),(9.25,(4.2,13.)),(9.75,(7.2,13.6)),(LEAPT,(10.4,14.4)),(SEAT,(11.5,17.)),(99,(11.5,17.))],ease=False)
def fool(t):
    s=step(t); sh=shot(t); CF=camF(t); ex={}
    if t<.75 or t>=GONE: return None
    if sh in 'AB':
        k=[q for q in (A_ if sh=='A' else B_) if q[0]<=s+1e-6][-1]; pose,face,show=k[1:]; w=FOOL.copy(); up=np.array([0,0,1.]); h=FH
        sw={'eyes':'up'} if pose is GAZE else {'eyes':'left'} if pose is SEE else {'eyes':'down'} if pose in (STEP2,LOOK) else {}
        if pose in (THINK,STOP): sw={'eyes':'down'}
        pose=add(pose,dangle(t,.6 if s<3 else 1.1),dict(tasL=24))
    else:
        i,j=where(t); V=paper(t); M=body(told(t)); U=frames_(V)[2]; p_=bil(V,float(i),float(j)); up=unit(bil(U,float(i),float(j))); h=FH*(1.14+.16*float(ss(s,10.4,12.))+.42*float(ss(s,11.2,13.))); show=CO; sw={}; up=up@M[:3,:3].T; w=ap(M,p_-unit(bil(U,float(i),float(j)))*.1)
        if s<RUN0: pose,face=(GRASP,'worry') if s<8.125 else (add(GRASP,{'armL':8,'head':-6,'root':(0,-14,-8)}),'worry')
        elif s<LEAPT: pose,face=RUN(int(round((s-RUN0)*8))),'worry'
        elif s<SEAT: pose,face=LEAP,'shock'
        elif s<DOWN: pose,face=(HOLD1 if int(round(s*8))%4<2 else HOLD2),'worry'; sw={'eyes':'tight'} if s<11. else {}
        elif s<OFF: pose,face=((SIT,'sad') if s<12.75 else (SITD,'sad')); sw={'eyes':'right'} if s<12.75 else {'eyes':'down'}
        elif s<15.: q=HOLD1 if int(round(s*8))%2 else HOLD2; pose,face={**q,'shinL':(q['shinL'],0,0,1,.6),'shinR':(q['shinR'],0,0,1,.6)},'shock'      # the shins shortened: the feet stay down in the fold
        elif s>=SHUT: pose,face=(HOLD2,'shock') if s<SHUT+.2 else (LEFT1,'shock') if s<16.375 else (LEFT2,'worry') if s<16.75 else (LEFT3,'sad')
        else: pose,face=(FLOAT if int(round(s*8))%4<2 else FLOA2),'cry' if s>15.75 else 'shock'
        pose=add(pose,dangle(t,1.3),dict(tasL=18))
    a,b=pxc([w,w+up*h],CF); hh=float(np.hypot(*(b-a)[:2])); rot=math.degrees(math.atan2(b[0]-a[0],a[1]-b[1])); k=3.130
    if sh=='C': rot=rot*.75; hh=max(hh,h*viewc(CF)[4]/a[2]*.9)
    r=pose.get('root',(0,0,0)); pose=dict(pose); pose['root']=(r[0],r[1]*hh/1000,r[2]*hh/1000)
    if sh=='C' and s>=SHUT:      # the ball shuts without him: the last scrap comes loose with him on it and drifts away, first a jerk, then slowly, up into the dark
        q=(t-SHUT)/(GONE-SHUT); u=min((t-SHUT)/.14,1.); hh=FH*1.5*viewc(CF)[4]/a[2]; x=float(a[0])+34*u+470*q**1.55; y=float(a[1])-30*u-210*q**1.25+7*math.sin(t*2.6); rot=9*u-13*q+2.5*math.sin(t*2.1); hh*=1-.30*q
        return dict(x=x,y=y,h=hh,rot=rot,pose={**pose,'root':(r[0],r[1]*hh/1000,r[2]*hh/1000)},face=face,show=show,swap=sw,world=w,up=up,depth=float(a[2]),shot=sh,isl=1.,dim=1-float(ss(q,.55,1.)))
    return dict(x=float(a[0]),y=float(a[1]),h=hh,rot=rot if sh=='C' else 0,pose=pose,face=face,show=show,swap=sw,world=w,up=up,depth=float(a[2]),shot=sh)
