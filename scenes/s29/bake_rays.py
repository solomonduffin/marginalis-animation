"""s29: the sixteen rays of the sun of s05, one by one, so that they can fall off. Writes assets/cut/s29/ray00..15.png, each with its own middle at 1.30 radii of the disc (unit: 660 px = the radius)"""
import cv2,numpy as np
v=cv2.imread('assets/cut/s05/sun2_rays.png',-1); h,w=v.shape[:2]; yy,xx=np.mgrid[:h,:w]; an=np.degrees(np.arctan2(yy-h/2,xx-w/2))%360; r=np.hypot(yy-h/2,xx-w/2)
for k in range(16):
    d=np.abs((an-k*22.5+180)%360-180); m=(d<11.25)&(r>640); o=v.copy(); o[...,3]=np.where(m,o[...,3],0); a=np.radians(k*22.5); cx,cy=w/2+1.3*660*np.cos(a),h/2+1.3*660*np.sin(a); s=230; x0,y0=int(round(cx-s)),int(round(cy-s)); q=np.zeros((2*s,2*s,4),np.uint8); X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(w,x0+2*s),min(h,y0+2*s); q[Y0-y0:Y1-y0,X0-x0:X1-x0]=o[Y0:Y1,X0:X1]; cv2.imwrite(f'assets/cut/s29/ray{k:02d}.png',q)
