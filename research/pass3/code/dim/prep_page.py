import sys,numpy as np; sys.path[:0]=['.','out/check/dim']
from PIL import Image,ImageFilter; from scipy import ndimage as nd; from prep_fool import P,DR
Pz=dict(torso=-3,head=-6,crest=8,armL=48,foreLo=62,armR=-30,foreR=-38,legL=10,shinL=-3,legR=-9,shinR=4,tasL=8,tasR=-6,tasB=14)
z=np.load('out/check/dim/fool3d.npz'); W,H=2560,1440; k=H/1.8      # px per unit
sil=np.zeros((H,W),np.float32); lo=min(z[f'{n}_f_V'][:,2].min() for n in z['names']); allx=np.concatenate([z[f'{n}_f_V'][:,0] for n in z['names']]); cx=(allx.min()+allx.max())/2; OX=float(__import__('os').environ.get('OX','.50'))
for n in z['names']:
    V=z[f'{n}_f_V'].copy(); F=z[f'{n}_f_F']; import cv2; p=np.stack([(V[:,0]-cx+OX+1.6)*k,H-(V[:,2]-lo+.18)*k],1).astype(np.int32); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,list(p[F]),255); sil=np.maximum(sil,m/255.)
sil=nd.gaussian_filter(sil,2)>.5; sil=nd.binary_dilation(sil,iterations=4)
pg=Image.open('assets/plates/s01/vel_a.jpg').convert('RGB').resize((W,H),Image.LANCZOS); A=np.asarray(pg).astype(np.float32)
d=nd.distance_transform_edt(~sil); A*=(1-.55*np.exp(-d/5.))[...,None]
# pencil lines and a frame of leaves would be here; ruled lines
yy=np.arange(H)[:,None]
for y in range(180,1320,95): A*=1-.16*np.exp(-((yy-y)/1.6)**2)[...,None]
Image.fromarray(np.dstack([A.clip(0,255),np.where(sil,0,255)]).astype(np.uint8)).save('out/check/dim/page_hole.png')
f=np.asarray(Image.open('assets/plates/s01/vel_a.jpg').convert('RGB').resize((2048,2048),Image.LANCZOS)).astype(np.float32)*.82; Image.fromarray(f.clip(0,255).astype(np.uint8)).save('out/check/dim/floor.png')
