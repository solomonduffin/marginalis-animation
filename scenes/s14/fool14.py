"""The Fool of scene 14, version 2: on his knees, the Compass pressed against his chest like a doll. The Compass is laid between his body and his forearms, so his arms really go round it."""
from kit import *
from kit.puppet import mat
import numpy as np, math
RIG=3130.
INK_=(.42,.20,.09)                                                   # the shadow of arms and Compass on his own body: narrow and brown like a pen line, so that it leaves no smear on the sun
ARMS=('foreR','handR','armL','foreL','handL','foreLo')
KN=dict(legL=62,shinL=-138,legR=30,shinR=-112)                       # on both knees
HUG=dict(armR=16,foreR=118,armL=-6,foreL=-112)                       # both arms round it
ONE=dict(armR=16,foreR=118)                                          # the right arm alone holds it
def load(S):
    from kit.hands import fists
    F=fists(S,Puppet(S,'assets/cut/fool/motley')); S.pp['f14']=F; S.pp['div']=[S.tex('assets/cut/s14/divider/'+n+'.png') for n in('legA_s','legB','joint')]; return F
def compass(S,M,c,H,**fx):
    """c: hinge in pixels of the torso, tilt (degrees on the torso), half opening, size"""
    jx,jy,tilt,half,k=c; K=.86*k; q=.4415; a,b,j=S.pp['div']; J=np.array([jx,jy])
    for img,pv,tp,s in((b,(78,-52),(943,2454),-1),(a,(871,52),(8,2579),1)):          # each leg from the hinge to its point
        w=tilt+s*half-math.degrees(math.atan2(tp[1]-pv[1],tp[0]-pv[0]))+90.; S.sprite_m(img,M['torso']@mat(J[0],J[1],w,K*1.2,K*1.2,pv[0]*q,pv[1]*q),**fx)
    S.sprite_m(j,M['torso']@mat(J[0],J[1],tilt,K*1.3,K*1.3,144*q,129*q),**fx)
# ---- version 3: both fists really close round the shaft. The arms are bent so that the middle of the fist lies on the leg of the dividers (all in pixels of the torso)
ARM=dict(R=((566.,196.),(107.,302.),(172.9,166.4)),L=((56.,189.),(-161.,354.),(74.6,228.1)))          # shoulder, elbow from the shoulder, fist from the elbow
def onleg(c,d,s):
    """the point at distance d from the hinge along a leg: s=1 the leg on the left of the picture (legA), -1 the other, 0 between them"""
    a=math.radians(c[2]+s*c[3]); return c[0]-d*math.sin(a),c[1]+d*math.cos(a)
def reach(side,to,bend=1,shift=(0,0)):
    """angles of upper arm and forearm that bring the fist to the point `to`"""
    sh,u,v=[np.array(q) for q in ARM[side]]; sh=sh+np.array(shift); g=np.array(to,float)-sh; a,b=np.hypot(*u),np.hypot(*v); D=min(np.hypot(*g),(a+b)*.998); D=max(D,abs(a-b)*1.01); q=math.acos(max(-1,min(1,(a*a+D*D-b*b)/(2*a*D)))); w=math.atan2(g[1],g[0])+bend*q; el=np.array([math.cos(w),math.sin(w)])*a; f=g/np.hypot(*g)*D-el
    A=math.degrees(w-math.atan2(u[1],u[0])); B_=math.degrees(math.atan2(f[1],f[0])-math.atan2(v[1],v[0])); n=lambda x:(x+180)%360-180; return n(A),n(B_-A)
def hold(c,dR=None,dL=None,sR=1,sL=-1,hR=0,hL=0):
    """pose of the arms that hold the dividers c=(x,y,tilt,half,size). dR, dL: how far down the legs the fists sit"""
    o={}
    if dR is not None: a,f=reach('R',onleg(c,dR,sR),-1); o.update(armR=a,foreR=f,handR=c[2]+sR*c[3]-a-f+hR)
    if dL is not None: a,f=reach('L',onleg(c,dL,sL),1); o.update(armL=a,foreL=f,handL=c[2]+sL*c[3]-a-f+63.+hL)          # 63: the closed left hand is stored turned (kit/hands.py)
    return o
def raised(po):
    """a raised arm lifts its shoulder: the pin goes in and up, so that the arm grows out of the body"""
    a=po.get('armL',0); a=a if isinstance(a,tuple) else (a,0,0); k=min(1.,max(0.,(a[0]-25)/60.)); return {**po,'armL':(a[0],a[1]+98*k,a[2]-80*k)+tuple(a[3:])}
def low(F,M):
    """the lowest point of his legs: soles and knees"""
    return max([F.point(M,s,150,1185)[1] for s in('shinL','shinR')]+[F.point(M,s,194,40)[1] for s in('shinL','shinR')])
def draw(S,F,x,y,H,pose,face,t=0.,swap=None,open_=False,flip=True,seed=3,c=(330,95,14,11,.86),lum=(1,1,1),head=1.,turn=1.,stand=True,rot=0,jitter=.4,edge=0.,**fx):
    """x,y: where his knees or soles rest. open_: his left hand is the open one. head: 1 looks where the body looks, -1 the other way, between: turning (a narrow picture). turn: width of the whole figure while it turns round"""
    po=dict(pose); show=('crown',)+(('openL',) if open_ else ())
    if head!=1.: h=po.get('head',0); h=h if isinstance(h,tuple) else(h,0,0); po['head']=(h[0],h[1],h[2],head,1)
    if turn!=1.: po['root']=(0,0,0,turn,1)
    po=raised(po)
    if stand:
        M=F.solve(x,y,H,po,flip,rot,1.,0.,seed,t); y=y+(y-low(F,M))
    M=F.solve(x,y,H,po,flip,rot,1.,jitter,seed,t); kw=dict(t=t,pose=po,face=face,swap=swap or {},show=show,flip=flip,rot=rot,seed=seed,jitter=jitter,tint=lum)
    if edge:          # a dark ink line round him where he is small
        for a in range(8): F.draw(x+edge*math.cos(a*math.pi/4),y+edge*math.sin(a*math.pi/4),H,**{**kw,'tint':(.3,.3,.3)},flat=1.,flatcol=(.13,.06,.045),shadow=0,rim=0,edge=0.)
    F.draw(x,y,H,hide=ARMS+('tasA','tasB'),**kw,**fx)
    compass(S,M,c,H,tint=(.86*lum[0],.78*lum[1],.70*lum[2]),contrast=1.1,shadow=.42,shadow_off=(-1.5,3),shadow_blur=2.2,shadow_col=INK_,rim=.35)
    F.draw(x,y,H,hide=[n for n in F.parts if n not in ARMS],**kw,**{**fx,'shadow':.40,'shadow_off':(-1.5,2.5),'shadow_blur':2.2,'shadow_col':INK_})
    return M,x,y
