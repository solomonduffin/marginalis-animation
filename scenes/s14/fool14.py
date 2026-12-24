"""The Fool of scene 14, version 2: on his knees, the Compass pressed against his chest like a doll. The Compass is laid between his body and his forearms, so his arms really go round it."""
from kit import *
from kit.puppet import mat
import numpy as np, math
RIG=3130.
ARMS=('foreR','handR','armL','foreL','handL','foreLo')
KN=dict(legL=62,shinL=-138,legR=30,shinR=-112)                       # on both knees
HUG=dict(armR=16,foreR=118,armL=-6,foreL=-112)                       # both arms round it
ONE=dict(armR=16,foreR=118)                                          # the right arm alone holds it
def load(S):
    from kit.hands import fists
    F=fists(S,Puppet(S,'assets/cut/fool/motley')); S.pp['f14']=F; S.pp['div']=[S.tex('assets/cut/s14/divider/'+n+'.png') for n in('legA','legB','joint')]; return F
def compass(S,M,c,H,**fx):
    """c: hinge in pixels of the torso, tilt (degrees on the torso), half opening, size"""
    jx,jy,tilt,half,k=c; K=.86*k; q=.4415; a,b,j=S.pp['div']; J=np.array([jx,jy])
    for img,pv,tp,s in((b,(78,-52),(943,2454),-1),(a,(871,52),(8,2579),1)):          # each leg from the hinge to its point
        w=tilt+s*half-math.degrees(math.atan2(tp[1]-pv[1],tp[0]-pv[0]))+90.; S.sprite_m(img,M['torso']@mat(J[0],J[1],w,K*1.2,K*1.2,pv[0]*q,pv[1]*q),**fx)
    S.sprite_m(j,M['torso']@mat(J[0],J[1],tilt,K*1.3,K*1.3,144*q,129*q),**fx)
def low(F,M):
    """the lowest point of his legs: soles and knees"""
    return max([F.point(M,s,150,1185)[1] for s in('shinL','shinR')]+[F.point(M,s,194,40)[1] for s in('shinL','shinR')])
def draw(S,F,x,y,H,pose,face,t=0.,swap=None,open_=False,flip=True,seed=3,c=(330,95,14,11,.86),lum=(1,1,1),back=False,stand=True,rot=0,jitter=.4,edge=0.,**fx):
    """x,y: where his knees or soles rest. open_: his left hand is the open one. back: head looks the other way than the body"""
    po=dict(pose); show=('crown',)+(('openL',) if open_ else ())
    if back: h=po.get('head',0); h=h if isinstance(h,tuple) else(h,0,0); po['head']=(h[0],h[1],h[2],-1,1)
    if stand:
        M=F.solve(x,y,H,po,flip,rot,1.,0.,seed,t); y=y+(y-low(F,M))
    M=F.solve(x,y,H,po,flip,rot,1.,jitter,seed,t); kw=dict(t=t,pose=po,face=face,swap=swap or {},show=show,flip=flip,rot=rot,seed=seed,jitter=jitter,tint=lum)
    if edge:          # a dark ink line round him where he is small
        for a in range(8): F.draw(x+edge*math.cos(a*math.pi/4),y+edge*math.sin(a*math.pi/4),H,**{**kw,'tint':(.3,.3,.3)},flat=1.,flatcol=(.13,.06,.045),shadow=0,rim=0,edge=0.)
    F.draw(x,y,H,hide=ARMS,**kw,**fx)
    compass(S,M,c,H,tint=(.86*lum[0],.78*lum[1],.70*lum[2]),contrast=1.1,shadow=.5,shadow_off=(-3,6),shadow_blur=6,rim=.35)
    F.draw(x,y,H,hide=[n for n in F.parts if n not in ARMS],**kw,**{**fx,'shadow':.35,'shadow_off':(-3,5),'shadow_blur':6})
    return M,x,y
