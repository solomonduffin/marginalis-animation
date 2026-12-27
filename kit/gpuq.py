"""One GPU job at a time across all processes: stills first, then previews, then full renders, each in order of arrival. Also a 2-slot queue for CPU-heavy jobs.
    with gpu_slot('s02 preview'): ...
    python -m kit.gpuq run "label" -- command args...      (wrap any external GPU command)
    python -m kit.gpuq cpu "label" -- command args...
    python -m kit.gpuq status"""
import os,time,sys,subprocess,contextlib,ctypes,json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); QD=os.path.join(ROOT,'logs','queue'); os.makedirs(QD,exist_ok=True)
PAUSE_TEXT="""=== PAUSE, from the director ===
The laptop loses power and internet for a few minutes. No render starts now. Nothing is wrong with your scene and nothing is lost.
1. At once: leave your scene.py so that it runs, and write three lines into scenes/sNN/NOTES.md: what is done, what is half done, what comes next.
2. Then run exactly this, with a Bash timeout of 600000 ms:   .venv/Scripts/python.exe tools/hold.py
   It waits here on the laptop. If it says STILL PAUSED, run it again the same way. When it says GO, carry on where you were.
Do nothing else until then."""
def pause_gate():
    """while logs/PAUSE exists no new render starts"""
    if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'logs','PAUSE')) and not os.environ.get('GPU_FRONT'): print(PAUSE_TEXT,flush=True); sys.exit(3)
def _alive(pid):
    k=ctypes.windll.kernel32; h=k.OpenProcess(0x1000,False,pid)
    if not h: return False
    c=ctypes.c_ulong(); k.GetExitCodeProcess(h,ctypes.byref(c)); k.CloseHandle(h); return c.value==259
def _prio(c):
    """priority of this process only: 0x8000 above normal, 0x20 normal, 0x4000 below normal"""
    k=ctypes.windll.kernel32; k.GetCurrentProcess.restype=ctypes.c_void_p; k.SetPriorityClass.argtypes=[ctypes.c_void_p,ctypes.c_ulong]; return bool(k.SetPriorityClass(k.GetCurrentProcess(),c))
def _tickets(q):
    out=[]
    for f in sorted(os.listdir(QD)):
        if not f.startswith(q+'-'): continue
        pid=int(f.split('-')[2])
        if _alive(pid): out.append(f)
        else:
            try: os.remove(os.path.join(QD,f))
            except OSError: pass
    return out
def _claim(q):
    """second safety: whoever is first in line must also own logs/queue/<q>.run"""
    p=os.path.join(QD,q+'.run')
    try: fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY); os.write(fd,str(os.getpid()).encode()); os.close(fd); return True
    except FileExistsError: pass
    except OSError: return False
    try: pid=int(open(p).read() or 0); old=time.time()-os.path.getmtime(p)
    except (OSError,ValueError): return False
    if (pid and not _alive(pid)) or (not pid and old>5):
        try: os.remove(p)
        except OSError: pass
    return False
@contextlib.contextmanager
def slot(q,label,n=1,quiet=False,late=0.):
    """late: seconds of head start that quick jobs get over this one. The holder is protected by its .run file, so nobody can overtake a running job."""
    pause_gate()
    f=f"{q}-{time.time_ns()+int(late*1e9):020d}-{os.getpid()}-{os.urandom(2).hex()}"; p=os.path.join(QD,f); open(p,'w').write(label); t0=time.time(); told=0; own=False; info={}
    try:
        while True:
            if f in _tickets(q)[:n] and (n>1 or _claim(q)): own=n==1; break
            if not quiet and time.time()-t0>10 and time.time()-told>60: print(f'[queue] {label}: waiting for {q}, {len(_tickets(q))} in line',file=sys.stderr,flush=True); told=time.time()
            time.sleep(.15)
        t1=time.time(); _prio(0x8000 if q=='gpu' else 0x4000); yield info       # the job that holds the GPU goes before background work, CPU jobs after everything else
        with open(os.path.join(ROOT,'logs',q+'_jobs.jsonl'),'a') as g: g.write(json.dumps(dict(at=time.strftime('%H:%M:%S'),day=time.strftime('%Y-%m-%d'),label=label,wait=round(t1-t0,1),run=round(time.time()-t1,1),**info))+'\n')
    finally:
        _prio(0x20)
        for x in ([os.path.join(QD,q+'.run')] if own else [])+[p]:
            for _ in range(20):
                try: os.remove(x); break
                except FileNotFoundError: break
                except OSError: time.sleep(.05)
def gpu_slot(label,late=None):
    if os.environ.get('GPU_FRONT'): late=-7200          # the director only: next in line
    if late is None and label.startswith('blender '): late=0       # a Blender label may end in ' frames' too, and those are long
    if late is None: late=-1500 if label.endswith(' frames') else -600 if label.endswith(' preview') else 0       # stills take seconds: they go before full renders, so builders can keep looking
    return slot('gpu',label,1,late=late)
def cpu_slot(label): return slot('cpu',label,2)
if __name__=='__main__':
    if sys.argv[1]=='status':
        for q in('gpu','cpu'):
            for f in _tickets(q): print(q,open(os.path.join(QD,f)).read(),'pid',f.split('-')[2])
        sys.exit()
    q={'run':'gpu','cpu':'cpu'}[sys.argv[1]]; i=sys.argv.index('--')
    import re
    for x in sorted(set(re.findall(r's\d\d',sys.argv[2]))):
        n=os.path.join(ROOT,'scenes',x,'DIRECTOR.md')
        if os.path.exists(n): print(f'--- note from the director, scenes/{x}/DIRECTOR.md ---\n'+open(n,encoding='utf-8').read().strip()+'\n---',flush=True)
    with (gpu_slot(sys.argv[2]) if q=='gpu' else cpu_slot(sys.argv[2])): c=sys.argv[i+1:]; e=os.path.normpath(c[0]); e=os.path.abspath(e) if os.path.exists(e) else e; rc=subprocess.call([e]+c[1:])
    sys.exit(rc)
