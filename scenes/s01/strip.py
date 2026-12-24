"""contact strip of raw 3D frames: python scenes/s01/strip.py out.jpg folder a b step cols"""
import numpy as np,cv2,sys
o,d=sys.argv[1:3]; a,b,st,cols=map(int,sys.argv[3:7]); R=[]
for f in range(a,b,st):
    c=np.load(f'{d}/{f:05d}.npz')['rgb'].astype(np.float32); c=1-np.exp(-c*1.6); c=np.clip(c,0,1)**(1/2.2); r=cv2.resize((c[...,::-1]*255).astype(np.uint8),(480,270),interpolation=cv2.INTER_AREA); cv2.putText(r,f'{f/24:.2f}',(6,18),0,.5,(255,255,255),1); R.append(r)
while len(R)%cols: R.append(R[-1]*0)
cv2.imwrite(o,np.vstack([np.hstack(R[i:i+cols]) for i in range(0,len(R),cols)]),[cv2.IMWRITE_JPEG_QUALITY,88])
