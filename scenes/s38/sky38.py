"""s38: a wide piece of the painted night for the wall, without mirrored star patterns. -> assets/plates/s38/night.jpg (3840 x 1620, the middle 1920 x 1080 is sky.png)"""
import cv2,numpy as np
a=cv2.imread('assets/plates/s38/sky.png').astype(np.float32); r=a[::-1,::-1]; f=a[:,::-1]
H,W=1080,1920; C=np.zeros((1620,3840,3),np.float32); Z=np.zeros((1620,3840,1),np.float32)+1e-4
def put(p,x,y):
    h,w=p.shape[:2]; m=np.minimum(np.minimum.outer(np.minimum(np.arange(h),np.arange(h)[::-1]),np.full(w,1e9)),np.minimum(np.arange(w),np.arange(w)[::-1])[None]); m=(np.clip((m+1)/70,0,1)**2)[...,None]
    y0,x0=max(0,-y),max(0,-x); y1,x1=min(h,1620-y),min(w,3840-x); q,k=p[y0:y1,x0:x1],m[y0:y1,x0:x1]; s=np.s_[y+y0:y+y1,x+x0:x+x1]; old=Z[s]; C[s]=C[s]*(1-k)+q*k; Z[s]=np.maximum(Z[s],k)
C[:]=np.median(a.reshape(-1,3),0)
for p,x,y in((r[:,300:],-560,480),(f[200:,:1500],2760,700),(r[:900],-300,-330),(f[:,200:],1180,-560),(r[100:,:1400],2700,-260),(a,960,540)): put(p,x,y)
cv2.imwrite('assets/plates/s38/night.jpg',np.clip(C,0,255).astype(np.uint8),[1,95]); print('ok')
