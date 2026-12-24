"""VERSION 2 of the scene (24 Dec, 12:30): paints every arm pose that scene.py uses (poseF at 8 a second) into assets/cut/s07/king3, with the brush of bake_r2.py. Run it again after any change of fR, fs or foreL:
    python -m kit.gpuq cpu "s07 arms" -- .venv/Scripts/python.exe scenes/s07/bake_v2.py"""
import sys,os,json; sys.path[:0]=['scenes/s07',os.getcwd()]
import bake_r2 as b
K3='assets/cut/s07/king3/'; os.makedirs(K3,exist_ok=True); b.K2=K3
import importlib.util as iu; sp=iu.spec_from_file_location('sc7','scenes/s07/scene.py'); m=iu.module_from_spec(sp); sp.loader.exec_module(m); done={}
for i in range(int(m.DUR*8)+1):
    q=m.poseF(i/8)
    for k,side in(('foreR',1),('foreL',-1)):
        v=q[k]; f,fs=(v[0],v[3]) if isinstance(v,tuple) else (v,1.); key=f'{k}_{f:.1f}_{fs:.3f}'
        if key not in done: done[key]=b.arm(f,fs,side,f'arm_{len(done):02d}.png',3 if side>0 else 6)
json.dump(done,open(K3+'arms.json','w'),indent=0); print(len(done),'arms',list(done))
