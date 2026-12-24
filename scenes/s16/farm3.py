"""python scenes/s16/farm3.py   plaster frames of 24 December: the open hands (plan_hand.txt), then the third form (knot), then plan_odd.txt. One queue slot of under 2 minutes at a time, then to the end of the line, so that others get theirs. Stops when out/frames3d/s16/stop exists."""
import os,sys,time,subprocess,math
sys.path.insert(0,'scenes/s16'); import tl
D='out/frames3d/s16/'; has=lambda d,f:os.path.exists(f'{D}{d}/{f:05d}.png')
def left(P):
    F=set()
    for l in open(D+P):
        l=l.split('#')[0].strip()
        if l and l!='knot': a,b,s=l.split(':'); F|={f for f in range(round(float(a)*24),round(float(b)*24),int(s)) if not has('hi',f)}
    return len(F)
kleft=lambda:sum(not has('knot',f) for f in range(math.ceil(tl.KN0*24),int(tl.KN1*24)+1))
while not os.path.exists(D+'stop'):
    a,k,b=left('plan_hand.txt'),kleft(),left('plan_odd.txt'); print(time.strftime('%H:%M:%S'),'left',a,k,b,flush=True)
    if a: A=['hi',D+'plan_hand.txt']
    elif k: A=['knot','x','knot']
    elif b: A=['hi',D+'plan_odd.txt']
    else: break
    r=subprocess.run([sys.executable,'tools/blend.py','s16 '+A[0],'scenes/s16/render3d.py',*A],env=dict(os.environ,MORE='0',CHUNK='105'),capture_output=True,text=True,errors='replace')
    if r.returncode: print(r.stdout[-1200:],r.stderr[-800:]); break
print('FARM DONE',flush=True)
