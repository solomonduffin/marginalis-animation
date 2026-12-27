"""s26: the good valley as it lies in the pupil of the winged eye: .venv/Scripts/python.exe scenes/s26/bake_pupil.py -> assets/cut/s26/pupil.png (after bake_below.py)"""
import os,cv2,numpy as np; os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
a=cv2.imread('assets/plates/s26/below.jpg'); h,w=a.shape[:2]; s=int(h*.92); y0=(h-s)//2; x0=(w-s)//2; c=cv2.resize(a[y0:y0+s,x0:x0+s],(700,700),interpolation=cv2.INTER_AREA).astype(np.float32)
Y,X=np.mgrid[0:700,0:700]; r=np.hypot(X-350,Y-350)/350; al=np.clip((1-r)*60,0,1); c*=(1.12-.75*np.clip((r-.55)/.45,0,1)**2)[...,None]; g=np.exp(-(((X-215)/60)**2+((Y-190)/42)**2)*1.6)[...,None]; c=c*(1-.8*g)+255*.8*g
cv2.imwrite('assets/cut/s26/pupil.png',np.dstack([c.clip(0,255),al*255]).astype(np.uint8))
