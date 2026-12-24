"""quick look at raw 3D frames: python scenes/s01/quick.py out.jpg cols a.npz b.npz ..."""
import numpy as np,cv2,sys,os
R=[]; cols=int(sys.argv[2])
for p in sys.argv[3:]:
    c=np.load(p)['rgb'].astype(np.float32); c=1-np.exp(-c*1.6); c=np.clip(c,0,1)**(1/2.2); r=(c[...,::-1]*255).astype(np.uint8).copy(); cv2.putText(r,os.path.basename(p)[:-4],(8,20),0,.55,(255,255,255),1); R.append(r)
while len(R)%cols: R.append(R[-1]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+cols]) for i in range(0,len(R),cols)]),[cv2.IMWRITE_JPEG_QUALITY,90])
