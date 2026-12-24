"""s15: where everything is at time t. numpy only, shared by Blender (world.py) and the quick look (soft.py)."""
import numpy as np, math, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(HERE)); AP=lambda p:os.path.join(R,p)
ss=lambda x,a=0.,b=1.: (lambda q:q*q*q*(q*(6*q-15)+10))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def keys(t,ks,ease=True):
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if t<=b or (b,v)==ks[-1]:
            q=min(max((t-a)/(b-a),0),1); q=q*q*(3-2*q) if ease else q; return np.asarray(u,float)*(1-q)+np.asarray(v,float)*q
def spline(t,ks):
    """monotone cubic through keys (no overshoot), all channels"""
    T=np.array([k[0] for k in ks],float); V=np.array([np.atleast_1d(k[1]) for k in ks],float); h=np.diff(T); d=np.diff(V,axis=0)/h[:,None]; m=np.zeros_like(V)
    for a in range(1,len(T)-1):
        s=(d[a-1]*d[a]>0); w1,w2=2*h[a]+h[a-1],h[a]+2*h[a-1]; m[a]=np.where(s,(w1+w2)/(w1/np.where(s,d[a-1],1)+w2/np.where(s,d[a],1)),0)
    t=min(max(t,T[0]),T[-1]); a=min(max(np.searchsorted(T,t)-1,0),len(h)-1); x=(t-T[a])/h[a]; r=(1+2*x)*(1-x)**2*V[a]+x*(1-x)**2*h[a]*m[a]+x*x*(3-2*x)*V[a+1]+x*x*(x-1)*h[a]*m[a+1]; return r if len(r)>1 else float(r[0])
unit=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
D=np.load(os.environ.get('FOLD',AP('scenes/s15/fold12.npz'))); FV=D['V'].astype(float); FT=D['t']; NI,NJ=FV.shape[1:3]; FPS=round(1/(FT[1]-FT[0])); TR=D['tris']; UV=D['uv']; X0,Y0=FV[0,...,0],FV[0,...,1]
def fold(t):
    a=min(max(t,0),FT[-1]-1e-6)*FPS; i=int(a); x=a-i; g=lambda k:FV[min(max(k,0),len(FV)-1)]
    if t<=7.: return FV[0]
    p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2); return .5*((2*p1)+(p2-p0)*x+(2*p0-5*p1+4*p2-p3)*x*x+(3*p1-p0-3*p2+p3)*x**3)
VEND=FV[-1].reshape(-1,3); BC=.5*(VEND.max(0)+VEND.min(0)); SOLR=float(np.linalg.norm(VEND-BC,axis=1).max())
def T4(p): M=np.eye(4); M[:3,3]=p; return M
def rot(ax,a):
    c,s=math.cos(a),math.sin(a); M=np.eye(4); i,j=[(1,2),(2,0),(0,1)]['XYZ'.index(ax)]; M[i,i]=M[j,j]=c; M[i,j]=-s; M[j,i]=s; return M
def body(t):
    """the whole land leaves the ground and turns, very slowly; the turn goes on into the next scene"""
    u=float(ss(t,14.9,19.3)); return T4((0,0,12.8*u))@T4(BC)@rot('Y',math.radians(24)*float(ss(t,15.6,19.8)))@rot('Z',math.radians(-58)*float(ss(t,14.8,22.)))@T4(-BC)
