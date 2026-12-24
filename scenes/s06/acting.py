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
POINT=P(-19,-4,(104,30),78,HIP,False,(27,-20),-6)
KNEE=P(8,8,(20,70),30,(70,60),True,(52,-6),-70,'delight')
STAMP=P(-6,9,(52,44),4,(112,30),True,(15,-13),0,'delight')
JUDGE=P(14,13,(-8,112),205,(44,128),True,(12,-6),0,'smug','half')
FENCE=P(-15,-4,(-150,-58),104,(62,30),True,(29,-24),-10)
BATD=P(-6,11,(-24,-8),150,(48,50),True,(6,-6),0,'happy')
BATU=P(5,-8,(-140,20),188,(104,58),True,(4,-7),0,'delight')
BATD2=P(-2,9,(-34,0),140,(58,30),True,(5,-5),0,'happy')
BATE=P(9,-9,(-158,26),180,(128,28),True,(5,-5))
FIELDS=P(-24,-3,(92,30),46,(74,126),True,(34,-22),-28)
CHEST=P(3,6,(-6,120),206,HIP,False,(4,-4),0,'smug')
UP=P(0,0,(-160,27),180,(-22,0),True,(1,-1))
SIGN=P(-3,2,(16,30),6,(68,24),True,(-1,1))
HEELS=P(0,5,(4,124),183,(-22,0),True,(-2,2),0,'smug')
NARROW=P(0,0,(-140,27),180,(120,24),True,(-2,2),0,'concentrate','tight')
