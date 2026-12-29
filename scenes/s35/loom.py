"""s35 The Loom: where everything is. numpy only; used by the film engine (scene.py) and the bake.
World: x right, y away from us, z up. The eye stands at (0,0,EH). The ground is z=0, seen from 20 to 180; behind it stands the painted distance (a strip at y=FAR).
The ring of leaves: middle C, first level like a crown over the land, then it tips up and faces us and the leaves open outward like petals."""
import numpy as np, math
DUR=10.5; FOC=1400.; EH=9.6; FAR=185.
NL=16; R=23.; GAP=1.3; HL=10.6; HW=HL*.4
C=np.array([0.,100.,38.2]); G0=np.array([0.,92.])          # middle of the ring; the place on the ground where the taking begins
def ease(u): u=min(1.,max(0.,u)); return u*u*u*(u*(6*u-15)+10)
def sm(u): u=min(1.,max(0.,u)); return u*u*(3-2*u)
def nz(v): v=np.asarray(v,float); return v/np.linalg.norm(v)
# ---- the clock
T_ROW=(.15,1.82)          # the leaves come over our heads from both sides and close to a ring
T_UP=(1.8,2.6)           # first threads: ground -> opening
T_IN=(3.75,4.4)           # opening -> middle
T_TIP=(3.0,4.65)          # the crown tips up and opens
T_SUN=(4.55,5.9)          # only when the wheel stands: night bursts out from behind it, and its middle is the only light
T_W=(4.35,7.45)            # it weaves
T_LAND=(4.35,5.6)         # the small land, from its middle to its castle and trees
T_GROW=(5.4,7.2)          # it grows to its full size, more and more threads
T_SKY=(6.3,7.45)          # its sky is woven round it, out to the cord
T_OFF=(7.0,7.8)         # the last ends leave the ground and run in
T_GO=(7.95,10.2)         # we go to it until it fills the picture
def land(t): u=(t-T_LAND[0])/(T_LAND[1]-T_LAND[0]); return 0. if u<=0 else .04+.98*min(1,u)          # how far the small land is woven, in its own radius (rim .6, tops of the trees .84)
def size(t): return .64+.36*sm((t-T_GROW[0])/(T_GROW[1]-T_GROW[0]))          # how large the land is in the round
def sky(t): return 0. if t<T_SKY[0] else .56+.46*min(1.,(t-T_SKY[0])/(T_SKY[1]-T_SKY[0]))
def edge(t): return max(.012,min(land(t),.585)*size(t),min(.995,sky(t)))          # where the upper threads end
_kt=np.arange(0,14,1/96.); _kr=np.interp(_kt,[0,1.84,2.05,2.6,3.2,3.9,4.4,5.1,5.95,14],[0,0,7,22,36,56,74,115,235,235]); _kr=np.convolve(np.pad(_kr,12,'edge'),np.ones(25)/25,'valid'); _kr[_kt<1.84]=0
def rho(t): return float(np.interp(t,_kt,_kr))          # how far from G0 the land has given up its colour (units)
_ks=np.cumsum([8.-3.*sm((x-8.7)/1.5) for x in _kt])/96.
def spin(t): return math.radians(-15.+float(np.interp(t,_kt,_ks)-np.interp(DUR,_kt,_ks)))          # the round turns 8 degrees a second, 5 at the end; the castle is on top at the cut
# ---- the camera
def basis(t):
    "ring: r, u (its up), n (its face)"
    k=ease((t-T_TIP[0])/(T_TIP[1]-T_TIP[0])); el=math.atan2(C[2]-EH,C[1]); full=90+math.degrees(el)-3.*math.sin(max(0,t-5.2)*.6415)          # it faces our eye, and never stands quite still
    a=math.radians(full*k); u=np.array([0,math.cos(a),math.sin(a)]); n=np.array([0,-math.sin(a),math.cos(a)]); r=np.array([1.,0,0])
    y=math.radians((1-k)*0+9*math.sin((t-4.1)*.62)*ease((t-3.3)/1.5)*(1-ease((t-6.4)/1.6))); cy,sy=math.cos(y),math.sin(y); M=np.array([[cy,-sy,0],[sy,cy,0],[0,0,1]]); return M@r,M@u,M@n
def ring_angle(k,t): return 2*math.pi*(k+.5)/NL+math.radians(5.864*max(0.,t-T_ROW[1])*sm((t-T_ROW[1])/1.))*(1-0.)          # the ring goes the other way round, slowly
AIM=(0.,.45)          # the place in the round (in its own radius) that we end at
def cam(t):
    """eye, right, up, forward"""
    e=np.array([0.,0.,EH]); p=math.radians(7.4)+math.radians(13.7-7.4)*ease((t-.4)/2.9)
    x=7*math.sin((t-1)*.42)*ease(t/3)*(1-ease((t-6.1)/2.0)); e=e+np.array([x,-6.*ease((t-2.8)/2.2),0]); f=np.array([-x*.0055,math.cos(p),math.sin(p)]); f/=np.linalg.norm(f)
    u=(t-T_GO[0])/(T_GO[1]-T_GO[0])
    if u>0:
        k=ease(u); r_,u_,n_=basis(t); tg=C+R*(AIM[0]*r_+AIM[1]*u_); d0=np.linalg.norm(tg-e); d1=FOC*R*.93/1080; d=d0*(d1/d0)**k*(1-.05*sm((t-9.5)/1.6)); q=(d0-d)/(d0-d1)          # so that it grows evenly
        e2=tg+n_*d1; pos=e+(e2-e)*q; look0=e+f*d0; at=look0+(tg-look0)*ease(min(1,u*1.35)); f=nz(at-pos); up=nz(np.array([0,0,1.])*(1-k)+u_*k); e=pos
    else: up=np.array([0,0,1.])
    r=nz(np.cross(f,up)); return e,r,np.cross(r,f),f
