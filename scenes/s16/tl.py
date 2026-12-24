"""Scene 16, one shared clock. Pure numpy: Blender (render3d.py) and the kit (scene.py) both read every position from here,
so a line drawn in 2D always lies exactly on the plaster in 3D. Units: eye radius 1. x right, y away from us, z up."""
import numpy as np, math
W,H=1920,1080
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def sm(u): u=cl(u); return u*u*u*(u*(u*6-15)+10)
def s3(u): u=cl(u); return u*u*(3-2*u)
def ramp(t,a,b,x=0.,y=1.,e=sm): return x+(y-x)*e((t-a)/(b-a))
def keys(t,K,e=sm):
    if t<=K[0][0]: return np.asarray(K[0][1],float)
    for p,q in zip(K,K[1:]):
        if t<q[0]: k=e((t-p[0])/(q[0]-p[0])); return np.asarray(p[1],float)*(1-k)+np.asarray(q[1],float)*k
    return np.asarray(K[-1][1],float)
def spline(t,K):
    """smooth curve through keys (Hermite with finite-difference tangents): never stops at a key"""
    T=[k[0] for k in K]; V=np.array([np.atleast_1d(np.asarray(k[1],float)) for k in K])
    if t<=T[0]: return V[0]
    if t>=T[-1]: return V[-1]
    i=max(j for j in range(len(T)) if T[j]<=t); 
    def m(j): return np.zeros_like(V[0]) if j in(0,len(T)-1) else (V[j+1]-V[j-1])/(T[j+1]-T[j-1])
    h=T[i+1]-T[i]; x=(t-T[i])/h; return (2*x**3-3*x*x+1)*V[i]+(x**3-2*x*x+x)*h*m(i)+(-2*x**3+3*x*x)*V[i+1]+(x**3-x*x)*h*m(i+1)
def rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
D2R=math.pi/180
# ------------------------------------------------------------------ camera
CAM=[(16.7,(0,-12,0, 0,0,0, 3200)),(20.4,(0,-19.4,-1.7, 0,0,-.55, 1640)),(21.6,(0,-19.2,-1.7, 0,0,-.55, 1640)),(23.1,(-1.05,-10.35,-3.67, -1.0,0,-3.60, 1640)),(26.0,(-1.05,-10.1,-3.67, -1.0,0,-3.64, 1640)),(28.2,(-1.0,-10.0,-3.67, -1.0,0,-3.62, 1640)),(29.3,(0,-19.4,-1.7, 0,0,-.55, 1640)),(31,(0,-19.4,-1.7, 0,0,-.55, 1640))]
def cam(t):
    k=keys(t,CAM); C,T,F=k[:3],k[3:6],k[6]; f=T-C; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); return C,r,u,f,F
def project(P,t):
    """world -> 1080p stage units (origin centre, y down), depth, pixels per unit"""
    C,r,u,f,F=cam(t); q=np.asarray(P,float)-C; d=q@f; return np.stack([F*(q@r)/d,-F*(q@u)/d],-1),d
# ------------------------------------------------------------------ surfaces, all on one (u,v) sheet: u goes round, v goes out
def uv(nu,nv): return np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij')
def fit(P,s=1.):
    a=P.reshape(-1,3); P=P-(a.max(0)+a.min(0))/2; return P/np.sqrt((P**2).sum(-1)).max()*s
LAM=.235; OM=7.2; RMAX=2.02
def sources(t):
    """wave centres on the plane: one, then two, then three"""
    a=ramp(t,6.0,7.7)*.62; b=ramp(t,7.3,8.6); w=.22*(t-6); 
    P=[(-a,-.36*b*a/.62),(a,-.36*b*a/.62),(0,.72*b)]; c,s=math.cos(w),math.sin(w); return [(c*x-s*y,s*x+c*y) for x,y in P],(1.,ramp(t,6.0,6.5),b)
def height(x,y,t):
    P,A=sources(t); h=0
    for (a,b),k in zip(P,A): r=np.sqrt((x-a)**2+(y-b)**2+.0025); h=h+k*np.sin(2*np.pi*r/LAM-OM*t)/(1+1.5*r)
    return h
