"""python tools/edge_ab.py OUTDIR s02:3,15 s04:8 ...   the same frames with S.edge=0 and S.edge=.85 (kit/engine_try.py): OUTDIR/s02_3_0.png and _1.png"""
import sys,os,time,importlib.util,gc; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R); os.chdir(R)
from PIL import Image; from kit.gpuq import gpu_slot; import kit.engine as B
O=sys.argv[1]; os.makedirs(O,exist_ok=True); L=[]
with gpu_slot('edge test frames'):
    for a in sys.argv[2:]:
        sid,ts=a.split(':'); p=f'scenes/{sid}/scene.py'; d=os.path.dirname(os.path.abspath(p)); sys.path.insert(0,d); sp=importlib.util.spec_from_file_location(sid,p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); S=B.Stage(ss=2); m.setup(S)
        for t in ts.split(','):
            for e in(0.,.85):
                S.edge=e; t0=time.time(); S.begin(float(t)); m.draw(S,float(t)); f=S.finish().copy(); L.append((f'{O}/{sid}_{t}_{int(e>0)}.png',f,time.time()-t0))
        sys.path.remove(d); [sys.modules.pop(k) for k in list(sys.modules) if getattr(sys.modules[k],'__file__',None) and os.path.abspath(sys.modules[k].__file__).startswith(d)]; del S; gc.collect()
for p,f,t in L: Image.fromarray(f).save(p,compress_level=1); print(p,f'{t*1000:.0f} ms')
