"""Version 2: the camera is closer to the palace window now. window3.png is window2.png at twice its size with the stair-steps of its lines rounded (blurred, then sharpened), and the grain of the paper put back."""
import cv2,numpy as np
from PIL import Image
cv2.setNumThreads(4); a=np.asarray(Image.open('assets/cut/s08/window2.png').convert('RGBA')); b=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); m=cv2.merge([cv2.medianBlur(c,5) for c in cv2.split(b)]).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),2.9); m=m+(m-cv2.GaussianBlur(m,(0,0),6))*1.5
g=b.astype(np.float32)-cv2.GaussianBlur(b.astype(np.float32),(0,0),3); lum=np.clip(g[...,:3].mean(-1,keepdims=True),-16,16); m[...,:3]+=lum*.55+np.random.default_rng(3).normal(0,3.2,lum.shape)
Image.fromarray(m.clip(0,255).astype(np.uint8)).save('assets/cut/s08/window3.png',compress_level=2); print(a.shape,m.shape)