ap=lambda M,p:np.asarray(p)@M[:3,:3].T+M[:3,3]
# camera
CAM0=np.array([-7.5,-31.,7.6]); az,elv=math.radians(-7.),math.radians(10.8); MD=1200.; MOON=CAM0+MD*np.array([math.sin(az)*math.cos(elv),math.cos(az)*math.cos(elv),math.sin(elv)]); MR=70.; LENS=29.
BEND=ap(body(20.),BC); L0=300/1920*36*MD/MR; DEND=LENS/36*1920*SOLR/200*0.9989
def cam(t):
    p=spline(t,[(0,CAM0),(5,CAM0),(8.6,CAM0+[-.6,-.8,.6]),(11.3,(-10.4,-26.0,5.4)),(14.0,(-16.5,-35.0,4.4)),(15.2,(-17.,-35.6,4.4))])
    e=float(ss(t,15.0,19.2)); dirv=unit(np.array([-.37,-.86,-.352])); pe=BEND+dirv*DEND; p=p*(1-e)+pe*e; p[2]=max(p[2],1.2)      # the last distance is set by the size of the solid
    tg=spline(t,[(0,(1.5,5.,8.6)),(5.0,(1.5,5.,8.6)),(7.6,(1.5,3.,4.2)),(9.,(1.5,3.,4.4)),(11.3,(-.6,2.,6.2)),(14.0,(-5.2,1.,8.6)),(15.2,(-5.2,1.,8.8))]); tg=tg*(1-e)+BEND*e
    a=float(ss(t,.25,3.4)); d=unit(unit(MOON-p)*(1-a)+unit(tg-p)*a); tg=p+d*40
    lens=math.exp(keys(t,[(.0,math.log(L0)),(.15,math.log(L0)),(3.5,math.log(LENS)),(5,math.log(LENS)),(20,math.log(LENS))])); return p,tg,lens
def viewc(c):
    p,tg,ln=c; p=np.asarray(p,float); f=unit(np.asarray(tg,float)-p); r=unit(np.cross(f,[0,0,1.])); return p,r,np.cross(r,f),f,ln/36*1920
def view(t): return viewc(cam(t))
def px(P,t): return pxc(P,cam(t))
def pxc(P,c): p,r,u,f,F=viewc(c); q=np.asarray(P)-p; d=q@f; return np.stack([F*(q@r)/d,-F*(q@u)/d,d],-1)
# the line of light: from the horizon to the lens
LN=(5.0,7.35)
def line_y(t):
    if t<LN[0]: return 1e5
    q=((t-LN[0])/(LN[1]-LN[0]))**1.25; return -45.6+9.5*1560/(6+q*619.5)      # seen from camera A; it stops at the near edge of the sheet, at his feet
_g=np.linspace(LN[0],LN[1],600); _ly=np.array([line_y(x) for x in _g])
passed=lambda y:float(_g[np.argmax(_ly<=y)]) if (_ly<=y).any() else LN[1]
# pop-ups and people
def bil(V,i,j):
    i=min(max(i,0),NI-1.0001); j=min(max(j,0),NJ-1.0001); a,b=int(i),int(j); x,y=i-a,j-b; return (V[a,b]*(1-x)+V[a+1,b]*x)*(1-y)+(V[a,b+1]*(1-x)+V[a+1,b+1]*x)*y
def frames_(V):
    """middle surface of the pleats: right, along, up"""
    P=np.pad(V,((1,1),(1,1),(0,0)),mode='reflect',reflect_type='odd'); P=(P[:-2]+2*P[1:-1]+P[2:])/4; P=(P[:,:-2]+2*P[:,1:-1]+P[:,2:])/4; P=np.pad(P,((2,2),(2,2),(0,0)),mode='reflect',reflect_type='odd'); Q=sum(P[a:a+NI,b:b+NJ] for a in range(5) for b in range(5))/25; rx=np.gradient(Q,axis=1); al=np.gradient(Q,axis=0); return unit(rx),unit(al),unit(np.cross(rx,al))
def mat4(x,y,z,p): M=np.eye(4); M[:3,0]=x; M[:3,1]=y; M[:3,2]=z; M[:3,3]=p; return M
_sz={}
def asp(p):
    if p not in _sz:
        with open(AP(p),'rb') as f: b=f.read(32)
        _sz[p]=int.from_bytes(b[16:20],'big')/int.from_bytes(b[20:24],'big')
    return _sz[p]
