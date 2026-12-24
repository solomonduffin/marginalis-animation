"""python scenes/s16/farm.py   renders the plaster frames named in out/frames3d/s16/plan.txt (lines a:b:step, seconds; step in frames), one queue slot at a time, first line first.
The plan may be edited while it runs. While out/frames3d/s16/hold exists it does not ask for a new slot."""
import os,sys,time,subprocess
D='out/frames3d/s16/'
def todo():
    for l in open(D+'plan.txt'):
        l=l.split('#')[0].strip()
        if not l: continue
        a,b,s=l.split(':')
        if any(not os.path.exists(f'{D}hi/{f:05d}.png') for f in range(round(float(a)*24),round(float(b)*24),int(s))): return a,b,s
while True:
    while os.path.exists(D+'hold'): time.sleep(1)
    q=todo()
    if not q: print('PLAN DONE',flush=True); break
    env=dict(os.environ,MORE='0',CHUNK='115'); r=subprocess.run([sys.executable,'tools/blend.py','s16 hi','scenes/s16/render3d.py','hi',D+'plan.txt'],env=env,capture_output=True,text=True); L=[x for x in r.stdout.splitlines() if x.startswith('FRAME') or 'rror' in x]
    print(time.strftime('%H:%M:%S'),q,len(L),L[-1:] ,r.returncode,flush=True)
    if r.returncode or not L: print(r.stdout[-1500:],r.stderr[-1500:],flush=True); break
