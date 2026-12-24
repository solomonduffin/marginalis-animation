"""tree_may_r of scene 2 is cut straight on its right side (the edge of the painted page). Its good left half, turned over and bent a little, becomes the right half."""
import numpy as np, cv2; from PIL import Image
a=np.asarray(Image.open('assets/cut/s02/tree_may_r.png').convert('RGBA')).astype(np.float32); H,W=a.shape[:2]; a[...,:3]*=a[...,3:]/255; X=287; W2=int(X*1.93)
yy,xx=np.mgrid[:H,:W2].astype(np.float32); u=np.clip((xx-X)/X,0,1); r=np.maximum(xx-X,0); crown=np.clip((600-yy)/60,0,1)
sx=np.where(xx<X,xx,X-r*1.08-7*np.sin(yy/47)*u); sy=np.where(xx<X,yy,yy-crown*(46*u*u+9*np.sin(xx/31)*u))
o=cv2.remap(a,sx,sy,cv2.INTER_LINEAR,borderValue=(0,0,0,0)); t=(yy>585)&(xx>X-34)&(xx<X+40); o[t]=a[yy[t].astype(int),np.minimum(xx[t].astype(int),W-1)]      # the trunk stays as painted
o[...,:3]*=1-.10*u[...,None]; al=o[...,3:]; o[...,:3]=o[...,:3]/np.maximum(al/255,1e-3); Image.fromarray(o.clip(0,255).astype(np.uint8)).save('assets/cut/s06/maytree.png'); print(o.shape)
