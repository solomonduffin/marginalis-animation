"""s18 version 5: he takes the poet's flower; and the step into the margin, the decision the whole film leads to. Page units.
 He stands at the lower edge of the healed picture and looks back at them once; below, on the shell of the snail, the painted child stretches out its hand to him, as on the wall of the cave; he sees it; he sits down on the gold bar, his legs over the margin, takes the hand, and lets himself down to them; there he stands, hand in hand."""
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
STEM_=(-47.,128.)          # the stem under the hand of the poet (val18.bloom, 'hold')
def takes(S,t,p,x,y,h,q,f,sw):
    """his open hand comes and closes round the stem, under the hand of the poet; for a moment both hold it; the poet lets go, he draws the flower to him and smells it, and looks up"""
    P=S.mgfool; x+=pick(p,[(0,0.),(HANDC+.125,-10.),(BOTH-.125,-24.),(BOTH,-40.),(SMELL+.125,-14.),(SMELL+.25,24.),(SMELL+.375,46.)])          # he leans to it; with his flower he goes half a step back: it is clear of the one in the seam
    if p<BOTH: g=pick(p,[(0,(46.,196.)),(HANDC+.125,(8.,158.)),(HANDC+.25,(-24.,134.))]); q=ik(P,x,y,h,{**q,'armL':14,'foreLo':84},False,0,1.,'L',True,g,t); P.draw(x,y,h,t=t,pose=q,face=f,swap=sw,show=('openL','openR'),**LOOK); return
    if p<SMELL: q=ik(P,x,y,h,{**q,'armL':14,'foreL':84},False,0,1.,'L',False,STEM_,t); P.draw(x,y,h,t=t,pose=q,face=f,swap=sw,show=('openR',),**LOOK); return
    n=P.solve(x,y,h,q,False,0,1.,1.,11,t)['head']@np.array([200.,760.,1.]); near=(n[0]-40,n[1]+98); g,r=pick(p,[(0,((STEM_[0]+22,STEM_[1]+4),-6)),(SMELL+.125,((STEM_[0]+58,STEM_[1]+12),-2)),(SMELL+.25,((near[0]-22,near[1]+18),2)),(SMELL+.375,(near,8)),(SMELL+1.,((near[0]+2,near[1]+34),2))]); q=ik(P,x,y,h,{**q,'armL':14,'foreL':84},False,0,1.,'L',False,g,t); M=P.draw(x,y,h,t=t,pose=q,face=f,swap=sw,show=('openR',),**LOOK); bloom(S,P,M,'L',r)
# ---------------------------------------------------------------- the child on the shell of the snail
KX,KY,KH=-140.,862.,222.
HANDK=(KX-57*KH/150,KY-176*KH/150-18)          # its hand, when it stands on tiptoe
def kidhand(S,p):
    """its fingers lie over his hand: one sees that they hold on to each other"""
    if TAKEH+.25<=p<CUT0: CH.over(S,HANDK[0]+4,HANDK[1]+(8 if p<STEPD+.5 else 22),15.,lambda:kid(S,p,True))
def kid(S,p,hand=False):
    up=p>=REACH; k=round((p-REACH)*8); sq=1.
    if p<REACH-.125: bo,hd,ln,ti='still','up',-2,-6
    elif not up: bo,hd,ln,ti,sq='still','up',0,-2,.93
    else: bo,hd,ln,ti='hang','up' if p<TAKEH+.25 else 'smile',-3 if k else -7,-6; sq=1.05 if k==0 else 1.
    ti+=0
    toe=pick(p,[(0,0.),(TAKEH+.125,18.),(STEPD+.5,0.)]); hand or S.points([(KX,KY-1)],[(88,15)],(.12,.07,.04,.5)); CH.put(S,KX,KY-toe,bo,hd,ln,ti+1.5*math.sin(p*2),1,1,h=KH,sq=sq,**(dict(shadow=0) if hand else {}))
