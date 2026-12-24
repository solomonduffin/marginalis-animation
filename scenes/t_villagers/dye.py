"""Step 5: the same gown from another dye pot. Only strongly coloured cloth is dyed; skin, linen and ink stay. python scenes/t_villagers/dye.py"""
import os,json,glob,shutil; import numpy as np,cv2; from PIL import Image
JOB=[('vil_redlady','vil_bluelady',(4,42),106,.56,.74),('vil_orange','vil_rosegown',(4,42),160,.42,.80),('vil_yellow','vil_russet',None,0,0,0)][:2]
HAND={('vil_redlady','foreL'):.44,('vil_redlady','armR'):.62,('vil_orange','armR'):.60,('vil_orange','foreL'):.84}   # where the hand begins, as a share of the part's length
for src,dst,(h0,h1),nh,ks,kv in JOB:
    d='assets/cut/cast/'+dst; os.makedirs(d,exist_ok=True); r=json.load(open(f'assets/cut/cast/{src}/rig.json')); r['name']=dst; r['dyed_from']=src; json.dump(r,open(d+'/rig.json','w'),indent=1)
    for f in glob.glob(f'assets/cut/cast/{src}/*.png'):
        a=np.asarray(Image.open(f).convert('RGBA')); b=os.path.basename(f)
        if b[:4]!='head' and b[:-4] not in r['parts']: continue
        if b=='order_hat.png': shutil.copy(f,d+'/'+b); continue
        hsv=cv2.cvtColor((a[...,:3].astype(np.float32)/255),cv2.COLOR_RGB2HSV); H,S_,V=hsv[...,0],hsv[...,1],hsv[...,2]; dh=(H+180)%360-180; lo=.52 if b.startswith('head') or b.startswith('fore') or b.startswith('arm') else .30
        k=np.clip((S_-lo)/.16,0,1)*np.clip((dh+22)/8,0,1)*np.clip((56-dh)/8,0,1); 
        if b.startswith('head'): k*=(np.arange(a.shape[0])[:,None]>a.shape[0]*.8)
        k=k.astype(np.float32); k0=k; k=np.maximum(k,cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))*np.clip((V-.25)/.2,0,1)*np.clip((S_-.12)/.1,0,1)) if b[:3] in('arm','for','tor') else k
        if b[:3] in('arm','for'):
            pv=np.array(r['parts'][b[:-4]]['pivot']); Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; al=a[...,3]>128; vv=np.stack([X[al],Y[al]],1)-pv; q=np.hypot(*vv.T); u=vv[q>=np.percentile(q,97)].mean(0); L=np.hypot(*u); z=((X-pv[0])*u[0]+(Y-pv[1])*u[1])/L/L; w=np.clip((z-HAND.get((src,b[:-4]),9))/.03,0,1); k=k*(1-w)+k0*w*(b[:4]!='foreL')
        k=cv2.GaussianBlur(k,(0,0),1.0)[...,None]; n=np.dstack([np.full_like(H,nh*2)+dh*.35-6,np.clip(S_*ks,0,1),np.clip(V*kv*(1-.25*(S_>.85)*(dh<12)),0,1)]).astype(np.float32); o=cv2.cvtColor(n,cv2.COLOR_HSV2RGB)*255; q=a[...,:3]*(1-k)+o*k; Image.fromarray(np.dstack([np.clip(q,0,255),a[...,3]]).astype(np.uint8)).save(d+'/'+b)
