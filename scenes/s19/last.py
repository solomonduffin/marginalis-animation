"""python scenes/s19/last.py   one place in the GPU line: the 3D frames still missing in logs/s19_jobs.txt (at most 75 s), then the final"""
import subprocess,sys,os,time
sys.path.insert(0,os.getcwd()); from kit.gpuq import gpu_slot
B='tools/bin/blender-4.5.18-windows-x64/blender.exe'
RUN="import sys,runpy,contextlib,kit.gpuq as q\n@contextlib.contextmanager\ndef n(*a,**k): yield {}\nq.gpu_slot=n; sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name='__main__')"
with gpu_slot('s19 final'):
    t=time.time()
    for k in range(3):          # code 3: the 75 s are over, some frames are left
        p=subprocess.run([os.path.abspath(B),'-b','--factory-startup','--python-exit-code','1','-P','scenes/s19/book3d19.py','--','s19jobs','--w','1920','--samples','14','--chunk','75','--out','out/frames3d/s19_f'],capture_output=True,text=True,errors='replace'); L=[l for l in p.stdout.splitlines() if l.startswith('FRAME')]; print(time.strftime('%H:%M:%S'),'3D code',p.returncode,len(L),'frames',L[-1:],round(time.time()-t),'s',flush=True)
        if p.returncode!=3: break
    miss=[n for n in range(203,352) if not(304<n<337 and n%2) and not os.path.exists(f'out/frames3d/s19_f/{1000+n:05d}.npz')]
    if miss: print('3D frames missing, no final:',miss,p.stdout[-1200:],p.stderr[-800:],flush=True); sys.exit(1)          # never two different snails in one film: the old video stays
    c=subprocess.call([sys.executable,'-c',RUN,'render.py','s19','--final']); print(time.strftime('%H:%M:%S'),'final',c,round(time.time()-t),'s',flush=True); sys.exit(c)
