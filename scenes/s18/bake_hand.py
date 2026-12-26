"""the giant's hand of scene 14 alone, on nothing: open, half closed. Run once: python -m kit.gpuq run "s18 hand" -- python scenes/s18/bake_hand.py"""
import sys,os; sys.path[:0]=[os.getcwd(),os.path.join(os.getcwd(),'scenes','s14')]
import numpy as np, importlib.util
from PIL import Image
from kit.engine import Stage
sp=importlib.util.spec_from_file_location('s14b','scenes/s14/scene.py'); X=importlib.util.module_from_spec(sp); sp.loader.exec_module(X)
import palm,close as C
S=Stage(ss=2); X.setup(S); d=S.d; I=d['I']
kw=dict(light=(-.62,.55,-.56),sun=(-40,8,300),hazec=((1.,.70,.32),(.95,.50,.22)),lowc=(1.,.74,.40),ink=(.150,.072,.048),cut=1.)
out=[]
for n,t in enumerate((12.0,17.9,18.25)):
    S.begin(t); k,cx,cy=1.35,250.,300.; cam=palm.View(k,cx,cy)
    with S.group(keep=True) as g: I.nocast=set(); I.draw(cam,[(d['hand'],palm.palm(t))],X.PAL,bounds=((2.2,-1.2,8.),5.),haze=(0,1,0,0),low=(-1e9,-1e9,0),**{**kw,'lw':.95,'amb':.29,'kkey':.47})
    a=np.frombuffer(g['fbo'].read(components=4,dtype='f2',alignment=1),np.float16).reshape(S.RH,S.RW,4)[::-1].astype(np.float32); al=a[...,3:4]; print(t,al.min(),al.max(),a[...,:3].max())
    rgb=np.where(al>1e-3,a[...,:3]/np.maximum(al,1e-3),0); q=(np.clip(np.concatenate([rgb,al],-1),0,1)*255).astype(np.uint8); Image.fromarray(q).save(f'assets/cut/_inputs/s18/hand{n}.png')
