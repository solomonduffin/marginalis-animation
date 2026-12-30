"""python -m kit.gpuq cpu "s40 loop" -- .venv/Scripts/python.exe scenes/s40/loopbake.py : the tiles of out/frames3d/s40/loop/ (r40.py tiles) -> assets/plates/s40/loop/: level.png (one level of the endless picture, log-polar: across = angle, down = log of the distance), sil.png (outline of the red room), pause.png (the window before its own room)"""
import sys,os; sys.path[:0]=['scenes/s40']; import numpy as np,cv2,json,tl; from four import *; cv2.setNumThreads(4)
SETS=dict(room1=(135,3,4,1.12,.64),room2=(405,3,4,.37,.21),room3=(900,3,4,.17,.096),win=(135,3,5,1.12,.64),pause=(90,2,2,1.7,.97)); SETS.update({k+'_g':v for k,v in SETS.items() if k!='pause'}); D='out/frames3d/s40/loop/'; O='assets/plates/s40/loop/'; os.makedirs(O,exist_ok=True)
def mosaic(nm):
    ln,nx,ny,dx,dy=SETS[nm]; k=1280/(3.5555556*45/ln); hw=(nx-1)/2*dx+640/k; hh=(ny-1)/2*dy+360/k; M=np.zeros((int(2*hh*k),int(2*hw*k),3),np.uint8)
    for i in range(nx):
        for j in range(ny):
            im=cv2.imread(f'{D}{nm}_{i}_{j}.png'); x0=((i-(nx-1)/2)*dx+hw)*k-640; y0=(hh-(j-(ny-1)/2)*dy)*k-360; A=np.float32([[1,0,x0-round(x0)],[0,1,y0-round(y0)]]); im=cv2.warpAffine(im,A,(1280,720),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); x0,y0=int(round(x0)),int(round(y0)); H,W=M.shape[:2]
            a,b=max(0,y0),min(H,y0+720); c,d=max(0,x0),min(W,x0+1280); M[a:b,c:d]=im[a-y0:b-y0,c-x0:d-x0]
    return M,k,hw,hh
