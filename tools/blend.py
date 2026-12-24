"""python tools/blend.py "label" script.py [args...]   runs the right Blender through the GPU queue, again and again until all frames exist."""
import subprocess,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,R)
from kit.gpuq import gpu_slot
B=os.path.join(R,'tools','bin','blender-4.5.18-windows-x64','blender.exe')
while True:
    with gpu_slot('blender '+sys.argv[1]): c=subprocess.call([B,'-b','--factory-startup','--python-exit-code','1','-P',sys.argv[2],'--',*sys.argv[3:]],creationflags=0x8000)
    if c!=3: sys.exit(c)
