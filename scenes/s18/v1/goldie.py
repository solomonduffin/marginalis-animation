"""bakes two small things, run once: the little gold angel of scene 13 at small size with a sleeping face, and the daisy of scene 8 in two layers (stalk under the thread, flower over it). Reads assets/cut/s13/little_gold and assets/cut/s08/flower.png."""
import json,os,shutil,sys; sys.path[:0]=['scenes/s18']
import numpy as np, cv2, mini
from PIL import Image
T='assets/cut/s18/_goldsrc/little_gold/'; shutil.copytree('assets/cut/s13/little_gold',T,dirs_exist_ok=True)
h=cv2.imread(T+'head.png',-1).astype(np.float32)
# closed eye: skin from the cheek below, softly set in, then one curved lid line and three lashes
ex,ey=63,170; m=np.zeros(h.shape[:2],np.float32); cv2.ellipse(m,(ex+1,ey-1),(20,13),18,0,360,1.,-1); m=cv2.GaussianBlur(m,(0,0),3.2)[...,None]
sk=cv2.GaussianBlur(np.roll(h[...,:3],-34,axis=0),(0,0),2.0); sk=sk*np.array([1.,1.02,1.03],np.float32); h[...,:3]=h[...,:3]*(1-m)+sk*m
big=np.zeros((h.shape[0]*4,h.shape[1]*4),np.uint8); cv2.ellipse(big,(ex*4+4,ey*4-22),(17*4,10*4),16,12,168,255,9,cv2.LINE_AA)
for a in(150,128,104): q=np.deg2rad(a); c,s=np.cos(np.deg2rad(16)),np.sin(np.deg2rad(16)); x,y=68*np.cos(q),40*np.sin(q); X,Y=x*c-y*s+ex*4+4,x*s+y*c+ey*4-22; cv2.line(big,(int(X),int(Y)),(int(X-14),int(Y+20)),255,5,cv2.LINE_AA)
l=(cv2.resize(big,(h.shape[1],h.shape[0]),interpolation=cv2.INTER_AREA)/255.*.88)[...,None]; h[...,:3]=h[...,:3]*(1-l)+np.array([26,38,62],np.float32)*l
cv2.imwrite(T+'head_sleep.png',h.clip(0,255).astype(np.uint8)); r=json.load(open(T+'rig.json')); r['parts']['head']['faces']=dict(calm='head.png',sleep='head_sleep.png'); json.dump(r,open(T+'rig.json','w'))
mini.SRC='assets/cut/s18/_goldsrc/'; mini.H['little_gold']=820; print(mini.one('little_gold')); shutil.rmtree('assets/cut/s18/_goldsrc')
f=cv2.imread('assets/cut/s08/flower.png',-1).astype(np.float32); k=.42; f[...,:3]*=f[...,3:]/255; f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); H,W=f.shape[:2]; yy,xx=np.mgrid[0:H,0:W]
cx,cy,rr=205*k,150*k,138*k; hd=np.clip((rr-np.hypot(xx-cx,yy-cy))/1.5+.5,0,1); green=f[...,1]-f[...,2]; g=hd*(1-np.clip((green-12)/10,0,1)*(np.hypot(xx-cx,yy-cy)>90*k)); 
top=f*g[...,None]
for a,n in((f,'daisy'),(top,'daisy_top')):
    a=a.copy(); a[...,:3]/=np.maximum(a[...,3:],1e-3)/255; cv2.imwrite(f'assets/cut/s18/{n}.png',a.clip(0,255).astype(np.uint8))
print(W,H,cx,cy)
