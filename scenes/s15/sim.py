"""s15: the folding of the land, solved. A Miura-ori crease pattern of rigid facets (projective dynamics: every triangle keeps its exact shape, every quad wants to stay flat)
is led by a slowly changing middle surface (guide). The pleats are not drawn, they are what paper has to do to get there.
    python scenes/s15/sim.py [fps]  -> scenes/s15/fold.npz : V (frames, NI, NJ, 3), uv, faces, t
axes: x right, y away from the camera, z up. i runs along y (ridges, zigzag), j runs along x (across the pleats)."""
import numpy as np, sys, time
OUTF=sys.argv[2] if len(sys.argv)>2 else 'scenes/s15/fold.npz'
NI,NJ=22,29                         # vertices along y, along x
G=np.radians(75); A=1.28; B=1.86     # facet: A across, B along the ridge, G the corner angle
DUR=20.
ss=lambda x,a=0.,b=1.: (lambda q:q*q*q*(q*(6*q-15)+10))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def kf(t,ks):
    """smooth keys, velocity zero at each key only if marked by a repeated value: monotone cubic through keys"""
    from scipy.interpolate import PchipInterpolator
    T,Vv=np.array([k[0] for k in ks],float),np.array([k[1] for k in ks],float); return PchipInterpolator(T,Vv)(np.clip(t,T[0],T[-1]))
i,j=np.meshgrid(np.arange(NI),np.arange(NJ),indexing='ij')
X0=(j-(NJ-1)/2)*A+ (i%2-.5)*B*np.cos(G)          # flat positions
Y0=(i-(NI-1)/2)*B*np.sin(G)
LX,LY=np.ptp(X0),np.ptp(Y0); N=NI*NJ
rest=np.stack([X0,Y0],-1).reshape(-1,2)
vid=lambda i,j:i*NJ+j
quads=np.array([(vid(a,b),vid(a,b+1),vid(a+1,b+1),vid(a+1,b)) for a in range(NI-1) for b in range(NJ-1)])
tris=[]
for q in quads:                                  # short diagonal of each parallelogram
    if np.linalg.norm(rest[q[0]]-rest[q[2]])<np.linalg.norm(rest[q[1]]-rest[q[3]]): tris+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]
    else: tris+=[(q[0],q[1],q[3]),(q[1],q[2],q[3])]
tris=np.array(tris)
# ---------- projective dynamics ----------
class Elems:
    def __init__(s,idx,w):
        s.idx=idx; k=idx.shape[1]; q=rest[idx]; s.q=q-q.mean(1,keepdims=True); s.w=w; s.C=np.linalg.inv(np.einsum('nki,nkj->nij',s.q,s.q))
        s.k=k
    def mat(s,M):
        k=s.k; L=np.eye(k)-1./k
        for a in range(k):
            for b in range(k): np.add.at(M,(s.idx[:,a],s.idx[:,b]),s.w*L[a,b])
    def rhs(s,X,R):
        p=X[s.idx]; F=np.einsum('nki,nkj->nij',p-p.mean(1,keepdims=True),s.q)@s.C        # 3x2 deformation gradient
        C=np.einsum('nki,nkj->nij',F,F); d=np.sqrt(np.maximum(C[:,0,0]*C[:,1,1]-C[:,0,1]**2,1e-12)); tr=np.sqrt(C[:,0,0]+C[:,1,1]+2*d)
        S=(C+d[:,None,None]*np.eye(2))/tr[:,None,None]; Q=F@np.linalg.inv(S+1e-9*np.eye(2)); t=np.einsum('nij,nkj->nki',Q,s.q)*s.w
        for a in range(s.k): 
            for c in range(3): R[:,c]+=np.bincount(s.idx[:,a],t[:,a,c],N)
def smoother():
    """average over the 3x3 stencil, so the guide leads the middle surface and never touches the pleats"""
    S=np.zeros((N,N)); w={0:.5,1:.25,-1:.25}
    for a in range(NI):
        for b in range(NJ):
            for da in w:
                for db in w:
                    aa,bb=a+da,b+db
                    if aa<0 or aa>=NI: aa=a-da
                    if bb<0 or bb>=NJ: bb=b-db
                    S[vid(a,b),vid(aa,bb)]+=w[da]*w[db]
    return S
