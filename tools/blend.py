"""python tools/blend.py "label" script.py [args...]   runs the right Blender through the GPU queue, again and again until all frames exist."""
import subprocess,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,R)
from kit.gpuq import gpu_slot
B=os.path.join(R,'tools','bin','blender-4.5.18-windows-x64','blender.exe')
from kit.quality import full
if not full(): print('quality: DRAFT (edit/quality.json): films from Blender at 1280 x 720 and at most 64 samples, see kit/quality.py. Only Solomon switches to full.',flush=True)
turn=0
while True:
    turn+=1
    with gpu_slot('blender '+sys.argv[1],late=-600 if turn>1 else None):          # a render that has begun keeps its place instead of going to the back after every turn
        c=subprocess.call([B,'-b','--factory-startup','--python-exit-code','1','-P',sys.argv[2],'--',*sys.argv[3:]],creationflags=0x8000)
    if c!=3: sys.exit(c)
