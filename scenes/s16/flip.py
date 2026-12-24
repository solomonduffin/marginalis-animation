"""python scenes/s16/flip.py video t0 t1 fps out.png [cols]   contact sheet from a video"""
import sys,cv2,numpy as np
v,a,b,f,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; c=int(sys.argv[6]) if len(sys.argv)>6 else 5; V=cv2.VideoCapture(v); r=V.get(cv2.CAP_PROP_FPS); I=[]
for t in np.arange(a,b,1/f):
    V.set(cv2.CAP_PROP_POS_FRAMES,round(t*r)); ok,i=V.read()
    if not ok: break
    i=cv2.resize(i,(480,270),interpolation=cv2.INTER_AREA); cv2.putText(i,f'{t:.2f}',(6,18),0,.5,(90,200,255),1,cv2.LINE_AA); I.append(i)
while len(I)%c: I.append(I[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)]))
