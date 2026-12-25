"""critique 1, round 2: horse1c = horse1b without the hard dashes on the added hind part and without the pale step under the belly. python scenes/s21/bake9.py"""
import json,numpy as np,cv2; from PIL import Image
C='assets/cut/s21/'; rd=lambda n: np.asarray(Image.open(C+n+'.png').convert('RGBA')).astype(np.float32)
b=rd('horse1b'); a=rd('horse1'); j=json.load(open(C+'horse1b.json')); H,W=b.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Y=xx+j['x'],yy+j['y']
real=np.zeros((H,W),np.float32); real[:a.shape[0],:a.shape[1]]=a[...,3]/255; real=cv2.erode(real,np.ones((5,5)))
rgb=b[...,:3].copy(); al=(b[...,3:]/255); new=np.clip((X-497)/4,0,1)*(1-cv2.GaussianBlur(real,(0,0),1.2))       # what was added behind the coat
strap=cv2.GaussianBlur(cv2.dilate(((rgb[...,0]-rgb[...,2])>42).astype(np.float32),np.ones((5,5))),(0,0),.8)
w=al*(1-strap[...,None])+1e-4; g=cv2.GaussianBlur(rgb*w,(0,0),7)/cv2.GaussianBlur(w,(0,0),7)[...,None]; d=np.clip(rgb-g,-6,9); m=(new*(1-strap))[...,None]; rgb=rgb*(1-m)+(g+d)*m
# the belly runs on below the painted edge (y 613) with its own fur, to and fro over a few rows; one even shade turns it under, down to the wall
y0=611-j['y']; src=rgb.copy(); g2=cv2.GaussianBlur(src,(0,0),5); at=np.clip((X-498)/8,0,1)[...,None]
for k in range(0,H-y0):
    n=k%36; n=n if n<18 else 35-n; tone=np.broadcast_to(np.median(src[y0-16:y0-2,508-j['x']:560-j['x']].reshape(-1,3),0),(W,3)); u=at[y0+k]*min(1.,(k+1)/3.); rgb[y0+k]=rgb[y0+k]*(1-u)+(tone*.6+.4*g2[y0-3]+(src[y0-2-n]-g2[y0-2-n])*.6)*u
q=np.clip((Y-588)/52.,0,1); rgb*=1-.40*(q*q*(3-2*q))[...,None]*at
# the belly line rises towards the foreleg; under it one sees the roadway, not a square block
low=616+np.where(X>503,(np.clip(X-503,0,None)/70.)**1.5*34,0); cut=1-np.clip((Y-low)/2.5+.5,0,1)*np.clip((X-499)/3,0,1); b[...,3]*=cut; e=np.clip(1-np.abs(Y-low+3)/3.5,0,1)*(X>501)*(X<590); rgb=rgb*(1-e[...,None]*.35)+np.array([74,66,60.])*e[...,None]*.35
Image.fromarray(np.clip(np.dstack([rgb,b[...,3]]),0,255).astype(np.uint8)).save(C+'horse1c.png'); json.dump(j,open(C+'horse1c.json','w')); print('horse1c',W,H)