def rd(m,x,y): M,k,hw,hh=m; return cv2.remap(M,((x+hw)*k-.5).astype(np.float32),((hh-y)*k-.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
# the outline of the room and of its far door at film picture 92, from the geometry (as in roomgeo.py)
FC0=np.array([V0[f].mean(0) for f in F]); FC0/=np.linalg.norm(FC0,axis=1,keepdims=True); inr=np.array([red in c for c in fc]); door=[i for i in range(720) if inr[i] and np.hypot(FC0[i,0],FC0[i,2])<1e-3]
def loop(i,n=24):
    P=V0[F[i]]; out=[]
    for a,b in zip(P,np.roll(P,-1,0)): u=np.linspace(0,1,n,endpoint=False)[:,None]; q=a*(1-u)+b*u; out.append(q/np.linalg.norm(q,axis=1,keepdims=True))
    return np.concatenate(out)
q=tl.state(92/24); M4=turn(np.radians(q['tha']),np.radians(q['tw'])); c=np.array(q['cam'],float)
def proj(Q): X=Q@M4; P=st(X); kw=1/(1-X[:,3]); y=np.maximum(P[:,1]-c[1],.05); k=1280*tl.LENS/36/y/360; return np.stack([k*P[:,0],k*P[:,2]],1),y,np.minimum(.017*kw,.022*np.linalg.norm(P-c,axis=1))*k      # half heights, y up
Dr=[proj(loop(i)) for i in door]; far=max(Dr,key=lambda d:d[1].mean()); near=min(Dr,key=lambda d:d[1].mean()); al=[proj(loop(i)) for i in range(720) if inr[i]]
pts=np.concatenate([p[0]+p[0]/np.linalg.norm(p[0],axis=1,keepdims=True)*p[2][:,None] for p in al]).astype(np.float32); hull=cv2.convexHull(pts)[:,0]; r=np.linalg.norm(far[0],axis=1,keepdims=True); hole=far[0]-far[0]/r*far[2][:,None]*.75
def mask(poly,x,y,R): n=4096; m=np.zeros((n,n),np.uint8); cv2.fillPoly(m,[np.round(np.stack([(poly[:,0]/R*.5+.5)*n,(.5-poly[:,1]/R*.5)*n],1)*16).astype(np.int32)],255,cv2.LINE_AA,4); return cv2.remap(m,((x/R*.5+.5)*n-.5).astype(np.float32),((.5-y/R*.5)*n-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)[...,None]/255.
RIM=371/360.; FR=np.linalg.norm(near[0],axis=1).mean(); HI=np.linalg.norm(hole,axis=1).min(); A=.50/FR; B=HI/(RIM*1.045); S=1/(A*B); L=float(np.log(S)); lr=float(np.log(RIM/S*1.0)); N=6144; M=int(round(N*L/2/np.pi)); print('front',FR,'hole',HI,'one level',S,'L',L,'tile',M,N)
if __name__=='__main__':
    v,u=np.meshgrid((np.arange(M)+.5)/M,(np.arange(N)+.5)/N,indexing='ij'); r=np.exp(lr+v*L); x=(r*np.cos(u*2*np.pi)).astype(np.float32); y=(r*np.sin(u*2*np.pi)).astype(np.float32); del u,v
    def band(e0,e1,z): z=np.clip((z-e0)/(e1-e0),0,1); return (z*z*(3-2*z))[...,None]
    xr,yr=x/A,y/A; mx=np.maximum(np.abs(xr)/.55,np.abs(yr)/.41); my=np.maximum(np.abs(xr)/.25,np.abs(yr)/.186); a=mask(hull,xr,yr,1.6); h=mask(hole.astype(np.float32),xr,yr,1.6)
    def level(z):      # z: '' the glass, '_g' the gold alone (the panes out, no sky)
        m={k:mosaic(k+z) for k in('room1','room2','room3','win')}; room=rd(m['room1'],xr,yr); k=band(.9,1.,mx); room=room*k+rd(m['room2'],xr,yr)*(1-k); k=band(.9,1.,my); room=room*k+rd(m['room3'],xr,yr)*(1-k)
        win=rd(m['win'],x,y); ins=rd(m['win'],xr/B,yr/B); lv=((room*(1-h)+ins*h)*a+win*(1-a)).clip(0,255).astype(np.uint8); cv2.imwrite(O+('level_gold.png' if z else 'level.png'),lv); return lv
    lv=level(''); go=level('_g')
    # every pane its own number, for when they go out one after the other: what is not a beam that looks the same with and without glass
    d=np.abs(lv.astype(int)-go).sum(2); beam=((go.max(2)>38)&(d<60)).astype(np.uint8); beam=cv2.morphologyEx(beam,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); n,lab=cv2.connectedComponents(1-beam,connectivity=4); P=np.arange(n)
    def root(i):
        while P[i]!=i: i=P[i]
        return i
    for e,f in((lab[0],lab[-1]),(lab[:,0],lab[:,-1])):
        for i,j in {(i,j) for i,j in zip(e,f) if i and j}: P[max(root(i),root(j))]=min(root(i),root(j))
    P=np.array([root(i) for i in range(n)]); rnd_=np.random.default_rng(5).uniform(0,1,n)[P]; im=(rnd_[lab]*255).astype(np.uint8); im=cv2.dilate(np.where(beam>0,0,im).astype(np.uint8),np.ones((9,9),np.uint8)); cv2.imwrite(O+'pane_id.png',cv2.cvtColor(cv2.medianBlur(im[::2,::2],21),cv2.COLOR_GRAY2BGR)); print('panes',n)
    mp=mosaic('pause'); cv2.imwrite(O+'pause.png',mp[0]); n=1024; R=1.6*A; g=(np.arange(n)+.5)/n*2-1; X,Y=np.meshgrid(g*R/A,-g*R/A); cv2.imwrite(O+'sil.png',cv2.cvtColor((mask(hull,X,Y,1.6)[...,0]*255).astype(np.uint8),cv2.COLOR_GRAY2BGR))
    json.dump(dict(L=L,lr=lr,N=N,sil=[R,R],pause=[mp[2],mp[3]]),open(O+'level.json','w'))
