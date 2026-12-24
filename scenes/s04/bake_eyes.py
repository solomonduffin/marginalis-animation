"""Gold eyes for the close shot: only the iris of the eye at screen right moves, down to the crystal and back (eyes_golddn1 half way, eyes_golddn2 all the way). Everything else is eyes_goldwide. Run after bake_touch.py."""
from bakelib import *
import json
M=C+'motley/'; D=C+'motley2/'
im=cv2.imread(M+'eyes_goldwide.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; r0,a=im[...,2::-1].copy(),im[...,3].copy(); h,w=a.shape; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); cx,cy=458.,167.
inn=blur(cv2.erode((a>.5).astype(np.float32)*(xx>330),np.ones((23,23))),1.); fill=np.array([.97,.84,.33]); grain=(noise(h,w,14,3,3)-.5)[...,None]*.16
J=json.load(open(D+'rig.json')); F=J['parts']['eyes']['faces']
for n,dx,dy in(('golddn1',21,17),('golddn2',45,38)):
    T=np.float32([[1,0,dx],[0,1,dy]]); ir=ss(72,69,np.hypot(xx-cx,yy-cy)); r2=cv2.warpAffine(r0,T,(w,h)); i2=cv2.warpAffine(ir,T,(w,h)); lid=.80+.20*ss(0,26,yy-95)      # a little shade under the upper lid
    q=(fill+grain)*lid[...,None]*(1-i2[...,None])+r2*i2[...,None]; r=r0*(1-inn[...,None])+q*inn[...,None]; wr(D+f'eyes_{n}.png',r,a); F[n]=f'eyes_{n}.png'
json.dump(J,open(D+'rig.json','w'),indent=1)
