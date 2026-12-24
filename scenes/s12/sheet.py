"""sheet.py OUT COLS W png png ...   puts stills side by side"""
import cv2,sys,numpy as np,os
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=[]
for f in sys.argv[4:]: i=cv2.imread(f); i=cv2.resize(i,(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(i,os.path.basename(f)[:-4],(6,18),0,.55,(0,0,0),3); cv2.putText(i,os.path.basename(f)[:-4],(6,18),0,.55,(255,255,255),1); F.append(i)
while len(F)%c: F.append(np.zeros_like(F[0]))
cv2.imwrite(o,np.vstack([np.hstack(F[i:i+c]) for i in range(0,len(F),c)]),[1,88])
