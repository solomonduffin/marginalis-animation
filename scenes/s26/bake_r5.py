"""s26, last round (CPU): python scenes/s26/bake_r5.py
assets/cut/s26/angel/  the golden angel of kit cast/golden for this scene: body, neck, head and halo are ONE piece, laid together exactly as they stand in the old picture (Beatus, The Met, the seventh angel), so the neck comes out of the collar. skin.png is face, hair and neck once more, to be drawn less golden; it ends on the drawn line of her collar. Halo cut round, rest of the old wing on her shoulder taken off. Arms and wings are the old ones."""
import cv2,json,shutil,numpy as np,os
G='assets/cut/cast/golden/'; O='assets/cut/s26/angel/'; os.makedirs(O,exist_ok=True); rd=lambda n:cv2.imread(G+n+'.png',-1).astype(np.float32)
b,h=rd('body'),rd('head_smile'); PX,PY=0,340; HX,HY=373,-319+PY; H,W=b.shape[0]+PY,b.shape[1]
def soft(p,a): m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],255); return cv2.GaussianBlur(m,(0,0),1.)/255.
b[...,3]*=1-soft([(676,46),(712,58),(740,66),(800,72),(860,75),(935,84),(1010,84),(1010,-5),(676,-5)],b)      # what was left of the old wing over her shoulder
e=np.zeros(h.shape[:2],np.uint8); cv2.ellipse(e,(190,184),(177,172),0,0,360,255,-1); cv2.fillPoly(e,[np.array([(110,300),(300,300),(300,437),(110,437)])],255); h[...,3]*=cv2.GaussianBlur(e,(0,0),1.)/255.
c=np.zeros((H,W,4),np.float32)
def put(o,x,y):
    R=c[y:y+o.shape[0],x:x+o.shape[1]]; a=o[...,3:]/255.; A=R[...,3:]/255.; n=a+A*(1-a); R[...,:3]=(o[...,:3]*a+R[...,:3]*A*(1-a))/np.maximum(n,1e-4); R[...,3:]=n*255
put(b,PX,PY); put(h,HX,HY); cv2.imwrite(O+'body.png',c.clip(0,255).astype(np.uint8))
s=c[HY:HY+442,HX:HX+380].copy(); m=soft([(90,194),(94,152),(113,118),(152,101),(190,95),(238,101),(277,122),(294,152),(300,200),(296,232),(287,297),(268,339),(250,349),(253,382),(247,412),(244,431),(217,436),(206,434),(202,426),(196,411),(184,411),(172,413),(155,415),(155,402),(165,379),(160,374),(134,341),(114,315),(93,277),(97,249),(100,229),(87,212)],s); s[...,3]*=m; cv2.imwrite(O+'skin.png',s.clip(0,255).astype(np.uint8))
for n in('armL','armR','wingL','wingR'): shutil.copy(G+n+'.png',O+n+'.png')
r=json.load(open(G+'rig.json')); P=r['parts']; del P['head']; P['body']['pivot'][1]+=PY; r['foot'][1]+=PY
for n in('armL','armR','wingL','wingR'): P[n]['at'][1]+=PY
P['skin']=dict(img='skin.png',pivot=[190.,184.],z=3,parent='body',at=[HX+190.,HY+184.]); json.dump(r,open(O+'rig.json','w'),indent=1)
v=np.full((H,W,3),(120,70,80),np.float32); a=c[...,3:]/255.; v=v*(1-a)+c[...,:3]*a; q=np.full((H,W,3),(120,70,80),np.float32); a=s[...,3:]/255.; R=q[HY:HY+s.shape[0],HX:HX+s.shape[1]]; R[:]=R*(1-a)+s[...,:3]*a; cv2.imwrite('out/check/s26r5/angel.jpg',np.concatenate([v,q],1)[:1100])
