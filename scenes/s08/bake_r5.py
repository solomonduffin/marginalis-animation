"""last round: the pale line on the feet of the red-hooded man in his new poses (y0-y4). Run after `bake_folk.py crowd vil_redhood_y0,...`"""
import cv2,numpy as np,glob; from PIL import Image
C='assets/cut/s08/bk/'; ld=lambda p:np.asarray(Image.open(p).convert('RGBA')).copy()
def feet(p):
    a=ld(p); h=a.shape[0]; al=(a[...,3]>120).astype(np.uint8); al=cv2.copyMakeBorder(al,1,1,1,1,cv2.BORDER_CONSTANT); d=cv2.distanceTransform(al,cv2.DIST_L2,5)[1:-1,1:-1]; c=a[...,:3].astype(np.int32); mx,mn=c.max(-1),c.min(-1); m=((mn>105)&(mx-mn<92)&(d<15)&(np.arange(h)[:,None]>h*.70)).astype(np.float32); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),.9)[...,None]*.92; a[...,:3]=np.clip(c*(1-m)+np.array([62,36,26])*m,0,255); Image.fromarray(a).save(p,compress_level=1)
for i in range(5): feet(C+f'vil_redhood_y{i}.png')
