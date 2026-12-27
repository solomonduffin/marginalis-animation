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
CAM=[(16.7,(0,-12,0, 0,0,0, 3200)),(20.4,(0,-20.5,-3.1, 0,0,-.75, 1640)),(21.6,(0,-20.2,-3.1, 0,0,-.75, 1640)),(23.1,(-1.05,-10.35,-3.67, -1.0,0,-3.60, 1640)),(26.0,(-1.05,-10.1,-3.67, -1.0,0,-3.64, 1640)),(28.2,(-1.0,-10.0,-3.67, -1.0,0,-3.62, 1640)),(29.35,(0,-19.6,-1.9, 0,0,0, 1640)),(31,(0,-19.6,-1.9, 0,0,0, 1640))]
# ------------------------------------------------------------------ the giving: a second clock
# From G0 on the screen the plaster has its own frames. There t = 100 + screen seconds. G0..G1: the close shot (locked). G1..G2: the wide shot in which the Compass comes home.
G0,G1,G2=20.125,25.875,28.22; CLICK=26.60; LEAVEP=23.50      # the plaster frames of the close shot were made on this clock (version 1)
# VERSION 2 (24 December, 13:00). t = seconds on the screen, T = the old clock the plaster was made on.
# AFTER THE FIRST VIEWING OF THE WHOLE FILM (24 December, 15:10): 29 s. One wide shot up to the measuring: the ball falls to points, the points ripple, the ripple closes into a surface, the surface opens as the eye. Then the close shot.
C0,C1=4.75,6.25              # the rippled disc closes into the ball (frames `clo`, 0..NCLO, one for every picture)
OPEN=8.0                     # the wings are out, the lids part: slowly, and large in the picture (cam(): wz)
GO0,GO1=9.85,10.55           # the camera goes to him
S0=14.625                    # the cut into the last close shot
SB0,SB1=9.8,11.9             # frames of the closing ball, numbered by the screen of version 2 (out/frames3d/s16/sph): not shown any more
LID0,LID1=27.25,28.35        # the eye closes for good: frames of their own (out/frames3d/s16/lid, 0..NLID)
NLID=26; LIDK=[None]; LIDT=122.30
SPIZ=(1.30,400.,-10.)
WARP=[(0,0),(.3,.85),(1.9,4.3),(2.75,5.5),(4.3,8.7),(C0-1e-4,9.6),(C0,16.7),(C1,17.35),(6.6,18.45),(OPEN,20.25),(8.9,20.85),(9.2,21.7),(GO0,21.8),(GO1,23.1),(GO1+.2,23.15),(S0,23.6)]
OLDW=[(0,0),(.4,.85),(2.75,4.5),(3.4,5.25),(5.7,8.75),(SB0,12.40),(10.3,16.2),(11.0,17.6),(SB1,18.45)]      # the clock on which `sph` was numbered
def sph_at(T): return float(np.interp(T,[b for _,b in OLDW],[a for a,_ in OLDW]))
PLK=[(S0,21.96),(22.0,22.36),(22.8,23.15),(24.6,23.25),(25.4,22.40),(LID0,22.30)]      # close shot: the eye looks at him; down to the palm while he gives; at him again
def pl(s): return 100.+float(np.interp(s,[a for a,_ in PLK],[b for _,b in PLK]))
def W_(s): return pl(s) if s>=S0 else clo_cam((s-C0)/(C1-C0)) if C0<=s<C1 else float(np.interp(s,[a for a,_ in WARP],[b for _,b in WARP]))
def lidk(s): return .92*(1-s3((s-LID0)/(LID1-LID0)/.93))      # how far the eye is open while it closes for good
def tp(t): return t-98.5 if t>90 else t      # the clock of everything that only breathes; meets the old clock again at G2
EB=(400,-235); KB=430.; DB=9.; RB=np.array([.2,-2.3,-2.70])      # where the eye stands on the screen in the close shot, pixels per unit there, distance
CB=RB-np.array([EB[0]/KB,DB,-EB[1]/KB]); CB=np.array([RB[0]-EB[0]/KB,RB[1]-DB,RB[2]+EB[1]/KB]); FB=KB*DB
def camB(): return CB,np.array([1.,0,0]),np.array([0,0,1.]),np.array([0,1.,0]),FB
def unproj(x,y,Y): d=Y-CB[1]; return np.array([CB[0]+x*d/FB,Y,CB[2]-y*d/FB])
CAMC=[(G1,(0,-18.6,-1.9, 0,0,-.05, 1640)),(27.3,(0,-19.6,-1.9, 0,0,0, 1640))]
PALM=(-121.,66.)      # where the Compass lies on his open hand (screen, centre of the Compass)
def comp_path(s):
    """the Compass after it leaves the hand, close shot: hangs a moment over the palm, then rises past the great pupil and out of the picture. x, y, turn"""
    k=spline(s,[(LEAVEP,(*PALM,-107.)),(LEAVEP+.45,(PALM[0]+10,PALM[1]-46,-99.)),(LEAVEP+1.0,(PALM[0]+95,PALM[1]-190,-52.)),(LEAVEP+1.55,(PALM[0]+225,PALM[1]-430,-16.)),(LEAVEP+2.05,(PALM[0]+330,PALM[1]-760,-4.))]); return k
