"""the page with the hole he came out of: the outline of his drawing. hole.py out.png x(0..1) [pose json]"""
import sys,json,numpy as np; sys.path[:0]=['.','out/check/dim']
from PIL import Image; from scipy import ndimage as nd; from prep_worm import comp
W,H=3200,1800; k=H/1.8; out=sys.argv[1]; cx=float(sys.argv[2]); size=float(sys.argv[3]) if len(sys.argv)>3 else .98
pz=dict(torso=-7,head=-9,crest=8,armL=84,foreLo=74,armR=-10,foreR=-6,legL=-30,shinL=44,legR=6,shinR=2,tasL=8,tasR=-6,tasB=14)
im=comp(pz,'shock',('crown','openL'),k=4); a=np.asarray(im.getchannel('A')); ys,xs=np.where(a>120); im=Image.fromarray(a[ys.min():ys.max()+1,xs.min():xs.max()+1]); h=round(size*k); im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
sil=np.zeros((H,W),np.float32); x0=round(cx*W-im.width/2); y0=H-round(.035*k)-h; sil[y0:y0+h,x0:x0+im.width]=np.asarray(im)/255.; rng=np.random.default_rng(2); sil=nd.gaussian_filter(sil,5)+nd.zoom(rng.normal(size=(H//10,W//10)),10,order=1)*.05>.45; lab,n=nd.label(sil); sz=nd.sum(sil,lab,range(1,n+1)); sil=lab==1+np.argmax(sz)
A=np.asarray(Image.open('assets/plates/s01/vel_a.jpg').convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32); d=nd.distance_transform_edt(~sil); yy=np.arange(H)[:,None]
for y in range(150,1700,96): A*=1-.24*np.exp(-((yy-y-3*np.sin(np.arange(W)/900+y))/1.7)**2)[...,None]
rim=np.exp(-d/5.); A=A*(1-.55*np.exp(-(d/22.))[...,None]*.5); torn=(d<5+4*nd.zoom(rng.normal(size=(H//16+1,W//16+1)),16,order=1)[:H,:W])[...,None]; A=np.where(torn,A*.38+np.array([226,206,166.])*.68,A); A*=(1-.75*np.exp(-d/1.6))[...,None]
Image.fromarray(np.dstack([A.clip(0,255),np.where(sil,0,255)]).astype(np.uint8)).save(out); print(out,sil.mean())
