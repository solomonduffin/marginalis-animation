"""Round 2 of repairs: the Marotte in the eye without her pale cut border and without the sawn-off corner of her cap. The pale paper that touches the edge of each part is taken away down to the drawn line; a thin soft rim stays.
   python scenes/s16/cut_marotte.py      assets/cut/fool/marotte_short -> assets/cut/s16/marotte (own copy, the shared one is not touched)"""
import numpy as np,cv2,os,json,shutil,colorsys
from PIL import Image
S,D='assets/cut/fool/marotte_short/','assets/cut/s16/marotte/'; os.makedirs(D,exist_ok=True)
for f in os.listdir(S):
    if os.path.isfile(S+f): shutil.copy(S+f,D+f)
R=json.load(open(D+'rig.json'))
for n in('stick','head','crest','earL','earR'):
    a=np.asarray(Image.open(S+n+'.png').convert('RGBA')).copy(); k=1 if n in('head','stick') else 3
    if k>1: a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)      # the small parts are enlarged once, cleanly, with their edge
    a=np.pad(a,((6,6),(6,6),(0,0))); q=cv2.GaussianBlur(a[...,:3],(0,0),2.2).astype(int); lum=q@np.array([.3,.59,.11]); sat=q.max(-1)-q.min(-1); pale=((lum>150)&(sat<95)|(a[...,3]<128)).astype(np.uint8)
    if n=='head': pale[int(.08*len(pale)):int(.52*len(pale)),int(.20*pale.shape[1]):int(.72*pale.shape[1])]=0      # the face itself stays
    c,l=cv2.connectedComponents(pale); keep=np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])); out=np.isin(l,keep[keep>0])&(pale>0); m=(~out).astype(np.uint8)
    c,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); al=cv2.GaussianBlur(m.astype('f4'),(0,0),1.3); al=np.clip((al-.25)*2,0,1)*(a[...,3]/255.); ink=np.array([74,38,26]); dist=cv2.distanceTransform(m,cv2.DIST_L2,3); e=np.clip(1-dist/5.,0,1)[...,None]*.75; rgb=a[...,:3]*(1-e)+ink*e
    Image.fromarray(np.dstack([rgb,al*255]).clip(0,255).astype(np.uint8)).save(D+n+'.png'); p=R['parts'][n]; p['pivot']=[v*k+6 for v in p['pivot']]
    if k>1: p['scale']=p.get('scale',1.)/k
    if n in('head','stick'):
        for q in R['parts'].values():
            if q.get('parent')==n: q['at']=[v+6 for v in q['at']]
json.dump(R,open(D+'rig.json','w'),indent=1)