def wz(t):
    """round 2 of repairs: the lens goes in on the being before its lids part, and gives way again when the camera goes to him"""
    return 1. if not 19.<t<23.1 else 1.9**(ramp(t,19.1,20.25)*(1-ramp(t,21.6,23.1)))
def cam(t):
    if t>90:
        if t-100<G1: return camB()
        k=keys(t-100,CAMC,lambda u:1-(1-cl(u))**3); C,T,F=k[:3],k[3:6],k[6]; f=T-C; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); return C,r,np.cross(r,f),f,F
    k=keys(t,CAM); C,T,F=k[:3],k[3:6],k[6]*wz(t)
    if t<4.6: d=5.8+6.2*ramp(t,.4,4.5); C=np.array([0,-d,0.]); F=d*3200/12       # starts with scene 15's lens and draws back while it closes: the solid keeps its size
    if 19.<t<23.1:      # the ball goes one straight way on the screen: middle, a little high, then to its place beside him
        E=root(t); q=ramp(t,19.1,20.25)*(1-ramp(t,21.6,23.1)); D=np.array([0,-62.])*(1-ramp(t,21.6,23.1))+np.array([240.,-192.])*ramp(t,21.6,23.1)
        w=1. if t>20.25 else ramp(t,19.1,20.25); w=w*(1-ramp(t,22.6,23.1))
        for _ in range(3):
            f=T-C; L=np.linalg.norm(f); f=f/L; r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); e=E-C; d=e@f; x,y=F*(e@r)/d,-F*(e@u)/d; T=T+(r*(x-D[0])-u*(y-D[1]))*w*L/F
            if w<1: break
    f=T-C; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); return C,r,u,f,F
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
SEAM=.42      # where the sheet is joined (part of a turn): at the back, out of sight
def wave(nu,nv,t,amp=1.):
    u,v=uv(nu,nv); a=2*np.pi*(u+SEAM); r=.02+(RMAX-.02)*v**.8; x,y=r*np.cos(a),r*np.sin(a); e=1-np.clip((r-RMAX*.86)/(RMAX*.14),0,1)**2; return np.stack([x,y,amp*.075*height(x,y,t)*e],-1)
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
FORMS=[(8.0,10.35,'wave',None,0,(0,0),RMAX),(11.0,11.4,'cat',24,-10,(-34,-20),1.58),(12.05,12.4,'heli',12,14,(4,14),1.66),(13.0,13.4,'enn',40,-16,(38,50),1.60),(14.05,15.0,'kuen',6,7,(166,196),1.74),(15.65,16.0,'dini',14,-20,(222,234),1.80),(16.6,16.95,'boy',58,12,(306,318),1.55)]
_C={}
def _form(n,nu,nv,t):
    if n=='wave': return (wave(nu,nv,t)@rz(60*D2R).T if t>=9.9 else wave(nu,nv,t))/RMAX
    if n in('cat','heli'): return None
    k=(n,nu,nv)
    if k not in _C: _C[k]=fit(dict(enn=enneper,kuen=kuen,dini=dini,boy=boy)[n](nu,nv))
    return _C[k]
def catk(t): return ramp(t,11.35,12.2,math.pi/2,0.)
def tiltwave(t): return ramp(t,7.9,9.9,90,37)
# The third form (24 December): from the spiral straight into the knot; it comes so near that it leaves the frame, then closes into the ball.
# These pictures are numbered by the SCREEN: out/frames3d/s16/knot, number = screen second x 24. KS[0] is that second while one of them is made.
KN0,KN1=8.77,11.34; KS=[None]
KZ=[(8.25,(1.58,120.,0.)),(8.77,(1.60,330.,-20.)),(9.35,(1.85,190.,10.)),(10.05,(2.75,-250.,60.)),(10.45,(2.35,-160.,40.)),(10.95,(1.35,-20.,5.)),(11.35,(1.,0.,0.)),(11.8,(1.,0.,0.))]      # zoom, place on the screen
def kz(s): return [float(v) for v in spline(s,KZ)]
def kT(s): return float(np.interp(s,[5.3,9.15,10.4,10.72,11.35],[8.75,12.80,16.55,17.25,17.90]))
SPH=[None]      # screen second while one of those pictures is made or shown
SZ=[(SB0,(1.50,280.,-20.)),(10.4,(1.42,240.,-16.)),(11.0,(1.12,70.,-5.)),(11.4,(1.,0.,0.)),(SB1,(1.,0.,0.))]
def sz(s): return [float(v) for v in spline(s,SZ)]
def sph_form(s,nu,nv):
    """strip -> the neck of the saddle -> ball: the same sheet, bent, then closed at both mouths"""
    A=fit(catenoid(nu,nv,ramp(s,SB0,10.75,0.,math.pi/2,s3))); u,v=uv(nu,nv); a,b=2*np.pi*(u-.5),1e-3+(np.pi-.002)*v; B=np.stack([np.sin(b)*np.cos(a),np.sin(b)*np.sin(a),-np.cos(b)],-1); k=ramp(s,10.0,10.95); return A*(1-k)+B*k
