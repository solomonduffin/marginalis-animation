"""look at parts laid over each other: lay.py out.png zoom x0,y0,x1,y1 part[:dx:dy:rot:px:py] ..."""
import cv2,sys,json,math,numpy as np
o,z=sys.argv[1],float(sys.argv[2]); x0,y0,x1,y1=map(int,sys.argv[3].split(',')); D='assets/cut/s22/'; M=json.load(open(D+'parts.json')); bg=cv2.imread('assets/plates/s22/P_bg.png').astype(np.float32); f=cv2.resize(bg[y0:y1,x0:x1],None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)
for s in sys.argv[4:]:
    q=s.split(':'); v=[float(t) for t in q[1:]]+[0]*5; a=cv2.imread(D+q[0]+'.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; ox,oy=M[q[0]] if q[0] in M else json.load(open(D+q[0]+'.json'))['origin']; r=math.radians(v[2]); c,n=math.cos(r),math.sin(r); px,py=v[3],v[4]
    A=np.array([[c,-n,px-c*px+n*py+v[0]],[n,c,py-n*px-c*py+v[1]],[0,0,1]])@np.array([[1,0,ox],[0,1,oy],[0,0,1.]]); A=np.array([[z,0,-x0*z],[0,z,-y0*z],[0,0,1.]])@A; b=cv2.warpAffine(a,A[:2],(f.shape[1],f.shape[0]),flags=cv2.INTER_CUBIC); f=f*(1-b[...,3:]/255)+b[...,:3]
cv2.imwrite(o,np.clip(f,0,255).astype(np.uint8))
