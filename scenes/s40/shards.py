"""python scenes/s40/shards.py : 15 single panes of the window (bold_<colour>.png, glass.py) in a gold frame, cut to their five corners -> assets/plates/s40/fall/shard_NN.png. They fly past us at the end of fall.py"""
import numpy as np,cv2
P='assets/plates/s40/'; gold=cv2.imread(P+'goldworn.jpg'); N=360; an=np.arange(5)*2*np.pi/5; pt=lambda r:(np.stack([N/2+r*np.sin(an),N/2+8-r*np.cos(an)],1)*16).round().astype(np.int32); n=0
for c in('ruby','green','blue','gold','sky'):
    a=cv2.imread(f'{P}bold_{c}.png'); h=a.shape[0]//2
    for v in((0,2,5) if c!='ruby' else (0,2,4)):
        q=cv2.resize(a[(v//4)*h:(v//4+1)*h,(v%4)*h:(v%4+1)*h],(N-24,N-24),interpolation=cv2.INTER_AREA); q=cv2.copyMakeBorder(q,20,4,12,12,cv2.BORDER_REPLICATE).astype(float); g=cv2.resize(gold[:400,:400],(N,N)).astype(float)*[.55,.8,1.05]
        mo=np.zeros((N,N),np.uint8); cv2.fillPoly(mo,[pt(N/2-10)],255,cv2.LINE_AA,4); mi=mo*0; cv2.fillPoly(mi,[pt(N/2-32)],255,cv2.LINE_AA,4); d=cv2.distanceTransform((mo>128).astype(np.uint8),cv2.DIST_L2,5)-cv2.distanceTransform((mi>128).astype(np.uint8),cv2.DIST_L2,5); sh=np.clip(.35+1.0*np.sin(np.clip(d/18,0,1)*np.pi),0,1.3)[...,None]; k=mi[...,None]/255.
        cv2.imwrite(f'{P}fall/shard_{n:02d}.png',np.dstack([(q*1.25*k+g*sh*(1-k)).clip(0,255),mo]).astype(np.uint8)); n+=1
