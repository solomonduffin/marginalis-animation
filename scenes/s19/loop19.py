"""python scenes/s19/loop19.py     does the last page come back to the same picture after 32 poses? Mean and largest difference (of 255) between the page at three moments and the same page 4 s later -> out/tmp19/loop.png (where they differ)"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s19')]
import importlib.util,numpy as np; from PIL import Image; from kit.gpuq import gpu_slot
with gpu_slot('s19 loop frames'):
    from kit.engine import Stage
    S=Stage(ss=1); sp=importlib.util.spec_from_file_location('s19loop','scenes/s19/scene.py'); X=importlib.util.module_from_spec(sp); sp.loader.exec_module(X); X.setup(S); V=S.X; m=np.zeros((1080,1920),np.float32)
    def pic(t):
        S.t19=t; S.begin(20.); S.T=20.; V.fullpage(S,V.DUR+t,margin=False,c=(0.,80.,.4655)); S.post.update(grain=0.); return S.finish().astype(np.float32)
    for t in(8.,9.125,10.5):
        d=np.abs(pic(t)-pic(t+4.)).mean(2); m=np.maximum(m,d); print(t,'mean',round(float(d.mean()),3),'largest',round(float(d.max()),1),'pixels over 12:',int((d>12).sum()),flush=True)
Image.fromarray(np.clip(m*4,0,255).astype(np.uint8)).save('out/tmp19/loop.png')
