"""python scenes/s16/farm2.py   plaster frames of the giving (second clock, tl.py), plan in out/frames3d/s16/plan_dir2.txt. One queue slot of 2 minutes at a time."""
import os,sys,time,subprocess
D='out/frames3d/s16/'
def left():
    n=0
    for l in open(D+'plan_dir2.txt'):
        l=l.split('#')[0].strip()
        if l: a,b,s=l.split(':'); n+=sum(not os.path.exists(f'{D}hi/{f:05d}.png') for f in range(round(float(a)*24),round(float(b)*24),int(s)))
    return n
while left():
    r=subprocess.run([sys.executable,'tools/blend.py','s16 hi','scenes/s16/render3d.py','hi',D+'plan_dir2.txt'],env=dict(os.environ,MORE='0',CHUNK='118'),capture_output=True,text=True); print(time.strftime('%H:%M:%S'),'left',left(),r.returncode,flush=True)
    if r.returncode: print(r.stdout[-800:],r.stderr[-800:]); break
print('FARM DONE')
