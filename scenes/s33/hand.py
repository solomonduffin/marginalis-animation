"""The learned hand as a field: bones (tapered capsules), pads, mounds and creases, smooth union. Units: 100 = wrist crease to tip of the middle finger.
x across (thumb side +), y toward the fingers, z out of the palm. pose(stage, close) -> primitives. field(P, prims) numba.
stage 0 = wrong hand (seven long fingers and a thumb), 1 = six, 2 = five, right. close 0 open .. 1 fist."""
import numpy as np, math
from numba import njit,prange
# proportions from general anatomy; index, middle, ring, little: knuckle place, three bones, radii
F5=[dict(x=15.,y=53.,z=-1.0,a=-7., L=(25.,14.5,10.5),r=(5.6,4.7,4.1,3.1),c=(17,22,16)),
    dict(x=4.5,y=55.,z=-.2,a=-1.5,L=(28.,17.5,11.),r=(5.8,4.8,4.2,3.2),c=(14,19,14)),
    dict(x=-6.,y=52.,z=-.8,a=4.5, L=(26.,16.5,11.),r=(5.4,4.5,4.0,3.0),c=(18,24,16)),
    dict(x=-15.5,y=46.5,z=-2.,a=12.,L=(20.,12.,9.5),r=(4.9,4.0,3.5,2.6),c=(24,28,18))]
# wrong: seven fingers, all alike and too long, spread like a fan
F8=[dict(x=19.-6.2*i,y=50.+2.5*math.sin(math.pi*i/6),z=-1.,a=-37.+12.4*i,L=(29.,20.,16.),r=(3.7,3.1,2.6,1.8),c=(9+2*(i%3),12-3*(i%2),8+4*(i%2))) for i in range(7)]
# nearly right: five fingers, all of one length
F6=[dict(x=17.-8.6*i,y=51.+1.5*math.sin(math.pi*i/4),z=-1.,a=-25.+12.6*i,L=(28.,17.5,13.),r=(4.6,3.9,3.4,2.5),c=(12,15,11)) for i in range(5)]
M86=[0,1,1,2,3,3,4]; M65=[0,1,2,2,3]
M=lambda a,b,k:{q:(tuple(np.array(a[q])*(1-k)+np.array(b[q])*k) if isinstance(a[q],tuple) else a[q]*(1-k)+b[q]*k) for q in a}
sm=lambda u:min(1,max(0,u))**2*(3-2*min(1,max(0,u)))
def fingers(stage):
    out=[]
    for i in range(7):
        a,b=F8[i],F6[M86[i]]; c=F5[M65[M86[i]]]; out.append(M(a,b,sm(stage)) if stage<1 else M(b,c,sm(stage-1)))
    return out
