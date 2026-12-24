"""The Compass with legs that really open and close (for measuring her hand). Same art as assets/cut/fool/compass, brought to the size of the Fool's own h_compass.png. Run from the project root."""
import json,os,numpy as np,cv2
from PIL import Image,ImageDraw
OUT='assets/cut/s13/divider/'; os.makedirs(OUT,exist_ok=True); D='assets/cut/fool/compass/'; K=.4415
for n in('legA','legB','joint'):
    im=np.asarray(Image.open(D+n+'.png').convert('RGBA')).copy(); a=im[...,3]
    if n=='legA': m=Image.new('L',(im.shape[1],im.shape[0]),0); ImageDraw.Draw(m).polygon([(760,0),(800,150),(826,200),(812,250),(858,300),(866,340),(838,470),(1200,470),(1200,0)],fill=255); a[np.asarray(m)>0]=0
    k,l,s,_=cv2.connectedComponentsWithStats((a>90).astype(np.uint8),connectivity=8); big=1+np.argmax(s[1:,4]); keep=cv2.dilate((l==big).astype(np.uint8),np.ones((5,5),np.uint8)); im[...,3]=a*keep
    q=im.astype(np.float32); q[...,:3]*=q[...,3:]/255; w,h=round(im.shape[1]*K),round(im.shape[0]*K); q=cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA); q[...,:3]/=np.maximum(q[...,3:]/255,1e-3); Image.fromarray(np.clip(q,0,255).astype(np.uint8),'RGBA').save(OUT+n+'.png'); print(n,w,h)