T_=Elems(tris,1.); Q_=Elems(quads,.35); S_=smoother()
# ---------- the middle surface ----------
CR=float(sys.argv[4]) if len(sys.argv)>4 else 2.6; KD=float(sys.argv[5]) if len(sys.argv)>5 else 12.
yp=3.0          # material row that becomes the crest
def guide(t):
    """middle surface (NI,NJ,3) that leads the land at time t"""
    n=400; Y=np.linspace(Y0.min(),Y0.max(),n); r=Y-yp; d=np.abs(r); far=r>0
    lag=lambda k:k*np.where(far,.35,1.)*(d/LY)      # every part of the land has its own clock: the fold travels like weather, the far side first
    g=ss(t-lag(2.4),7.9,12.8)               # gathering: flat -> standing drape
    tb=float(kf(t,[(11.0,11.2),(13.4,13.95),(15.1,14.75),(16.6,16.1),(18.6,17.95),(20,18.8)]))   # it stands a while, then goes on
    b=ss(tb-lag(.9),11.2,17.9)              # curling: drape -> ball
    dn=ss(t,16.2,19.8)                      # it keeps folding, denser
    phi_d=np.radians(82)*(-np.tanh(r/CR))*np.exp(-(d/9.5)**4.)   # up on the near side, down behind
    R=3.96+.59*(1-dn); cl_ball=2*np.pi*R*.985/LY; phi_b=-r*cl_ball/R
    cl=(1-g)+g*(.72+.12*ss(d,6,15)); cl=(1-b)*cl+b*cl_ball
    bp=1-(1-b)**1.5; phi=(1-bp)*phi_d*g+bp*phi_b         # the loop opens first, the sides close after
    ds=np.gradient(Y)*cl; cy=np.cumsum(np.cos(phi)*ds); cz=np.cumsum(np.sin(phi)*ds); ic=np.argmin(d); cy=cy-cy[ic]
    half=np.radians(80); wid=(1-g)+g*(.40+.40*ss(d,5,15)); wid=(1-b)*wid+b*2*half*R/LX
    kd=g*np.radians(KD)/(LX/2*.42)*np.exp(-(d/7.5)**4.); bk=b**2.2; k=(1-bk)*kd+bk/R+1e-5
    lift=ss(t,7.2,8.9)*(1-ss(t,9.3,12.4))   # the sheet is picked up at its rim
    z0=(cz-cz.min())
    f=lambda a:np.interp(Y0,Y,a)
    P,Z,PH,WI,K=f(cy),f(z0),f(phi),f(wid),f(k); l=WI*X0
    Yx=np.sin(K*l)/K; Qn=(1-np.cos(K*l))/K
    M=np.stack([Yx,P+np.sin(PH)*Qn,Z-np.cos(PH)*Qn],-1)
    ex=np.maximum(np.abs(X0)-LX/2+6.5,0)/6.5; ey=np.maximum(np.abs(Y0)-LY/2+6.5,0)/6.5
    M[...,2]+=lift*(2.6*ex**2+np.where(Y0>0,3.6,1.3)*ey**2)
    # twist and lean of the standing cloth
    s=ss(t,10.,13.6)*(1-ss(tb,14.6,17.6)); h=np.clip(M[...,2]/9.,0,1.2); a=np.radians(38)*s*h**1.3; co,si=np.cos(a),np.sin(a); x,y=M[...,0].copy(),M[...,1].copy(); M[...,0]=co*x-si*y-1.8*s*h**2; M[...,1]=si*x+co*y
    gr=ss(tb,14.6,17.0); return M,gr
def pleats(M):
    """what a Miura fold does to follow M: the alternating part of every vertex"""
    mx=np.gradient(M,axis=1)/A; my=np.gradient(M,axis=0); lx=np.linalg.norm(mx,axis=-1); tx=mx/lx[...,None]; nn=np.cross(mx,my); nn/=np.linalg.norm(nn,axis=-1)[...,None]+1e-9
    s2=np.clip((1-lx**2)/np.sin(G)**2,.0004,.995); h=A*np.sqrt(s2)*np.sin(G)/2; q=np.sqrt(1+(1-s2)*np.tan(G)**2); v=B/q/2
    ry=tx-0; return ((j%2)*2-1)[...,None]*h[...,None]*nn+((i%2)*2-1)[...,None]*v[...,None]*ry
def solve(fps=12,iters=260,wg=.02,wb=float(sys.argv[3]) if len(sys.argv)>3 else .10,verbose=True):
    ts=np.arange(int(DUR*fps)+1)/fps; I=np.eye(N)
    M0=np.zeros((N,N)); T_.mat(M0); Q_.mat(M0); D=I-S_; wm=.004; SS,DD=S_.T@S_,D.T@D
    X=np.stack([X0,Y0,0*X0],-1).reshape(-1,3); out=[]; t0=time.time()
    for n,t in enumerate(ts):
        if t<7.0: out.append(np.stack([X0,Y0,0*X0],-1)); continue
        k=1+4.*float(ss(t,15.1,18.4)); Mi=np.linalg.inv(M0+k*wg*SS+k*wb*DD+wm*I); SG=k*wg*S_.T; DG=k*wb*D.T
        m,gr=guide(t); g=m.reshape(-1,3); base=SG@g+DG@pleats(m).reshape(-1,3); fl=-60*gr
        for it in range(iters):
            R=base+wm*X; T_.rhs(X,R); Q_.rhs(X,R); Xn=Mi@R; X=X+1.6*(Xn-X) if it<iters-30 else Xn; X[:,2]=np.maximum(X[:,2],fl)
        out.append(X.reshape(NI,NJ,3).copy())
        if verbose and n%fps==0: print('%.1f'%t,'strain max %.3f mean %.4f'%strain(X),'z %.2f..%.2f'%(X[:,2].min(),X[:,2].max()),'gerr %.2f'%np.abs(S_@X-g).max(),round(time.time()-t0,1),flush=True)
    return ts,np.array(out)
def edges():
    e=set()
    for q in quads:
        for a in range(4): e.add(tuple(sorted((q[a],q[(a+1)%4]))))
    return np.array(sorted(e))
E_=edges(); EL=np.linalg.norm(rest[E_[:,0]]-rest[E_[:,1]],axis=1)
def strain(X):
    X=X.reshape(-1,3); l=np.linalg.norm(X[E_[:,0]]-X[E_[:,1]],axis=1)/EL-1; return np.abs(l).max(),np.abs(l).mean()
if __name__=='__main__':
    fps=int(sys.argv[1]) if len(sys.argv)>1 else 12
    ts,V=solve(fps); uv=(rest-rest.min(0))/np.ptp(rest,axis=0); np.savez_compressed(OUTF,V=V.astype('f4'),t=ts,uv=uv,quads=quads,tris=tris)
