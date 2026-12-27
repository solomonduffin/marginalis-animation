"""Does the picture live? Measures a FINISHED scene (no graphics card, about 10 s): how much of the picture is moving, who moves, and how long it is dead. Proposal for tools/life.py; what it is for: research/pass3/opening.md.
  python research/pass3/life.py s23 [--v other.mp4] [--t0 --t1] [--limit 0.5]
How: one picture from the middle of every pose (8 a second) is compared with the one a quarter second later. The camera's own move is measured on the ground and taken out. MOVED = travelled at least 3 px (of 1920). So tremble, grain and a breath of grass do not count.
FIELDS: the picture has 16 x 9 fields of 120 px; a field lives if 2 % of it moved. DEAD = fewer than 6 of the 144 fields live and the camera travels less than 8 px in a quarter second. PASS: never dead for longer than --limit.
CAST: boxes from life_cast.json. A figure is alive if more than 1 % of its box moved. PASS: never for longer than 1 s fewer than 2 of the cast alive. Boxes hold only while the camera stands and the figure stays in its place."""
import argparse,json,os,subprocess as sp,numpy as np,cv2
W,H=960,540; TH=6.; cv2.setNumThreads(4)
def load(v):
    p=sp.run(['ffmpeg','-loglevel','error','-i',v,'-vf',f"select='eq(mod(n,3),1)',scale={W}:{H}:flags=area,format=gray",'-vsync','0','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(-1,H,W)
def camera(a,b):
    """how the ground went from a to b: the motion that most points share"""
    P=[]
    for y in range(0,H,H//3):
        for x in range(0,W,W//4):
            q=cv2.goodFeaturesToTrack(a[y:y+H//3,x:x+W//4],40,.01,6)
            if q is not None: P.append(q+np.array([[[x,y]]],np.float32))
    I=np.array([[1,0,0],[0,1,0.]])
    if not P: return I,0.
    p=np.concatenate(P).astype(np.float32); q,ok,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(21,21),maxLevel=4); k=ok[:,0]==1
    if k.sum()<20: return I,0.
    M,inl=cv2.estimateAffinePartial2D(p[k],q[k],method=cv2.RANSAC,ransacReprojThreshold=.6,maxIters=4000)
    return (I,0.) if M is None else (M,float(inl.mean()))
def moved(F,gap=2):
    """mask of what travelled at least 3 px (of 1920) in a quarter second, tremble and grain do not count; how much of the picture agrees on one camera move; the camera's own move"""
    out=[]; ag=[]; pan=[]; dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    for i in range(len(F)-1):
        a,b=F[i],F[min(i+gap,len(F)-1)]; M,k=camera(a,b); c=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP); bad=cv2.erode(cv2.warpAffine(np.full((H,W),255,np.uint8),M,(W,H),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),np.ones((9,9)))<255
        d=np.abs(cv2.GaussianBlur(c.astype(np.float32)-a,(0,0),1.5)); f=dis.calc(a,c,None); m=(d>TH)&(np.hypot(f[...,0],f[...,1])>1.5); m[bad]=0; out.append(m); ag.append(k); pan.append(float(np.hypot(*(M@np.array([W/2,H/2,1.])-[W/2,H/2]))))
    return np.array(out),np.array(ag),np.array(pan)
def runs(ok,dt=.125):
    r=[]; i=0
    while i<len(ok):
        j=i
        while j<len(ok) and ok[j]==ok[i]: j+=1
        if not ok[i]: r.append(((j-i)*dt,i*dt,j*dt))
        i=j
    return sorted(r,reverse=True)
def on(al,t0):
    r=[]; i=0
    while i<len(al):
        j=i
        while j<len(al) and al[j]: j+=1
        if j>i: r.append(f'{t0+i/8:.2f}-{t0+j/8:.2f}')
        i=max(j,i+1)
    return ', '.join(r) or 'NEVER'
if __name__=='__main__':
    A=argparse.ArgumentParser(); A.add_argument('sid'); A.add_argument('--v'); A.add_argument('--t0',type=float,default=0); A.add_argument('--t1',type=float,default=1e9); A.add_argument('--limit',type=float,default=.5); o=A.parse_args()
    F=load(o.v or f'out/scenes/{o.sid}.mp4'); F=F[int(o.t0*8):int(min(o.t1*8,len(F)))]; D,ag,pan=moved(F); n=len(D); w=np.array([D[max(0,i-1):i+1].any(0) for i in range(n)]); c=(w.reshape(n,9,60,16,60).mean((2,4))>.02).sum((1,2)); cam=pan*2>8; ok=(c>=6)|cam; f=lambda q:', '.join(f'{d:.2f} s ({o.t0+a:.2f} to {o.t0+b:.2f})' for d,a,b in q[:3]) or 'none'
    print(f'{o.sid}: living fields of 144, one number each half second, (camera moving)'); print('  '+' '.join(f'({v})' if q else str(v) for v,q in zip(c[::4],cam[::4]))); r=runs(ok); bad=bool(r) and r[0][0]>o.limit
    print(f'  picture: dead {100*(1-ok.mean()):.0f} % of the time, longest {f(r)}  '+('FAIL' if bad else 'PASS'))
    J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'life_cast.json'))).get(o.sid)
    if J:
        a0=max(0,int((J['t'][0]-o.t0)*8)); a1=min(n,int((J['t'][1]-o.t0)*8)); L=[]; t0=o.t0+a0/8
        for nm,b in J['cast'].items(): x0,y0,x1,y1=[v//2 for v in b]; al=[bool(w[i][y0:y1,x0:x1].mean()>.01 and w[i][y0:y1,x0:x1].sum()*4>150) for i in range(a0,a1)]; L.append(al); s=runs(al); print(f'  {nm:22s} alive {100*np.mean(al):3.0f} %, longest still {s[0][0] if s else 0:5.2f} s, moves {on(al,t0)}')
        k=np.array(L).sum(0); r=runs(k>=2); print(f'  cast ({t0:.1f} to {t0+(a1-a0)/8:.1f}): on average {k.mean():.1f} of {len(L)} alive; fewer than 2 alive {100*np.mean(k<2):.0f} % of the time, longest '+', '.join(f'{d:.2f} s ({t0+a:.2f} to {t0+b:.2f})' for d,a,b in r[:3])+'  '+('FAIL' if r and r[0][0]>1 else 'PASS'))
