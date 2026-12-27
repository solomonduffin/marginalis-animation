"""the body of the dragon: every pose of his life as a carved slat -> assets/plates/s39/body_*.npz.  python -m kit.gpuq cpu "s39 body" -- .venv/Scripts/python.exe scenes/s39/bake39.py [sheet | front | CHUNK...]"""
import sys,os,numpy as np; sys.path[:0]=['.','scenes/s39']
from PIL import Image; from scipy import ndimage as nd; from skimage import measure; from kit.puppet import Puppet; from life39 import *; import act39 as G; import cv2; cv2.setNumThreads(4)
class D:
    def tex(s,*a): pass
P=Puppet(D(),'assets/cut/fool/motley'); DR='assets/cut/fool/motley/'; H,W=620,520; S0=470./P.h; IM={}; OUT='assets/plates/s39/'
def comp(pose,face,show,y0=0,k=1.):
    M=P.solve(0,0,P.h,pose,jitter=0.); hid=set(); im=Image.new('RGBA',(round(W*k),round(H*k)))
    for g in show: hid|=set(P.rig.get('hides',{}).get(g,()))
    for n in sorted(P.parts,key=lambda n:P.parts[n].get('z',0)):
        p=P.parts[n]
        if n in hid or (p.get('grp') and p['grp'] not in show): continue
        fa=p.get('faces',{}); fn=fa.get(face,p['img']) if fa else p['img']; s=S0*k; A=np.array([[s,0,W*k*.52],[0,s,(H-14)*k+y0*k],[0,0,1]])@M[n]; f=max(1,int(1/np.hypot(*A[:2,0])*.7)); kk=(n,fn,f); I=np.linalg.inv(A)
        if kk not in IM: a=Image.open(DR+fn).convert('RGBA'); IM[kk]=a.reduce(f) if f>1 else a
        I=np.diag([1/f,1/f,1])@I; im.alpha_composite(IM[kk].transform(im.size,Image.AFFINE,tuple(I[:2].ravel()),Image.BICUBIC))
    return im
def pic(x,k=1.):
    """x: slat number, broken inside a slat. Two thirds of the change happen in steps: so one sees and counts his poses"""
    i=math.floor(x); p,dy,h,q=life(i+.5+(x-i-.5)*.30); qq=EDGE[min(max(i,0),NS-1)]; p['head']=(p['head'],0,0,h,h); return comp(p,'curious' if qq>5 else 'calm',show(qq),dy,k)
def carve(a0,a1,cap0,cap1):
    """slats a0..a1 -> mesh. x: slat number"""
    pad=8; X=np.arange(a0*SUB-pad,a1*SUB+pad)/SUB+.5/SUB; vol=np.zeros((len(X),H,W,4),np.uint8)
    for i,x in enumerate(X):
        if (cap0 and x<a0) or (cap1 and x>a1) or x<0 or x>NS: continue
        vol[i]=np.asarray(pic(x))
    al=vol[...,3]; a=al.astype(np.float32)/255.; a=nd.gaussian_filter(a,(1.,1.3,1.3)); a=np.pad(a,1); V,F,_,_=measure.marching_cubes(a,.45,step_size=2 if a1-a0>1 else (2)); g=np.stack([nd.map_coordinates(nd.sobel(a[::2,::2,::2],k),V.T/2,order=1) for k in range(3)],1); V-=1; g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9
    hard=np.stack([nd.binary_erosion(m,iterations=5) for m in al>200]); idx=nd.distance_transform_edt(~hard[:,::2,::2],sampling=(1.5,2,2),return_distances=False,return_indices=True)
    q=V+g*4; q=np.stack([np.clip(np.round(q[:,0]),0,len(X)-1).astype(int),np.clip((q[:,1]/2).round(),0,idx.shape[2]-1).astype(int),np.clip((q[:,2]/2).round(),0,idx.shape[3]-1).astype(int)]); j=idx[:,q[0],q[1],q[2]]; C=vol[j[0],np.minimum(j[1]*2,H-1),np.minimum(j[2]*2,W-1),:3]
    x=(V[:,0]-pad)/SUB+a0; k=np.floor(x).astype(int); rn=np.random.default_rng(7).random((NS+9,3)); fr=x-k; out=(rn[k,0]-.5)*2.6-1.5*np.exp(-(np.minimum(fr,1-fr)/.10)**2)*(.35+1.1*rn[(k+(fr>.5)),1])          # every slat a little prouder or lower than its neighbour, and a joint between them
    V[:,1:]-=g[:,1:]*out[:,None]
    ok=((x[F]>=a0-(.5 if cap0 else .06))&(x[F]<=a1+(.5 if cap1 else .06))).all(1); F=F[ok]; use=np.unique(F); m=np.zeros(len(V),int); m[use]=np.arange(len(use)); V=V[use]; x=x[use]; C=C[use]; F=m[F]
    return dict(x=x.astype(np.float32),X=((V[:,2]-W*.52)/470.).astype(np.float32),Z=((H-14-V[:,1])/470.).astype(np.float32),F=F.astype(np.int32),C=C)
