"""frames where some tile changes far more than in the frames around it (camera motion removed)"""
import sys,cv2,numpy as np; cv2.setNumThreads(4)
v=cv2.VideoCapture(sys.argv[1]); F=[]
while 1:
    ok,f=v.read()
    if not ok: break
    F.append(cv2.resize(f,(320,180),interpolation=cv2.INTER_AREA))
F=np.array(F); print(F.shape); R=[]
for i in range(1,len(F)):
    a,b=F[i-1].astype(np.float32),F[i].astype(np.float32); best=None
    for dy in range(0,14) if i<300 else range(-34,1):
        s=np.roll(a,dy,0); d=np.abs(s-b).mean(-1)[34:-34]; m=d.mean()
        if best is None or m<best[0]: best=(m,dy,d)
    d=cv2.blur(best[2],(24,24)); R.append((best[0],d.max(),best[1],np.unravel_index(d.argmax(),d.shape)))
m=np.array([r[1] for r in R])
for i in range(3,len(m)-3):
    n=np.median(np.r_[m[max(0,i-9):i],m[i+1:i+10]])
    if m[i]>2.3*n and m[i]>16: print(f'{(i+1)/24:.3f}s  peak {m[i]:.0f} around {n:.0f}  at x{int(R[i][3][1]*6)} y{int((R[i][3][0]+34)*6)} dy{R[i][2]*6}')
