# pop-ups stand on the ridges of the pleats (odd j) and close like a pop-up book when the solid shuts. Included by world.py.
def bil(V,i,j):
    i=min(max(i,0),NI-1.0001); j=min(max(j,0),NJ-1.0001); a,b=int(i),int(j); x,y=i-a,j-b; return (V[a,b]*(1-x)+V[a+1,b]*x)*(1-y)+(V[a,b+1]*(1-x)+V[a+1,b+1]*x)*y
def frames_(V):
    """middle surface of the pleats: position, right, along, up"""
    P=np.pad(V,((1,1),(1,1),(0,0)),mode='reflect',reflect_type='odd'); P=(P[:-2]+2*P[1:-1]+P[2:])/4; P=(P[:,:-2]+2*P[:,1:-1]+P[:,2:])/4; P=np.pad(P,((2,2),(2,2),(0,0)),mode='reflect',reflect_type='odd'); Q=sum(P[a:a+NI,b:b+NJ] for a in range(5) for b in range(5))/25; rx=np.gradient(Q,axis=1); al=np.gradient(Q,axis=0); up=np.cross(rx,al); n=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9); return n(rx),n(al),n(up)
def mat4(x,y,z,p): return Matrix(((x[0],y[0],z[0],p[0]),(x[1],y[1],z[1],p[1]),(x[2],y[2],z[2],p[2]),(0,0,0,1)))
def asp(p): im=img(p); return im.size[0]/im.size[1]
POP=[]
def pop(name,i,j,h,crop=(0,0,1,1),dy=0.,flip=False,w=None):
    p=f'assets/cut/s15/p_{name}.png'; ww=h*asp(p)*(crop[2]-crop[0]); o=card(name,cutmat(p),ww,h,(crop[2],crop[1],crop[0],crop[3]) if flip else crop); POP.append(dict(o=o,i=i,j=j,dy=dy,h=h,s=len(POP)))
CI=12.0; CH=6.6
for k,j in enumerate((9,11,13,15)): pop('castle',CI,j,CH,(max(0,k/4-.006),0,min(1,(k+1)/4+.006),1),dy=.06*(k%2))
rg=np.random.default_rng(4)
for i,j,h in [(14.5,5,3.4),(14.2,7,4.1),(15.6,17,4.2),(15.,19,3.6),(15.4,21,4.4),(14.8,23,3.5),(15.3,25,4.0),(16.4,3,3.7),(16.8,1,4.3),(16.5,27,3.9)]: pop('tree_round' if rg.random()<.62 else 'tree_flora',i,j,h*(.8 if rg.random()<.5 else .95),flip=rg.random()<.5)
for i,j,h in [(8.6,21,2.8),(9.1,23,3.2),(8.7,25,2.7),(6.4,17,2.5),(9.6,3,3.0),(9.2,1,2.6)]: pop('tree_round' if rg.random()<.75 else 'tree_flora',i,j,h,flip=rg.random()<.5)
pop('moathouse',10.4,20,3.9); pop('barn_may',7.6,5,2.1); pop('sheep1',4.6,19,.95); pop('sheep2',4.1,21,1.0); pop('sheep1',5.3,21,.9,flip=True); pop('cow1',5.0,7,.85)
# ---- the people. path: (t, i, j) keys; side -1 = on the underside
WK=[]
def walker(name,path,h=1.55,side=1,ph=0,out=17.2):
    ms=[]
    for k in range(8): ms.append(cutmat(f'assets/cut/s15/w_{name}_{k}.png'))
    o=card('w_'+name,[ms[0][0],ms[0][1]],h*asp(f'assets/cut/s15/w_{name}_0.png'),h,n=3,th=.03); o.data.materials.append(ms[0][0]); o.data.polygons[3].material_index=2; WK.append(dict(o=o,m=ms,path=path,h=h,side=side,ph=ph,out=out))
exec(open(AP('scenes/s15/people.py')).read())
def props(t,V,Mw,cp,yl):
    R3,A3,U3=frames_(V); inv=Mw.inverted(); cl=np.array(inv@Vector(cp))
    for q in POP:
        o=q['o']; y=float(np.interp(q['i'],np.arange(NI),Y0[:,0])); 
        if t<LN[0] or (t<LN[1] and yl>y): o.hide_render=True; continue
        o.hide_render=False; q.setdefault('t0',None)
        if q['t0'] is None: g=np.linspace(LN[0],LN[1],400); q['t0']=float(g[np.argmax(np.array([line_y(x) for x in g])<=y)])
        u=(t-q['t0']-.04*(q['s']%4))/.75; u=min(max(u,0),1); op=1+2.4*(u-1)**3+1.4*(u-1)**2 if u<1 else 1.
        c=float(ss(t,15.0+.05*(q['s']%16)+.02*q['i'],16.5+.05*(q['s']%16)+.02*q['i'])); a=math.radians(90)*(1-op)+math.radians(86)*c
        x,al,up=bil(R3,q['i'],q['j']),bil(A3,q['i'],q['j']),bil(U3,q['i'],q['j']); x=x/np.linalg.norm(x); up=up-x*(up@x); up/=np.linalg.norm(up); al=np.cross(up,x)
        z=up*math.cos(a)+al*math.sin(a); y_=np.cross(z,x); k=max(1-c,.0)**.6; p=bil(V,q['i'],q['j'])+al*q['dy']-up*.05
        o.hide_render=k<.03; o.matrix_world=Mw@mat4(x*k,y_*k,z*k,p)
    ts=math.floor(t*8+1e-6)/8; Vs,Ms=(V,Mw)
    for q in WK:
        o=q['o']; pa=q['path']; 
        if ts<pa[0][0] or t>=q['out']: o.hide_render=True; continue
        o.hide_render=False; f=lambda c,T:float(np.interp(T,[k[0] for k in pa],[k[c] for k in pa])); i,j=f(1,ts),f(2,ts); i2,j2=f(1,ts+.25),f(2,ts+.25); p=bil(V,i,j); d=bil(V,i2,j2)-p
        up=bil(U3,i,j)*q['side']; 
        up=up/np.linalg.norm(up); v=cl-p; v=v-up*(v@up); v/=np.linalg.norm(v)+1e-9; yy=-v; xx=np.cross(yy,up); mv=(d@xx)>=0 if abs(d@xx)>.01 else q.get('mv',True); q['mv']=mv
        c=float(ss(t,q['out']-1.1,q['out'])); gr=min(1.,(ts-pa[0][0]+.125)/.25) if pa[0][0]>LN[1] else 1.; k=max(1-c,.02)*gr
        if t<LN[1] and yl>float(np.interp(i,np.arange(NI),Y0[:,0])): o.hide_render=True; continue
        K=int(round(ts*8)+q['ph'])%8; 
        for a,b in ((0,0),(1,1),(2,0)): o.data.materials[a]=q['m'][K][b]
        s_=1 if mv else -1; o.matrix_world=Mw@mat4(xx*k*s_,yy*k,up*k,p+up*(.015+(.05 if q['side']<0 else 0)))