def project(P,t,c=None):
    """world -> stage units (middle 0,0, y down), depth"""
    e,r,u,f=c or cam(t); D=np.asarray(P,float)-e; z=D@f; k=FOC/np.where(np.abs(z)<1e-3,1e-3,z); return np.stack([D@r*k,-(D@u)*k],-1),z
# ---- the leaves
def flight(k,t):
    "0..1: how far leaf k has come. Eight from the right, eight from the left; the far places are filled first, the ring closes in front"
    i=(3-k)%16 if (k<4 or k>11) else k-4; t0=T_ROW[0]+.076*i+(0. if (k<4 or k>11) else .12); return 1-(1-min(1.,max(0.,(t-t0)/1.02)))**1.75
def turned(k,t): return ease((t-5.85-.085*((4-k)%16))/.62)          # each leaf turns over once, one after the other round the ring: now it shows what it has taken
def leaf(k,t):
    """hinge (inner end), long axis (outward), width axis, opening"""
    r,u,n=basis(t); ra=R+GAP; q=flight(k,t); th=ring_angle(k,t); rad=r*math.cos(th)+u*math.sin(th); tan=-r*math.sin(th)+u*math.cos(th); p=C+rad*ra
    op=ease((t-T_TIP[0]-.2-.05*((k*7)%NL)/NL*4)/(T_TIP[1]-T_TIP[0]-.4)); b=math.radians(6+84*op); ax=n*math.cos(b)+rad*math.sin(b)
    wv=math.pi*turned(k,t)+.10*math.sin(1.1*t+k*1.7)*sm((t-3.)/1.)*(1-.6*sm((t-6.5)/1.))
    if t>T_GO[0]: wv+=math.radians(84)*ease((t-T_GO[0]-.10*((k*5)%4)/4)/1.0)          # they turn edge-on and let us in
    m0=nz(np.cross(ax,rad*math.cos(b)-n*math.sin(b))); nn=np.cross(m0,ax); w=m0*math.cos(wv)+nn*math.sin(wv); p=p+rad*.22*math.sin(1.6*t+k*2.4)*sm((t-3.2)/1.)*op
    if q<1:          # over our heads, near and large, then away and up to its place
        s=1. if (k<4 or k>11) else -1.; P=[np.array([s*25.,6.,5.]),np.array([s*22.,46.,11.]),p+rad*7.+np.array([0,-3.,-7.]),p]; v=1-q; p=P[0]*v**3+P[1]*3*v*v*q+P[2]*3*v*q*q+P[3]*q**3
        e=cam(t)[0]; f=nz((p-e)*np.array([1,1,0])); wf=nz(np.cross(f,ax)); wf=wf if wf@w>0 else -wf; k_=1-ease((q-.45)/.55); a_=.55*s; wf=wf*math.cos(a_)+f*math.sin(a_); w=w*(1-k_)+wf*k_; w=nz(w-ax*(w@ax))
    return p,ax,w,p+ax*HL*.235
def leaves(t):
    "hinge, long axis, width axis, layer of cards.npy"
    out=[]
    for k in range(NL):
        if flight(k,t)<=0: continue
        p,ax,w,o=leaf(k,t); out.append(dict(p=p,ax=ax,w=w,k=k,pic=3+(k*7+4)%16 if turned(k,t)>.5 else k%3,on=turned(k,t)>.5))
    return out
# ---- the threads
PER=54; NT=NL*PER; _r=np.random.default_rng(5); KK=np.repeat(np.arange(NL),PER); II=np.tile(np.arange(PER),NL); FAN=((II+.5)/PER-.5)*2*np.pi/NL; JB=_r.random((NT,4)); RND=_r.random(NT)
NEAR=62.          # as far as this the threads stand on the edge of the bare land; after that (from T_FAR on) they rise from the far hills
T_FAR=next(i/240. for i in range(3000) if rho(i/240.)>NEAR)
_d=(2*np.pi*(KK+.5)/NL+FAN+(JB[:,0]-.5)*.5+np.pi/2+np.pi)%(2*np.pi)-np.pi; _AN=np.sign(_d)*(math.radians(62)+abs(_d)*118/180)-np.pi/2          # no thread rises between us and the emptied ground: the curtain is open in front
def base(tau):
    """the spot of ground a thread rises from at time tau (NT x n): on the edge of what is already bare. Its place on the ground lies under its leaf"""
    tau=np.asarray(tau); rh=np.minimum(np.interp(tau,_kt,_kr),NEAR); a=_AN[:,None]
    q=rh+(JB[:,1:2]**1.5)*(4+.10*rh); return G0[0]+np.cos(a)*q*.82,np.clip(G0[1]+np.sin(a)*q*.78,30.,FAR-1.5)
FARX=np.cos(2*np.pi*(KK+.5)/NL+FAN)*66+(JB[:,0]-.5)*46; FARZ=JB[:,1]*9.
if __name__=='__main__':
    for t in (0,.5,1,1.5,2.15,3,4,5.5,7,8.5,9.5,10.5):
        e,r,u,f=cam(t); hz=project(np.array([e[0]*0,1e6,0]),t)[0]; print(t,'eye',e.round(1),'horizon',hz.round(0),'C',project(C,t)[0].round(0),'w',round(edge(t),2),'rho',round(rho(t),1))
