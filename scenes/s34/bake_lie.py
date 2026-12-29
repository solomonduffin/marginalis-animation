"""the dog lies down (two drawings more): lieA = belly on the grass, head still up; lieB = head on its paws. Same fur, same maker as the other poses (scenes/s02/bake_dog.py), then the same cleaning as bake_cast.py.  -> assets/plates/s34/cast/"""
import sys,os; sys.path[:0]=['scenes/s02']
import bake_dog as BD
import importlib.util; sp=importlib.util.spec_from_file_location('cast34','scenes/s34/bake_cast.py'); BC=importlib.util.module_from_spec(sp); sp.loader.exec_module(BC)
from bake_r4 import thin
from bakelib import src,save
import numpy as np; from PIL import Image
SET=dict(lieA=dict(tilt=-2,arch=.08,Hc=54,fore=((172,0),(160,0)),hind=((-46,0),(-30,0)),head=2,tail=-62,ear=1,hd=(3,3)),
         lieB=dict(tilt=1,arch=.12,Hc=47,fore=((174,0),(162,0)),hind=((-46,0),(-30,0)),head=13,tail=-88,ear=0,hd=(14,31)))
if __name__=='__main__':
    T='out/check/s34_fin/'; os.makedirs(T,exist_ok=True); ims=[]
    for n,kw in SET.items():
        o,_=BD.pose(**kw); save(T+n+'0.png',o); save(T+n+'1.png',thin(src(T+n+'0.png'),8,.36,.72)); h=660
        BC.clean(T+n+'1.png',BC.O+n+'.png',max(1.,h/.5*.0042),rim=min(14,max(3,h/.5*.007)),joints=False); ims.append(Image.open(BC.O+n+'.png'))
    ims=[Image.open(BC.O+'crouch.png')]+ims; s=Image.new('RGBA',(sum(i.width for i in ims),660),(150,170,110,255)); x=0
    for i in ims: s.alpha_composite(i,(x,660-i.height)); x+=i.width
    s.convert('RGB').resize((s.width//2,330)).save(T+'lie.png')