POP=[]; WK=[]; AWAY=('vil_astronomer','vil_orange')
def pop(name,i,j,h,crop=(0,0,1,1),dy=0.,flip=False): p=f'assets/cut/s15/p_{name}.png'; POP.append(dict(tex=p,i=i,j=j,dy=dy,h=h,w=h*asp(p)*(crop[2]-crop[0]),crop=(crop[2],crop[1],crop[0],crop[3]) if flip else crop,s=len(POP),t0=passed(float(np.interp(i,np.arange(NI),Y0[:,0])))))
def walker(name,path,h=1.55,side=1,ph=0,out=14.0): p='assets/cut/s15/w_'+name+'_%d.png'; WK.append(dict(name=name,tex=p,path=path,h=h,w=h*asp(p%0),side=side,ph=ph,out=out))
exec(open(AP('scenes/s15/people.py'),encoding='utf-8').read())
def _steep():
    """when the land under a tree gets steep, the tree closes like a page of a pop-up book; the castle stays longest"""
    G_=np.arange(8.,16.01,.25); U=[frames_(fold(x))[2][...,2] for x in G_]
    for q in POP:
        z=[float(bil(u[...,None],q['i'],q['j'])[0]) for u in U]; h=[x for x,k in zip(G_,z) if k<.62]; q['t1']=15.5 if 'castle' in q['tex'] else min(max(h[0] if h else 14.6,10.4),14.6)+.05*(q['s']%7)
