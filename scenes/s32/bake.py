"""the back wall of his tower for 7d: the front wall of assets/cut/s09/tower.png, cut free of the floor, ragged where the tower is broken"""
import cv2,numpy as np
a=cv2.imread('assets/cut/s09/tower.png',-1); r=np.random.default_rng(3)
P=[(150,443),(432,492),(434,383),(470,381),(474,410),(500,412),(503,387),(530,388),(533,414),(560,416),(565,392),(596,394),(598,418),(622,418),(625,396),(668,398),(672,425),(694,428),(697,403),(705,432),(735,440),(757,447),(757,503),(1000,452)]
R=[(1000+r.uniform(-26,14)-18*i*.35,470+i*24) for i in range(13)]; L=[(150,780)]
m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(P+R+L,np.float32).round().astype(np.int32)],255,cv2.LINE_AA); a[...,3]=np.minimum(a[...,3],m); b=a[375:775,140:1020].astype(float); rgb=b[...,:3]
b[...,:3]=np.clip(rgb,0,255); print(b.shape); cv2.imwrite('assets/cut/s32/parapet.png',b.astype(np.uint8))
