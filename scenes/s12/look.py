"""contact sheet from the rendered film: look.py T0 T1 STEP COLS NAME [path]"""
import cv2,sys,numpy as np
a,b,st,c,n=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; v=cv2.VideoCapture(sys.argv[6] if len(sys.argv)>6 else 'out/preview/s12.mp4'); T=np.arange(a,b+1e-6,st); F=[]
for t in T:
    v.set(cv2.CAP_PROP_POS_FRAMES,min(int(round(t*24)),int(v.get(7))-1)); ok,f=v.read(); w=2560//c; f=cv2.resize(f,(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{t:.2f}',(4,14),0,.45,(255,255,255),2); cv2.putText(f,f'{t:.2f}',(4,14),0,.45,(0,0,0),1); F.append(f)
while len(F)%c: F.append(np.zeros_like(F[0]))
cv2.imwrite('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s12/'+n+'.jpg',np.vstack([np.hstack(F[i:i+c]) for i in range(0,len(F),c)]),[1,88]); print(v.get(7),v.get(3),v.get(4))
