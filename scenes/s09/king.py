"""The Fool in his robe as an actor who can bend: he is painted once, then the picture is bent at the knees and at the hip. His hands really close on the Compass.
Screen side: he faces right (flip). His blue left arm is on the right, his ochre right arm on the left."""
import numpy as np, math
from kit.motion import *
import world as Wd
UP=(205.,470.); OPEN=(215.,560.)                                   # where the fist sits on the open forearm (pixels of foreL_open), middle of the open hand
_s=lambda a,b,u:(lambda k:k*k*(3-2*k))(np.clip((u-a)/(b-a),0,1))
class Bend:
    """a1 shin, a2 thigh, a3 upper body: degrees from upright, positive = to screen right"""
    def __init__(s,x,y,H,a1=0,a2=0,a3=0):
        s.x,s.y,s.H=x,y,H; u=np.linspace(-.2,1.8,801); th=np.radians(a1*_s(0,.12,u)+(a2-a1)*_s(.13,.36,u)+(a3-a2)*_s(.34,.62,u)); du=(u[1]-u[0])*H; X=np.cumsum(np.sin(th))*du; Y=np.cumsum(np.cos(th))*du; i=np.argmin(abs(u)); s.u=u*H; s.th=th; s.X=X-X[i]; s.Y=Y-Y[i]; s.a3=a3; s.any=abs(a1)+abs(a2)+abs(a3)>.01
    def __call__(s,p):
        p=np.asarray(p,float); h=s.y-p[...,1]; o=p[...,0]-s.x; t=np.interp(h,s.u,s.th); return np.stack([s.x+np.interp(h,s.u,s.X)+o*np.cos(t),s.y-np.interp(h,s.u,s.Y)+o*np.sin(t)],-1)
    def inv(s,q,around=.7):
        """for points on the upper body"""
        a=np.array([s.x,s.y-around*s.H]); b=s(a); r=math.radians(s.a3); d=np.asarray(q,float)-b; return a+np.array([math.cos(r)*d[0]+math.sin(r)*d[1],-math.sin(r)*d[0]+math.cos(r)*d[1]])
def ik(P,x,y,h,pose,arm,fore,elbow,hand,target,out=1.):
    """angles for upper arm and forearm so that the hand comes to target (before bending). out: which side the elbow goes"""
    q=dict(pose); q[arm]=0; q[fore]=0; M=P.solve(x,y,h,q,True,0,1.,0.); pv=P.parts[arm]['pivot']; S=np.array(P.point(M,arm,*pv)); E=np.array(P.point(M,arm,*elbow)); W=np.array(P.point(M,fore,*hand)); A,B=np.hypot(*(E-S)),np.hypot(*(W-E)); d=np.asarray(target)-S; D=min(max(np.hypot(*d),abs(A-B)+1),A+B-.5); g=math.atan2(d[1],d[0]); k=math.acos(np.clip((A*A+D*D-B*B)/(2*A*D),-1,1)); f1=g+out*k; e=S+A*np.array([math.cos(f1),math.sin(f1)]); w=S+D*np.array([math.cos(g),math.sin(g)]); f2=math.atan2(*(w-e)[::-1]); r1=f1-math.atan2(*(E-S)[::-1]); r2=f2-math.atan2(*(W-E)[::-1]); n=lambda v:(math.degrees(v)+180)%360-180
    return -n(r1),-n(r2-r1)