_steep()
def place(t,tp=None,V=None,eye=None):
    """[(item, 4x4 matrix or None, pose number)] in world space. tp: the clock of the walkers, V: the paper, eye: the camera, if they differ from the paper clock t"""
    tp=t if tp is None else tp; V=fold(t) if V is None else V; Mw=body(t); Rr,Aa,Uu=frames_(V); cp=ap(np.linalg.inv(Mw),cam(t)[0] if eye is None else eye); out=[]
    for q in POP:
        if t<q['t0']: out.append((q,None,0)); continue
        g_=stands(kN(tp),float(np.interp(q['j'],np.arange(NJ),X0[0])),float(np.interp(q['i'],np.arange(NI),Y0[:,0])))      # version 4: it stands up when the land has run past it
        if g_ is None: out.append((q,None,0)); continue
        u=min(max((t-q['t0']-.04*(q['s']%4))/.75,0),1); op=1+2.4*(u-1)**3+1.4*(u-1)**2 if u<1 else 1.
        op=g_ if g_!=1. else op
        c=float(ss(t,q['t1'],q['t1']+1.1)); a=math.radians(90)*(1-op)+math.radians(86)*c
        x,up=unit(bil(Rr,q['i'],q['j'])),bil(Uu,q['i'],q['j']); up=unit(up-x*(up@x)); al=np.cross(up,x); z=up*math.cos(a)+al*math.sin(a); y=np.cross(z,x); k=max(1-c,0.)**.6; p=bil(V,q['i'],q['j'])+al*q['dy']-up*.05
        if 'castle' in q['tex']:      # four strips on four ridges: they stay one castle (no gap wider than a hair) and keep a little of their face to us when the mountain turns
            P4=np.array([bil(V,q['i'],j_) for j_ in (9,11,13,15)]); d4=np.diff(P4,axis=0); w4=np.array([c_['w'] for c_ in POP if 'castle' in c_['tex']]); d4*=np.minimum(1,(w4[1:]+w4[:-1])*.5*.985/np.maximum(np.linalg.norm(d4,axis=1),1e-6))[:,None]; Q4=np.vstack([[0,0,0],np.cumsum(d4,0)]); p=(Q4-Q4.mean(0)+P4.mean(0))[(q['j']-9)//2]-up*.12+al*q['dy']
            v=cp-p; v=v-up*(v@up); w_=float(np.arctan2(v@x,-(v@al))); w_=max(-1.,min(1.,w_))*.72*float(ss(t,10.6,13.2)); cw,sw=math.cos(w_),math.sin(w_); q_=lambda e:e*cw+np.cross(up,e)*sw+up*(up@e)*(1-cw); x,y,z=q_(x),q_(y),q_(z)
        out.append((q,Mw@mat4(x*k,y*k,z*k,p) if k>.03 else None,0))
    ts=math.floor(tp*8+1e-6)/8
    if tp>=100:      # version 2, the two shots of the crack: people who stand and then step back, all together
        k_=int(round((tp-100)*24)); w_=min(k_,NP)/NP
        for q in WK:
            z=NMEN.get(q['name']) if q['side']>0 and q['path'][0][0]<11 else None
            if True: out.append((q,None,0)); continue      # round 1: the people of the two crack shots are puppets now (scene.py)
            (x_,y_),bk,sg,K0=z
            if k_>=K2 and sg<0: out.append((q,None,0)); continue      # nobody stands behind his head in the close shot
            x_=x_+bk*w_*-sg; i=float(np.interp(y_,Y0[:,0],np.arange(NI))); j=float(np.interp(x_,X0[0],np.arange(NJ))); p=bil(V,i,j); up=unit(bil(Uu,i,j)); up=unit(up*.35+np.array([0,0,1.])*.65); v=cp-p; v=unit(v-up*(v@up)); yy=-v; xx=np.cross(yy,up); K=K0 if k_ in (0,) or k_>=NP else (K0-k_)%8
            out.append((q,Mw@mat4(xx*sg,yy,up,p+up*.015),K))
        return out
    for q in WK:
        if q['name'] in AWAY and q['side']>0 or q['side']<0: out.append((q,None,0)); continue      # round 1: the astronomer and the lady in orange (she is in the way) are not in the land; nobody hangs under it
        pa=q['path'] if t>8.5 or q['name'] not in NMEN else [(7.,float(np.interp(NMEN[q['name']][0][1],Y0[:,0],np.arange(NI))),float(np.interp(NMEN[q['name']][0][0],X0[0],np.arange(NJ))))]*2; early=pa[0][0]<=LN[1]; t0=passed(float(np.interp(pa[0][1],np.arange(NI),Y0[:,0]))) if early else pa[0][0]; go=max(pa[0][0],t0+.55)+.09*q['ph'] if early else pa[0][0]      # they stand up when the light has passed, wait a moment, and set off one after the other
        if t<t0 or t>=q['out']: out.append((q,None,0)); continue
        K=[(go,*pa[0][1:])]+list(pa[1:]); f=lambda c,T:float(np.interp(T,[k[0] for k in K],[k[c] for k in K])); tw=max(ts,math.ceil(go*8)/8); i,j=f(1,ts),f(2,ts); u=min((t-t0)/.6,1.); op=1+2.4*(u-1)**3+1.4*(u-1)**2 if u<1 else 1.
        p=bil(V,i,j); d=bil(V,f(1,tw+.25),f(2,tw+.25))-bil(V,f(1,tw),f(2,tw)); up=unit(bil(Uu,i,j))*q['side']; v=cp-p; v=unit(v-up*(v@up)); yy=-v; xx=np.cross(yy,up); mv=(d@xx)>=0; c=float(ss(t,q['out']-1.1,q['out'])); k=max(1-c,.02)
        a_=math.radians(88)*(1-op); u2=up*math.cos(a_)+yy*math.sin(a_); y2=np.cross(u2,xx)
        out.append((q,Mw@mat4(xx*k*(1 if mv else -1),y2*k,u2*k,p+up*(.015+(.05 if q['side']<0 else 0))),int(round(tw*8)+q['ph'])%8))
    return out
# the fleet
def sky_at(az_,el,d,k,dl): A,E=math.radians(az_),math.radians(el); return (CAM0[0]+d*math.sin(A),CAM0[1]+d*math.cos(A),CAM0[2]+d*math.tan(E),k,math.radians(-az_-1.5+dl))   # dl 0: an edge towards us, sunlit face left, dark face right
FLEET=[sky_at(18.,10.6,170,13.5,-15.),sky_at(9.6,9.2,330,13,8.),sky_at(29.5,8.4,300,15,-9.),sky_at(14.2,6.2,600,14,16.),sky_at(-2.2,2.5,900,14,-10.),sky_at(24.2,5.6,680,15,5.),sky_at(3.4,3.0,1000,14,18.),sky_at(37.,4.8,620,15,-6.),sky_at(41.,9.2,330,14,12.),sky_at(49.,6.4,480,15,-12.),
 ]    # (2nd direction: no more shadows of ships nobody sees)
SHIPV=np.array([(0,0,-2.9*.62),(.95,.5,2.9*.38),(-.95,.5,2.9*.38),(0,-1.05,2.9*.38)]); SHIPF=[(0,1,3),(0,3,2),(0,2,1),(1,2,3)]
def ship(k,t): x,y,z,s,r=FLEET[k]; return (x,y,z+.35*math.sin(t*.35+k*1.7)),s,(math.radians(4),0,r+(math.radians(16)*float(ss(t,1.5,6.5)) if k==0 else 0.))

# ------------------------------------------------------------------ the film clock (second direction, 18 s). Three shots:
#   A 0 to TB: the camera comes down to the Fool, the valley unrolls to his feet.  B TB to TC: closer, the Compass.  C TC to 18: the folding, as it was, on the paper clock 8.6 to 20
TB,TC,DUR=5.0,7.75,18.0; TOUCH=6.75; FOLD=6.92                  # TOUCH: the point of the Compass meets the paper
FOOL=np.array([-.5,-22.6,0.]); FH=3.75               # where he stands in A and B; his height in the world
_c0,_c1=8.6,17.5; _t1=TC+(_c1-_c0); _S=DUR-_t1; _E=20.-_c1     # rate 1, then a swell, then rate 1 again at the last picture
def told(t):
    """the clock of the first version for a time of the film"""
    if t>=100: return 9.2
    if t<TB: return 5.+(t-2.1)*(2.35/1.6) if t<3.7 else 7.35+(t-3.7)
    if t<TC: return 9.2
    if t<=_t1: return _c0+(t-TC)
    x=(t-_t1)/_S; b=x-math.sin(2*math.pi*x)/(2*math.pi); return _c1+(t-_t1)+(_E-_S)*b
def tpeople(t): return t if t>=100 else told(t) if t<TB else 8.65+(t-TB) if t<TC else told(t)
def shot(t): return 'N' if t>=100 else 'A' if t<TB else 'B' if t<TC else 'C'
PA=np.array([-8.6,-46.,9.6]); VY0=14.                # px a second at which the moon is still rising at the cut from scene 14
_az=lambda a,e:np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)])
def camA(t):
    p=PA+np.array([.5,1.8,-.35])*float(ss(t,1.2,6.5)); m=unit(MOON-p); a0,e0=math.atan2(m[0],m[1]),math.asin(m[2]); a1,e1=math.radians(9.5),math.radians(-5.4); T=2.45
    k=float(ss(t,.0,T)); L=math.exp(math.log(300/1920*36/(MR/np.linalg.norm(MOON-PA)))*(1-float(ss(t,.0,T)))+math.log(LENS)*float(ss(t,.0,T))); F0=300/(MR/np.linalg.norm(MOON-PA)); x=min(t/T,1.); lin_=VY0*T/F0/(e0-e1)*x*(1-x)**2
    e=e0+(e1-e0)*(k+lin_); a=a0+(a1-a0)*float(ss(t,.25,T)); return p,p+_az(a,e)*40,L
