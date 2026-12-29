"""HE RUNS AFTER HIS STATUE, 1.4 to 11.6 (flight time). A small red king in the ride, always in a gap of the crowd (clear() opens it), lit gold on the side of the statue.
 on the bridge STOP, the statue goes through under him; he jumps after it | he wades | he nearly has the plank (4.625 to 4.875), it is caught and pulled away | over the fence | he slips on the ice and sits (6.75 to 7.25)
 | arms up under the flying statue | past the burning house | in hell he falls behind on the left, and stands on his tower at 11.85 (places.actors)
place(t) -> x (right of the lens), d (away), y (above the ground) in men, or None. TR: the table; from pose to pose it is a straight line."""
import math,numpy as np
from kit import step,rnd
from kit import chaosfool as CF
import flight as F
H=1.62
#    time   x      d     y
TR=[(2.625,-2.05,5.7,0),(3.0,-1.8,4.9,0),(3.5,-1.85,4.7,0),(4.125,-1.95,4.9,0),(4.375,-2.15,5.8,0),(4.5,0,0,0),(4.875,0,0,0),(5.0,-2.15,5.3,0),(5.125,-2.2,4.9,0),(5.25,-2.15,4.8,.45),(5.375,-2.1,4.75,1.05),(5.5,-2.05,4.7,.75),(5.625,-2.0,4.7,.0),
    (6.5,-1.95,4.6,0),(7.25,-1.75,4.3,0),(7.5,-1.6,4.3,0),(7.75,-.9,4.0,0),(8.,.3,4.,0),(8.25,1.45,4.6,0),(9.0,1.55,4.9,0),(9.625,1.35,5.4,0),(9.875,1.2,6.6,0),(10.25,.2,8.2,0),(10.5,-1.7,10.4,0),(10.875,-2.9,11.,0),(11.25,-4.9,11.,0),(11.5,-8.0,11.,0),(11.625,-11.,11.,0)]
A,B=1.25,11.625
def _tr(t):
    return [float(np.interp(t,[k[0] for k in TR],[k[j] for k in TR])) for j in(1,2,3)]
def world(W,x,d): P=np.array(W.C)+np.array(W.f0)*d+np.array(W.r0)*x; return P[0],P[2]
def place(W,t):
    """-> (X,Y,Z) of his feet and his depth"""
    if not A<=t<B: return None
    p=step(t)
    if t<2.125: X,Z=F.at(31.07,-1.75); Y=3.0
    elif t<2.625:      # the leap from the bridge into the river
        q=(t-2.125)/.5; X0,Z0=F.at(31.07,-1.75); x1,z1=world(W,-2.05,5.7); X,Z=X0+(x1-X0)*q**.7,Z0+(z1-Z0)*q**.7; Y=3.0*(1-q)+float(F.ground(np.array(x1),np.array(z1))[0])*q+1.2*math.sin(math.pi*q)
    elif 4.5<=p<4.95:      # one hand's breadth from the end of the plank
        s,u,y=F.statue(t); dx=(-2.30,-2.24,-2.20,-2.30)[int(round((p-4.5)*8))%4]; X0,Z0=F.at(s,u); X,Z=X0+W.r0[0]*dx-W.f0[0]*.35,Z0+W.r0[2]*dx-W.f0[2]*.35; Y=float(F.ground(np.array(X),np.array(Z))[0])
    else:
        x,d,y=_tr(t if not 4.4<t<5. else 4.375 if t<4.5 else 5.); X,Z=world(W,x,d); Y=float(F.ground(np.array(X),np.array(Z))[0])+y
    return X,Y,Z,float((np.array([X,Y,Z])-W.C)@W.F)
