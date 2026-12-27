"""The one movement back of scene 19 (round 2), pure functions of the film time. Used by scene.py and, inside Blender, by book3d19.py (mode s19pull).
BACK to TN: straight down on the page (the big light picture). TN to TJ: new 3D frames, the same movement goes on and tilts, the painted snail walks round on the table and is always in the picture. From TJ on: the 3D frames of version 1 in the time NV; those from TJ to where version 1 has whole frames (262) are made again with the new set (no trail)."""
import math
import path as PT, clock19 as CK
E_=(-135.,1112.,1.42); BACK=6.25; TN=7.5; TJ=7+73/24; ZN=.50; N_=(-190.,690.)          # where the camera stands when the snail has left the page; when it goes back; first 3D frame; the join with the frames of version 1; scale and middle of the picture at TN (page units)
def _nv():
    """film frame (from 7.0 on) -> frame of version 1; used from TJ on. Slow where the snail does something, quick while leaves fly"""
    import numpy as np
    V=[149.]
    def to(v,n,w=None): w=np.ones(n) if w is None else np.interp(np.linspace(0,1,n),*zip(*w)); V.extend(V[-1]+(v-V[-1])*np.cumsum(w)/w.sum())
    to(161,12); to(180,17); to(184,16,[(0,2.2),(.25,.5),(.75,.5),(1,3.)]); to(214,16); to(221,12,[(0,1.4),(1,1.)]); to(239,11); to(264,24); to(300,29); to(312,8); to(318,7); V.extend([318.]*6); to(321,3); to(330,7); to(336,7); V.extend([336.]*5); to(339,4); V.extend([339.]*5); to(351,13); V+= [351.]*60; return V
NV=_nv()
def v1(t):
    """film time -> time of version 1"""
    k=int(round((t-7.)*24)); v=NV[max(0,min(len(NV)-1,k))]
    if v>=312: v=math.floor(v+1e-6); v-=v<337 and v%2          # the camera hardly moves any more: whole pictures, on twos until the snail blows, as in version 1
    return v/24
def old(t): c=min(CK.clock(v1(t)),PT.TEND); return PT.s19(c)
def _state(P): return [P['el'],P['az'],math.log(P['dist']),*P['target']]
_J=_state(old(TJ)); _J1=_state(old(TJ+3/24)); VJ=[(b-a)*8 for a,b in zip(_J,_J1)]          # where the join is and how fast the camera of version 1 moves there
LE=math.log(PT.zd(E_[2])); LN=math.log(PT.zd(ZN)); LJ=_J[2]
def _prof():
    """distance (log) from BACK to TJ: it starts softly, is quickest at once after that, then runs out into the speed at the join"""
    n=2000; T=TJ-BACK; v=[]
    for i in range(n):
        u=(i+.5)/n; v.append(PT.sm(u/.25)*((1-u)**PW))
    a=sum(v)*T/n; k=(LJ-LE-VJ[2]*T*.5)/a; o=[LE]
    for i in range(n): u=(i+.5)/n; o.append(o[-1]+(k*v[i]+VJ[2]*u)*T/n)
    return o
PW=2.6; _P=_prof()
def ld(t): x=PT.pr(t,BACK,TJ)*(len(_P)-1); i=min(int(x),len(_P)-2); return _P[i]+(_P[i+1]-_P[i])*(x-i)
def flat(t):
    """BACK to TN: middle and scale of the picture"""
    z=50/36*1920/(2320.*math.exp(ld(t))); zn=50/36*1920/(2320.*math.exp(ld(TN))); k=(1/z-1/E_[2])/(1/zn-1/E_[2]); return E_[0]+(N_[0]-E_[0])*k,E_[1]+(N_[1]-E_[1])*k,z
