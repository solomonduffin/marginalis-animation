"""python tools/engine_ab.py s13:8.3,13 s04:9.6 ...   old engine (kit/engine.py) against kit/engine_try.py: same pixels? how fast?"""
import sys,os,time,importlib,importlib.util,gc; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R); os.chdir(R)
import numpy as np; from kit.gpuq import gpu_slot; import kit.engine as A, kit.engine_try as B
def load(sid):
    p=f'scenes/{sid}/scene.py'; d=os.path.dirname(os.path.abspath(p)); sys.path.insert(0,d); sp=importlib.util.spec_from_file_location(sid,p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
bad=0
with gpu_slot('engine test'):
    for a in sys.argv[1:]:
        sid,ts=a.split(':'); ts=[float(x) for x in ts.split(',')]; out=[]
        for E in(A,B):
            m=load(sid); S=E.Stage(ss=1); m.setup(S); F=[]
            for t in ts: S.begin(t); m.draw(S,t); F.append(S.finish().copy())
            t0=time.time()
            for i in range(10): t=ts[0]+i/24; S.begin(t); m.draw(S,t); F.append(S.finish().copy())
            out.append((F,time.time()-t0)); S._gl.release() if hasattr(S._gl,'release') else None; del S; gc.collect()
        d=[int(np.abs(x.astype(int)-y.astype(int)).max()) for x,y in zip(out[0][0],out[1][0])]; bad+=max(d)>0; print(f'{sid}: largest pixel difference over {len(d)} frames {max(d)}   ms per frame {out[0][1]*100:.0f} -> {out[1][1]*100:.0f}',flush=True)
sys.exit(bad)