def wave(nu,nv,t,amp=1.):
    u,v=uv(nu,nv); a=2*np.pi*u; r=.02+(RMAX-.02)*v**.8; x,y=r*np.cos(a),r*np.sin(a); e=1-np.clip((r-RMAX*.86)/(RMAX*.14),0,1)**2; return np.stack([x,y,amp*.075*height(x,y,t)*e],-1)
def catenoid(nu,nv,k): 
    u,v=uv(nu,nv); a=2*np.pi*(u-.5); w=(v-.5)*2.9; c,s=math.cos(k),math.sin(k); return np.stack([c*np.sinh(w)*np.sin(a)+s*np.cosh(w)*np.cos(a),-c*np.sinh(w)*np.cos(a)+s*np.cosh(w)*np.sin(a),a*c+w*s],-1)
def enneper(nu,nv,R=1.5,n=2):
    u,v=uv(nu,nv); z=R*v*np.exp(2j*np.pi*u); m=n; return np.stack([np.real(z-z**(2*m-1)/(2*m-1)),-np.imag(z+z**(2*m-1)/(2*m-1)),np.real(2*z**m/m)*.98],-1)
def kuen(nu,nv):
    u,v=uv(nu,nv); a=(u-.5)*8.9868; b=.035+v*(np.pi-.07); d=1+a*a*np.sin(b)**2; return np.stack([2*(np.cos(a)+a*np.sin(a))*np.sin(b)/d,2*(np.sin(a)-a*np.cos(a))*np.sin(b)/d,np.log(np.tan(b/2))+2*np.cos(b)/d],-1)
def dini(nu,nv,tw=.2,turns=2.,v0=.02,v1=1.95):
    u,v=uv(nu,nv); a=2*np.pi*turns*u; b=v0+(v1-v0)*v; return np.stack([np.cos(a)*np.sin(b),np.sin(a)*np.sin(b),np.cos(b)+np.log(np.tan(b/2))+tw*a],-1)
def boy(nu,nv):
    u,v=uv(nu,nv); z=(1e-3+.998*v)*np.exp(2j*np.pi*u); d=z**6+np.sqrt(5)*z**3-1; g1=-1.5*np.imag(z*(1-z**4)/d); g2=-1.5*np.real(z*(1+z**4)/d); g3=np.imag((1+z**6)/d)-.5; g=g1**2+g2**2+g3**2; return np.stack([g1/g,g2/g,g3/g],-1)
# form keys: (hold from, hold to, name, tilt about x, lean about y, spin about z, size)
FORMS=[(8.0,10.45,'wave',None,0,0,1.),(11.15,11.45,'cat',24,-10,40,1.62),(12.1,12.4,'heli',12,14,75,1.72),(13.05,13.35,'enn',52,-16,150,1.62),(14.1,15.0,'kuen',-6,7,232,1.80),(15.7,16.0,'dini',14,-24,330,1.86),(16.65,16.95,'boy',58,12,415,1.55)]
_C={}
def _form(n,nu,nv,t):
    if n=='wave': return wave(nu,nv,t)
    if n in('cat','heli'): return None
    k=(n,nu,nv)
    if k not in _C: _C[k]=fit(dict(enn=enneper,kuen=kuen,dini=dini,boy=boy)[n](nu,nv))
    return _C[k]
def catk(t): return ramp(t,11.35,12.2,math.pi/2,0.)
def tiltwave(t): return ramp(t,7.9,9.9,90,37)
def main_pose(t):
    """rotation and size of the single surface; the turning never stops"""
    T=[(9.9,(tiltwave(9.9),0,0,1.))]+[((a+b)/2,(x,y,z,s)) for a,b,n,x,y,z,s in FORMS[1:]]
    if t<9.9: return rx(tiltwave(t)*D2R),1.
    x,y,z,s=spline(t,T+[(18.4,(80,0,480,1.5))]); return ry(y*D2R)@rx(x*D2R)@rz(z*D2R),s
def main_local(t,nu,nv):
    def get(n):
        if n in('cat','heli'): return fit(catenoid(nu,nv,catk(t)))
        return _form(n,nu,nv,t)
    for i,(a,b,n,*_) in enumerate(FORMS):
        if t<=b or i==len(FORMS)-1: return get(n)
        a2,n2=FORMS[i+1][0],FORMS[i+1][2]
        if t<a2: k=s3((t-b)/(a2-b)); return get(n)*(1-k)+get(n2)*k
