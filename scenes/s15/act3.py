"""s15, version 3 (18 s): what he does and when. Shots:
P the bare page, the arc, the valley stands up | H his face: home | B1 the hole | B the blanket, from the front | F the people fold too | R left behind; the ball."""
from act2 import *
import act2,geo,geo3
DUR=18.; TP=0.; TH,T1,T2,TF,TR=3.875,6.375,8.375,13.125,geo3.T_R
# P
SET=1.375; DRAW=1.5; RUNS=2.125; FULL=3.5; T_HAPPY=2.75
BP=[dict(t=0.,pose=KNEE,face='sad'),dict(t=SET-.125,pose=OVER,face='concentrate'),dict(t=DRAW+.25,pose=SWEEP,face='concentrate'),dict(t=T_HAPPY,pose=LOOK,face='happy',swap=dict(eyes='left'),mv=3)]
def landP(p):
    if p<RUNS: return geo.KE
    n=int(round((p-RUNS)*8)); return [31,31,32,33,34,35,36,37,38,39,40][n] if n<11 else geo.K2
# H
GREET=4.125; T_LAUGH=4.75
# N1
HOLE=6.625; T_FOLK=7.; T_WORRY=7.125
B1=[dict(t=T1,pose=JOY,face='happy'),dict(t=T_WORRY,pose=FEAR,face='worry',mv=4)]
# B, from the front
LAY=8.75; GRIP=9.25; LIFT=9.625; OVERT=10.125; DOWN_=10.625; PAT=(11.,11.375); T_GLAD=11.; RUNB=12.25; T_SHOCK=12.375
STB=[(0.,0),(GRIP,1),(LIFT,2),(LIFT+.125,3),(OVERT,4),(OVERT+.125,5),(OVERT+.25,6),(OVERT+.375,7),(PAT[0],8)]+[(RUNB+.125*i,9+i) for i in range(8)]
def landB(p): return [k for a,k in STB if p>=a-1e-6][-1]
KB=dict(legL=34,shinL=-112,legR=2,shinR=-80)
SITB=P(dy=386,hips=-4,torso=-3,head=-8,crest=-6,armL=30,foreLo=16,armR=-24,foreRo=-14,**KB)
PUTB=P(dy=392,hips=-8,torso=-18,head=2,crest=-12,armL=30,foreLo=16,armR=-24,foreRo=-14,**KB)
BENDB=P(dy=418,hips=0,torso=6,head=-10,crest=-12,armL=20,foreLo=16,armR=-20,foreRo=-14,**KB)
UPB=P(dy=376,hips=-2,torso=5,head=-6,crest=12,armL=20,foreLo=16,armR=-20,foreRo=-14,**KB)
PATB=P(dy=404,hips=-13,torso=-52,head=27,crest=-6,armL=20,foreLo=16,armR=-20,foreRo=-14,**KB)
GLADB=P(dy=402,hips=-12,torso=-46,head=24,crest=14,armL=24,foreLo=22,armR=-24,foreRo=-20,**KB)
SHKB=P(dy=378,dx=14,hips=0,torso=9,head=-12,crest=26,armL=64,foreLo=66,armR=-58,foreRo=-74,**KB)
BB=[dict(t=T2,pose=SITB,face='worry',swap=dict(eyes='down')),dict(t=LAY,pose=PUTB,face='worry',swap=dict(eyes='down')),dict(t=GRIP-.125,pose=BENDB,face='concentrate',mv=2),dict(t=LIFT,pose=UPB,face='concentrate',mv=3,ant=False),dict(t=OVERT+.125,pose=PATB,face='concentrate',mv=3,ant=False),dict(t=T_GLAD+.0,pose=PATB,face='happy',mv=2),dict(t=PAT[1]+.375,pose=GLADB,face='happy',mv=3),dict(t=T_SHOCK,pose=SHKB,face='shock',mv=1,ant=False)]
# F
WAVE=13.125
# R
GO=16.9; T_REACH=15.5
RCH=P(dy=392,dx=-30,hips=-12,torso=-36,head=8,crest=-8,armL=160,foreLo=4,armR=14,foreRo=26,legL=30,shinL=-108,legR=2,shinR=-80)
SINK=P(dy=400,dx=-10,hips=-10,torso=-34,head=-14,crest=-26,armL=48,foreLo=10,armR=14,foreRo=26,legL=30,shinL=-108,legR=2,shinR=-80)
BR=[dict(t=TR,pose=P(dy=388,hips=-8,torso=-16,head=2,crest=8,armL=100,foreLo=24,armR=6,foreRo=30,legL=32,shinL=-110,legR=2,shinR=-80),face='sad'),dict(t=T_REACH,pose=RCH,face='sad',mv=3,ant=False),dict(t=GO+.375,pose=SINK,face='sad',mv=3)]
