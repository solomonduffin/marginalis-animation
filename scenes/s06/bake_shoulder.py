"""Run after bake_extra.py: the sleeve of arm.png ends in a rounded shoulder with an ink line and a rim of paper, as a jointed paper puppet's does, not in a straight cut."""
import numpy as np, cv2; from PIL import Image
F='assets/cut/s06/arm.png'; a=np.asarray(Image.open(F).convert('RGBA')).astype(np.float32).copy(); h,w=a.shape[:2]; yy,xx=np.mgrid[:h,:w].astype(np.float32)
cx,cy,rx,ry=172.,96.,101.,91.
d=np.where(yy<cy,(np.hypot((xx-cx)/rx,(yy-cy)/ry)-1)*ry,-99.)      # below 0: inside the shoulder
keep=np.clip(.5-d,0,1); ink=np.clip(1-np.abs(d+8.5)/2.2,0,1)*.82; rim=np.clip((d+6.)/1.2,0,1)
g=np.random.default_rng(6).normal(0,5,(h,w)); g=cv2.GaussianBlur(g.astype(np.float32),(0,0),1.)*2; paper=np.array([206,187,150],np.float32)+g[...,None]
c=a[...,:3]; c=c*(1-ink[...,None])+np.array([38,44,52],np.float32)*ink[...,None]; c=c*(1-rim[...,None])+paper*rim[...,None]; a[...,:3]=c; a[...,3]*=keep
Image.fromarray(a.clip(0,255).astype(np.uint8)).save(F)