def camB(t):
    u=float(ss(t,TB-.6,TC+.8)); p=np.array([-8.6,-30.6,3.3])+np.array([.75,.6,-.12])*u; return p,p+_az(math.radians(33.),math.radians(-4.2))*40,LENS*1.02
def camF(t): return camN(t) if t>=100 else camA(t) if t<TB else camB(t) if t<TC else cam(told(t))
TJ=13; TP=FV[0][0,TJ].copy()                         # the point he touches: the near edge, on a ridge of the later folding
def ridge(t):
    """height of the ridge on column j at row i: the first one shoots away from the point of the Compass, its neighbours follow it, two by two"""
    H=np.zeros((NI,NJ)); i=np.arange(NI)
    for n in range(0,8):
        q=t-FOLD-(.0 if n==0 else .20+.09*n)
        if q<=0: continue
        fr=q*(34. if n==0 else 30.); up=np.clip((fr+1.-i)/3.,0,1); up=up*up*(3-2*up); amp=(1.02 if n==0 else .86-.03*n)*min(1.,(q/.16))*(1+.22*math.exp(-q*6)*math.sin(q*24))
        for j in {TJ-2*n,TJ+2*n}:
            if 0<=j<NJ: H[:,j]=amp*up
    return H
def pleat(t):
    """a rigid gathering: every strip keeps its width, so the sheet draws in towards the touched point"""
    V=FV[0].copy(); H=ridge(t); dX=np.diff(X0,axis=1); dz=np.diff(H,axis=1); dx=np.sqrt(np.maximum(dX**2-dz**2,1e-6)); X=np.concatenate([np.zeros((NI,1)),np.cumsum(dx,1)],1); X+=(X0[:,TJ]-X[:,TJ])[:,None]; V[...,0]=X; V[...,2]+=H; return V
