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
def view(t):
    p,tg,ln=cam(t); f=unit(tg-p); r=unit(np.cross(f,[0,0,1.])); return p,r,np.cross(r,f),f,ln/36*1920
def px(P,t): p,r,u,f,F=view(t); q=np.asarray(P)-p; d=q@f; return np.stack([F*(q@r)/d,-F*(q@u)/d,d],-1)
# the line of light: from the horizon to the lens
LN=(5.0,7.35)
def line_y(t):
    if t<LN[0]: return 1e5
    q=((t-LN[0])/(LN[1]-LN[0]))**1.25; return CAM0[1]+CAM0[2]*1560/(6+q*1000)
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
POP=[]; WK=[]
def pop(name,i,j,h,crop=(0,0,1,1),dy=0.,flip=False): p=f'assets/cut/s15/p_{name}.png'; POP.append(dict(tex=p,i=i,j=j,dy=dy,h=h,w=h*asp(p)*(crop[2]-crop[0]),crop=(crop[2],crop[1],crop[0],crop[3]) if flip else crop,s=len(POP),t0=passed(float(np.interp(i,np.arange(NI),Y0[:,0])))))
def walker(name,path,h=1.55,side=1,ph=0,out=17.9): p='assets/cut/s15/w_'+name+'_%d.png'; WK.append(dict(name=name,tex=p,path=path,h=h,w=h*asp(p%0),side=side,ph=ph,out=out))
exec(open(AP('scenes/s15/people.py'),encoding='utf-8').read())
def _steep():
    """when the land under a tree gets steep, the tree closes like a page of a pop-up book; the castle stays longest"""
    G_=np.arange(8.,16.01,.25); U=[frames_(fold(x))[2][...,2] for x in G_]
    for q in POP:
        z=[float(bil(u[...,None],q['i'],q['j'])[0]) for u in U]; h=[x for x,k in zip(G_,z) if k<.62]; q['t1']=15.5 if 'castle' in q['tex'] else min(max(h[0] if h else 14.6,10.4),14.6)+.05*(q['s']%7)
_steep()
def place(t):
    """[(item, 4x4 matrix or None, pose number)] in world space"""
    V=fold(t); Mw=body(t); Rr,Aa,Uu=frames_(V); cp=ap(np.linalg.inv(Mw),cam(t)[0]); yl=line_y(t); out=[]
    for q in POP:
        if t<q['t0']: out.append((q,None,0)); continue
        u=min(max((t-q['t0']-.04*(q['s']%4))/.75,0),1); op=1+2.4*(u-1)**3+1.4*(u-1)**2 if u<1 else 1.
        c=float(ss(t,q['t1'],q['t1']+1.1)); a=math.radians(90)*(1-op)+math.radians(86)*c
        x,up=unit(bil(Rr,q['i'],q['j'])),bil(Uu,q['i'],q['j']); up=unit(up-x*(up@x)); al=np.cross(up,x); z=up*math.cos(a)+al*math.sin(a); y=np.cross(z,x); k=max(1-c,0.)**.6; p=bil(V,q['i'],q['j'])+al*q['dy']-up*.05
        if 'castle' in q['tex']:      # four strips on four ridges: they stay one castle (no gap wider than a hair) and keep a little of their face to us when the mountain turns
            P4=np.array([bil(V,q['i'],j_) for j_ in (9,11,13,15)]); d4=np.diff(P4,axis=0); w4=np.array([c_['w'] for c_ in POP if 'castle' in c_['tex']]); d4*=np.minimum(1,(w4[1:]+w4[:-1])*.5*.985/np.maximum(np.linalg.norm(d4,axis=1),1e-6))[:,None]; Q4=np.vstack([[0,0,0],np.cumsum(d4,0)]); p=(Q4-Q4.mean(0)+P4.mean(0))[(q['j']-9)//2]-up*.12+al*q['dy']
            v=cp-p; v=v-up*(v@up); w_=float(np.arctan2(v@x,-(v@al))); w_=max(-1.,min(1.,w_))*.72*float(ss(t,10.6,13.2)); cw,sw=math.cos(w_),math.sin(w_); q_=lambda e:e*cw+np.cross(up,e)*sw+up*(up@e)*(1-cw); x,y,z=q_(x),q_(y),q_(z)
        out.append((q,Mw@mat4(x*k,y*k,z*k,p) if k>.03 else None,0))
    ts=math.floor(t*8+1e-6)/8
    for q in WK:
        pa=q['path']; early=pa[0][0]<=LN[1]; t0=passed(float(np.interp(pa[0][1],np.arange(NI),Y0[:,0]))) if early else pa[0][0]; go=max(pa[0][0],t0+.55)+.09*q['ph'] if early else pa[0][0]      # they stand up when the light has passed, wait a moment, and set off one after the other
        if t<t0 or t>=q['out']: out.append((q,None,0)); continue
        K=[(go,*pa[0][1:])]+list(pa[1:]); f=lambda c,T:float(np.interp(T,[k[0] for k in K],[k[c] for k in K])); tw=max(ts,math.ceil(go*8)/8); i,j=f(1,ts),f(2,ts); u=min((t-t0)/.6,1.); op=1+2.4*(u-1)**3+1.4*(u-1)**2 if u<1 else 1.
        p=bil(V,i,j); d=bil(V,f(1,tw+.25),f(2,tw+.25))-bil(V,f(1,tw),f(2,tw)); up=unit(bil(Uu,i,j))*q['side']; v=cp-p; v=unit(v-up*(v@up)); yy=-v; xx=np.cross(yy,up); mv=(d@xx)>=0; c=float(ss(t,q['out']-1.1,q['out'])); k=max(1-c,.02)
        a_=math.radians(88)*(1-op); u2=up*math.cos(a_)+yy*math.sin(a_); y2=np.cross(u2,xx)
        out.append((q,Mw@mat4(xx*k*(1 if mv else -1),y2*k,u2*k,p+up*(.015+(.05 if q['side']<0 else 0))),int(round(tw*8)+q['ph'])%8))
    return out
# the fleet
def sky_at(az_,el,d,k,dl): A,E=math.radians(az_),math.radians(el); return (CAM0[0]+d*math.sin(A),CAM0[1]+d*math.cos(A),CAM0[2]+d*math.tan(E),k,math.radians(-az_-1.5+dl))   # dl 0: an edge towards us, sunlit face left, dark face right
FLEET=[sky_at(18.,10.6,170,13.5,-27.),sky_at(9.6,9.2,330,13,8.),sky_at(29.5,8.4,300,15,-14.),sky_at(14.2,6.2,600,14,16.),sky_at(-2.2,2.5,900,14,-10.),sky_at(24.2,5.6,680,15,5.),sky_at(3.4,3.0,1000,14,18.),sky_at(37.,4.8,620,15,-6.),sky_at(41.,9.2,330,14,12.),sky_at(49.,6.4,480,15,-12.),
 (-100,-26,31,8,.2),(-128,30,44,10,.6),(-42,-75,33,8,1.)]    # the last three are never seen, only their shadows
SHIPV=np.array([(0,0,-2.9*.62),(.95,.5,2.9*.38),(-.95,.5,2.9*.38),(0,-1.05,2.9*.38)]); SHIPF=[(0,1,3),(0,3,2),(0,2,1),(1,2,3)]
def ship(k,t): x,y,z,s,r=FLEET[k]; return (x,y,z+.35*math.sin(t*.35+k*1.7)),s,(math.radians(4),0,r+(math.radians(19)*float(ss(t,3.5,5.0)) if k==0 else 0.))
