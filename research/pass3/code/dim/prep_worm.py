"""all moments of a walk as one solid. z of the volume = time."""
import sys,numpy as np; sys.path[:0]=['.','out/check/dim']
from PIL import Image; from scipy import ndimage as nd; from skimage import measure; from prep_fool import P,DR
import kit.motion as K
H,W=420,300; S0=350./P.h; IM={}
def pic(n,fn,sc):
    k=(n,fn,round(sc,4))
    if k not in IM: a=Image.open(DR+fn).convert('RGBA'); IM[k]=a
    return IM[k]
def comp(pose,face,show,flip=False,k=1.,y0=0):
    M=P.solve(0,0,P.h,pose,jitter=0.); hid=set(); im=Image.new('RGBA',(round(W*k),round(H*k)))
    for g in show: hid|=set(P.rig.get('hides',{}).get(g,()))
    for n in sorted(P.parts,key=lambda n:P.parts[n].get('z',0)):
        p=P.parts[n]
        if n in hid or (p.get('grp') and p['grp'] not in show): continue
        fa=p.get('faces',{}); a=pic(n,fa.get(face,p['img']) if fa else p['img'],1); s=S0*k; A=np.array([[s,0,W*k*.52],[0,s,(H-14)*k+y0*k],[0,0,1]])@M[n]; I=np.linalg.inv(A); f=max(1,int(1/np.hypot(*A[:2,0])*.7)); kk=(n,a.size,f)
        if f>1:
            if kk not in IM: IM[kk]=a.reduce(f)
            a=IM[kk]; I=np.diag([1/f,1/f,1])@I
        im.alpha_composite(a.transform(im.size,Image.AFFINE,tuple(I[:2].ravel()),Image.BICUBIC))
    return im
def pose(u):   # u: seconds of his life, smooth
    a=2*np.pi*u*.9; s=np.sin(a); c=np.cos(a); hop=max(0,np.sin(2*np.pi*u*.225))**2
    return dict(legL=30*s,legR=-30*s,shinL=22*max(0,-c)+6,shinR=22*max(0,c)+6,armL=-30*s+18+70*hop,armR=30*s-18-70*hop,foreL=22+15*c,foreR=-24-12*c,torso=4*c,head=-5*c+8*np.sin(a*.31),crest=16*np.sin(a-.8),tasL=18*np.sin(a-.9),tasR=18*np.sin(a-1.1),tasA=20*np.sin(a-1),tasB=20*np.sin(a-.7),tasC=16*np.sin(a-1),tasD=16*np.sin(a-1.2)),-26*hop-5*abs(c)
if __name__=='__main__':
    Nt=640; T=7.0; vol=np.zeros((Nt,H,W,4),np.uint8)
    for i in range(Nt): p,dy=pose(i/Nt*T); vol[i]=np.asarray(comp(p,'curious',(),y0=dy))
    p,dy=pose(0); comp(p,'curious',(),k=4,y0=dy).save('out/check/dim/worm_front.png')
    a=nd.gaussian_filter(vol[...,3].astype(np.float32)/255.,(1.2,1.,1.)); a=np.pad(a,1); V,F,_,_=measure.marching_cubes(a,.45,step_size=2); V-=1; print(V.shape,F.shape)
    A=(vol[...,3:]>250).astype(np.float32); g=(2.5,1.,1.); w=nd.gaussian_filter(A[...,0],g); vol=np.stack([nd.gaussian_filter(vol[...,c]*A[...,0],g)/np.maximum(w,1e-3) for c in range(3)],-1); A=w
    ins=A>.55; idx=nd.distance_transform_edt(~ins[::2,::2,::2],return_distances=False,return_indices=True); q=np.clip((V/2).round().astype(int),0,np.array(idx.shape[1:])-1); j=idx[:,q[:,0],q[:,1],q[:,2]]*2; C=vol[j[0],j[1],j[2],:3]/255.
    np.savez('out/check/dim/worm.npz',V=V.astype(np.float32),F=F.astype(np.int32),C=C.astype(np.float32),Nt=Nt,H=H,W=W)