def main(t,nu=420,nv=260):
    R,s=main_pose(t); return main_local(t,nu,nv)*s@R.T
# ------------------------------------------------------------------ the Geometer
def shell(nu,nv,L,r0,r1,phi,bend,a0,spread,twist=0.,notch=.35,flare=2.2,thick=.035,back=0.,bend2=0.):
    """one feather of plaster: a scroll that leaves the body as a thin tube and opens into a curved blade ending in a knife edge.
    phi: direction at the root in the x-z plane (radians from +x), bend: how it curves on the way."""
    u,v=uv(nu,nv); q=1-np.abs(2*u-1); side=np.where(u<.5,1.,-1.); w=2*q-1    # u runs along the front face, round the edge, back along the rear face
    s=v**.85*(1-notch*np.abs(w)**2.2*v); S=np.linspace(0,1.0,200); ph=phi+bend*S+bend2*S*S; cx=np.concatenate([[0],np.cumsum((np.cos(ph[1:])+np.cos(ph[:-1]))/2)*(S[1]-S[0])])*L; cz=np.concatenate([[0],np.cumsum((np.sin(ph[1:])+np.sin(ph[:-1]))/2)*(S[1]-S[0])])*L
    X,Z,P=np.interp(s,S,cx),np.interp(s,S,cz),np.interp(s,S,ph); r=r0+r1*s**flare-.12*r1*s**6; sp=(2*np.pi*(1-s**.5)*1.0+spread*s**.5)/2; a=a0+w*sp+twist*s; r=r-side*thick*(1-v**3)*np.minimum(1,s*6+.2)*(1-np.abs(w)**6)
    n=r*np.cos(a); y=-r*np.sin(a)+back*s**1.5; return np.stack([X-np.sin(P)*n,y,Z+np.cos(P)*n],-1)
WINGS=[ # angle, bend, length, radius, a0, spread, twist, y offset, sweep back, notch
 (70,-42,5.6,1.10,1.5,2.5,1.9,.75,.8,.42),(8,16,9.3,1.60,1.35,2.5,2.0,.95,.5,.42),(-50,-34,5.5,1.15,1.5,2.5,1.9,.25,-.3,.42)]
LAY=[(1.,1.,0.,0.),(.79,.88,-11.,-.22),(.58,.76,-23.,-.42)]          # three feathers: length, radius, turn (deg), towards us
def wing(i,k,side,t,nu,nv,op=1.):
    ang,bd,L,r1,a0,spd,tw,y,bk,no=WINGS[i]; fl,fr,da,dy=LAY[k]; b=math.sin(t*1.05+i*1.3)*(1+.15*k); sg=[1,1,-1][i]; fan=(da*op-(1-op)*4*k)*sg; A=ang+b*1.8+fan-(1-op)*[-20,48,-20][i]; B=bd+b*3.5+(1-op)*[30,20,-30][i]
    P=shell(nu,nv,L*fl*(.72+.28*op),.055,r1*fr*(.5+.5*op),A*D2R,B*D2R,a0+.12*k,spd,tw+.05*b,back=bk+dy*1.2,notch=no,flare=1.7); P=P+[.62,y+dy,0]
    if side<0: P=P*[-1,1,1]
    return P
def body(nu,nv,t):
    P=dini(nu,nv,tw=.36,turns=5.,v0=.035,v1=1.62); u,v=uv(nu,nv); z=P[...,2]; h=(z-z.min())/(z.max()-z.min()); r=.30+.80*h**1.25; Q=np.stack([P[...,0]*r*1.22,P[...,1]*r*1.22,h*5.9-6.3],-1); return Q@rz(t*.42).T+[0,1.0,0]
