"""grid look: g.py src out x0 y0 x1 y1 zoom step"""
import sys,cv2,numpy as np
src,out=sys.argv[1:3]; x0,y0,x1,y1=map(int,sys.argv[3:7]); z=float(sys.argv[7]); st=int(sys.argv[8])
a=cv2.imread(src,cv2.IMREAD_UNCHANGED)
if a.shape[2]==4: k=a[...,3:]/255.; a=(a[...,:3]*k+np.array([140,112,122])*(1-k)).astype(np.uint8)
c=cv2.resize(a[y0:y1,x0:x1],None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)
for x in range((x0//st+1)*st,x1,st): X=int((x-x0)*z); cv2.line(c,(X,0),(X,c.shape[0]),(255,255,255),1); cv2.putText(c,str(x),(X+2,12),0,.42,(0,0,255),1)
for y in range((y0//st+1)*st,y1,st): Y=int((y-y0)*z); cv2.line(c,(0,Y),(c.shape[1],Y),(255,255,255),1); cv2.putText(c,str(y),(2,Y-3),0,.42,(0,0,255),1)
cv2.imwrite(out,c)