def main_pose(t):
    """rotation and size of the single surface; the turning never stops"""
    T=[(9.9,(tiltwave(9.9),0,-60,RMAX))]+[(k,(x,y,q,s)) for a,b,n,x,y,z,s in FORMS[1:] for k,q in((a,z[0]),(b,z[1]))]
    if t<9.9: return rx(tiltwave(t)*D2R),RMAX
    if SPH[0] is not None: x,y,z,k=spline(SPH[0],[(SB0-.3,(12,14,5,1.66)),(SB0,(12,14,12.7,1.66)),(10.4,(22,8,42,1.45)),(11.0,(40,0,95,1.)),(11.5,(40,0,120,1.))]); return ry(y*D2R)@rx(x*D2R)@rz(z*D2R),k
    T=T+[(18.4,(80,0,372,1.5))]; x,y,z,s=spline(t,T)
    if KS[0] is not None and KS[0]<10.4: a=spline(16.55,T); x,y,z,s=spline(KS[0],[(8.25,(16,8,2,1.66)),(8.77,(12,14,14,1.66)),(10.4,(a[0],a[1],a[2]-240,a[3])),(10.72,(a[0]+6,a[1]-3,a[2]-216,a[3]))])      # the knot looks the same after every third of a turn
    return ry(y*D2R)@rx(x*D2R)@rz(z*D2R),s
def main_local(t,nu,nv):
    def get(n):
        if n in('cat','heli'): return fit(catenoid(nu,nv,catk(t)))
        return _form(n,nu,nv,t)
    if SPH[0] is not None: return sph_form(SPH[0],nu,nv)
    if KS[0] is not None:
        k=s3((KS[0]-8.80)/.86); A,B=get('heli'),_form('boy',nu,nv,t)
        if k<=0: return A
        if k>=1: return B
        M=A*(1-k)+B*k; q=lambda X:math.sqrt(float((X[::4,::4]**2).sum(-1).mean())); mr=math.sqrt(float((M[::3,::3]**2).sum(-1).max())); return M*min(1.45,(q(A)*(1-k)+q(B)*k)/q(M),1.0/mr if .05<k<.95 else 9.)
    for i,(a,b,n,*_) in enumerate(FORMS):
        if t<=b or i==len(FORMS)-1: return get(n)
        a2,n2=FORMS[i+1][0],FORMS[i+1][2]
        if t<a2: 
            k=s3((t-b)/(a2-b)); A,B=get(n),get(n2); M=A*(1-k)+B*k; q=lambda X:math.sqrt(float((X[::4,::4]**2).sum(-1).mean())); mr=math.sqrt(float((M[::3,::3]**2).sum(-1).max())); return M*min(1.45,(q(A)*(1-k)+q(B)*k)/q(M),1.0/mr if .05<k<.95 else 9.)      # it keeps its size while it changes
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
 (85,-26,5.4,1.12,1.5,2.5,1.9,.75,.8,.42),(8,16,9.3,1.60,1.35,2.5,2.0,.95,.5,.42),(-76,22,5.4,1.15,1.5,2.5,1.9,.25,-.3,.42)]
LAY=[(1.,1.,0.,0.),(.79,.88,-11.,-.22),(.58,.76,-23.,-.42)]          # three feathers: length, radius, turn (deg), towards us
V3=[False]      # version 3, first half (rings.py sets it): the lower pair of wings is the upper pair seen in a mirror, its own form had a step in its edge
def wing(i,k,side,t,nu,nv,op=1.,g=1.):
    """g: how far it has grown (0..1), op: how far the feathers are spread"""
    if V3[0] and i==2 and t<90: return wing(0,k,side,t+.9,nu,nv,op,g)*[.96,1.,-1.04]+[0,-.12,0]
    ang,bd,L,r1,a0,spd,tw,y,bk,no=WINGS[i]; ang,bd=(ang,bd) if not(t>90 and t-100<G1) else ((92,-20),(40,-6),(-108,14))[i] if side<0 else ((85,-26),(12,12),(-70,20))[i]; fl,fr,da,dy=LAY[k]; b=math.sin(tp(t)*1.05+i*1.3)*(1+.15*k); sg=[1,1,-1][i]; fan=(da*op-(1-op)*3*k)*sg; A=ang+b*1.8+fan-(1-op)*[6,30,-16][i]; B=bd+b*3.5+(1-op)*[14,20,-30][i]; g=max(g,.02)
    P=shell(nu,nv,L*fl*g**1.15,.055*min(1,g*3),r1*fr*g**1.5*(.45+.55*op),A*D2R,B*D2R,a0+.12*k-(1-op)*.8,spd+(1-op)*1.5,tw+.05*b,back=(bk+dy*1.2)*g,notch=no,flare=1.7); P=P+[.62*g,y+dy*g,0]
    if side<0: P=P*[-1,1,1]
    return P
def body(nu,nv,t):
    P=dini(nu,nv,tw=.36,turns=5.,v0=.035,v1=1.62); u,v=uv(nu,nv); z=P[...,2]; h=(z-z.min())/(z.max()-z.min()); r=.30+.80*h**1.25; Q=np.stack([P[...,0]*r*1.22,P[...,1]*r*1.22,h*5.9-6.3],-1); return Q@rz(tp(t)*.42).T+[0,1.0,0]
