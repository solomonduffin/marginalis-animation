"""The town as one clearly cut-out block of paper with a tower at each end (town3.png), so that the same print standing side by side with gaps looks meant. After bake_city.py."""
import numpy as np,cv2; from PIL import Image
cv2.setNumThreads(4); C='assets/cut/s06/'; t=np.asarray(Image.open(C+'town2.png').convert('RGBA')).astype(np.float32); P=26; h,w=t.shape[:2]; a=np.zeros((h+P,w+2*P,4),np.float32); a[P:,P:P+w]=t
al=a[...,3]/255; solid=cv2.morphologyEx((al>.35).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))      # small holes closed: scissors do not go round every twig
n,lab,st,_=cv2.connectedComponentsWithStats(solid); keep=np.isin(lab,[i for i in range(1,n) if st[i,4]>4000]).astype(np.uint8)
E=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)); paper=cv2.GaussianBlur(cv2.dilate(keep,E(25)).astype(np.float32),(0,0),1.6); paper=np.clip((paper-.3)/.4,0,1); line=np.clip(paper-np.clip((cv2.GaussianBlur(cv2.dilate(keep,E(19)).astype(np.float32),(0,0),1.6)-.3)/.4,0,1),0,1)
rng=np.random.RandomState(2); g=cv2.resize(rng.rand(h//6,w//6).astype(np.float32),(w+2*P,h+P),interpolation=cv2.INTER_CUBIC)[...,None]; col=np.array([222,204,166],np.float32)*(.93+.10*g); col=col*(1-.55*line[...,None])+np.array([92,58,32])*.55*line[...,None]
al=al[...,None]; o=np.dstack([a[...,:3]*al+col*(1-al),np.maximum(paper,al[...,0]*keep)*255]); Image.fromarray(o.clip(0,255).round().astype(np.uint8)).save(C+'town3.png'); print(o.shape)
