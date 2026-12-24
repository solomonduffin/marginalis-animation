"""The man under the beam, for the near view: the shared builder2 at twice its size, sharpened, with paper grain and a brown instead of a cream cut edge. -> assets/cut/s05/builder2
python scenes/s05/bake_builder.py"""
import os,sys,json,numpy as np,cv2; H0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H0,os.path.dirname(os.path.dirname(H0))]
import scene
I='assets/cut/cast/builder2_rig/'; O='assets/cut/s05/builder2/'; os.makedirs(O,exist_ok=True); r=json.load(open(I+'rig.json',encoding='utf-8')); K=2; R=np.random.RandomState(3)
def big(a,k,e=9.):
    c=a[...,:3].astype(np.float32); m=a[...,3:].astype(np.float32)/255; b=cv2.GaussianBlur(c*m,(0,0),6)/np.maximum(cv2.GaussianBlur(m,(0,0),6),.02)[...,None]; c=c*m+b*(1-m)
    z=lambda q:cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4) if k!=1 else q
    c=z(c); m=np.clip(z(m),0,1); m=m if m.ndim==2 else m[...,0]; m=np.clip((m-.5)*1.7+.5,0,1); c=c+(c-cv2.GaussianBlur(c,(0,0),1.6*max(k,1)))*1.1+(c-cv2.GaussianBlur(c,(0,0),5*max(k,1)))*.35
    g=cv2.GaussianBlur(R.randn(*m.shape).astype(np.float32),(0,0),.8)*2.2+cv2.GaussianBlur(R.randn(*m.shape).astype(np.float32),(0,0),2.2)*3.; c=c*(1+.045*g[...,None]); o=np.dstack([np.clip(c,0,255),m*255]).round().astype(np.uint8)
    return scene.age(o,e,1.)
for n,p in r['parts'].items():
    for q in {p['img'],*p.get('faces',{}).values()}: a=cv2.cvtColor(cv2.imread(I+q,-1),cv2.COLOR_BGRA2RGBA); cv2.imwrite(O+q,cv2.cvtColor(big(a,K),cv2.COLOR_RGBA2BGRA))
    for k in('pivot','at'):
        if p.get(k): p[k]=[v*K for v in p[k]]
r['height']*=K; r['foot']=[v*K for v in r['foot']]; json.dump(r,open(O+'rig.json','w',encoding='utf-8'))
a=cv2.cvtColor(cv2.imread('assets/cut/s05/b2_wow.png',-1),cv2.COLOR_BGRA2RGBA); cv2.imwrite('assets/cut/s05/b2_wow_aged.png',cv2.cvtColor(scene.age(a,13,1.),cv2.COLOR_RGBA2BGRA)); print(a.shape)
