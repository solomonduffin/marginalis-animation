"""The finished page of s18 without the people who still move on it (they are drawn live in s19): python scenes/s19/pagebake.py assets/plates/s19/page_s18.png
Reads scenes/s18/scene.py, changes nothing there."""
import sys,os; sys.path[:0]=[os.getcwd(),os.path.join(os.getcwd(),'scenes','s18')]
import numpy as np, importlib.util
from PIL import Image
from kit.gpuq import gpu_slot
def load(n,p): sp=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
with gpu_slot('s19 page texture'):
    from kit.engine import Stage
    X=load('s18_for_s19','scenes/s18/scene.py'); S=Stage(ss=2); X.setup(S); t=X.DUR-1/24.; nop=lambda *a,**k:None
    S.cast.draw=nop; S.mg.draw=nop; S.mg.glow=nop
    if hasattr(X,'drawcrowd'): X.drawcrowd=nop
    if hasattr(X,'marotte'): X.marotte=nop
    W=4400; z=W/3300.; HH=int(round(2320*z)); out=np.zeros((HH,W,3),np.float32); tw,th=S.RW,S.RH; k=z/2
    for y0 in range(0,HH,th):
        for x0 in range(0,W,tw):
            S.begin(t); c=((x0+tw/2-W/2)/z,(y0+th/2-HH/2)/z+80,k); X.camera=lambda S_,t_:c
            with S.group(keep=True) as g: X.draw(S,t)
            a=np.frombuffer(g['fbo'].read(components=4,dtype='f2',alignment=1),np.float16).reshape(th,tw,4)[::-1]; S._pool+=S._stack; S._stack=[]; h,w=min(th,HH-y0),min(tw,W-x0); out[y0:y0+h,x0:x0+w]=a[:h,:w,:3]
    Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8)).save(sys.argv[1]); print(sys.argv[1],out.shape)
