"""the wet way of the snail over the table, on the finished 3D frames: the set draws it as an even grey film; here it is broken up, dark and dry in most places, bright and wet along its edges and where the candle finds it"""
import math,numpy as np,cv2
import path as PT, clock19 as CK
SNP=(-1.10,-.80); _c,_s=math.cos(math.radians(31)),math.sin(math.radians(31))
def tb(x,y,z=0.): return (.55+x*_c-y*_s,x*_s+y*_c,z)
def ribbon():
    Pw=np.array([tb(*v) for v in((.01,-.665,.0016),(-.10,-.655,.0016),(-.26,-.60,.0016),(-.52,-.50,.0016),(-.82,-.445,.0016),(-1.10,-.45,.0016),(-1.31,-.52,.0016),(-1.425,-.65,.0016),(-1.41,-.765,.0016),(-1.33,-.80,.0016),(-1.22,-.80,.0016))]); n=len(Pw); u=np.linspace(0,n-1.001,260); i0=u.astype(int); f=(u-i0)[:,None]; G=lambda i:Pw[np.clip(i,0,n-1)]; a,b,c,d=G(i0-1),G(i0),G(i0+1),G(i0+2); C=.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3); T=np.gradient(C,axis=0); N=np.stack([-T[:,1],T[:,0],0*T[:,0]],1); N/=np.linalg.norm(N,axis=1)[:,None]; w=.026*(1+.22*np.sin(np.arange(260)*.21)+.12*np.sin(np.arange(260)*.53+1)); return np.stack([C+N*w[:,None]*k*1.06 for k in np.linspace(-1,1,9)],1)
RB=ribbon(); _r=np.random.default_rng(8); _n=_r.normal(0,1,(259,8)); K=np.exp(-.5*(np.arange(-9,10)/3.2)**2); K/=K.sum()
W=np.stack([np.convolve(_n[:,j],K,'same') for j in range(8)],1); W/=W.std(); WET=np.clip(.30+.34*W,0,1); WET[:,0]=np.clip(.72+.25*W[:,0],0,1); WET[:,7]=np.clip(.55+.3*W[:,7],0,1); WET*=np.clip(np.arange(259)/14.,0,1)[:,None]**.7
def apply(L,n):
    """L: linear picture (h,w,3) float32 of film frame n (205: warm light under the turning leaf, the film is less grey there)"""
    h,w=L.shape[:2]; P=PT.s19(min(CK.clock(n/24),PT.TEND)); c,r,u,b=[np.array(v) for v in PT.eye(P)]; q=RB-c; z=-(q@b); F=P['lens']/36*w; x=F*(q@r)/z+w/2; y=-F*(q@u)/z+h/2
    M=np.zeros((h,w),np.float32); V=np.zeros((h,w),np.float32); pts=np.stack([x,y],-1)
    for i in range(259):
        if y[i].min()>h+20: continue
        for j in range(8): p=np.round(np.array([pts[i,j],pts[i+1,j],pts[i+1,j+1],pts[i,j+1]])*16).astype(np.int32); cv2.fillConvexPoly(M,p,1.,cv2.LINE_8,4); cv2.fillConvexPoly(V,p,float(WET[i,j]),cv2.LINE_8,4)
    if M.max()<=0: return L
    ys,xs=np.where(M>0); y0,y1,x0,x1=max(0,ys.min()-6),min(h,ys.max()+7),max(0,xs.min()-6),min(w,xs.max()+7); s=(slice(y0,y1),slice(x0,x1)); M=cv2.GaussianBlur(M[s],(0,0),1.1); V=cv2.GaussianBlur(V[s],(0,0),1.3); A=L[s]; R,G,B=A[...,0],A[...,1],A[...,2]; lum=A@np.array([.3,.6,.1],np.float32)
    Q=cv2.GaussianBlur(A,(0,0),1.6); R,G,B=Q[...,0],Q[...,1],Q[...,2]; rb=6.2 if n==205 else 3.9; grey=np.clip((rb-R/(B+1e-4))/.6,0,1)*np.clip((R/(G+1e-4)-1.31)/.05,0,1); g=cv2.GaussianBlur(grey.astype(np.float32),(0,0),1.2)*M; lit=np.clip(cv2.GaussianBlur(lum,(0,0),9)/.10,0,1.6)
    f=.42+.50*V; sh=np.clip(V-.46,0,1)*M*np.clip(.35+1.1*lit,0,1.5)*np.clip(.25+g*1.2,0,1)*GLOW; L[s]=A*(1-g[...,None])+A*f[...,None]*g[...,None]*np.array([1.03,1.,.97],np.float32)+sh[...,None]*np.array([1.,.80,.50],np.float32); return L
GLOW=.62          # how bright the wet way shines where it is wet: one must see at a glance where the snail came from
