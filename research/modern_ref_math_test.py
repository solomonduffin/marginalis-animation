import numpy as np
from PIL import Image,ImageDraw
# --- 1 Miura fold rigidity
def miura(n,m,a,b,g,th):
    c=np.cos(th)*np.tan(g); q=np.sqrt(1+c*c); S=b*c/q; V=b/q; H=a*np.sin(th)*np.sin(g); L=a*np.sqrt(1-(np.sin(th)*np.sin(g))**2)
    i,j=np.meshgrid(np.arange(n),np.arange(m),indexing='ij'); return np.stack([S*i,L*j+V*(i%2),H*(j%2)],-1)
def cell(P):
    A,B,C,D=P[1,1],P[2,1],P[2,2],P[1,2]; e=[np.linalg.norm(x) for x in(B-A,C-B,D-C,A-D)]; ang=np.degrees(np.arccos((B-A)@(D-A)/e[0]/e[3])); return np.round(e+[ang,abs(np.linalg.det([B-A,C-A,D-A]))],6)
for th in (0,.5,1.,1.4): print('miura theta',th,'edges,angle,planarity',cell(miura(5,5,1,1.3,np.radians(62),th)))
# --- 2 iris: straight rods between two rings, twist phi -> waist R|cos(phi/2)|
R,h=1.,1.
for phi in (0,1.,2.,3.,np.pi):
    A=np.array([R,0,-h]);B=np.array([R*np.cos(phi),R*np.sin(phi),h]);t=np.linspace(0,1,2001)[:,None];d=np.hypot(*(A+(B-A)*t)[:,:2].T); print('iris phi %.2f waist %.4f formula %.4f'%(phi,d.min(),abs(np.cos(phi/2))))
# --- 3 surfaces + curvature
def kuen(u,v): d=1+(u*np.sin(v))**2; return np.stack([2*(np.cos(u)+u*np.sin(u))*np.sin(v)/d,2*(np.sin(u)-u*np.cos(u))*np.sin(v)/d,np.log(np.tan(v/2))+2*np.cos(v)/d],-1)
def dini(u,v,a=1.,b=.2): return np.stack([a*np.cos(u)*np.sin(v),a*np.sin(u)*np.sin(v),a*(np.cos(v)+np.log(np.tan(v/2)))+b*u],-1)
def assoc(u,v,t=0.): # helicoid(t=0) to catenoid(t=pi/2), isometric
    c,s=np.cos(t),np.sin(t); return np.stack([c*np.sinh(v)*np.sin(u)+s*np.cosh(v)*np.cos(u),-c*np.sinh(v)*np.cos(u)+s*np.cosh(v)*np.sin(u),u*c+v*s],-1)
def K(f,u,v,e=1e-3):
    fu=(f(u+e,v)-f(u-e,v))/2/e; fv=(f(u,v+e)-f(u,v-e))/2/e; fuu=(f(u+e,v)-2*f(u,v)+f(u-e,v))/e/e; fvv=(f(u,v+e)-2*f(u,v)+f(u,v-e))/e/e; fuv=(f(u+e,v+e)-f(u+e,v-e)-f(u-e,v+e)+f(u-e,v-e))/4/e/e
    n=np.cross(fu,fv); n/=np.linalg.norm(n); E,F,G=fu@fu,fu@fv,fv@fv; return ((fuu@n)*(fvv@n)-(fuv@n)**2)/(E*G-F*F),(E,F,G)
print('K kuen',[round(K(kuen,np.float64(u),np.float64(v))[0],3) for u,v in((1.,1.),(2.3,1.9),(-3.,.8))],' dini(expect %.3f)'%(-1/(1+.04)),[round(K(dini,np.float64(u),np.float64(v))[0],3) for u,v in((1.,1.),(5.,.6))])
for t in(0,.8,1.57): print('assoc t',t,'metric',np.round(K(lambda a,b:assoc(a,b,t),np.float64(.7),np.float64(.9))[1],4))
# --- 4 look test: one raking key light, near-black fill, raking tool marks
def render(P,N,rot,size=620,zoom=1.,seed=1):
    ax,ay=rot; Rx=np.array([[1,0,0],[0,np.cos(ax),-np.sin(ax)],[0,np.sin(ax),np.cos(ax)]]); Rz=np.array([[np.cos(ay),-np.sin(ay),0],[np.sin(ay),np.cos(ay),0],[0,0,1]]); M=Rx@Rz
    P=P@M.T; N=N@M.T; N=N*np.sign(-N[:,1:2]+1e-9); P=P-(P.max(0)+P.min(0))/2; s=size*.44*zoom/np.abs(P[:,[0,2]]).max()
    x=(size/2+P[:,0]*s).astype(int); y=(size/2-P[:,2]*s).astype(int); ok=(x>=0)&(x<size)&(y>=0)&(y<size); x,y,P,N=x[ok],y[ok],P[ok],N[ok]
    l=np.array([-.86,-.30,.42]); l/=np.linalg.norm(l); d=np.clip(N@l,0,1)**.9; col=.105+.80*d+.035*np.clip(N[:,0],0,1); o=np.argsort(-P[:,1]); im=np.full((size,size),.095); im[y[o],x[o]]=col[o]; return im
def surf(f,u0,u1,v0,v1,n=2300):
    u,v=np.meshgrid(np.linspace(u0,u1,n),np.linspace(v0,v1,n),indexing='ij'); P=f(u,v); N=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1)); rng=np.random.default_rng(3); g=rng.normal(size=(n,1)).repeat(n,1); N=N/(np.linalg.norm(N,axis=-1,keepdims=True)+1e-12); N=N+.05*g[...,None]*np.array([1,.3,.2]); N/=np.linalg.norm(N,axis=-1,keepdims=True); return P.reshape(-1,3),N.reshape(-1,3)
T=[('Kuen',surf(kuen,-4.4,4.4,.02,3.12),(.25,.6)),('Dini',surf(dini,0,12.5,.02,2.),(.3,.5)),('helicoid-catenoid t=0.9',surf(lambda u,v:assoc(u,v,.9),-3.14,3.14,-1.6,1.6),(.5,.4))]
Sh=Image.new('RGB',(3*620,650),'#181818'); d=ImageDraw.Draw(Sh)
for i,(n,(P,N),r) in enumerate(T): Sh.paste(Image.fromarray((np.clip(render(P,N,r),0,1)*255).astype('uint8')).convert('RGB'),(i*620,30)); d.text((i*620+8,8),n,fill='#ccc')
Sh.save('research/sheets/modern_ref_math_test.jpg',quality=92)
