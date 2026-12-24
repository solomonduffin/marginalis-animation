"""runs every frame of the scene without a GPU, to catch mistakes before waiting in the queue; also reports the path of the Fool"""
import sys,os,contextlib; sys.path.insert(0,os.getcwd())
import numpy as np, importlib.util
from PIL import Image
from kit.engine import Stage
sp=importlib.util.spec_from_file_location('s03','scenes/s03/scene.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
class T: 
    def __init__(s,z): s.size=z
class Dry:
    def __init__(s): s.w,s.h,s.ss=1920,1080,1; s.RW,s.RH=1920,1080; s._texs={}; s.nsp=0; s._stack=[]; s._pool=[]; s.reset()
    reset=Stage.reset; camera=Stage.camera; cammat=Stage.cammat; project=Stage.project
    def tex(s,i,key=None):
        k=key or i
        if k not in s._texs: s._texs[k]=T(Image.open(i).size if isinstance(i,str) else (300,150))
        return s._texs[k]
    def sprite(s,t,x=0,y=0,**k): float(x)+float(y); s.nsp+=1
    def sprite_m(s,*a,**k): s.nsp+=1
    def points(s,*a,**k): pass
    def draw2d(s,*a,**k): pass
    def shader(s,*a,**k): pass
    @contextlib.contextmanager
    def group(s,**k): yield dict(tex=T((1920,1080)))
S=Dry(); m.setup(S)
for i in range(348): S.reset(); S.nsp=0; m.draw(S,i/24)
for n in range(0,m.NP,6): print(n/8,'fool x %.0f y %.0f'%tuple(S.path[n][:2]),'cam %.0f %.0f %.0f'%m.cam(n/8))
S.reset(); m.paint(S,m.DUR); print('glint at end',S.project(m.GX,m.GY,m.GZ))
