"""The Fool in the wide shot of s06: one silhouette for each command, struck on the beat and held hard.
The compass never leaves his right hand (the one at screen left when he looks at the valley).
pose(...) takes the direction A of the compass on the screen: 0 legs down, 90 at the valley, 180 straight up, -90 away from it."""
def P(torso=0,head=0,R=(0,0),A=0,L=(0,0),open=True,legs=(4,-4),shin=0,face='power',eyes='gold',**k):
    a=dict(torso=torso,head=head,armR=R[0],foreR=R[1],h_compass=A-torso-R[0]-R[1],armL=L[0],legL=legs[0],legR=legs[1],shinL=shin,**k); a['foreLo' if open else 'foreL']=L[1]
    return dict(pose=a,open=open,face=face,eyes=eyes)
HIP=(34,-92)          # left fist on the hip
def soft(q,**d):      # the same pose one step later: the blow has landed, he settles into it
    q=dict(q); a=dict(q['pose']); A=sum(a[k] for k in('torso','armR','foreR','h_compass'))
    for k,v in d.items(): a[k]+=v
    a['h_compass']=A-a['torso']-a['armR']-a['foreR']; q['pose']=a; return q
TWIRL0=P(-4,-8,(-96,-14),-80,(44,34),True,(2,-3),0,'delight','up')
TWIRL1=P(-6,-12,(-124,-20),-196,(70,40),True,(10,-6),-24,'delight','up')
TWIRL2=P(4,-6,(-128,-10),-308,(80,44),True,(12,-8),-20,'delight','up')
CATCH=P(6,6,(-60,-60),206,HIP,False,(12,-10),0,'power')
COIL=P(12,8,(-34,90),228,(40,64),True,(-4,-8),0,'delight')
POINT=P(-19,-4,(104,30),78,HIP,False,(27,-20),-6)
KNEE=P(9,7,(20,70),30,(70,60),True,(74,-7),-92,'delight')
KNEE2=P(13,10,(28,74),24,(96,48),True,(96,-9),-104,'delight')
STAMP=P(-6,9,(52,44),4,(112,30),True,(15,-13),0,'delight')
JUDGE=P(14,13,(-34,112),228,(44,128),True,(12,-6),0,'smug','half')
FENCE=P(-15,-4,(-158,-34),116,(62,30),True,(29,-24),-10)
BATD=P(-9,8,(-38,-14),-52,(150,14),True,(25,-22),0,'happy')      # one arm up, one down: never both straight out
BATU=P(5,-8,(-140,20),188,(104,58),True,(4,-7),0,'delight')
BATD2=P(-2,9,(-44,-10),210,(14,84),True,(5,-5),0,'happy')
BATE=P(9,-9,(-152,26),184,(128,28),True,(5,-5))
FIELDS=P(-24,-3,(92,30),46,(74,126),True,(34,-22),-28)
CHEST=P(3,6,(-34,112),222,HIP,False,(4,-4),0,'smug')
UP=P(0,0,(-146,24),180,(-22,0),True,(1,-1))
SIGN=P(-3,2,(16,30),6,(68,24),True,(-1,1))
HEELS=P(0,5,(-20,118),202,(-22,0),True,(-2,2),0,'smug')
NARROW=P(0,0,(-140,27),180,(120,24),True,(-2,2),0,'concentrate','tight')
LOOK=P(-4,-2,(-20,118),200,(-22,0),True,(-2,2),0,'smug','left')      # these two are drawn facing left, towards the Marotte
NOD=P(-9,-17,(-20,118),196,(-22,0),True,(-2,2),0,'smug','half')
# ---- version 2: only these are used. Raise, strike, hold; the same three times. The arm goes over the top: 214 is up and a little behind him, 104 forward
LAND=P(-10,8,(96,40),150,HIP,False,(16,-14),0)      # he has landed on the hill, knees soft
LEAP=P(4,-6,(-128,-10),-170,HIP,False,(24,-20),-24)
RAISE=P(9,-7,(212,18),186,HIP,False,(5,-7),0)
STRIKE=P(-19,-2,(100,-2),68,HIP,False,(27,-20),-6)
RAISE['pose'].update(armR=(212,0,0,1,1),handR=(0,0,0,1,1)); STRIKE['pose'].update(armR=(100,-185,-14,1.18,1.18),handR=(0,0,0,1/1.18,1/1.18))      # the whole shoulder comes forward with the blow
LIFTED=P(-15,-6,(122,-2),92,HIP,False,(24,-18),-6)      # round 2: after the houses the Compass goes up to the horizon, for the towns
LIFTED['pose'].update(armR=(122,-185,-14,1.18,1.18),handR=(0,0,0,1/1.18,1/1.18))
