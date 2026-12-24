"""python scenes/s19/restage.py   the new last picture (3D): one place in the GPU line; when our turn comes it runs logs/s19_restage.txt (arguments for book3d.py, one job a line), about 110 s a turn, until all frames exist"""
import subprocess,sys,os,time
sys.path.insert(0,os.getcwd()); from kit.gpuq import gpu_slot
B=os.path.join(os.getcwd(),'tools','bin','blender-4.5.18-windows-x64','blender.exe'); J='logs/s19_restage.txt'; t9=time.time()
while time.time()-t9<5400:
    with gpu_slot('blender s19 restage'):
        t0=time.time(); left=[l.split() for l in open(J)] if os.path.exists(J) else None; c=3
        for l in left or []:
            r=max(20,int(112-(time.time()-t0)))
            if r<=20: c=3; break
            c=subprocess.call([B,'-b','--factory-startup','--python-exit-code','1','-P','scenes/s01/book3d.py','--',*l,'--chunk',str(r)])
            if c: break
    print('TURN',time.strftime('%H:%M:%S'),'code',c,round(time.time()-t0),'s',flush=True)
    if left and c!=3: sys.exit(c)
    if not left: time.sleep(5)
