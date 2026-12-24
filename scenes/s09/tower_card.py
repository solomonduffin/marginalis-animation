"""python scenes/s09/tower_card.py -> assets/cut/s09/tower.png : THE tower of the film in one transparent picture (parapet, red wheel floor, shaft), for the scenes after 09"""
import os,sys,numpy as np; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path[:0]=[R,os.path.join(R,'scenes','s09')]; os.chdir(R)
from PIL import Image
from kit.gpuq import gpu_slot
from kit.engine import Stage
import world as W
with gpu_slot('s09 tower card frames'):
    S=Stage(ss=2); import importlib.util as iu; sp=iu.spec_from_file_location("s09sc","scenes/s09/scene.py"); m=iu.module_from_spec(sp); sp.loader.exec_module(m); m.setup(S); S.begin(0.); S.camera(0,480,0,1.0)
    with S.group(keep=True) as g:
        W.tower(S,0.,part='back'); W.tower(S,0.,part='front')
    a=np.frombuffer(g['tex'].read(),np.uint8 if g['tex'].dtype=='f1' else np.float16).reshape(g['tex'].size[1],g['tex'].size[0],4).astype(np.float32); f1=g['tex'].dtype=='f1'
a=a[::-1]/(255. if f1 else 1.); al=a[...,3:4]; rgb=a[...,:3]/np.maximum(al,1e-4); im=(np.clip(np.concatenate([rgb,al],-1),0,1)*255).astype(np.uint8); ys,xs=np.where(im[...,3]>200); im=im[ys.min():ys.max()+1,xs.min():xs.max()+1]
import cv2
k=im.shape[1]/475.; al=im[...,3].astype(np.float32)/255; al=np.clip((al-.86)/.12,0,1); wall=im[...,:3].astype(np.float32); H,Wd=al.shape          # no baked shadow
ring=np.zeros((H,Wd),np.float32); cv2.ellipse(ring,(int(238*k),int(100*k)),(int(226*k),int(74*k)),0,180,360,1.,-1,cv2.LINE_AA); ring[int(100*k):]=0; ring=ring*(1-al); src=wall[int(200*k):int(280*k),int(70*k):int(170*k)]*.34; t=np.tile(np.concatenate([src,src[:,::-1]],1),(H//src.shape[0]+1,Wd//(2*src.shape[1])+1,1))[:H,:Wd]
o=al+ring; rgb=(wall*al[...,None]+t*ring[...,None])/np.maximum(o,1e-3)[...,None]; im=np.dstack([rgb,np.clip(o,0,1)*255]).clip(0,255).astype(np.uint8)
Image.fromarray(im).save(sys.argv[1] if len(sys.argv)>1 else 'assets/cut/s09/tower.png'); print(im.shape)