CH=[(FRONT+i*42,min(NS,FRONT+(i+1)*42)) for i in range((NS-FRONT+41)//42)]
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); a=sys.argv[1:]
    if a[:1]==['sheet']:
        ks=np.linspace(2,NS-2,24).astype(int); o=Image.new('RGB',(8*260,3*310),(90,90,90))
        for i,k in enumerate(ks): im=pic(k+.5); im.thumbnail((260,310)); o.paste(im,((i%8)*260,(i//8)*310),im)
        o.save('out/check/s39/life.jpg'); print(NS,CH); sys.exit()
    if a[:1]==['faces']:          # the sharp drawing for the front of each slat that he makes while we look
        for k in range(17):
            im=np.asarray(pic(k+.5,4.)).astype(np.uint8); m=nd.binary_erosion(im[...,3]>200,iterations=4); idx=nd.distance_transform_edt(~m[::2,::2],return_distances=False,return_indices=True)*2; y,x=np.mgrid[:im.shape[0],:im.shape[1]]; jy,jx=idx[0][y//2,x//2],idx[1][y//2,x//2]; o=np.where(m[...,None],im[...,:3],im[jy,jx,:3]); Image.fromarray(o).save(OUT+f'face_{k}.jpg',quality=94)
        print('faces'); sys.exit()
    if a[:1]==['grow']:          # the slats he makes at the end: his hand comes up from one to the next
        d={}; o=Image.new('RGB',(G.NG*260,310),(90,90,90))
        for j in range(G.NG):
            u=(j+1)/G.NG; sg=1 if j%2 else -1; pose=dict(armL=-4+112*u,foreLo=22-6*u,armR=-12,foreR=-14,legL=16*sg*(1-u*.6),legR=-16*sg*(1-u*.6),shinL=8,shinR=8,torso=-2,head=-4,crest=-8,tasL=10,tasR=-6)
            pic=lambda x,k=1.,pose=pose: comp(pose,'delight',('crown','openL'),0,k)
            for n,v in carve(j,j+1,1,1).items(): d[f'{n}{j}']=v
            im=np.asarray(pic(0,4.)).astype(np.uint8); m=nd.binary_erosion(im[...,3]>200,iterations=4); idx=nd.distance_transform_edt(~m[::2,::2],return_distances=False,return_indices=True)*2; y,x=np.mgrid[:im.shape[0],:im.shape[1]]; jy,jx=idx[0][y//2,x//2],idx[1][y//2,x//2]; Image.fromarray(np.where(m[...,None],im[...,:3],im[jy,jx,:3])).save(OUT+f'face_g{j}.jpg',quality=94); im=pic(0); im.thumbnail((260,310)); o.paste(im,(j*260,0),im)
        np.savez(OUT+'grow.npz',**d); o.save('out/check/s39/grow.jpg'); print('grow'); sys.exit()
    if a[:1]==['front']:
        d={}
        for k in range(FRONT):
            for n,v in carve(k,k+1,1,1).items(): d[f'{n}{k}']=v
        np.savez(OUT+'front.npz',**d); print('front',sum(len(d[f'F{k}']) for k in range(FRONT))); sys.exit()
    for c in map(int,a): lo,hi=CH[c]; m=carve(lo,hi,c==0,c==len(CH)-1); np.savez(OUT+f'body_{c}.npz',**m); print(c,lo,hi,m['F'].shape,flush=True)
