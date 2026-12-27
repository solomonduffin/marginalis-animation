"""s15, version 3 (18 s): what he does and when. Shots:
P the bare page with the ghost of his home, the arc, the valley stands up | H his face: home | N1 the hole | B the blanket | F the people fold too | R left behind; the ball."""
from act2 import *
import act2,geo,geo3
DUR=18.; TP=0.; TH,T1,T2,TF,TR=3.75,6.,geo3.T2,geo3.TF,geo3.T_R
# P
SET=1.125; DRAW=1.25; RUNS=1.875; T_HAPPY=2.5
BP=[dict(t=0.,pose=KNEE,face='sad'),dict(t=SET-.125,pose=OVER,face='concentrate'),dict(t=DRAW+.25,pose=SWEEP,face='concentrate'),dict(t=T_HAPPY,pose=LOOK,face='happy',swap=dict(eyes='left'),mv=3)]
STP=[31,31,32,33,34,35,35,36,36,37,37,38,39,40]
def landP(p):
    if p<RUNS: return geo.KE
    n=int(round((p-RUNS)*8)); return STP[n] if n<len(STP) else geo.K2
# H: he looks at her first, then he laughs and the people lift their arms
T_LAUGH=4.625; GREET=4.875
# N1
HOLE=6.25; T_FOLK=6.5; T_WORRY=6.625
STANDS=P(legL=8,shinL=-6,legR=-10,shinR=2,torso=-7,head=2,crest=8,armL=26,foreLo=34,armR=-14,foreR=6,h_compass=20)
B1=[dict(t=T1,pose=STANDS,face='happy'),dict(t=T_WORRY,pose=FEAR,face='worry',swap=dict(eyes='down'),mv=4)]
# B, the blanket: its clock is in geo3.py, because Blender needs it too
from geo3 import LAY,GRIP,PAT,RUNB,T_SHOCK,landB
T_GLAD=PAT[0]
KB=dict(legL=34,shinL=-112,legR=2,shinR=-80)
SITB=P(dy=390,hips=-8,torso=-20,head=2,crest=-6,armL=30,foreLo=16,armR=-24,foreRo=-14,**KB)
LOWB=P(dy=404,hips=-18,torso=-72,head=40,crest=-12,armL=30,foreLo=16,armR=-24,foreRo=-14,**KB)
UPB=P(dy=396,hips=-10,torso=-40,head=16,crest=10,armL=20,foreLo=16,armR=-20,foreRo=-14,**KB)
PATB=P(dy=406,hips=-13,torso=-50,head=22,crest=-6,armL=20,foreLo=16,armR=-20,foreRo=-14,**KB)
GLADB=P(dy=400,hips=-12,torso=-44,head=16,crest=14,armL=24,foreLo=22,armR=-24,foreRo=-20,**KB)
SHKB=P(dy=380,dx=30,hips=0,torso=9,head=-12,crest=26,armL=64,foreLo=66,armR=-58,foreRo=-74,**KB)
DROP=P(dy=396,dx=30,hips=2,torso=15,head=-6,crest=-20,armL=58,foreLo=20,armR=-46,foreRo=-14,**KB)
BB=[dict(t=T2,pose=SITB,face='worry',swap=dict(eyes='down')),dict(t=GRIP-.125,pose=LOWB,face='concentrate',mv=2,ant=False),dict(t=9.125,pose=UPB,face='concentrate',mv=3,ant=False),dict(t=9.875,pose=PATB,face='concentrate',mv=2,ant=False),dict(t=T_GLAD,pose=PATB,face='happy',mv=2),dict(t=PAT[1]+.25,pose=GLADB,face='happy',mv=2),dict(t=T_SHOCK,pose=SHKB,face='shock',mv=1,ant=False),dict(t=12.625,pose=DROP,face='shock',mv=2,ant=False)]
# F: he kneels on the bare page in front and sees it
LOSE=P(dy=388,hips=-4,torso=-8,head=0,crest=10,armL=72,foreLo=28,armR=-22,foreRo=20,**KB)
BF=[dict(t=TF,pose=DROP,face='shock'),dict(t=TF+.25,pose=LOSE,face='shock',mv=3)]
# R
GO=16.125; T_REACH=15.25
RCH=P(dy=392,dx=-30,hips=-10,torso=-24,head=30,crest=-8,armL=132,foreLo=-2,armR=14,foreRo=26,legL=30,shinL=-108,legR=2,shinR=-80)
BR=[dict(t=TR,pose=P(dy=388,hips=-5,torso=-12,head=16,crest=8,armL=92,foreLo=16,armR=6,foreRo=30,legL=32,shinL=-110,legR=2,shinR=-80),face='sad',swap=dict(eyes='left')),dict(t=T_REACH,pose=RCH,face='sad',swap=dict(eyes='left'),mv=3,ant=False)]