def collar(nu,nv,t,g=1.): P=fit(enneper(nu,nv,R=1.30,n=3))*2.75*max(g,.05); P[...,2]*=.42*g; return P@rz(tp(t)*.13).T@rx(math.pi/2).T+[0,1.0,0]
def sphere(nu,nv,r=1.,b0=1e-3): u,v=uv(nu,nv); a,b=2*np.pi*u,b0+(np.pi-.001-b0)*v; return r*np.stack([np.cos(a)*np.sin(b),-np.cos(b),np.sin(a)*np.sin(b)],-1)
def lid(nu,nv,up,op):
    """half a thin dome in front of the eye; op 0 shut .. 1 open"""
    u,v=uv(nu,nv); q=1-np.abs(2*u-1); side=np.where(u<.5,1.,-1.); r=1.075-side*.012*(1-q**8*0); az=(v-.5)*np.pi*1.02; el=q*np.pi*.5; el=el; P=np.stack([r*np.sin(az),-r*np.cos(az)*np.sin(el),r*np.cos(az)*np.cos(el)],-1)   # q=1: the rim, facing us
    a=(90*op-(1-op)*1.6)*D2R; P=P*(1.004 if up else 1.)@rx(-a).T
    return P*[1,1,1 if up else -1]
def tube(nu,nv,R,r,a0,a1): u,v=uv(nu,nv); a=a0+(a1-a0)*u; b=2*np.pi*v; q=R+r*np.cos(b); return np.stack([q*np.cos(a),r*np.sin(b),q*np.sin(a)],-1)
def spire(nu,nv,L,r,cur):
    """one finger: a pseudosphere, base in the palm, needle outward along +z, bending by cur"""
    u,v=uv(nu,nv); a=2*np.pi*u; w=4.4*v**1.15; s=1/np.cosh(w); z=(w-np.tanh(w))/(4.4-1); x=r*s*np.cos(a); y=r*s*np.sin(a); th=cur*z; R=L*z; xx=np.where(abs(cur)<1e-6,0,1)*0+x*np.cos(th); return np.stack([xx+0*z,y*1.+(R*np.sinc(th/2/np.pi)*np.sin(th/2)),R*np.sinc(th/2/np.pi)*np.cos(th/2)],-1)
NOWIRE=19.0      # from here on the plaster is rendered without its thin grid: every line you see is the engraver's (scene.py, PL)
HALO_R=4.75; HOME=90*D2R; NSOL=11
def halo_at(a): return np.array([HALO_R*math.cos(a),1.7,HALO_R*math.sin(a)])

FOOL=np.array([-2.18,-6.,-4.69]); FOOLH=1.04           # where he stands and how tall he is, in the being's world
def root(t):
    if t>90:
        s=t-100
        if s<G1: return RB+[0,0,.02*math.sin(s*1.1)]
        return keys(s,[(G1,(.05,-.5,-.55)),(27.2,(0,0,0))],lambda u:1-(1-cl(u))**3)
    return keys(t,[(21.0,(0,0,0)),(23.0,(.2,-2.2,-2.66)),(26.2,(.2,-2.3,-2.72)),(28.1,(.15,-2.3,-2.70)),(29.2,(0,0,0))])
def tilt(t):
    if t>90: return float(keys(t-100,[(20.2,11),(21.1,9),(22.4,13),(23.6,11),(25.3,-4),(G1+.05,-4),(27.3,0)]))
    return float(keys(t,[(22.25,0),(22.6,-3.5),(23.25,17),(24.6,15.5),(25.8,14),(26.6,5),(27.7,8),(28.4,3),(29.15,0)]))
def lids(t):
    if LIDK[0] is not None: return LIDK[0]
    if t>90:
        s=t-100; a=float(keys(s,[(G0,.92),(22.4,.92),(22.9,1.),(27.0,1.)])); x=abs(s-21.62)/.30
        return a*(s3((x-.12)/.88) if x<1 else 1.)      # one slow blink, like a cat that trusts you
    a=float(keys(t,[(20.25,0),(20.85,.80),(21.95,.80),(22.35,1.),(25.4,1.),(26.4,.80),(27.9,.72),(28.5,.66),(29.2,.80),(29.5,1.)]))
    for b in(21.45,25.95,27.85): x=abs(t-b)/.17; a*=s3(x) if x<1 else 1
    return a
def look_at(t):
    if t>90:
        s=t-100; Y=RB[1]-2.2; face=unproj(-420,30,Y); hand_=unproj(-120,70,Y); up=np.array([0,-3.4,3.5])
        if s<LEAVEP+.12: return keys(s,[(20.3,face),(20.62,unproj(-270,90,Y)),(21.2,unproj(-270,90,Y)),(21.45,face),(22.55,face),(22.95,hand_),(LEAVEP+.12,hand_)])
        if s<G1:
            x,y,_=comp_path(s-.10); tgt=unproj(x*1.0-20,max(y,-900)*1.25,Y); k=ramp(s,LEAVEP+.12,LEAVEP+.5); return hand_*(1-k)+tgt*k
        return keys(s,[(G1,up),(CLICK+.30,up),(CLICK+.75,(0,-19.6,-1.9))])
    """what the eye looks at (world point)"""
    f=FOOL+[0,0,.85]; c=np.array([0,-17.,-1.5]); hand=FOOL+[.86,0,.45]
    return keys(t,[(21.0,c),(21.45,c*.5+f*.5),(21.7,f),(23.3,f),(23.9,FOOL+[0,0,1.05]),(24.7,FOOL+[-.1,0,.5]),(25.4,FOOL+[.1,0,.2]),(25.9,f),(26.5,f),(26.8,hand),(27.2,f),(28.2,f),(28.45,hand+[0,0,.5]),(28.95,(0,-3.4,3.4)),(29.18,(0,-3.4,3.6)),(29.45,(0,-19.6,-1.9)),(31,(0,-19.6,-1.9))])
