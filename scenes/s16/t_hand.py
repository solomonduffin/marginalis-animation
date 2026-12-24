"""python scenes/s16/t_hand.py T,T,.. out.png   the open hands of the being, shaded roughly on the CPU over the plaster frames. No GPU."""
import sys; sys.path[:0]=['scenes/s16']; import tl,numpy as np,cv2,os
o=[]
for t in [float(x) for x in sys.argv[1].split(',')]:
    p=f'out/frames3d/s16/hi/{int(round(t*24)):05d}.png'; im=cv2.imread(p,1) if os.path.exists(p) else np.zeros((1080,1920,3),np.uint8); im=im//2; F=[]
    for sp in tl.parts_spec():
        if sp[3] not in('palm','finger'): continue
        P=tl.part(sp,t)
        if P is None: continue
        xy,d=tl.project(P.reshape(-1,3),t); xy=xy.reshape(*P.shape[:2],2)+[960,540]; d=d.reshape(P.shape[:2])
        for i in range(0,P.shape[0]-1):
            for j in range(0,P.shape[1]-1):
                q=P[[i,i+1,i+1,i],[j,j,j+1,j+1]]; n=np.cross(q[2]-q[0],q[3]-q[1]); n=n/(np.linalg.norm(n)+1e-9); F.append((d[i,j],xy[[i,i+1,i+1,i],[j,j,j+1,j+1]],abs(float(n@np.array([-.8,-.3,.5])))))
    for z,q,l in sorted(F,key=lambda f:-f[0]): cv2.fillConvexPoly(im,np.round(q).astype(int),(60+190*l,)*3)
    o.append(cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+2]) if len(o[i:i+2])==2 else np.hstack([o[i],o[i]*0]) for i in range(0,len(o),2)]))
