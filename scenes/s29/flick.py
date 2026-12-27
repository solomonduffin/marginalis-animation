"""python scenes/s29/flick.py film.mp4 [stills] : the light-dark test of tools/chaos.py with its working shown: when, up or down, how many of the 24 fields"""
import sys,cv2,numpy as np
v=cv2.VideoCapture(sys.argv[1]); F=[]
while 1:
    ok,q=v.read()
    if not ok: break
    F.append(cv2.cvtColor(cv2.resize(q,(480,270),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32)/255)
if len(sys.argv)>2:      # the last 30 frames from the stills of render.py --at
    for i in range(90,120): F[i]=cv2.cvtColor(cv2.resize(cv2.imread(f'out/frames/s29_{i/24:.2f}.png'),(480,270),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32)/255
L=np.stack([cv2.resize(f,(6,4),interpolation=cv2.INTER_AREA).ravel() for f in F])**2.2; ev=np.zeros(L.shape,int)
for k in range(24):
    ref=L[0,k]; d=0; ext=ref
    for i in range(1,len(L)):
        x=L[i,k]; ext=max(ext,x) if d>0 else min(ext,x) if d<0 else ext
        if d>=0 and ext-x>=.10: ev[i,k]=-1; d=-1; ext=x
        elif d<=0 and x-ext>=.10: ev[i,k]=1; d=1; ext=x
f=lambda z:np.stack([(ev[max(0,i-3):i+1]==z).any(0) for i in range(len(ev))]).sum(1)
u,d=f(1),f(-1)
for n,a in(('up',u),('down',d)): print(n,' '.join(f'{i/24:.2f}:{a[i]}' for i in range(len(a)) if a[i]>=4))
