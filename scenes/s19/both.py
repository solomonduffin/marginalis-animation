"""python scenes/s19/both.py   one place in the GPU line for the finals of s01 and s19 (they share the set). Each is only rendered if logs/ready_s01 / logs/ready_s19 exists when our turn comes."""
import subprocess,sys,os,time
sys.path.insert(0,os.getcwd()); from kit.gpuq import gpu_slot
RUN="import sys,runpy,contextlib,kit.gpuq as q\n@contextlib.contextmanager\ndef n(*a,**k): yield {}\nq.gpu_slot=n; sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name='__main__')"
with gpu_slot('s01 s19 final'):
    for s in('s01','s19'):
        if os.path.exists(f'logs/ready_{s}'): t=time.time(); c=subprocess.call([sys.executable,'-c',RUN,'render.py',s,'--final']); print(s,'exit',c,round(time.time()-t),'s',flush=True)
        else: print(s,'not ready',flush=True)
