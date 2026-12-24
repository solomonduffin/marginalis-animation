"""One GPU job at a time, first come first served, across all processes. Also a 2-slot queue for CPU-heavy jobs.
    with gpu_slot('s02 preview'): ...
    python -m kit.gpuq run "label" -- command args...      (wrap any external GPU command)
    python -m kit.gpuq cpu "label" -- command args...
    python -m kit.gpuq status"""
import os,time,sys,subprocess,contextlib,ctypes,json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); QD=os.path.join(ROOT,'logs','queue'); os.makedirs(QD,exist_ok=True)
def _alive(pid):
    k=ctypes.windll.kernel32; h=k.OpenProcess(0x1000,False,pid)
    if not h: return False
    c=ctypes.c_ulong(); k.GetExitCodeProcess(h,ctypes.byref(c)); k.CloseHandle(h); return c.value==259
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
@contextlib.contextmanager
def slot(q,label,n=1,quiet=False):
    f=f"{q}-{time.time_ns():020d}-{os.getpid()}-{os.urandom(2).hex()}"; p=os.path.join(QD,f); open(p,'w').write(label); t0=time.time(); told=0
    try:
        while f not in _tickets(q)[:n]:
            if not quiet and time.time()-t0>10 and time.time()-told>60: print(f'[queue] {label}: waiting for {q}, {len(_tickets(q))} in line',file=sys.stderr,flush=True); told=time.time()
            time.sleep(.15)
        t1=time.time(); yield
        with open(os.path.join(ROOT,'logs',q+'_jobs.jsonl'),'a') as g: g.write(json.dumps(dict(at=time.strftime('%H:%M:%S'),label=label,wait=round(t1-t0,1),run=round(time.time()-t1,1)))+'\n')
    finally:
        try: os.remove(p)
        except OSError: pass
def gpu_slot(label): return slot('gpu',label,1)
def cpu_slot(label): return slot('cpu',label,2)
if __name__=='__main__':
    if sys.argv[1]=='status':
        for q in('gpu','cpu'):
            for f in _tickets(q): print(q,open(os.path.join(QD,f)).read(),'pid',f.split('-')[2])
        sys.exit()
    q={'run':'gpu','cpu':'cpu'}[sys.argv[1]]; i=sys.argv.index('--')
    with slot(q,sys.argv[2],1 if q=='gpu' else 2): c=sys.argv[i+1:]; e=os.path.normpath(c[0]); e=os.path.abspath(e) if os.path.exists(e) else e; rc=subprocess.call([e]+c[1:])
    sys.exit(rc)