def opened(t): return ramp(t,18.2,20.6)*(1-.06*ramp(t,22,23))
def gather(t,i,n=1.7,span=1.5):
    """0: still the single surface .. 1: in its own place; every part leaves a little later than the one before"""
    a=16.95+span*i; return sm((t-a)/n)
ORDER={}
def parts_spec():
    """name, nu, nv, kind, args, when it starts to grow"""
    S=[('eye',180,120,'eye',(),17.0)]
    for i in range(3):
        for k in range(3):
            for sd in(-1,1): S.append((f'w{i}{k}{"LR"[sd>0]}',100,84,'wing',(i,k,sd),17.35+[.12,0,.42][i]+.20*k))
    S+=[('body',330,80,'body',(),17.5),('collar',200,60,'collar',(),17.45),('lidU',64,64,'lid',(True,),17.9),('lidD',64,64,'lid',(False,),17.9)]
    for h in 'LR':
        S.append((f'p{h}',64,96,'palm',(h,),18.9))
        for i in range(5): S.append((f'f{h}{i}',32,72,'finger',(h,i),19.05+.10*i))
    return S
FING=[(-47,.66,.10),(-17,.94,-.02),(-2,1.06,-.06),(13,1.0,-.04),(29,.84,.02)]      # angle, length, offset towards us: a thumb set apart and four fingers
def hand(h,t):
    """centre of the palm, turn matrix, spread per finger (deg), curl, length"""
    sd=1 if h=='R' else -1; b=math.sin(tp(t)*1.2+sd); rest=np.array([sd*4.45,-2.0,-2.35+.08*b]); r0=(20*sd,-10,25+2*b,.55,2.5)
    R0=root(t)
    if t>90 and t-100<G1: k=np.array((*(RB+[sd*8.,3.,-6.]),*r0)); return k[:3],k[3:]      # the close shot belongs to his hand
    if t>90: k=np.array((*rest,*r0)); return k[:3],k[3:]
    if h=='L': k=keys(t,[(21.5,(*(rest),*r0)),(23.0,(*(rest+[-2.0,2.4,.5]),-30,-8,22,.45,2.5)),(28.1,(*(rest+[-2.0,2.4,.5]),-30,-8,22,.45,2.5)),(29.2,(*rest,*r0))]) ; k=np.array(k); k[:3]+=R0; return k[:3],k[3:]
    a=FOOL+[.86,-.05,.26]
    K=[(25.7,(*(rest+R0),*r0)),(26.75,(*(a+[.10,0,-.06]),10,-14,27,.50,.86)),(28.0,(*a,6,-16,29,.55,.86)),(28.30,(*a,6,-16,29,.55,.86)),(28.44,(*(a+[0,0,-.07]),6,-16,31,.6,.86)),(28.62,(*(a+[.02,0,.03]),6,-12,36,.6,.86)),(29.4,(*(rest),*r0)),(31,(*rest,*r0))]
    k=keys(t,K); return k[:3],k[3:]
# ---- THE OPEN HAND (24 December, 04:45). The being holds out both hands, palm up, as the little angel of scene 13 does: a second chance.
def palm2(nu,nv):
    """palm, wrist and the horn it grows out of; z along the fingers, x across, -y the side of the palm. Length 1 = one hand"""
    u,v=uv(nu,nv); z=-1.9+2.47*v; W=np.interp(z,[-1.9,-1.4,-.8,-.42,-.22,0,.2,.38,.50,.55,.57],[.004,.05,.115,.155,.185,.265,.315,.315,.27,.17,.0]); D=np.interp(z,[-1.9,-1.4,-.8,-.42,-.22,0,.2,.38,.50,.55,.57],[.004,.05,.11,.13,.125,.12,.115,.10,.075,.045,.0]); k=np.array([1,4,6,4,1.])/16
    for A in(W,D): 
        for _ in range(2): A[:,2:-2]=sum(k[j]*A[:,j:A.shape[1]-4+j] for j in range(5))
    a=2*np.pi*u; x=W*np.cos(a); y=D*np.sin(a); hol=.055*np.exp(-((z-.16)/.20)**2)*np.exp(-(x/.17)**2)*(np.sin(a)<0); bend=.10*np.clip(-z-.3,0,2)**1.6; return np.stack([x+bend*1.2,y+hol+bend*.8,z],-1)