# ---------------------------------------------------------------- he
XE,YE=-300.,545.          # where he stands: at the lower edge, in the last grass
XS,YS=-280.,843.          # on the shell
CONTENT=dict(eyes='left',brows='up',mouth='smile'); OPEN_=dict(eyes='down',brows='delight',mouth='delight')
FL=dict(armR=-34,foreR=-74)          # the hand with the flower
# time | x, y (of the feet if his legs were straight: his hips hang on it), squash | body | face | his front and his back foot (page units, None = just standing) | 1 = his hand is at the hand of the child
YB=557.; SITY=832.          # the gold bar; when he sits on it (hips on the bar, legs over the margin)
R=[(STAND,XE,YE,.95,dict(torso=0,head=-2,armL=8,foreLo=8,legL=10,legR=-11),CONTENT),(STAND+.125,XE,YE,1.02,dict(torso=3,head=3,armL=10,foreLo=10,legL=10,legR=-11),CONTENT),(STAND+.25,XE,YE,1.,dict(torso=2,head=7,armL=10,foreLo=12,legL=10,legR=-11),CONTENT),
 (SEEIT,XE,YE,1.,dict(torso=-3,head=-6,armL=14,foreLo=12,legL=10,legR=-11),OPEN_),(SEEIT+.125,XE,YE,1.,dict(torso=-8,head=-16,armL=16,foreLo=10,legL=10,legR=-12),OPEN_),
 (TAKEH,XE+4,YE+34,1.,dict(torso=-12,head=-8,armL=30,foreLo=10),OPEN_,(XE+62,YB+44),(XE-14,YE)),(TAKEH+.125,XE+2,SITY-70,1.,dict(torso=-18,head=-4,armL=40,foreLo=8),OPEN_,(XE+82,YB+150),(XE+46,YB+70)),
 (TAKEH+.25,XE,SITY+8,1.,dict(torso=-34,head=8,armL=40,foreLo=8),OPEN_,(XE+78,YB+232),(XE+34,YB+240),1),(TAKEH+.375,XE,SITY,1.,dict(torso=-28,head=4,armL=40,foreLo=8),OPEN_,(XE+72,YB+236),(XE+28,YB+240),1),(TAKEH+.625,XE,SITY,1.,dict(torso=-28,head=6,armL=40,foreLo=8),OPEN_,(XE+84,YB+228),(XE+18,YB+242),1),
 (STEPD,XS-8,YS+34,1.,dict(torso=-26,head=4,armL=36,foreLo=8),OPEN_,(XS+26,YS),(XS-20,YS),1),(STEPD+.125,XS-4,YS+22,1.,dict(torso=-18,head=0,armL=30,foreLo=8),OPEN_,(XS+22,YS),(XS-22,YS),1),(STEPD+.25,XS,YS,1.02,dict(torso=-4,head=-8,armL=16,foreLo=10,legL=9,legR=-10),OPEN_,None,None,1),(STEPD+.375,XS,YS,1.,dict(torso=-7,head=-9,armL=16,foreLo=10,legL=9,legR=-10),OPEN_,None,None,1)]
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
        i=min(w,4); x=[96,14,-68,-150,-228][i]; e=(1,-1)[i%2]; gy=542+.7*i; y=gy+26-(0,10)[i%2]; q=dict(torso=-6,head=0,legL=26*e,legR=-26*e,shinL=-24*(e<0),shinR=-24*(e>0),armL=34,foreL=70,armR=-10+22*e,foreRo=-14); VA.zonec.ground(S,x,gy,190,11,.42)
        M=P.draw(x,y,FH,t=t,pose=q,swap=CONTENT,show=('openR',),**LOOK); bloom(S,P,M,'L',-12); return
    x,y,sq,q,sw=stance(S,p,t)
    if p<TAKEH+.125: S.points([(XE+4,YE)],[(120,16)],(.10,.09,.04,.42))
    elif p<STEPD: S.points([(XE,YB-4)],[(130,18)],(.10,.08,.04,.55))
    else: S.points([(XS,YS)],[(96,15)],(.12,.07,.04,.5))
    M=P.draw(x,y,FH,t=t,pose=q,swap=sw,flip=True,squash=sq,show=('openL',),**LOOK); bloom(S,P,M,'R',-16)
