"""python scenes/s29/pick.py film.mp4 t1,t2,... out.jpg [cols w]: these frames of a film on one sheet"""
import sys,cv2,numpy as np
v=cv2.VideoCapture(sys.argv[1]); T=[float(x) for x in sys.argv[2].split(',')]; C=int(sys.argv[4]) if len(sys.argv)>4 else 3; w=int(sys.argv[5]) if len(sys.argv)>5 else 660; h=w*9//16; W=np.zeros(((len(T)+C-1)//C*(h+4),C*(w+4),3),np.uint8)
for i,t in enumerate(T):
    v.set(cv2.CAP_PROP_POS_FRAMES,round(t*24)); ok,f=v.read()
    if ok: f=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{t:.3f}',(6,18),0,.55,(255,255,255),2); y,x=i//C*(h+4),i%C*(w+4); W[y:y+h,x:x+w]=f
cv2.imwrite(sys.argv[3],W,[1,90])
