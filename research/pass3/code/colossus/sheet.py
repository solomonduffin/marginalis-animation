import sys,cv2,numpy as np,glob
out=sys.argv[1];n=int(sys.argv[2]);W=960;H=640
ims=[]
for f in sys.argv[3:]:
    a=cv2.imread(f);h,w=a.shape[:2];s=min(W/w,(H)/h);a=cv2.resize(a,None,fx=s,fy=s,interpolation=3);c=np.full((H,W,3),30,np.uint8);y=(H-a.shape[0])//2;x=(W-a.shape[1])//2;c[y:y+a.shape[0],x:x+a.shape[1]]=a
    cv2.putText(c,f.replace('\\','/').split('/')[-1][:40],(6,20),0,.6,(0,255,255),2);ims.append(c)
while len(ims)%n: ims.append(np.zeros((H,W,3),np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]),[1,88])
