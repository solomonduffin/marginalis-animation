import sys,json,urllib.request; import numpy as np,cv2; from PIL import Image
O='assets/cut/hell3/'; T='out/check/hell3_tmp/'
def patch(src,out,polys):
    r=json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8765/patch',json.dumps(dict(op='patch',src=src,out=out,polys=polys)).encode()),timeout=300).read()); assert 'error' not in r,r
def mend(n,fill=[],drop=[]):
    a=np.asarray(Image.open(O+n+'.png').convert('RGBA')).copy(); h,w=a.shape[:2]; C=lambda P:np.int32(P).reshape(-1,1,2)
    m=a[...,3].copy()
    for p in drop: cv2.fillPoly(m,[C(p)],0)
    if fill:
        k=(m>128).astype(np.uint8); _,l=cv2.distanceTransformWithLabels(1-k,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(k>0); mm=np.zeros(l.max()+1,int); mm[l[ys,xs]]=np.arange(len(ys)); q=mm[l]; rgb=a[ys[q],xs[q],:3]
        Image.fromarray(rgb).save(T+'_m.png'); patch(T+'_m.png',T+'_m2.png',fill); r=np.asarray(Image.open(T+'_m2.png').convert('RGB'))
        z=np.zeros((h,w),np.uint8); [cv2.fillPoly(z,[C(p)],255) for p in fill]; g=np.maximum(m,z); near=cv2.dilate(z,np.ones((5,5)))>0; a[...,:3]=np.where(near[...,None],r,a[...,:3]); m=g
    a[...,3]=np.minimum(255,cv2.GaussianBlur(m,(0,0),.6)) if drop or fill else m
    ys,xs=np.where(a[...,3]>5); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; Image.fromarray(a).save(O+n+'.png'); print(n,a.shape[1],a.shape[0])