def king(S,t,x,y,h=372,pose=None,face='power',swap=None,bend=(0,0,0),capes=((-63,.9,.84),),wave=1.,wind=1.,dim=(1,1,1),eyes=.25,gl=None,gr=None,out=(1.,-1.),gripL=False,gripR=False,tilt=0.,seed=2,front=False):
    """gl, gr: points on the screen that his left / right hand goes to. gripL/R: that hand is a closed fist (draw it later with fist()). capes: (angle from hanging, light, length). Returns the two fists."""
    P=S.fool; p=step(t); s=h/3130.; B=Bend(x,y,h,*bend); q=dict(add(dangle(t,1.+.9*wind,1.5),pose or {}))
    if gl is not None: q['armL'],q['foreLo']=ik(P,x,y,h,q,'armL','foreLo',(104,436),UP if gripL else OPEN,B.inv(gl),out[0])
    if gr is not None: q['armR'],q['foreRo']=ik(P,x,y,h,q,'armR','foreRo',(189,373),(215,470) if gripR else OPEN,B.inv(gr),out[1])
    n=B(np.array([x-6,y-h*.675])); w=wind
    for i,(a,o,l) in enumerate(capes): S.sprite(S.cape,n[0],n[1],h=2568*1.03*s*l,rot=-a+7*w*math.sin(p*5.2+i*1.7),flip=i%2==1,anchor=(.47 if i%2==0 else .53,.03),tint=(.78*o*dim[0],.64*o*dim[1],.66*o*dim[2]),shadow=.4,shadow_off=(4,7),shadow_blur=9,wave=(46*wave,900,-p*13+i*2,1),wave_pin='top',contrast=1.1,edge=.85)
    fx=dict(robe=dict(wave=(22*w,760,-p*12,1),wave_pin='top'),eyes=dict(emit=eyes),crown=dict(glint=.5))
    if gripL: fx['foreLo']=dict(crop=(0,0,1,.60))
    if gripR: fx['foreRo']=dict(crop=(0,0,1,.60))
    def paint(): return P.draw(x,y,h,t=t,pose=q,face=face,flip=True,show=('robe','crown','openL','openR'),seed=seed,swap=swap,sleeves='front' if front else 'behind',shadow=.5,shadow_off=(5,8),shadow_blur=9,rim=.35,tint=dim,parts_fx=fx)
    if B.any:
        with S.group(keep=True) as g: M=paint()
        X,Y=np.meshgrid(np.linspace(x-h*.95,x+h*.95,58),np.linspace(y-h*1.42,y+h*.16,64)); C=S.cammat(0); u=np.stack([(C[0,0]*X+C[0,1]*Y+C[0,2])/S.RW,1-(C[1,0]*X+C[1,1]*Y+C[1,2])/S.RH],-1); g['tex'].build_mipmaps(); S.mesh(g['tex'],B(np.stack([X,Y],-1)),uv=u)
    else: M=paint()
    r=[]
    for n_,pt in (('foreLo',UP),('foreRo',(215.,470.))): c=B(np.array(P.point(M,n_,*pt))); e=B(np.array(P.point(M,n_,pt[0],pt[1]-200))); r.append((c[0],c[1],math.degrees(math.atan2(c[1]-e[1],c[0]-e[0]))))
    return r,B
def fist(S,at,h=372,dim=(1,1,1),along=0.,sc=1.25,flip=False):
    """the closed hand, painted over what it holds. along: direction of the thing it holds, degrees from upright"""
    S.sprite('assets/cut/fool/motley/handR.png',at[0],at[1],scale=h/3130.*sc,rot=along,flip=flip,shadow=.55,shadow_off=(3,5),shadow_blur=5,rim=.3,edge=.85,tint=dim)
def on_leg(point,lean,f,sc=1.,lift=0.):
    """the place at part f (0 point, 1 hinge) of the standing leg, and its direction from upright"""
    r=math.radians(lean); L=math.hypot(855,2523)*Wd.CS*sc*f; a=Wd.HA+r; return np.array([point[0]+L*math.cos(a),point[1]-lift+L*math.sin(a)]),math.degrees(a)+90
def held(S,t,at,lean,f=.72,sc=.8,open_=26,gl=.6):
    """the Compass carried in a fist: at = the fist"""
    o,_=on_leg((0.,0.),lean,f,sc); Wd.compass(S,t,(at[0]-o[0],at[1]-o[1]),lean,None,gl=gl,sc=sc,open_=open_,shadow=.5); return math.degrees(Wd.HA+math.radians(lean))+90