FIN2=[(-.10,-.10,-40.8,.826,.080,.34),(-.225,.44,-7,.80,.066,.42),(-.075,.50,-2,.93,.070,.46),(.075,.49,3,.86,.067,.52),(.21,.42,9,.66,.058,.60)]      # root x, root z, angle, length, radius, how much it closes: a thumb set apart and four fingers
def finger2(nu,nv,i,b=0.):
    x0,z0,an,L,r,cu=FIN2[i]; u,v=uv(nu,nv); a=2*np.pi*u; q=v**.92; rad=r*(1-.38*q)*np.sqrt(np.clip(1-np.clip((q-.86)/.14,0,1)**2,0,1))*(1+.10*np.exp(-((q-.36)/.07)**2)+.08*np.exp(-((q-.66)/.06)**2)); rad=rad*(1+.42*np.exp(-((q-.24)/.15)**2))*np.sqrt(np.clip(1-np.clip(1-q/.16,0,1)**2,0,1)) if i==0 else rad;      # the thumb grows out of the ball of the hand
    S=np.linspace(0,1,120); th=(cu+b)*np.interp(S,[0,.30,.42,.60,.72,1],[0,.10,.45,.55,.95,1.05]); cz=np.concatenate([[0],np.cumsum(np.cos(th[1:])*(S[1]-S[0]))])*L; cy=-np.concatenate([[0],np.cumsum(np.sin(th[1:])*(S[1]-S[0]))])*L
    Z,Y,T=np.interp(q,S,cz),np.interp(q,S,cy),np.interp(q,S,th); P=np.stack([rad*np.cos(a),Y+rad*np.sin(a)*np.cos(T),Z+rad*np.sin(a)*np.sin(T)],-1); return P@ry(an*D2R).T+[x0,.0 if i else -.02,z0]
def hand2(h,t):
    """centre, turn, size of an open hand. Local: z the fingers, -y the palm"""
    sd=1 if h=='R' else -1; w=tp(t); b=math.sin(w*1.2+sd); rest=np.array([sd*5.60,-2.0,-3.52+.07*b]); k=np.array((*rest,8.+1.5*b,-48.,1.5))      # x y z, how far the fingers point down, how far the palm turns up, size
    if t>90 and t-100<G1: k[:3]=RB+[sd*8.,3.,-6.]
    elif t<90 and h=='L': k=keys(t,[(21.4,k),(23.1,(-6.62,-2.0,-5.02+.04*b,6.+1.2*b,-46.,1.5))])      # it stays beside him while he is measured
    elif t<90: k[:3]+=root(t)
    M=ry((90+k[3])*D2R)@rz(k[4]*D2R); M=np.diag([1. if sd<0 else -1.,1,1])@M; return k[:3],M,k[5]
def eye_rot(t):
    e=root(t); d=look_at(t)-e; d=d/np.linalg.norm(d); return rz(math.atan2(d[0],-d[1]))@rx(-math.asin(cl(d[2],-1,1))*1.)     # turns -y towards d
def part(sp,t):
    """where a part is at time t, in the world; None while it does not exist"""
    n,nu,nv,kind,a,t0=sp; R0=root(t); ti=tilt(t)*D2R
    if t<t0: 
        if kind!='eye': return None
    if kind=='eye':
        P=sphere(nu,nv,1.,1e-3+(math.asin(.5)-1e-3)*ramp(t,19.0,19.8))@eye_rot(t).T
    elif kind=='lid': 
        P=lid(nu,nv,a[0],lids(t)*(.90 if a[0] else .80))@rz(math.atan2(*(lambda d:(d[0],-d[1]))(look_at(t)-R0))*.55).T*(.90+.10*ramp(t,18.1,18.7))
    elif kind=='wing': i,k,sd=a; P=wing(i,k,sd,t,nu,nv,ramp(t,t0+.35,t0+2.55),ramp(t,t0,t0+2.3,0,1,s3)); P=P@ry(tilt(t-.22)*D2R*[.75,.5,.3][i]).T+R0
    elif kind=='body': g=ramp(t,t0,t0+2.4); P=body(nu,nv,t)*[max(g,.02)**.7,max(g,.02)**.7,max(g,.02)]; P=P@ry(tilt(t-.35)*D2R*.18).T+R0
    elif kind=='collar': P=collar(nu,nv,t,ramp(t,t0,t0+2.2)*(.30 if t>90 and t-100<G1 else 1.))
    elif kind in('palm','finger'):
        c,M,z=hand2(a[0],t); g=max(ramp(t,t0,t0+1.3),.02); P=palm2(nu,nv) if kind=='palm' else finger2(nu,nv,a[1],.10*math.sin(tp(t)*1.4+a[1]*.8)+.9*(1-ramp(t,t0+.5,t0+1.7))); P=P@M.T*z*g**.7+c      # the hand comes closed and opens
    if kind in('eye','lid','collar'): P=P@ry(ti).T+R0
    if kind=='eye' and t<18.75:      # the last surface breathes out into a perfect ball, every point along its own ray
        g=ramp(t,16.95,18.35) if SPH[0] is None else 1.; B=main_cached(nu,nv,t); q=np.linalg.norm(B,axis=-1,keepdims=True); P=B/np.maximum(q,1e-6)*(q*(1-g)+g)
    return P
_B={}
def main_cached(nu,nv,t):
    if (nu,nv) not in _B: _B[(nu,nv)]=fit(boy(nu,nv))
    R,s=main_pose(t); return _B[(nu,nv)]*s@R.T

# ---- THE THIRD HAND (version 2): the being's great open hand of the close shot, alone in front of the same lens and the same light. Unit: HU pixels.
HU=365.; HY=-4.4      # size on the screen, depth (nearer than the ball)
HTURN=(6.,-58.)       # how far the fingers point down, how far the palm turns up
HAT=(190.,250.)       # the middle of the palm on the screen when it has arrived
def hmat():
    M=ry((90+HTURN[0])*D2R)@rz(HTURN[1]*D2R); return np.diag([-1.,1,1])@M
def hplace(P):
    """local hand -> world, so that the palm stands at HAT"""
    d=HY-CB[1]; k=HU*d/FB; return (P-[0,0,.18])@hmat().T*k+unproj(*HAT,HY)
