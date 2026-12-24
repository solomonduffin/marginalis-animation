"""quick look at the raw 3D frames: python scenes/s01/quick.py out.jpg a.npz b.npz ..."""
import numpy as np,cv2,sys
R=[]
for p in sys.argv[2:]:
    c=np.load(p)['rgb'].astype(np.float32)*1.; c=c*1.0; c=1-np.exp(-c*1.6); c=np.clip(c,0,1)**(1/2.2); R.append((c[...,::-1]*255).astype(np.uint8))
n=len(R); w=R[0].shape[1]; cols=1 if n<2 else 2; h=R[0].shape[0]; S=np.zeros((h*((n+cols-1)//cols),w*cols,3),np.uint8)
for i,r in enumerate(R): S[i//cols*h:i//cols*h+h,i%cols*w:i%cols*w+w]=r
cv2.imwrite(sys.argv[1],S,[cv2.IMWRITE_JPEG_QUALITY,92])
