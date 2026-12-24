"""Whole little sprays as single cut-outs (with a scissor rim), grown by kit.page out of the real leaves. For wind, for the hole to swallow, for a hand to hold.
 python tools/page/sprigs.py  -> assets/cut/page/sprig_ivy_*.png, sprig_acanthus_*.png"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np, cv2
from PIL import Image
from kit.gpuq import gpu_slot
A='assets/cut/page/'
SP=[('ivy_a','ivy',[(-300,120),(-120,60),(60,-40),(260,-60)],250,3),('ivy_b','ivy',[(-200,200),(-120,40),(0,-90),(60,-230)],230,8),('ivy_c','ivy',[(-260,0),(-60,-40),(120,60),(300,20)],210,12),('acanthus_a','acanthus',[(-330,120),(-120,40),(100,60),(330,-60)],330,5),('acanthus_b','acanthus',[(-120,260),(-60,60),(60,-80),(40,-270)],320,9)]
with gpu_slot('page sprigs'):
    from kit.engine import Stage
    from kit.page import Vine
    S=Stage(ss=2); ims=[]
    for n,st,p,w,seed in SP:
        S.begin(0.); V=Vine(S,p,w,seed,st,rooms=0,leafs=1.5 if st=='acanthus' else 1.6,dense=0. if st=='acanthus' else .25)
        m=V.il<2; V.arr,V.ig,V.ip,V.il=V.arr[m],V.ig[m],V.ip[m],V.il[m]; V.rib=[r for r in V.rib if r['tex']!='ink']
        with S.group(keep=True) as g: V.draw(1.,glint=.25)
        a=np.frombuffer(g['fbo'].read(components=4,dtype='f4'),np.float32).reshape(S.RH,S.RW,4)[::-1].copy(); S.finish(); al=np.clip(a[...,3],0,1); rgb=np.clip(a[...,:3]/np.maximum(al[...,None],1e-3),0,1); k=(al>.3).astype(np.uint8)
        rim=cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))); rim=cv2.morphologyEx(rim,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); N,l,s,_=cv2.connectedComponentsWithStats(rim); rim=(l==1+s[1:,4].argmax()).astype(np.float32); rim=np.clip((cv2.GaussianBlur(rim,(0,0),1.5)-.5)*2+.5,0,1); pp=np.asarray(Image.open(A+'patch.png').convert('RGB')).astype(np.float32)/255; pp=np.tile(np.vstack([np.hstack([pp,pp[:,::-1]]),np.hstack([pp[::-1],pp[::-1,::-1]])]),(3,3,1))[:S.RH,:S.RW]; c=rgb*al[...,None]+pp*(1-al[...,None]); ys,xs=np.where(rim>.05); o=np.dstack([c*255,rim*255]).clip(0,255).astype(np.uint8)[ys.min():ys.max()+1,xs.min():xs.max()+1]; Image.fromarray(o).save(A+f'sprig_{n}.png'); ims.append(o); print(n,o.shape)
W=sum(i.shape[1] for i in ims)+20*len(ims); o=Image.new('RGB',(W,max(i.shape[0] for i in ims)),(110,96,80)); x=0
for i in ims: q=Image.fromarray(i); o.paste(q,(x,0),q); x+=q.width+20
o.thumbnail((2000,900)); o.save('out/frames/_page/sprigs.jpg',quality=90)
