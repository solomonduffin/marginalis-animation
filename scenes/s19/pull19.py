"""The one movement back of scene 19 (round 2), pure functions of the film time. Used by scene.py and, inside Blender, by book3d19.py (mode s19pull).
BACK to TN: straight down on the page (the big light picture). TN to TJ: new 3D frames, the same movement goes on and tilts, the painted snail walks round on the table and is always in the picture. From TJ on: the 3D frames of version 1 in the time NV; those from TJ to where version 1 has whole frames (262) are made again with the new set (no trail)."""
import math
import path as PT, clock19 as CK
E_=(-60.,1130.,1.42); BACK=6.; TN=7.5; TJ=7+73/24          # where the camera stands when the snail has left the page; when it goes back; first 3D frame; the join with the way of the book of version 1
SL0,SL1=7.25,9.; W_0=(-70.,250.,.405); W_1=(-90.,325.,.368)          # version 4: between SL0 and SL1 the camera is almost, never quite, at rest: the whole living page is in the picture, with the table and the snail below it; middle and scale at both ends
def _nv():
    """film frame (from 7.0 of the old clock on) -> frame of version 1; used from TJ on. Slow where the snail does something, quick while the book shuts"""
    import numpy as np
    V=[149.]
    def to(v,n,w=None): w=np.ones(n) if w is None else np.interp(np.linspace(0,1,n),*zip(*w)); V.extend(V[-1]+(v-V[-1])*np.cumsum(w)/w.sum())
    to(221,73); to(239,9,[(0,.85),(1,1.15)]); to(264,20); to(300,15,[(0,1.3),(.7,1.1),(1,.6)]); to(312,7,[(0,1.),(1,.5)]); to(318,6); V.extend([318.]*4); to(321,3); to(330,7); to(336,7); V.extend([336.]); to(339,4); V.extend([339.]); to(351,13); V+= [351.]*60; return V
NV=_nv()
def v1(t):
    """film time -> time of version 1"""
    k=int(round((t-7.)*24)); v=NV[max(0,min(len(NV)-1,k))]
    if v>=312: v=math.floor(v+1e-6); v-=v<337 and v%2          # the camera hardly moves any more: whole pictures, on twos until the snail blows, as in version 1
    return v/24
def old(t): c=min(CK.clock(v1(t)),PT.TEND); return PT.s19(c)
def _state(P): return [P['el'],P['az'],math.log(P['dist']),*P['target']]
_J=_state(old(TJ)); _J1=_state(old(TJ+3/24)); VJ=[(b-a)*8 for a,b in zip(_J,_J1)]          # where the join is and how fast the camera of version 1 moves there
LE,L0,L1=[math.log(PT.zd(v[2])) for v in(E_,W_0,W_1)]; LJ=_J[2]; SLOW=(L1-L0)/(SL1-SL0)
def herm(u,a,b,va,vb): return a*(2*u**3-3*u*u+1)+va*(u**3-2*u*u+u)+b*(3*u*u-2*u**3)+vb*(u**3-u*u)
def ld(t):
    """distance (log): away from the snail in one breath, softly begun and ended; on, very slowly; and into the speed at the join"""
    if t<=SL0: u=PT.pr(t,BACK,SL0); w=.45*u*u*(3-2*u)+.55*PT.smr(u); T=SL0-BACK; return LE+(L0-LE-SLOW*T*.5)*w+SLOW*T*.5*u*u
    if t<=SL1: return L0+SLOW*(t-SL0)
    T=TJ-SL1; return herm(PT.pr(t,SL1,TJ),L1,LJ,SLOW*T,VJ[2]*T)
def flat(t):
    """BACK to SL1: middle and scale of the picture, looking straight down"""
    z=50/36*1920/(2320.*math.exp(ld(t)))
    if t<=SL0: k=(1/z-1/E_[2])/(1/W_0[2]-1/E_[2]); return PT.mix(E_[0],W_0[0],k),PT.mix(E_[1],W_0[1],k),z
    k=(1/z-1/W_0[2])/(1/W_1[2]-1/W_0[2]); return PT.mix(W_0[0],W_1[0],k),PT.mix(W_0[1],W_1[1],k),z
LEAF=((8.875,.75),(9.31,.69),(9.335,.69),(9.36,.68))          # one leaf turns, and with it goes the living picture; three together after it
def leaves(t): return [1.,1.,1.]+[PT.leaf_t(t,a,d) for a,d in LEAF]
def cam(t):
    """the whole state of the set at film time t (from TN on)"""
    if t>=TJ-1e-6: v=v1(t); c=min(CK.clock(v),PT.TEND); P=PT.s19(c); P['film']=v; P['now']=c; return P
    o=CK.clock(v1(TJ))-(TJ-t); P=PT.s19(o); g=lambda q:(*PT.pg(q[0],q[1]),PT.H); T=TJ-SL1; TS=SL1-TN; u=PT.pr(t,SL1,TJ); m=[.0,.0,None]
    if t<=SL1: k=PT.pr(t,TN,SL1); P['el']=math.pi/2-TILT*k*k; P['az']=0.; P['target']=g(flat(t))          # the eye begins to come down while the page still lies whole in the picture
    else: P['el']=herm(u,math.pi/2-TILT,_J[0],-2*TILT/TS*T,VJ[0]*T); P['az']=herm(u,0.,_J[1],0.,VJ[1]*T); a,b=g(flat(SL1-1/24)),g(flat(SL1)); P['target']=tuple(herm(u,b[i],_J[3+i],(b[i]-a[i])*24*T,VJ[3+i]*T) for i in range(3)); P['target']=(P['target'][0],P['target'][1]-LOW*math.sin(math.pi*u)**2,P['target'][2])
    P['dist']=math.exp(ld(t)); w=PT.sm(PT.pr(t,TN,TJ)); P.update(fstop=PT.mix(22,old(TJ)['fstop'],w),focus=P['dist']*.94,leaves=leaves(t),theta=PT.TMAX,close=0.,film=v1(TJ),now=o,snail=0); return P
TILT=math.radians(12.); LOW=.06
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
