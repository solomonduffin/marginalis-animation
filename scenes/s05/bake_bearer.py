"""The two crown-bearers for the two-shot (11.125-13.5), where they are large: the upper end of their raised arm was a hard polygon with a brown edge laid on the chest. Here the sleeve runs softly, in brush grain, into the shoulder.
Copies of the shared rigs with one new arm each: assets/cut/s05/bearer_pink, bearer_orange (all other parts are read from the shared rigs)"""
import os,json,numpy as np,cv2
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
for n,arm,seg,r0 in(('pink','armR',[(66,118),(10,180),(6,240),(52,300)],(16,58)),('orange','armL',[(62,140),(20,226),(4,300)],(14,46))):
    O=f'assets/cut/s05/bearer_{n}/'; os.makedirs(O,exist_ok=True); K=f'assets/cut/cast/crown_bearer_{n}/'; r=json.load(open(K+'rig.json',encoding='utf-8'))
    for k,p in r['parts'].items():
        q=f'../../cast/crown_bearer_{n}/'; p['img']=(q if k!=arm else '')+p['img']
        if p.get('faces'): p['faces']={a:q+b for a,b in p['faces'].items()}
    a=cv2.imread(K+arm+'.png',-1); h,w=a.shape[:2]; m=np.full((h,w),255,np.uint8); cv2.polylines(m,[np.int32(seg)],False,0,1); d=cv2.distanceTransform(m,cv2.DIST_L2,5)
    g=cv2.GaussianBlur(np.random.RandomState(6).randn(h,w).astype(np.float32),(0,0),2.2); g/=g.std(); f=ss(*r0,d+g*7); a[...,3]=(a[...,3]*f).astype(np.uint8); cv2.imwrite(O+arm+'.png',a); json.dump(r,open(O+'rig.json','w',encoding='utf-8')); print(O)