def herm(u,a,b,va,vb): return a*(2*u**3-3*u*u+1)+va*(u**3-2*u*u+u)+b*(3*u*u-2*u**3)+vb*(u**3-u*u)
LEAF=((7.80,1.15),(9.05,.64),(9.20,.64),(9.35,.64))          # the painted page turns slowly, one sees it go; the picture on the next is seen; then three, one after the other
def leaves(t): return [1.,1.,1.]+[PT.leaf_t(t,a,d) for a,d in LEAF]
def cam(t):
    """the whole state of the set at film time t (from TN on)"""
    if t>=TJ-1e-6: v=v1(t); c=min(CK.clock(v),PT.TEND); P=PT.s19(c); P['film']=v; P['now']=c; return P
    o=CK.clock(v1(TJ))-(TJ-t); P=PT.s19(o); T=TJ-TN; u=PT.pr(t,TN,TJ); a,b=flat(TN-1/48),flat(TN); q0=(*PT.pg(b[0],b[1]),PT.H); q1=(*PT.pg(a[0],a[1]),PT.H); vq=[(x-y)*48 for x,y in zip(q0,q1)]
    P['el']=herm(u,math.pi/2,_J[0],0.,VJ[0]*T); P['az']=herm(u,0.,_J[1],0.,VJ[1]*T); P['dist']=math.exp(ld(t)); P['target']=tuple(herm(u,q0[i],_J[3+i],vq[i]*T*.8,VJ[3+i]*T) for i in range(3)); w=PT.sm(u); P['target']=(P['target'][0],P['target'][1]-LOW*PT.sm(u/.75)*PT.sm((1-u)/.34),P['target'][2])
    P.update(fstop=PT.mix(22,old(TJ)['fstop'],w),focus=P['dist']*.94,leaves=leaves(t),theta=PT.TMAX,close=0.,film=v1(TJ),now=o,snail=0); return P
LOW=.17          # the picture hangs a little lower on the way, so that the snail is always in it
# ------------------------------------------------ the way of the snail on the table, in book units, and when it is where
WAYB=[(.7205,-.6269),(.600,-.640),(.42,-.658),(.22,-.690),(.05,-.760),(-.08,-.880),(-.155,-1.02),(-.165,-1.13),(-.08,-1.215),(.058,-1.229)]
def _spl(Q,n=40):
    import numpy as np
    P=np.array(Q,float); q=[P[0]*2-P[1],*P,P[-1]*2-P[-2]]; o=[]
    for i in range(len(P)-1):
        a,b,c,d=q[i:i+4]; u=np.linspace(0,1,n,endpoint=i==len(P)-2)[:,None]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    o=np.vstack(o); return np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))],o
WL,WP=_spl(WAYB); WTURN=float(WL[7*40-10]); W0,W1=6.5,10.0          # lengths; where it turns round; when it walks
def walk(t):
    """length walked on the table (book units) at a pose time"""
    import numpy as np
    u=PT.pr(t,W0,W1); a=.06; v=lambda x:(x*x/(2*a) if x<a else x-a/2 if x<1-a else 1-a-(1-x)**2/(2*a))/(1-a); return float(WL[-1])*v(u)
WPOSE=next(k/8 for k in range(int(W0*8),int(W1*8)+1) if walk(k/8)>=WTURN)          # the pose in which it is turned
def at(w):
    import numpy as np
    return tuple(float(np.interp(w,WL,WP[:,i])) for i in(0,1))
def frames():
    """film frames that need a 3D picture: all up to the one where version 1 has whole frames, then the rest; a held picture once"""
    a=list(range(round(TN*24),16*24)); o=[]; seen=set()
    for k in a:
        v=None if k<round(TJ*24) else round(v1(k/24)*24,3)
        if v is not None and v in seen: continue
        seen.add(v); o.append(k)
    return o
def frame(t):
    """film time -> the number of the 3D picture that is seen"""
    k=int(round(t*24)); v=v1(t)
    while k>round(TJ*24) and abs(v1((k-1)/24)-v)<1e-6: k-=1
    return k

# ------------------------------------------------ the two clocks: film frame -> frame of the old clock (broken numbers where new pictures were made for it, or where a picture is held)
SEG0=174; SEGN=70          # first film frame and number of the new 3D pictures (out/frames3d/s19_q, one for each film frame) of the movement back with its leaves; the old clock runs a little slower there
def _ot():
    """left out: a quarter of a second while the snail waits before the light; four pictures while the board stands upright; the slow push after the thud goes quicker (30 pictures in 21). Won: the leaves (61 in 70)"""
    n=SEGN; b=[PT.sm((i+.5)/n/.2)*PT.sm((1-(i+.5)/n)/.2) for i in range(n)]; a=(n-61)/sum(b); w=[180.]
    for x in b: w.append(w[-1]+1-a*x)
    o=list(range(48))+list(range(54,180))+w[:-1]+[x for x in range(241,276) if x not in(259,261,263,265)]
    for i in range(1,22): v=i/21; o.append(int(round(276+30*(.45*v+.55*(v*v*(3-2*v))))))
    return o+list(range(307,319))+[318+10*(i+1)/11 for i in range(11)]+list(range(329,529))
OTF=_ot()
def seg(k): return SEG0<=k<SEG0+SEGN