def paper(t):
    if t>=100: return paperN(int(round((t-100)*24)))
    if t<TOUCH: return FV[0]
    if t<TC: return pleat(t)
    w=1-float(ss(told(t),8.75,10.4)); return fold(told(t))+((pleat(t)-FV[0])*w if w>0 else 0.)

# ------------------------------------------------------------------ VERSION 2 (24 December, 12:50): two new shots of the crack, frames 2400 and up (T = 100 + k/24)
#   k 0 to 5: N1, the closer view: the people stand (0) and step back (1 to 5).  k 6: N2, he kneels at the crack: flat.  7 to 10 the first ridge.  11, 12 pressed down where his hands are.  13 to 22 the neighbours spring up
NP=5; K2=6; TJN=17; XN=float(X0[:,TJN].mean()); MAN=(.62,18.5)      # the ridge the crack runs along; where he kneels (row, ridge)
#            where he stands (x,y), how far he steps back, which way he looks (1 right, -1 left), which picture of his walk
NMEN={'vil_green':((2.55,-14.6),1.25,1,0),'vil_yellow':((2.75,-9.6),1.3,1,0),'vil_orange':((4.9,-13.6),1.45,-1,0),'vil_redhood':((5.6,-8.4),1.3,-1,0),'vil_pilgrim':((-7.2,-12.5),0.,1,0)}
def camN(t):
    k=int(round((t-100)*24))
    if k<K2: p=np.array([-.9,-29.4,3.4]); return p,p+_az(math.radians(17.5),math.radians(-5.2))*40,LENS*1.02
    p=np.array([2.55,-26.4,2.15]); return p,p+_az(math.radians(10.),math.radians(-6.6))*40,LENS*1.02
def ridgeN(k):
    """heights on the ridges in state k of the second shot"""
    H=np.zeros((NI,NJ)); i=np.arange(NI)
    if k<=K2: return H
    q=k-K2; fr={1:2.2,2:6.,3:13.}.get(q,30.); up=np.clip((fr+1.-i)/3.,0,1); up=up*up*(3-2*up); a0={1:.55,2:1.02,3:1.16}.get(q,1.02); h=a0*up
    if q in (5,6): h=h*(1-(.55 if q==5 else .93)*np.clip(1-(i-1.2)/4.5,0,1)**.8)      # his hands
    if q>=7: b={7:.62,8:1.2}.get(q,1.04); h=h*np.where(i<6,b,1.)
    H[:,TJN]=h
    for n in range(1,9):
        u=q-7-.62*(n-1)      # one pair after the other
        if u<0: continue
        fr=5.+u*9.; up=np.clip((fr+1.-i)/3.,0,1); up=up*up*(3-2*up); am=(.94-.03*n)*{0:.6}.get(int(u),1.14 if u<2 else 1.)
        for j in {TJN-2*n,TJN+2*n}:
            if 0<=j<NJ: H[:,j]=am*up
    return H
def paperN(k):
    H=ridgeN(k)
    if not H.any(): return FV[0]
    V=FV[0].copy(); dX=np.diff(X0,axis=1); dz=np.diff(H,axis=1); dx=np.sqrt(np.maximum(dX**2-dz**2,1e-6)); X=np.concatenate([np.zeros((NI,1)),np.cumsum(dx,1)],1); X+=(X0[:,TJN]-X[:,TJN])[:,None]; V[...,0]=X; V[...,2]+=H; return V

