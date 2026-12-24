"""bakes assets/cut/s18/atlas18.png: the leaf atlas of kit/page.py with the straight scissor edges of the big leaves worn into a painted, uneven outline. Run once."""
import json,cv2,numpy as np; cv2.setNumThreads(4)
A='assets/cut/page/'; I=json.load(open(A+'atlas.json'))['items']; a=cv2.imread(A+'atlas.png',-1); R=np.random.default_rng(3)
def noise(h,w,s): return cv2.resize(R.random((h//s+3,w//s+3)).astype(np.float32),(w+2*s,h+2*s),interpolation=cv2.INTER_CUBIC)[s:s+h,s:s+w]
for n,v in I.items():
    if v['kind'] not in('big','leaf','flower','bud'): continue
    x,y,w,h=map(int,v['box']); c=a[y:y+h,x:x+w]; m=cv2.copyMakeBorder((c[...,3]>110).astype(np.uint8),1,1,1,1,cv2.BORDER_CONSTANT,value=0); d=cv2.distanceTransform(m,cv2.DIST_L2,5)[1:-1,1:-1]
    k=min(1.,max(w,h)/600); t=k*(15*np.clip(noise(h,w,34)-.28,0,1)+6*noise(h,w,9)); b=np.array(v['base']); yy,xx=np.mgrid[:h,:w]; t*=np.clip((np.hypot(xx-b[0],yy-b[1])-20)/40,0,1)          # the foot of the leaf stays, it sits on the stem
    c[...,3]=(c[...,3]*np.clip((d-t)/1.6+.5,0,1)).astype(np.uint8)
cv2.imwrite('assets/cut/s18/atlas18.png',a)