RUN=(dict(fL=(-92,-8),tL=18,fR=(80,-46),tR=-38,hy=8),dict(fL=(-22,0),tL=0,fR=(26,-66),tR=-50,hy=-2),dict(fR=(-92,-8),tR=18,fL=(80,-46),tL=-38,hy=8),dict(fR=(-22,0),tR=0,fL=(26,-66),tL=-50,hy=-2))
def run(k,arms='STOP'):
    w=(k//2)%2; q=dict(RUN[k%4],lean=-12,head=6,ls=.76,fw=.26,sk=16,c1=50,hx=-6)
    if arms=='STOP': q.update(pose='STOP',hL=(-104,-326) if w else (-62,-344),aL=-26 if w else 10,zL=2.6,hR=(96,-190) if w else (70,-250))
    elif arms=='UP': q.update(pose='STOP2',hL=(-96,-326) if w else (-70,-344),aL=-24 if w else -4,hR=(84,-344) if w else (110,-322),aR=6 if w else 26,zL=2.4,zR=2.4,lean=2,head=-8)
    elif arms=='AFTER': q.update(pose='AFTER',hL=(-172,-262 if w else -240),lean=-24,zL=2.0)
    return q
def pose(p):
    """-> pose, flip (True: he looks to the right), look, turn"""
    k=int(round(p*8)); w=k//2%2
    if p<2.125: return dict(pose='STOP2',hL=(-106,-318) if w else (-78,-340),aL=-26 if w else -6,hR=(78,-344) if w else (112,-318),aR=4 if w else 26,zL=2.7,zR=2.7,lean=-6,sk=6),True,'down',0
    if p<2.625: return dict(pose='STOP2',fL=(-104,-70),tL=10,fR=(92,-52),tR=-40,ls=.72,fw=.3,sk=20,c1=62,lean=-14,hy=4,zL=2.5,zR=2.5),True,'right',0
    if p<4.375: return run(k),True,'right',0
    if 4.5<=p<4.95: return dict(pose='AFTER',hL=(-176,-196),aL=-84,zL=2.0,lean=-32,head=14,fL=(-92,-6),fR=(96,-26),tR=-30,ls=.78,fw=.3,sk=16,c1=56),True,'right',0
    if p<5.25: return run(k,'AFTER'),True,'right',0
    if p<5.625: return dict(pose='STOP2',fL=(-128,-92) if p<5.45 else (-108,-40),tL=16,fR=(100,-96) if p<5.45 else (74,-84),tR=-44,ls=.62,fw=.36,sk=26,c1=66,lean=-12,hy=-8,zL=2.4,zR=2.4),True,'right',0
    if p<6.625: return run(k),True,'right',0
    if p<6.75: return dict(pose='STOP2',fL=(-126,-34),tL=30,fR=(-64,-20),tR=20,lean=26,hy=30,hx=26,ls=.66,sk=40,c1=20,zL=2.4,zR=2.4),True,'right',0
    if p<6.875: return dict(pose='STOP2',fL=(-122,-150),tL=40,fR=(-70,-96),tR=30,lean=30,hy=48,hx=34,ls=.55,sk=58,c1=10,zL=2.4,zR=2.4),True,'right',0
    if p<7.375: return dict(pose='SIT',hL=(-96,-296) if w else (-70,-312),LH='palm',zL=2.5,aL=-24 if w else -2,ls=.5),True,'right',0
    if p<7.5: return dict(pose='AFTER',fL=(-60,0),fR=(70,-4),hy=60,lean=-34,ls=.6),True,'right',0
    if p<7.75: return run(k),True,'right',0
    if p<8.125: return run(k,'AFTER'),True,'right',0
    if p<9.: return run(k,'UP'),False,'up',0
    if p<9.875: return run(k),False,'left',0
    if p<10.625: return run(k,'AFTER'),False,'left',0
    return run(k,'AFTER'),True,'right',0
RIM='''uniform sampler2D g; uniform vec2 L; uniform float k; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); if(c.a<.004) return vec4(0.); vec3 r=c.rgb/c.a; float e=0.; for(int i=1;i<=6;i++) e+=1.-texture(g,v+L*float(i)).a; e/=6.; r=r*mix(vec3(1.),vec3(1.02,.92,.76),k)+vec3(1.25,.70,.18)*pow(e,1.2)*k; return vec4(r*c.a,c.a); }'''
def drops(S,W,x,y,k,p):
    n=16; q=(p*3.1+np.array([rnd('hd',i) for i in range(n)]))%1.; a=np.array([(rnd('he',i)-.5)*1.5 for i in range(n)]); v=np.array([.4+.9*rnd('hf',i) for i in range(n)])
    S.points(np.stack([x+(a*q+.3*np.sign(a)*.6)*k,y-(.12+v*q*1.5-1.5*q*q)*k],1),(.05+.07*v)*k,np.stack([1.05*(1-q),1.0*(1-q),.76*(1-q),0*q+.0],1),blend='add')
def actors(S,W,t,scr,go):
    q=place(W,t)
    if q is None or q[3]<.9: return []
    p=step(t); x_,y_,z=W.project(q[:3]); a=math.radians(-W.roll); x,y=x_*math.cos(a)-y_*math.sin(a),x_*math.sin(a)+y_*math.cos(a); k=W.foc/z
    if abs(x)>1250: return []
    P,fl,look,ro=pose(p); s,u,sy=F.statue(t); sx,sy_,_=scr(s,u,sy+1.); lx,ly=sx-x,sy_-(y-.9*k); n=max(1.,math.hypot(lx,ly)); hop=.05*(int(round(p*8))%2==0)*k if P.get('ls')==.76 else 0.; win=77<F.CS(t)+4.5<95.5
    def f():
        S.points([(x,y-.8*k)],[(2.6*k,3.*k)],(.62,.34,.10,.0 if win else .30),blend='add')
        S.points([(x,y)],[(1.0*k,.20*k)],(0,0,0,.42)) if q[1]-float(F.ground(np.array(q[0]),np.array(q[2]))[0])<.1 else None
        with S.group(keep=True) as g: CF.fool(S,x,y-hop,H*(1.+.36*float(F.sm(10.,10.6,t)))*k,t,P,'shock',flip=fl,look=look,rot=ro,wind=1.,seed=3,tint=(1.10,1.05,1.05))
        cr=math.radians(W.roll); L=((lx*math.cos(cr)-ly*math.sin(cr))/n,(lx*math.sin(cr)+ly*math.cos(cr))/n); S.shader(RIM,dict(g=g['tex'],L=(L[0]*.0011,-L[1]*.0019),k=.75))
        if 2.6<t<3.8: drops(S,W,x,y,k,p)
    return [(z*(.35 if t>10.4 else 1.),go(f))]      # in hell he runs before the queue
def clear(W,X,Z,u,t,hw=0.):
    """no devil between the lens and him, and none right behind him: they pass on both sides. -> how far each has to go to the right (men)"""
    q=place(W,t)
    if q is None: return 0.
    C=W.C[[0,2]]; f,r=np.array(W.f0)[[0,2]],np.array(W.r0)[[0,2]]; D=np.stack([X,Z],-1)-C; z=np.maximum(D@f,.5); x=D@r; h=np.array([q[0],q[2]])-C; zh=max(h@f,.8); xh=h@r; w=.85/zh*z+np.minimum(hw,1.3); c=xh/zh*z; o=x-c; k=np.clip((zh+3.2-z)/1.6,0,1)*float(F.sm(1.25,1.45,t)*(1-F.sm(11.2,11.5,t))); new=np.where(np.abs(o)<w,np.where(o<0,-1,1)*(w+.35*np.abs(o)),o); return (new-o)*k
