"""all moments of his walk as one solid, one period that can be laid end to end -> days.npz"""
import sys,numpy as np; sys.path[:0]=['.','out/check/dim','out/check/solid']
from PIL import Image; from scipy import ndimage as nd; from skimage import measure; import prep_worm as W0
from geo import vnormals
W0.S0=470./W0.P.h; W0.H,W0.W=590,460; H,W=590,460; T=4/.9; Nt=416
def pose(u):
    a=2*np.pi*u*.9; s=np.sin(a); c=np.cos(a); hop=max(0,np.sin(2*np.pi*u*.225))**2; w=np.sin(2*np.pi*u*.225)
    return dict(legL=30*s,legR=-30*s,shinL=22*max(0,-c)+6,shinR=22*max(0,c)+6,armL=-26*s+14+64*hop,armR=26*s-14-64*hop,foreL=18+14*c,foreR=-20-12*c,torso=4*c+2*w,head=-5*c+7*w,crest=16*np.sin(a-.8),tasL=18*np.sin(a-.9),tasR=18*np.sin(a-1.1),tasA=20*np.sin(a-1),tasB=20*np.sin(a-.7),tasC=16*np.sin(a-1),tasD=16*np.sin(a-1.2)),-34*hop-6*abs(c)
vol=np.zeros((Nt,H,W,4),np.uint8)
for i in range(Nt): p,dy=pose(i/Nt*T); vol[i]=np.asarray(W0.comp(p,'curious',('crown',),y0=dy))
print('drawn',flush=True); al=vol[...,3]
a=np.concatenate([al[-8:],al,al[:9]]).astype(np.float32)/255.; a=nd.gaussian_filter(a,(1.6,1.3,1.3)); a=np.pad(a,((0,0),(1,1),(1,1))); V,F,_,_=measure.marching_cubes(a,.45,step_size=2); V-=[8,1,1]
n=vnormals(V,F); g=np.stack([nd.map_coordinates(nd.sobel(a[::2,::2,::2],k),(V+[8,1,1]).T/2,order=1) for k in range(3)],1); g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9        # g points inwards
idx=nd.distance_transform_edt(np.stack([nd.binary_erosion(m,iterations=5) for m in al>200])[::1,::2,::2]==0,sampling=(1.5,2,2),return_distances=False,return_indices=True)
q=V+g*4; q=np.stack([np.mod(np.round(q[:,0]),Nt).astype(int),np.clip((q[:,1]/2).round(),0,idx.shape[2]-1).astype(int),np.clip((q[:,2]/2).round(),0,idx.shape[3]-1).astype(int)]); j=idx[:,q[0],q[1],q[2]]; C=vol[j[0],np.minimum(j[1]*2,H-1),np.minimum(j[2]*2,W-1),:3]/255.
V=V-g*(1.1*np.cos(2*np.pi*V[:,:1]/Nt*36))            # eight poses a second: each one a carved slat
ok=((V[F][:,:,0]>=-2.6)&(V[F][:,:,0]<=Nt+2.6)).all(1); F=F[ok]
np.savez('out/check/solid/days.npz',V=V.astype(np.float32),F=F.astype(np.int32),C=C.astype(np.float32),Nt=Nt,H=H,W=W,S=470.,T=T); print(V.shape,F.shape)