def collar(nu,nv,t): P=fit(enneper(nu,nv,R=1.32,n=3))*2.35; P[...,2]*=.75; return P@rz(t*.16).T@rx(math.pi/2).T+[0,.62,0]
def sphere(nu,nv,r=1.,b0=1e-3): u,v=uv(nu,nv); a,b=2*np.pi*u,b0+(np.pi-.001-b0)*v; return r*np.stack([np.cos(a)*np.sin(b),-np.cos(b),np.sin(a)*np.sin(b)],-1)
def lid(nu,nv,up,op):
    """half a thin dome in front of the eye; op 0 shut .. 1 open"""
    u,v=uv(nu,nv); q=1-np.abs(2*u-1); side=np.where(u<.5,1.,-1.); r=1.075-side*.012*(1-q**8*0); az=(v-.5)*np.pi*1.02; el=q*np.pi*.5; el=el; P=np.stack([r*np.sin(az),-r*np.cos(az)*np.sin(el),r*np.cos(az)*np.cos(el)],-1)   # q=1: the rim, facing us
    a=(90*op-(1-op)*.6)*D2R; P=P@rx(-a).T
    return P*[1,1,1 if up else -1]
def tube(nu,nv,R,r,a0,a1): u,v=uv(nu,nv); a=a0+(a1-a0)*u; b=2*np.pi*v; q=R+r*np.cos(b); return np.stack([q*np.cos(a),r*np.sin(b),q*np.sin(a)],-1)
def spire(nu,nv,L,r,cur):
    """one finger: a pseudosphere, base in the palm, needle outward along +z, bending by cur"""
    u,v=uv(nu,nv); a=2*np.pi*u; w=4.4*v**1.15; s=1/np.cosh(w); z=(w-np.tanh(w))/(4.4-1); x=r*s*np.cos(a); y=r*s*np.sin(a); th=cur*z; R=L*z; xx=np.where(abs(cur)<1e-6,0,1)*0+x*np.cos(th); return np.stack([xx+0*z,y*1.+(R*np.sinc(th/2/np.pi)*np.sin(th/2)),R*np.sinc(th/2/np.pi)*np.cos(th/2)],-1)
HALO_R=4.75; HOME=90*D2R; NSOL=11
def halo_at(a): return np.array([HALO_R*math.cos(a),1.7,HALO_R*math.sin(a)])

FOOL=np.array([-2.15,-6.,-4.72]); FOOLH=1.15           # where he stands and how tall he is, in the being's world
def root(t): return keys(t,[(21.0,(0,0,0)),(23.0,(.2,-2.2,-2.66)),(26.2,(.2,-2.3,-2.72)),(28.1,(.15,-2.3,-2.70)),(29.2,(0,0,0))])
def tilt(t): return float(keys(t,[(22.25,0),(22.6,-3.5),(23.25,17),(24.6,15.5),(25.8,14),(26.6,5),(27.7,8),(28.4,3),(29.2,0)]))
def lids(t):
    a=float(keys(t,[(20.25,0),(20.85,.80),(21.95,.80),(22.35,1.),(25.4,1.),(26.4,.80),(27.9,.72),(28.5,.62),(29.2,.85)]))
    for b in(21.45,25.95,28.95): x=abs(t-b)/.17; a*=s3(x) if x<1 else 1
    return a
def look_at(t):
    """what the eye looks at (world point)"""
    f=FOOL+[0,0,.85]; c=np.array([0,-17.,-1.5]); hand=FOOL+[1.05,0,.45]
    return keys(t,[(21.0,c),(21.45,c*.5+f*.5),(21.7,f),(23.3,f),(23.9,FOOL+[0,0,1.05]),(24.7,FOOL+[-.1,0,.5]),(25.4,FOOL+[.1,0,.2]),(25.9,f),(26.5,f),(26.8,hand),(27.2,f),(28.2,f),(28.45,hand+[0,0,.5]),(29.05,(0,-3,3.0)),(29.4,(0,-9,-1.0)),(31,(0,-9,-1.0))])
def opened(t): return ramp(t,18.2,20.6)*(1-.06*ramp(t,22,23))
def gather(t,i,n=1.7,span=1.5):
    """0: still the single surface .. 1: in its own place; every part leaves a little later than the one before"""
    a=16.95+span*i; return sm((t-a)/n)
ORDER={}
def parts_spec():
    """name, nu, nv, kind, args, how late it leaves (0..1), engraved lines"""
    S=[('eye',220,150,'eye',(),0.)]
    for i in range(3):
        for k in range(3):
            for sd in(-1,1): S.append((f'w{i}{k}{"LR"[sd>0]}',150,110,'wing',(i,k,sd),.10+.16*i+.13*k+(.05 if sd>0 else 0)))
    S+=[('body',420,150,'body',(),.18),('collar',260,90,'collar',(),.05),('lidU',90,90,'lid',(True,),.3),('lidD',90,90,'lid',(False,),.3)]
    for h in 'LR':
        S.append((f'p{h}',60,40,'palm',(h,),.55))
        for i in range(5): S.append((f'f{h}{i}',56,90,'finger',(h,i),.5+.06*i))
    return S
