"""s18 version 5: he takes the poet's flower; and the step into the margin, the decision the whole film leads to. Page units.
 He stands at the lower edge of the healed picture and looks back at them once; below, on the shell of the snail, the painted child stretches out its hand to him, as on the wall of the cave; he sees it; he takes it, puts one foot on the gold bar and lets himself down to them; there he stands, hand in hand."""
import math,os
from kit import *
from kit.motion import clamp,smooth
import numpy as np
from timing import *
CH=VA=None; FH=520.
TIPS=dict(o=(200.,530.),L=(155.6,309.1),R=(254.9,248.4))          # the middle of the open hand and the fists, in the pictures of the lower arms
def ik(P,x,y,h,q,fl,r,sq,side,open_,goal,t,leg=False):
    """shoulder and elbow are turned until the hand is at goal"""
    A,F=('leg'+side,'shin'+side) if leg else ('arm'+side,'fore'+side+('o' if open_ else '')); u=(150.,1185.) if leg else TIPS['o' if open_ else side]; q=dict(q); v=np.array([float(q.get(A,20)),float(q.get(F,20))]); g=np.array(goal,float)
    def at(v): M=P.solve(x,y,h,{**q,A:v[0],F:v[1]},fl,r,sq,1.,11,t); return (M[F]@np.array([u[0],u[1],1.]))[:2]
    M=P.solve(x,y,h,{**q,A:v[0],F:v[1]},fl,r,sq,1.,11,t); a,b=[(M[n]@np.array([*P.parts[n]['pivot'],1.]))[:2] for n in(A,F)]; L=np.hypot(*(b-a))+np.hypot(*(at(v)-b)); D=np.hypot(*(g-a)); g=a+(g-a)*min(1.,.985*L/max(D,1.))          # what is too far away is only pointed at
    for _ in range(30):
        e=at(v); d=g-e
        if np.hypot(*d)<1.: break
        J=np.stack([(at(v+[1.,0.])-e),(at(v+[0.,1.])-e)],1); v=v+np.clip(np.linalg.solve(J.T@J+np.eye(2)*.02,J.T@d),-22,22)
    q[A],q[F]=map(float,v); return q
LOOK=dict(seed=11,shadow=.42,shadow_off=(5,8),shadow_blur=10,rim=.35)
def bloom(S,P,M,side,rot,h=150.):
    """the flower in his fist; the fingers lie over the stem"""
    a=M['fore'+side]@np.array([*TIPS[side],1.]); S.sprite('assets/cut/s08/flower.png',float(a[0]),float(a[1]),h=h,anchor=(372/560,640/960),rot=rot,shadow=.4,shadow_off=(4,6),shadow_blur=7,rim=.25); n='hand'+side; S.sprite_m(os.path.join(P.dir,P.parts[n]['img']),M[n],edge=.62,shadow=0)
def takes(S,t,p,x,y,h,q,f,sw):
    """his hand goes to the stem that the poet holds out to him; then the flower is his, and he smells it"""
    P=S.mgfool; stem=(-24.,62.)
    if p<SMELL+.25: q=ik(P,x,y,h,q,False,0,1.,'L',False,stem if p>=SMELL+.125 else (4.,86.) if p>=SMELL else (34.,120.),t); P.draw(x,y,h,t=t,pose=q,face=f,swap=sw,show=('openR',),**LOOK); return
    n=P.solve(x,y,h,q,False,0,1.,1.,11,t)['head']@np.array([200.,760.,1.]); g=(n[0]-34,n[1]+58) if p>=SMELL+.375 else (n[0]-60,n[1]+44); q=ik(P,x,y,h,q,False,0,1.,'L',False,g,t); M=P.draw(x,y,h,t=t,pose=q,face=f,swap=sw,show=('openR',),**LOOK); bloom(S,P,M,'L',4 if p>=SMELL+.375 else -14)
# ---------------------------------------------------------------- the child on the shell of the snail
KX,KY,KH=-140.,862.,222.
HANDK=(KX-57*KH/150,KY-176*KH/150-18)          # its hand, when it stands on tiptoe
def kid(S,p):
    up=p>=REACH; k=round((p-REACH)*8); sq=1.
    if p<REACH-.125: bo,hd,ln,ti='still','up',-2,-6
    elif not up: bo,hd,ln,ti,sq='still','up',0,-2,.93
    else: bo,hd,ln,ti='hang','up' if p<TAKEH+.25 else 'smile',-3 if k else -7,-6; sq=1.05 if k==0 else 1.
    if p>=STEPD+.75: ti+=4
    toe=pick(p,[(0,0.),(TAKEH+.125,18.),(STEPD+.5,0.)]); S.points([(KX,KY-1)],[(88,15)],(.12,.07,.04,.5)); CH.put(S,KX,KY-toe,bo,hd,ln,ti+1.5*math.sin(p*2),1,1,h=KH,sq=sq)
