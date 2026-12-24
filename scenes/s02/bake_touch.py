"""Last touch, 24 Dec 06:23: the poet in the blue coat of scenes 08 and 18 (assets/cut/s02/cast5/poet). The same parts as the shared rig (assets/cut/cast/poet_rig, which scenes 08 and 18 use), not dyed,
only with the thin cut edge of this scene; the raised sleeve that holds the book in front of his face is sewn again from the blue cloth.   python bake_touch.py"""
import os,sys,json,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bakelib import *; from bake_r3 import thin; import bake_r7
A='assets/cut/cast/poet_rig/'; B='assets/cut/s02/cast4/poet/'; D='assets/cut/s02/cast5/poet/'
os.makedirs(D,exist_ok=True); shutil.copy(B+'rig.json',D+'rig.json')
for f in('torso','armL','foreR','legL','legR','head','book'): save(D+f+'.png',thin(src(A+f+'.png'),13,.42))
bake_r7.poet(D,rimc=(22,28,50),crease=(22,40,78))
# the raised sleeve, matched to the coat beside it: as deep a blue as the coat, a painted (not a ruled) outline that swells and falls in like cloth, the light brush lines of his other sleeve; no scrap of cloth between his fingers
import numpy as np,cv2; from bake_r3 import noise
a=src(D+'armUp.png'); L=src(D+'armL.png'); h,w=a.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32)
c=a[...,:3]; blue=np.clip((c[...,2]-c[...,0]-24)/20,0,1); hand=np.clip((372-Y)/6,0,1); m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32([[190,250],[270,250],[270,308],[236,300],[214,284]])],255); a[...,3]*=(1-blue*hand*(Y<338))*(1-cv2.GaussianBlur(m,(0,0),1.)/255.)          # the scrap
sl=np.clip((Y-388)/40,0,1); amp=9.*sl; n1,n2=[cv2.GaussianBlur(np.random.RandomState(s).randn(h,w).astype(np.float32),(0,0),24) for s in(5,8)]; n1/=np.abs(n1).max(); n2/=np.abs(n2).max(); pm=a.copy(); pm[...,:3]*=pm[...,3:]/255; pm=cv2.remap(pm,X+n1*amp*1.6,Y+n2*amp*1.6,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); pm=np.clip(pm,0,255); a=pm.copy(); a[...,:3]=np.where(pm[...,3:]>1,pm[...,:3]*255/np.maximum(pm[...,3:],1),0)
c=a[...,:3]; g=cv2.GaussianBlur(L[...,:3],(0,0),1.); hi=np.clip((g-cv2.GaussianBlur(g,(0,0),9)).mean(-1),0,60); hi*=np.clip((L[...,2]-L[...,0]-30)/20,0,1)*(cv2.erode((L[...,3]>250).astype(np.uint8),np.ones((25,25)))>0); M=cv2.getRotationMatrix2D((float(L.shape[1])*.6,float(L.shape[0])*.4),152,1.05); M[:,2]+=np.array([262-L.shape[1]*.6,560-L.shape[0]*.4]); hi=cv2.warpAffine(hi.astype(np.float32),M,(w,h))
cl=np.clip((c[...,2]-c[...,0]-24)/24,0,1)*sl; k=.80+.07*n1; c=c*(1-cl[...,None])+(c*k[...,None]*np.array([.92,1.,.98])+hi[...,None]*np.array([1.2,1.5,1.5]))*cl[...,None]; ln=np.clip((62-c.mean(-1))/24,0,1)*sl*.55; c=c*(1-ln[...,None])+np.array([30.,66.,112.])*ln[...,None]; a[...,:3]=np.clip(c,0,255); save(D+'armUp.png',a)          # ln: the outline as soft as the coat's own