def pose(stage=2.,close=0.,spread=0.,grip=0.):
    """grip 0 = a fist that is shut, 1 = the same fist round a staff that is not there: a hollow runs through it, as through his own"""
    """-> array of primitives: kind 0 round cone a b ra rb smooth-k ; rows of 10 floats: ax ay az bx by bz ra rb k sign"""
    P=[]; cone=lambda a,b,ra,rb,k=3.,s=1.:P.append([*a,*b,ra,rb,k,s]); V=lambda *q:np.array(q,float)
    wr=sm(stage) if stage<1 else 1.
    # forearm, wrist: flat oval made of two bones side by side
    for dx,r0,r1 in((8.,9.2,12.),(-8.,8.6,11.5)): cone(V(dx*.92,-4,-1.5),V(dx*1.25,-60,-3.),r0*.94,r1,6.)
    cone(V(0,-4,-1),V(0,-60,-2.),9.4,13.,6.); cone(V(2.5,-2,5.5),V(1.5,-30,7.),2.6,2.2,4.)      # the tendons under the skin
    fs=fingers(stage); c=close
    # the fist closes finger after finger, the little one first and the thumb last, as a hand does that takes hold
    cl=lambda d:sm((close*1.62-d)/1.); Q=[cl((.42,.28,.14,0.)[M65[M86[i]]]) for i in range(7)]; ct=cl(.62)
    # palm: one long bone to every knuckle
    for f,c in zip(fs,Q):
        k=V(f['x'],f['y'],f['z']+3.*c); cone(V(f['x']*.62,4.,-1.5),k,7.6,f['r'][0]*(1.12+.10*(1-min(1.,wr))),6.5)
        if wr<1: a_=math.radians(f['a']); cone(k,k+V(-math.sin(a_),math.cos(a_),0.)*13.,f['r'][0]*1.22,f['r'][0]*.9,5.*(1-wr)+1.)          # the roots of the wrong fingers grow out of the palm
    c=close
    cone(V(-13.5,12,2.5),V(-15.5,36,2.0),7.2,5.6,7.)                    # the mound under the little finger
    for a,b in zip(fs[:-1],fs[1:]):                                       # cushions between the knuckles, and webs
        if abs(a['x']-b['x'])>1.: q=V((a['x']+b['x'])/2,(a['y']+b['y'])/2-1.,3.2); s0=1-min(1.,wr); cone(q+V(0,-4.*s0,-2.2*s0),q+V(0,-3-9*s0,-1.2*s0),3.6-1.0*s0,3.2,4.5+2.5*s0)
    # thumb: root, ball, two bones. It reaches out to the side and a little up out of the palm; in the fist it lies across the fingers
    t0=V(12.,9.,2.); o1,o2,o3=[V(*q) for q in((33.,30.,9.),(45.,45.5,13.),(50.,58.,16.))]; f1,f2,f3=[V(*q) for q in((25.,27.,17.),(17.,40.,26.),(5.,43.5,28.))]
    f1,f2,f3=[a*(1-grip)+V(*b)*grip for a,b in((f1,(31.,24.,14.)),(f2,(31.5,41.,23.)),(f3,(28.,55.,28.5)))]
    arc=math.sin(math.pi*ct); t1,t2,t3=[a*(1-ct)+b*ct+V(2.,-1.,7.)*w*arc for a,b,w in((o1,f1,.3),(o2,f2,.8),(o3,f3,1.3))]
    if stage<1: t1,t2,t3=[a+V(4,-6,-3)*(1-wr)*k for k,a in((.5,t1),(1.4,t2),(2.6,t3))]
    cone(t0,t1,9.2,6.3,7.); cone(V(13.,14.,5.),V(24.,27.,8.5+3*c),8.2,5.6,7.); cone(t1,t2,5.7,5.2,2.6); cone(t2,t3,5.3,3.7,2.)
    m=(t2+t3)/2+V(0,0,.0); cone(m+V(-1.,-.5,1.6),t3*.75+m*.25+V(-.8,-.4,1.4),3.9,3.2,2.)          # its pad
    # fingers
    J=[]
    for f,c in zip(fs,Q):
        a=math.radians(f['a']*(1-c)+0.); p=V(f['x'],f['y'],f['z']+3.*c); d0=V(-math.sin(a),math.cos(a),0); up=V(0,0,1.); th=0.; pts=[p]
        cu=[f['c'][i]*(1-c)+((78.,98.,62.)[i]*(1-grip)+(80.,94.,14.)[i]*grip)*c for i in range(3)]; gx=(1.9,.5,-.7,-1.7)[min(3,max(0,F5.index(min(F5,key=lambda e:abs(e['x']-f['x'])))))]*grip*c; p=p+V(gx,0,0); pts=[p]
        for i in range(3):
            th+=math.radians(cu[i]); d=d0*math.cos(th)+up*math.sin(th); n=-d0*math.sin(th)+up*math.cos(th); q=p+d*f['L'][i]*(1-.10*c); r0,r1=[v*(1+.05*grip*c) for v in(f['r'][i],f['r'][i+1])]
            cone(p,q,r0,r1,2.2+(3.3*(1-min(1.,wr)) if i==0 else 0.)); L=f['L'][i]; cone(p+d*L*.30+n*r0*.30,p+d*L*.72+n*r1*.34,r0*.80,r1*.84,1.6)                # pad on the palm side, between the creases
            if i==2: cone(p+d*L*.45+n*.6,q+n*.3,r1*1.12,r1*.96,1.5)
            p=q; pts.append(p)
        J.append(np.array(pts))
    c=close
    # the hollow of the palm and the three lines
    cone(V(1.,29.,16.-1.*c),V(-3.,33.,16.-1.*c),11.2,10.,4.,-1.)
    if 0:
        for a,b in((V(20,40,7.4),V(3,8,7.2)),(V(21,42,6.0),V(-10,30,7.0)),(V(-20,38,6.),V(8,50,6.6))): cone(a,b,.9*(1-c),.8*(1-c),1.2,-1.)
    return np.array(P,float),J
@njit(parallel=True,fastmath=True,cache=True)
def field(X,P):
    n=len(X); out=np.empty(n)
    for i in prange(n):
        x,y,z=X[i,0],X[i,1],X[i,2]; d=1e3
        for j in range(len(P)):
            ax,ay,az,bx,by,bz,ra,rb,k,s=P[j]; ux,uy,uz=bx-ax,by-ay,bz-az; l=ux*ux+uy*uy+uz*uz; h=((x-ax)*ux+(y-ay)*uy+(z-az)*uz)/(l+1e-9); h=0. if h<0 else 1. if h>1 else h
            dx,dy,dz=x-ax-h*ux,y-ay-h*uy,z-az-h*uz; q=math.sqrt(dx*dx+dy*dy+dz*dz)-(ra+(rb-ra)*h)
            if s>0: e=max(k-abs(d-q),0.)/k; d=min(d,q)-e*e*k*.25
            else: q=-q; e=max(k-abs(d-q),0.)/k; d=max(d,q)+e*e*k*.25
        out[i]=d
    return out
if __name__=='__main__':       # quick look: shaded views of the plain form
    import cv2,sys
    def look(P,az,el,W=560,sc=3.6,ce=(2,34,2)):
        a,e=math.radians(az),math.radians(el); f=np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e)]); r=np.array([math.cos(a),-math.sin(a),0]); u=np.cross(r,f); yy,xx=np.mgrid[0:W,0:W]; o=np.array(ce)-f*120+((xx.ravel()-W/2)/sc)[:,None]*r-((yy.ravel()-W/2)/sc)[:,None]*u; t=np.zeros(len(o)); hit=np.zeros(len(o),bool)
        for _ in range(60): d=field(o+f*t[:,None],P); t+=np.where(t<260,np.clip(d,-1,20)*.9,0); 
        hit=t<250; q=o+f*t[:,None]; E=.25; g=np.stack([field(q+np.eye(3)[i]*E,P)-field(q-np.eye(3)[i]*E,P) for i in range(3)],1); g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9; l=r*-.5+u*.75-f*.5; l/=np.linalg.norm(l); s=np.clip(g@l,0,1)*.8+.2; return (np.where(hit,s,.0)*255).reshape(W,W).astype('u1')
    A=[]
    for st,c in((2,0),(2,.2),(2,.4),(2,.6),(2,.8),(2,1.)):
        P,_=pose(st,c); A.append(np.vstack([look(P,0,-90+0.01) if 0 else look(P,0,89.9),look(P,90+180,35)]))
    cv2.imwrite('out/frames/s33_form.jpg',np.hstack(A))
