"""the globe: a page of a book rolled into a ball. Two painted ivy borders run round it, between them the bare ruled vellum on which he has lived -> assets/plates/s39/globe.jpg, globe_gold.png"""
import numpy as np,cv2,os; cv2.setNumThreads(4)
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
PX=400; LAP=2*np.pi*4.4; W=int(LAP*PX)//8*8; H=8*PX; rng=np.random.default_rng(3)          # 8 units from north to south, the middle is the equator
P=np.asarray(Image.open('assets/plates/s01/page_ivy.png').convert('RGB')).astype(np.float32); vel=P[760:2130,960:3440]          # bare vellum of our own page
mean=vel.reshape(-1,3).mean(0); vel=vel*(np.array((226,207,172),np.float32)/mean)*(mean/cv2.GaussianBlur(vel,(0,0),160)); vel=np.concatenate([vel,vel[:,::-1]],1); vel=np.concatenate([vel,vel[::-1]],0)
n=max(1,round(W/vel.shape[1])); vel=cv2.resize(vel,(W//n,int(vel.shape[0]*W/n/vel.shape[1])),interpolation=cv2.INTER_LANCZOS4); vel=np.tile(vel,(H//vel.shape[0]+1,n,1))[:H]; out=np.zeros((H,W,3),np.float32); out[:,:vel.shape[1]]=vel[:,:W]
# clouds of age: darker towards the poles, brown patches
def cloud(s,seed): r=np.random.default_rng(seed).normal(size=(H//s+2,W//s)).astype(np.float32); r=np.concatenate([r]*3,1); r=cv2.resize(cv2.GaussianBlur(r,(0,0),1.2),(3*W,(H//s+2)*s),interpolation=cv2.INTER_CUBIC)[:H,W:2*W]; return r/r.std()
age=.55*cloud(400,1)+.45*cloud(130,2); y=(np.arange(H)+.5)/PX-4; ed=np.clip((np.abs(y)-2.7)/1.3,0,1)[:,None]; k=np.clip(.10+.10*age+.55*ed,0,.75)[...,None]; out=out*(1-k)+out*np.array((.70,.52,.34),np.float32)*k
# ruling: faint brown lines along his way, pricks at the edge
for yy in np.arange(-.80,.81,.20): i=int((yy+4)*PX); w=.30+.18*cv2.GaussianBlur(rng.normal(size=(1,W)).astype(np.float32),(0,0),60)*20; out[i:i+2]*=1-np.clip(w,.05,.5)[...,None]*np.array((.35,.52,.60),np.float32)
# the borders
B=np.asarray(Image.open('assets/plates/s17/border17.png').convert('RGBA')).astype(np.float32); S=B[60:662,850:3290]; S=np.concatenate([S,S[:,::-1]],1); m=round(W/(S.shape[1]*PX/345.)); tw=W//m; th=int(S.shape[0]*tw/S.shape[1]); S=cv2.resize(S,(tw,th),interpolation=cv2.INTER_LANCZOS4); S=np.clip(S+.6*(S-cv2.GaussianBlur(S,(0,0),1.5)),0,255); S=np.tile(S,(1,m,1)); print('border',S.shape,'units high',th/PX,'tiles',m)
gold=np.zeros((H,W),np.float32)
def lay(T,y0):
    a=T[...,3:]/255; s=slice(y0,y0+len(T)); sh=cv2.GaussianBlur(a[...,0],(0,0),3)[...,None]; w=T.shape[1]; out[s,:w]=out[s,:w]*(1-.12*sh); out[s,:w]=out[s,:w]*(1-a)+T[...,:3]*a; r,g,b=[T[...,i] for i in range(3)]; gold[s,:w]=np.clip((r-b-70)/50,0,1)*np.clip((g-b-45)/40,0,1)*np.clip((r-105)/40,0,1)*a[...,0]
lay(S,int((4-.98)*PX)-th); lay(np.roll(S[::-1],tw//4,1),int((4+.98)*PX))          # north: the frame line is at its lower edge
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save('assets/plates/s39/globe.jpg',quality=93); Image.fromarray((gold*255).astype(np.uint8)).save('assets/plates/s39/globe_gold.png')
a=Image.fromarray(np.clip(out[:,:W//3],0,255).astype(np.uint8)); a.thumbnail((1900,1900)); a.save('out/check/s39/globe.jpg'); print(W,H)
