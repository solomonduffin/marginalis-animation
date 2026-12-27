"""the back of his hood without the skin-coloured half (from behind it read as a face without features): ochre cloth, a seam with stitches down the middle. python scenes/s30/bake_hood.py -> assets/cut/s30/hoodback.png"""
import numpy as np,os
from PIL import Image,ImageFilter
a=np.asarray(Image.open('assets/cut/s02/fool_back/head.png').convert('RGBA')).astype(np.float32)/255; h,w=a.shape[:2]; c=a[...,:3]; y,x=np.mgrid[0:h,0:w].astype(np.float32)
xs=np.interp(np.arange(h),[0,h],[.505*w,.525*w])[:,None]; lum=c.mean(-1,keepdims=True); inside=np.asarray(Image.fromarray((a[...,3]*255).astype(np.uint8)).filter(ImageFilter.MinFilter(25)).filter(ImageFilter.MinFilter(25)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32)/255
skin=((c[...,0]>c[...,2]+.02)&(x>xs-.05*w)&(y<.93*h)).astype(np.float32)[...,None]*np.clip(inside*1.6,0,1)[...,None]
o=lum*np.array([.86,.50,.15],np.float32); c=c*(1-skin)+o*skin
round_=1-.45*np.clip(np.abs(x-xs)/(.33*w),0,1)**2.2; c=c*round_[...,None]*np.array([.98,.98,1.0])
seam=np.exp(-((x-xs)/(w*.010))**2)*inside; c=c*(1-.85*seam[...,None])
st=(np.exp(-((((y/h*15)%1)-.5)/.13)**2)*(np.abs(x-xs)<w*.036))*inside*((y>.18*h)&(y<.86*h)); c=c*(1-st[...,None])+np.array([.93,.80,.50])*st[...,None]
os.makedirs('assets/cut/s30',exist_ok=True); Image.fromarray((np.clip(np.dstack([c,a[...,3]]),0,1)*255).astype(np.uint8)).save('assets/cut/s30/hoodback.png')
