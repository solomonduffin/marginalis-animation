"""What stays behind when a thing is lifted out: bare vellum in its shape, a ghost of the pen drawing, and a cut edge that throws a thin shadow."""
import cv2,numpy as np; from PIL import Image
v=np.asarray(Image.open('assets/plates/s15/land_back.jpg').convert('RGB').resize((3072,3072),Image.LANCZOS)).astype('f4')/255
def hole(src,dst,seed,scale=1.):
    a=np.asarray(Image.open(src).convert('RGBA')).astype('f4')/255
    if scale!=1: a=cv2.resize(a,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA)
    h,w=a.shape[:2]; r=np.random.default_rng(seed); y,x=r.integers(0,3072-h),r.integers(0,3072-w); q=v[y:y+h,x:x+w].copy(); al=a[...,3]; k=max(1.,h/300)
    lum=a[...,:3].mean(2); hp=np.clip((cv2.GaussianBlur(lum,(0,0),3*k)-lum)*5.,0,1); q*=(1-.42*hp*al)[...,None]*np.array([1.,.97,.92])      # the underdrawing
    sh=cv2.GaussianBlur(1-np.roll(al,(int(3*k),int(2*k)),(0,1)),(0,0),2.2*k); q*=(1-.62*np.clip(sh,0,1)*al)[...,None]; ed=al-cv2.erode(al,np.ones((3,3)),iterations=max(1,int(k))); q=q*(1-.35*ed[...,None])
    q=q/v.mean((0,1))*np.array([.90,.835,.70]); Image.fromarray((np.dstack([np.clip(q,0,1),al])*255).astype('u1')).save(dst)
W='out/check/reader/w/'; K='assets/cut/s02/'
hole(K+'tree_round.png',W+'h_tree.png',1); hole(K+'sheep1.png',W+'h_sheep.png',2); hole(K+'lamb1.png',W+'h_lamb.png',3)
for n in 'castle patmos cliff july clump_far:clump_c clump_b clump_a'.split():
    a,b=(n.split(':')+[n])[:2]; f={'cliff':'cliff2','july':'hill_c'}.get(b,b); hole(f'assets/plates/s02/{f}.png',W+f'h_{a}.png',7+len(a))
for f in('tree_round','sheep2','lamb1'): print(f,Image.open(K+f+'.png').size)
