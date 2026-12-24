"""python scenes/s01/turns.py [pid to wait for]   works through logs/s01_todo.txt: one queue slot at a time (kit.gpuq), about two minutes of work per slot, several small steps may share a slot.
A line is   3d <args of book3d.py>   (resumable, gets the time that is left)   or   <seconds> <script.py args>   (only started if it still fits)"""
import subprocess,sys,os,time
sys.path.insert(0,os.getcwd()); from kit.gpuq import gpu_slot
B=os.path.join(os.getcwd(),'tools','bin','blender-4.5.18-windows-x64','blender.exe'); TODO='logs/s01_todo.txt'; LOG=open('logs/s01_turns.log','a'); BUD=122.
RUN="import sys,runpy,contextlib,kit.gpuq as q\n@contextlib.contextmanager\ndef n(*a,**k): yield {}\nq.gpu_slot=n; sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name='__main__')"
def todo():
    try: return [l.strip() for l in open(TODO) if l.strip() and l[0]!='#']
    except OSError: return []
def pop(l): x=todo(); x.remove(l) if l in x else None; open(TODO,'w').write('\n'.join(x)+'\n')
def say(*a): print(time.strftime('%H:%M:%S'),*a,file=LOG,flush=True)
def mine(pid):
    try: run=open('logs/queue/gpu.run').read().strip()
    except OSError: run=''
    return run!=pid and any(f.startswith('gpu-') and f.split('-')[2]==pid for f in os.listdir('logs/queue'))
# one turn; as soon as it starts, the next one takes its place in the line (so: one running, never more than one waiting)
if not todo(): sys.exit()
with gpu_slot('blender s01 s19'):
    t0=time.time(); say('turn')
    if len(todo())>1 or (todo() and todo()[0].startswith('3d')): subprocess.Popen([sys.executable,sys.argv[0]],creationflags=0x00000008|0x00000200,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    while todo():
        l=todo()[0]; left=BUD-(time.time()-t0); w=l.split()
        if w[0]=='3d':
            if left<25: break
            c=subprocess.call([B,'-b','--factory-startup','--python-exit-code','1','-P','scenes/s01/book3d.py','--',*w[1:],'--chunk',str(int(left-9))],stdout=LOG,stderr=LOG)
        else:
            if left<float(w[0]) and left<BUD-8: break
            c=subprocess.call([sys.executable,'-c',RUN,*w[1:]],stdout=LOG,stderr=LOG)
        say('step',c,l)
        if c!=3: pop(l)
        else: break
