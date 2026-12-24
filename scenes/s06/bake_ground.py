import sys; sys.path.insert(0,'scenes/s06'); from ground import *
T=tex(); x,y,Z,X,K=grid(); B=base(T)
def fields(img):
    for cx,cy,rx,ry,t,sd,sc in((610,330,470,96,'plough',3,1.15),(-560,160,330,62,'wheat',7,1.),(560,84,240,26,'wheat',11,1.6)):
        f=patch(x,y,cx,cy,rx,ry,sd); c=samp(T[t],(x*(2.1 if t=='wheat' else sc)+300),(y*(1.7 if t=='wheat' else sc)+(0 if t=='wheat' else .06*x)+200)); c=c*(1+.12*np.clip((cy-y)/ry,-1,1)[...,None]); m=np.clip(f*ry*R/2.,0,1)[...,None]; img=img*(1-m)+c*m; img=edge(img,f,ry,(38,46,20),3.4,.8)
    return img
W0=fields(B); cv2.setNumThreads(4)
which=sys.argv[1:] or ['g0','g0a','g1a','g1','g2a','g2','g3a','g3','order']
ST=dict(g0=(1,1,1),g0a=(1.14,1.1,1.08),g1a=(-.16,1.05,1),g1=(0,1,1),g2a=(0,-.16,1.05),g2=(0,0,1),g3a=(0,0,-.2),g3=(0,0,0))
for n in which:
    if n=='order': continue
    st=ST[n]; f=river(st); im=paintriver(W0.copy(),f,T); q=[v==0 for v in st]; im=quay(im,*q) if any(q) else im; out(im,n)
if 'order' in which:
    # ruled: every tile a crop of its own. c column (0 is the canal), r row from the front
    im=np.zeros_like(B); col=np.floor(X/TS+.5); row=np.floor(K); fu=X/TS+.5-col; fv=K-row; ck=((col+row).astype(int)%2)
    rr=np.random.RandomState(2); 
    def tile(t,su,sv,seed):
        h,w=t.shape[:2]; o=np.random.RandomState(seed).rand(64,64,2); ci=(col.astype(int)%64); ri=(np.clip(row,0,1e6).astype(int)%64); ou=o[ri,ci,0]*(w-su); ov=o[ri,ci,1]*(h-sv); return cv2.remap(t,(ou+fu*su).astype(np.float32),(ov+(1-fv)*sv).astype(np.float32),cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
    a=tile(T['wheat'],330,210,1); b=tile(T['mush'],300,190,5); v=np.random.RandomState(8).uniform(-1,1,(64,64))[(np.clip(row,0,1e6).astype(int)%64),(col.astype(int)%64)][...,None]
    a=a*(1+.07*v); b=b*(1+.09*v); im=np.where(ck[...,None]==0,a,b)
    av=np.where(ck[...,None]==0,T['wheat'].reshape(-1,3).mean(0),T['mush'].reshape(-1,3).mean(0)); u=np.clip((Z-2.6)/5,0,1)[...,None]; im=im*(1-u)+av*u        # detail melts with distance
    e=np.minimum(np.minimum(fu,1-fu)*TS/Z,np.minimum(fv,1-fv)*np.abs(H0*TD/Z**2)*1.0); top=(1-fv)*np.abs(H0*TD/Z**2); lw=2.6/np.sqrt(np.maximum(Z,.8))
    im*=1-(.30*np.exp(-np.minimum(fv*np.abs(H0*TD/Z**2),40)/7))[...,None]; im*=1+(.16*np.exp(-np.minimum(top,60)/9))[...,None]   # each tile a little cushion
    ln=np.clip(1.25-e/lw,0,1)[...,None]*np.clip(1.6-Z/9,0,1)[...,None]; im=im*(1-.86*ln)+np.array([30,34,18],np.float32)*.86*ln
    f=river((0,0,0)); im=paintriver(im,f,T); im=quay(im); out(im,'order')