# ------------------------------------------------------------------ VERSION 4 (24 December, 15:30, the brief after the first viewing): he makes the valley with one arc, he folds it once over the hole
#   k 30: the empty plain in the view of N2.  31 to 40: the land has run out from his arc as far as RING; what stands on it stands up, near things first.
#   41 to 46: one fold, on the ridge TJN, goes up (3) and over to the left (3) and lies.  47 to 49: beside it other folds spring up by themselves; then 16 to 22 as before
ARC=np.array([4.42,-20.42,0.]); RAD=1.32; KE,KR0,KR1,KF0,KF1,KS1=30,31,40,41,46,49
RING=[1.36,2.1,3.2,4.8,7.2,10.8,16.,24.,60.,120.]
OPEN_=(.30,.72,1.07,1.)
def kN(t): return int(round((t-100)*24)) if t>=100 else -1
def ringN(k): return RING[k-KR0] if KR0<=k<=KR1 else (0. if k==KE else 1e5)
def stands(k,x,y):
    """how far a thing at this place has stood up in state k: None not yet, 1 upright"""
    if not KE<=k<=KR1: return 1.
    d=math.hypot(x-ARC[0],y-ARC[1]); a=[m for m in range(KR0,k+1) if RING[m-KR0]>=d]; return OPEN_[min(len(a)-1,3)] if a else None
FOLDS={41:(26.,0),42:(56.,0),43:(83.,0),44:(56.,1),45:(20.,1),46:(-6.,1),47:(-6.,1),48:(-5.,1),49:(4.,1)}      # the angle of the flap over the ground; 1: it has gone over
def paperF(k):
    a,over=FOLDS[k]; a=math.radians(a); V=FV[0].copy(); J=TJN; W=np.diff(X0,axis=1); H=np.zeros((NI,NJ)); i=np.arange(NI)
    f=np.clip((4.7-i)/1.8,0,1); f=f*f*(3-2*f)
    if k>=47:
        u0=k-47
        for n in (1,2,3):
            u=u0-(n-1)*.8
            if u<0: continue
            up=np.clip((5.+u*9.+1.-i)/3.,0,1); up=up*up*(3-2*up); am=(.94-.03*n)*(.55 if u<1 else 1.14 if u<2 else 1.)
            for j in {J-2*n,J+2*n}: H[:,j]=am*up
    dz=np.diff(H,axis=1); dx=np.sqrt(np.maximum(W**2-dz**2,1e-6)); X=np.concatenate([np.zeros((NI,1)),np.cumsum(dx,1)],1); X+=(X0[:,J+1]-X[:,J+1])[:,None]
    w1,w2=W[:,J-1],W[:,J]; b=X0[:,J+1]; z18=.20*over*(1-max(math.sin(a),0.)); ax=b-w2*math.cos(a); az=z18+w2*math.sin(a) if over else w2*math.sin(a)
    lx=(ax+w1*np.sqrt(np.maximum(1-(az/w1)**2,0.))-.02 if over else ax-w1*math.cos(a)); lx=np.minimum(lx,b-.02)
    sh=(lx-X0[:,J-1])*f; XF=X.copy(); XF[:,:J]+=((X0[:,J-1]-X[:,J-1])[:,None]*0)+sh[:,None]; XF[:,J]=X0[:,J]*(1-f)+ax*f; H[:,J]=az*f; H[:,J+1]=H[:,J+1]+z18*f
    V[...,0]=XF; V[...,2]+=H; return V
_paperN=paperN
def paperN(k): return FV[0] if KE<=k<=KR1 else paperF(k) if KF0<=k<=KS1 else _paperN(k)
def edgeF(k,i):
    """the flap in state k at row i: its foot on the right, its crest, its foot on the left"""
    V=paperN(k); return [bil(V,i,float(j)) for j in (TJN+1,TJN,TJN-1)]
