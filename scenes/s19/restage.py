"""python scenes/s19/restage.py   one place in the GPU line for everything scene 19 needs; about two minutes a turn:
 1. stills, if logs/s19_look.txt exists (arguments for render.py)  2. 3D frames: logs/s19_restage.txt (arguments for book3d.py, one job a line)  3. the final, if logs/ready_s19 exists and all 3D frames are there"""
import subprocess,sys,os,time
sys.path.insert(0,os.getcwd()); from kit.gpuq import gpu_slot
B=os.path.join(os.getcwd(),'tools','bin','blender-4.5.18-windows-x64','blender.exe'); J='logs/s19_restage.txt'; K='logs/s19_look.txt'; R='logs/ready_s19'; t9=time.time()
RUN="import sys,runpy,contextlib,kit.gpuq as q\n@contextlib.contextmanager\ndef n(*a,**k): yield {}\nq.gpu_slot=n; sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name='__main__')"
def rend(*a): return subprocess.call([sys.executable,'-c',RUN,'render.py','s19',*a])
while time.time()-t9<7200:
    with gpu_slot('blender s19 restage'):
        t0=time.time(); c=0
        if os.path.exists(K): a=open(K).read().split(); os.remove(K); print('LOOK',a,rend(*a),flush=True)
        for l in ([x.split() for x in open(J)] if os.path.exists(J) else []):
            r=int(108-(time.time()-t0))
            if r<20: c=3; break
            c=subprocess.call([B,'-b','--factory-startup','--python-exit-code','1','-P','scenes/s01/book3d.py','--',*l,'--chunk',str(r)])
            if c: break
        done=False
        if c==0 and os.path.exists(R) and time.time()-t0<75: os.remove(R); print('FINAL',rend('--final'),flush=True); done=True
    print('TURN',time.strftime('%H:%M:%S'),'code',c,round(time.time()-t0),'s',flush=True)
    if done or c not in(0,3): sys.exit(c)
    while c==0 and not(os.path.exists(R) or os.path.exists(K)): time.sleep(2)          # nothing to do: do not stand in the line
