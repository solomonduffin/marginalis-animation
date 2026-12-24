"""python scenes/s01/loop.py "label" script args...   like tools/blend.py, but steps aside while the file logs/s01_pause exists (so I never have two jobs in the queue)"""
import subprocess,sys,os,time
sys.path.insert(0,os.getcwd()); from kit.gpuq import gpu_slot
B=os.path.join(os.getcwd(),'tools','bin','blender-4.5.18-windows-x64','blender.exe')
while True:
    while os.path.exists('logs/s01_pause'): time.sleep(1)
    with gpu_slot('blender '+sys.argv[1]): c=subprocess.call([B,'-b','--factory-startup','--python-exit-code','1','-P',sys.argv[2],'--',*sys.argv[3:]])
    if c!=3: sys.exit(c)