def hpalm(nu,nv):
    """palm, wrist and a long forearm that leaves the picture on the right"""
    u,v=uv(nu,nv); z=-4.0+4.60*v**.8; X=[-4.0,-2.6,-1.6,-.9,-.45,-.22,0,.2,.36,.46,.53,.60]; W=np.interp(z,X,[.33,.28,.23,.19,.175,.20,.27,.325,.33,.305,.23,.0]); D=np.interp(z,X,[.28,.24,.20,.16,.14,.14,.14,.135,.12,.10,.075,.0]); k=np.array([1,4,6,4,1.])/16
    for A in(W,D):
        for _ in range(3): A[:,2:-2]=sum(k[j]*A[:,j:A.shape[1]-4+j] for j in range(5))
    a=2*np.pi*u; x=W*np.cos(a); y=D*np.sin(a); hol=.06*np.exp(-((z-.16)/.20)**2)*np.exp(-(x/.17)**2)*(np.sin(a)<0); return np.stack([x+.05*np.clip(-z-.4,0,9)**1.5,y+hol+.02*np.clip(-z-.4,0,9)**1.5,z],-1)
# ---- round 1 of repairs: a real fist. The four fingers close right down on what lies in the palm, the thumb folds over them.
def thumb(nu,nv,k,TH):
    """the thumb: from the open hand (k 0) to where it lies across the closed fingers (k 1); one tube along a line that bends over"""
    x0,z0,an,L,r,cu=FIN2[0]; u,v=uv(nu,nv); a=2*np.pi*u; q=v**.92; S=np.linspace(0,1,120); th=cu*np.interp(S,[0,.30,.42,.60,.72,1],[0,.10,.45,.55,.95,1.05]); h=S[1]-S[0]
    z=np.concatenate([[0],np.cumsum(np.cos(th[1:])*h)])*L*1.12; y=-np.concatenate([[0],np.cumsum(np.sin(th[1:])*h)])*L*1.12; A=np.stack([z*0,y,z],-1)@ry(an*D2R).T+[x0,-.02,z0]
    P=np.array(TH,float); d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); d/=d[-1]; B=np.array([spline(s,list(zip(d,P))) for s in S]); M=np.array([-.34,-.42,.22]); w=lambda t:(1-t)**2*A+2*t*(1-t)*((A+B)/2*.5+.5*(A*0+[x0,-.02,z0]+S[:,None]*(M-[x0,-.02,z0])*1.4))+t*t*B; C=w(k)
    T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); rf=np.array([.5,-.2,-.6]); N=np.cross(T,rf); N/=np.linalg.norm(N,axis=1,keepdims=True); Bn=np.cross(T,N)
    rad=r*1.12*(1-.30*q)*np.sqrt(np.clip(1-np.clip((q-.86)/.14,0,1)**2,0,1))*(1+.10*np.exp(-((q-.40)/.08)**2)+.10*np.exp(-((q-.70)/.07)**2))*(1+.42*np.exp(-((q-.20)/.15)**2))*np.sqrt(np.clip(1-np.clip(1-q/.16,0,1)**2,0,1)); I=lambda X:np.stack([np.interp(q,S,X[:,j]) for j in range(3)],-1)
    return I(C)+rad[...,None]*(np.cos(a)[...,None]*I(N)+np.sin(a)[...,None]*I(Bn))
def hfinger(nu,nv,i,k,CURL=(.9,2.75,2.85,2.9,2.95),RB=(.62,1.12,1.18,1.26,1.36),TH=((-.10,-.02,-.10),(-.26,-.26,.06),(-.10,-.56,.22),(.17,-.57,.34))):
    k=sm(cl(k*1.16-.04*(4-i))); 
    if i==0: return thumb(nu,nv,k,TH)
    P=finger2(nu,nv,i,CURL[i]*k); x0,z0=FIN2[i][:2]; r=np.array([x0,0,z0]); Q=P-r; ax=Q[...,0]*1.42
    v=uv(nu,nv)[1]; f=np.sqrt(np.clip(1-(1-np.clip(v/.09,0,1))**2,0,1)); Q=np.stack([ax,Q[...,1]*1.22,Q[...,2]],-1); mid=Q.mean(0,keepdims=True); Q=mid+(Q-mid)*f[...,None]-[0,0,.05]
    return Q@rx(RB[i]*k).T+r
ZOOM=[(10.2,(1.,0,0)),(11.25,(1.42,190,0)),(12.4,(1.50,240,-14)),(12.5,(1.,0,0))]      # the forms stand right of the middle: the Fool looks at them from the lower left corner
# ==== AFTER THE FIRST VIEWING OF THE WHOLE FILM (15:10): one thought, and an arm that belongs to the being
# ---- the rippled disc closes like a bag into the ball (frames `clo`, 0..NCLO)
NCLO=30; TCLO=9.6
def clo_cam(u): return 16.7+(17.35-16.7)*s3(cl(u))      # the clock of camera and light while it closes: ends where the being begins
def clo_mesh(nu,nv,u):
    """the sheet of the wave, bent more and more until its rim meets at one point; the ripples die away"""
    k=max(s3(cl(u/.94)),1e-3); t=TCLO+2.5*(u-.5*u*u); a,v=uv(nu,nv); a=2*np.pi*(a+SEAM); q=.004+.996*v**.8; L=RMAX+(np.pi-RMAX)*k; R=L/(k*np.pi); th=q*k*np.pi; x0,y0=RMAX*q*np.cos(a),RMAX*q*np.sin(a); h=.075*height(x0,y0,t)*(1-np.clip((q-.86)/.14,0,1)**2)*(1-ramp(u,.25,.85))
    r=R-h; P=np.stack([r*np.sin(th)*np.cos(a),r*np.sin(th)*np.sin(a),R-r*np.cos(th)-R*(1-math.cos(k*math.pi/2))],-1); return P@main_pose(TCLO)[0].T