# ---------------------------------------------------------------- he
XE,YE=-300.,545.          # where he stands: at the lower edge, in the last grass
XS,YS=-280.,843.          # on the shell
CONTENT=dict(eyes='left',brows='up',mouth='smile'); OPEN_=dict(eyes='down',brows='delight',mouth='delight')
FL=dict(armR=-34,foreR=-74)          # the hand with the flower
# time | x, y (of the feet if his legs were straight: his hips hang on it), squash | body | face | his front and his back foot (page units, None = just standing) | 1 = his hand is at the hand of the child
YB=557.          # the gold bar
R=[(STAND,XE,YE,.95,dict(torso=0,head=-2,armL=8,foreLo=8,legL=4,legR=-5),CONTENT),(STAND+.125,XE,YE,1.02,dict(torso=3,head=3,armL=10,foreLo=10,legL=4,legR=-5),CONTENT),(STAND+.25,XE,YE,1.,dict(torso=2,head=7,armL=10,foreLo=12,legL=4,legR=-5),CONTENT),
 (SEEIT,XE,YE,1.,dict(torso=-3,head=-6,armL=14,foreLo=12,legL=4,legR=-5),OPEN_),(SEEIT+.125,XE,YE,1.,dict(torso=-8,head=-16,armL=16,foreLo=10,legL=4,legR=-6),OPEN_),
 (TAKEH,XE+4,YE+14,1.,dict(torso=-14,head=-12,armL=34,foreLo=10),OPEN_,(XE+34,YB),(XE-16,YE)),(TAKEH+.125,XE-2,YE+88,1.,dict(torso=-42,head=8,armL=50,foreLo=8),OPEN_,(XE+34,YB),(XE-12,YB)),(TAKEH+.25,XE-16,YE+184,1.,dict(torso=-80,head=38,armL=66,foreLo=4),OPEN_,(XE+34,YB),(XE-12,YB),1),(TAKEH+.375,XE-16,YE+182,1.,dict(torso=-79,head=37,armL=66,foreLo=4),OPEN_,(XE+34,YB),(XE-12,YB),1),
 (OVER,XE-14,YE+184,1.,dict(torso=-77,head=35,armL=60,foreLo=4),OPEN_,(XE+62,YB+70),(XE-12,YB),1),(OVER+.125,XE-10,YE+190,1.,dict(torso=-72,head=32,armL=54,foreLo=4),OPEN_,(XE+50,YB+118),(XE-12,YB),1),
 (STEPD,XE+2,YE+214,1.,dict(torso=-56,head=22,armL=50,foreLo=6),OPEN_,(XE+44,YB+196),(XE-140,YB-16),1),(STEPD+.125,XE+14,YE+246,1.,dict(torso=-38,head=10,armL=40,foreLo=8),OPEN_,(XS+20,YS-28),(XE-130,YB+10),1),(STEPD+.25,XE+26,YE+280,1.,dict(torso=-22,head=0,armL=28,foreLo=10),OPEN_,(XS+16,YS),(XE-86,YB+70),1),
 (STEPD+.5,XS-6,YS-10,1.,dict(torso=-8,head=-8,armL=20,foreLo=10),OPEN_,(XS+16,YS),(XS-38,YS-90),1),(STEPD+.625,XS,YS+22,.98,dict(torso=-12,head=-4,armL=-20,foreLo=45),OPEN_,(XS+16,YS),(XS-16,YS),1),(STEPD+.75,XS,YS,1.02,dict(torso=-3,head=-10,armL=16,foreLo=10,legL=4,legR=-5),OPEN_,None,None,1),(STEPD+.875,XS,YS,1.,dict(torso=-6,head=-10,armL=16,foreLo=10,legL=4,legR=-5),OPEN_,None,None,1)]
def stance(S,p,t):
    """where and how he is: x, y, squash, pose, face"""
    P=S.mgfool; r=[v for v in R if p>=v[0]-1e-6][-1]; _,x,y,sq,q,sw=r[:6]; a,b,hold=(*r[6:],None,None,0)[:3] if len(r)>6 else (None,None,0); q={**FL,**q}
    for side,g in(('L',a),('R',b)):
        if g: q=ik(P,x,y,FH,{'leg'+side:58,'shin'+side:-70,**q},True,0,sq,side,False,g,t,True)
    if hold: q=ik(P,x,y,FH,q,True,0,sq,'L',True,(HANDK[0]+2,HANDK[1]+(0 if p<STEPD+.5 else 14)),t)
    return x,y,sq,q,sw
def fool(S,t):
    p=step(t); P=S.mgfool; w=int(round((p-GO)*8))
    if p<STAND:          # to the edge of the picture, before them all, the flower in his hand
        i=min(w,6); x=[74,10,-54,-118,-182,-244,XE][i]; e=(1,-1)[i%2]; y=536+1.4*i-(0,12)[i%2]; q=dict(torso=-6,head=0,legL=26*e,legR=-26*e,shinL=-24*(e<0),shinR=-24*(e>0),armL=34,foreL=70,armR=-10+22*e,foreRo=-14); VA.zonec.ground(S,x,y,150,11,.42)
        M=P.draw(x,y,FH,t=t,pose=q,face='happy',swap=dict(eyes='left'),show=('openR',),**LOOK); bloom(S,P,M,'L',-12); return
    x,y,sq,q,sw=stance(S,p,t)
    if p<STEPD: S.points([(XE+4,YE)],[(120,16)],(.10,.09,.04,.42))
    elif p>=STEPD+.25: S.points([(XS,YS)],[(96,15)],(.12,.07,.04,.5))
    M=P.draw(x,y,FH,t=t,pose=q,swap=sw,flip=True,squash=sq,show=('openL',),**LOOK); bloom(S,P,M,'R',-16)
