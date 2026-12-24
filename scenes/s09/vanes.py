"""two small crosses on spires of the printed town become weathervanes, copied from the next spire. Run once: python scenes/s09/vanes.py (it starts from out/versions/s09_last0/city_r_s.png)"""
import cv2,numpy as np
a=cv2.imread('out/versions/s09_last0/city_r_s.png',cv2.IMREAD_UNCHANGED); k=1980/1900; q=lambda v:int(round(v*k))
f=a[q(412):q(456),q(1190):q(1240)].copy(); px=q(1230)-q(1190)                         # flag, and where its pole stands
for x,ball,y0,x0,x1 in ((1015,434,390,996,1032),(955,543,500,934,972)):
    b=q(ball)-q(8); a[q(y0):b,q(x0):q(x1)]=0; h=f.shape[0]; t=a[b-h:b,q(x)-px:q(x)-px+f.shape[1]]; m=f[...,3:]/255.; t[:]=(f*m+t*(1-m)).astype(np.uint8); t[...,3]=np.maximum(t[...,3],f[...,3])
cv2.imwrite('assets/cut/s09/city_r_s.png',a)