# ---- the arm: from behind the ball down to an elbow in the picture, the forearm hangs, then lifts the open hand (frames `swg`, 0..18)
HAT=(246.,250.); ELB=(850.,330.,-4.0); SHO=(590.,40.,-1.25); NSWG=18; SWING=84.
def swing(u): return SWING*(1-s3(cl(u)))
def harm(nu,nv,phi=0.):
    """hand (from the wrist on as in hpalm), forearm, elbow, upper arm: one skin. In the world."""
    M=hmat(); d=HY-CB[1]; k=HU*d/FB; c=unproj(*HAT,HY); E,Sh=unproj(*ELB),unproj(*SHO); Rt=ry(-phi*D2R); turn=lambda W:(W-E)@Rt.T+E; loc=lambda P:turn((P-[0,0,.18])@M.T*k+c)
    m=int(nv*.42); A=hpalm(nu,400); zs=-4.0+4.60*np.linspace(0,1,400)**.8; zz=np.linspace(-.62,.60,m); I=np.interp(zz,zs,np.arange(400)); i0=np.clip(I.astype(int),0,398); f=(I-i0)[None,:,None]; hand=loc(A[:,i0]*(1-f)+A[:,i0+1]*f)
    mid=lambda z:loc(np.array([[[.05*max(-z-.4,0)**1.5,.02*max(-z-.4,0)**1.5,z]]]))[0,0]
    w0=mid(-.62); ax=w0-mid(-.50); ax/=np.linalg.norm(ax); F=w0+(E-w0)*.74; U=E+(Sh-E)*.24; q0=w0+ax*.26*k; q1=w0+ax*.62*k; q1=q1+((w0+(E-w0)*.42)-q1)*.6; K=[(0,w0),(.10,q0),(.22,q1),(.40,F),(.53,E+(F+U-2*E)*.20),(.66,U),(1.,Sh)]
    s=np.linspace(0,1,240); C=np.array([spline(x,K) for x in s]); C[:14]=w0+(C[13]-w0)*(s[:14]/s[13])[:,None]*.5+ax*np.linalg.norm(C[13]-w0)*(s[:14]/s[13])[:,None]*.5+(C[13]-(w0+(C[13]-w0)*.5+ax*np.linalg.norm(C[13]-w0)*.5))*(s[:14]/s[13])[:,None]**2; T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); X=(np.array([1.,0,0])@M.T)@Rt.T; N=np.zeros_like(C); n=X
    for i in range(len(C)): n=n-T[i]*(n@T[i]); n=n/np.linalg.norm(n); N[i]=n
    B=np.cross(T,N); Y=(np.array([0,1.,0])@M.T)@Rt.T; B=B*np.sign(B[0]@Y); g=np.linspace(0,1,nv-m+1)[::-1][:-1]; J=lambda V:np.stack([np.interp(g,s,V[:,j]) for j in range(3)],-1)
    W=np.interp(g,[0,.12,.36,.50,.64,1.],[.186,.20,.225,.235,.225,.27])*k; D=np.interp(g,[0,.12,.36,.50,.64,1.],[.145,.165,.20,.225,.215,.26])*k; a=2*np.pi*uv(nu,2)[0][:,:1]; arm=J(C)[None]+(W*np.cos(a))[...,None]*J(N)[None]+(D*np.sin(a))[...,None]*J(B)[None]; arm=arm+(hand[:,:1]*2-hand[:,1:2]-arm[:,-1:])*(np.clip(1-g/.14,0,1)**2)[None,:,None]; return np.concatenate([arm,hand],1)      # it meets the wrist without a step
def hturn(P,phi):
    E=unproj(*ELB); return (P-E)@ry(-phi*D2R).T+E if phi else P

# ==== ROUND 2 OF REPAIRS (24 December, 20:00)
SCR0,SCR1=4.25,S0            # plaster frames `scr`, numbered by the picture on the screen (second x 24): disc, closing, wings, the eye, the way to him, the measuring
QOK=7.1                      # from C1 to here the lens has not moved yet: the older frames `q` still hold
def scr_list():
    """the numbers that are needed: one for every picture; where the being hangs nearly still every third or eighth (scene.py mixes two)"""
    o=[]
    for f in range(int(SCR0*24),math.ceil(SCR1*24)+9):
        s=f/24
        if C1-1e-6<=s<QOK: continue
        if 9.3<s<GO0-.05 and f%3 or s>GO1+.3 and f%8: continue
        o.append(f)
    return o
def arm_wide(P,T):
    """the hanging arm of the close shot, at the same place of the same ball in the wide shot: it comes out behind the ball while the camera goes to him"""
    S=unproj(*SHO); g=ramp(T,21.85,23.0); return S+(P-S)*g-RB+root(T)