def hand(h,t):
    """centre of the palm, turn matrix, spread per finger (deg), curl, length"""
    sd=1 if h=='R' else -1; b=math.sin(t*1.2+sd); rest=np.array([sd*3.9,-2.0,-2.55+.08*b]); r0=(16*sd,-10,25+2*b,.55,2.1)
    R0=root(t)
    if h=='L': k=keys(t,[(26.0,(*(rest),*r0)),(27.0,(*(rest+[.2,-.6,.3]),0,-8,20,.45,2.1)),(28.6,(*rest,*r0))]) ; k=np.array(k); k[:3]+=R0; return k[:3],k[3:]
    a=FOOL+[1.12,-.05,.30]; far=np.array([3.4,-4.2,-6.2]); st=np.array([0,-9.0,-1.05])
    K=[(25.7,(*(rest+R0),*r0)),(26.75,(*(a+[.10,0,-.06]),10,-14,27,.50,.86)),(28.0,(*a,6,-16,29,.55,.86)),(28.35,(*(a+[0,0,-.03]),6,-16,33,.6,.86)),(29.02,(1.55,-7.6,-3.0,-18,-10,10,.25,1.15)),(29.50,(*(st+[.26,0,-1.02]),-14,0,2.2,.0,1.10)),(31,(*(st+[.26,0,-1.02]),-14,0,2.2,.0,1.10))]
    k=keys(t,K); return k[:3],k[3:]
def eye_rot(t):
    e=root(t); d=look_at(t)-e; d=d/np.linalg.norm(d); return rz(math.atan2(d[0],-d[1]))@rx(-math.asin(cl(d[2],-1,1))*1.)     # turns -y towards d
def part(sp,t):
    n,nu,nv,kind,a,late=sp; R0=root(t); ti=tilt(t)*D2R
    if kind=='eye': P=sphere(nu,nv,1.,math.asin(.5))@eye_rot(t).T
    elif kind=='lid': P=lid(nu,nv,a[0],lids(t)*(.90 if a[0] else .80))@rz(.35*0).T@(rz(math.atan2(*(lambda d:(d[0],-d[1]))(look_at(t)-R0))*.55)@rx(-.0)).T
    elif kind=='wing': i,k,sd=a; P=wing(i,k,sd,t,nu,nv,opened(t-.10*k-.12*i)); late_t=tilt(t-.22)*D2R*[.75,.5,.3][i]; P=P@ry(late_t).T+R0; 
    elif kind=='body': P=body(nu,nv,t)@ry(tilt(t-.35)*D2R*.18).T+R0
    elif kind=='collar': P=collar(nu,nv,t)
    elif kind=='palm':
        c,q=hand(a[0],t); P=sphere(nu,nv,.105*q[4])*[1.25,1,.8]+c
    elif kind=='finger':
        c,q=hand(a[0],t); i=a[1]; sd=1 if a[0]=='R' else -1; L=q[4]*(1.05-.13*abs(i-1.7)); P=spire(nu,nv,L,.105*q[4],q[3]*(1 if True else 0)); f=(i-2)*q[2]*D2R*sd; P=P@rx(.10*math.sin(t*1.4+i)*.4).T@ry(f).T; P=P@rx(q[1]*D2R).T@ry(q[0]*D2R).T+c
    if kind in('eye','lid','collar'): P=P@ry(ti).T+R0
    if t<21.:
        g=gather(t,late)
        if g<1:
            B=main_cached(nu,nv,t); sw=(1-g)*g*2.2; P=B*(1-g)+P*g; 
            if kind not in('eye',): P=P@ry(sw*.8).T
            P=P*(1+.0025*(late*8+1)*(1-g))
    return P
_B={}
def main_cached(nu,nv,t):
    if (nu,nv) not in _B: _B[(nu,nv)]=fit(boy(nu,nv))
    R,s=main_pose(t); return _B[(nu,nv)]*s@R.T
