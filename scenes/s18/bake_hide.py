"""the skin of the body of scene 10's hellmouth: its own neck, repeated.  assets/cut/s10/hell_up.png + hell_low.png -> assets/cut/s18/hide.png"""
import cv2,numpy as np
a,b=[cv2.imread(f'assets/cut/s10/hell_{n}.png',-1).astype(np.float32) for n in('up','low')]; k=b[...,3:]/255.; c=a[...,:3]*(1-k)+b[...,:3]*k; al=np.maximum(a[...,3],b[...,3])
q=c[90:1225,1140:1320]; m=al[90:1225,1140:1320]; print('holes',(m<250).mean()); bad=(m<250).astype(np.uint8); q=cv2.inpaint(np.clip(q,0,255).astype(np.uint8),bad,5,cv2.INPAINT_TELEA) if bad.any() else q.astype(np.uint8)
t=np.concatenate([q,q[:,::-1]],1); o=np.concatenate([t]*7,1); o=cv2.resize(o,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA); cv2.imwrite('assets/cut/s18/hide.png',o); print(o.shape)
