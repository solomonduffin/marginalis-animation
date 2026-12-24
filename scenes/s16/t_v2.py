"""python scenes/s16/t_v2.py out.png hand 0,.5,1  |  sph 9.9,10.3,10.6   the new plaster forms, shaded roughly on the CPU. No GPU."""
import sys; sys.path[:0]=['scenes/s16']; import tl,numpy as np,cv2
o=[]
for t in [float(x) for x in sys.argv[3].split(',')]:
    im=cv2.imread('out/frames3d/s16/hi/02935.png',1)//4 if sys.argv[2]=='hand' else np.zeros((1080,1920,3),np.uint8); F=[]
    if sys.argv[2]=='hand': G=[tl.hplace(tl.hpalm(40,90))]+[tl.hplace(tl.hfinger(20,40,i,t)) for i in range(5)]; T=tl.LIDT; z,ox,oy=1,0,0
    else: tl.SPH[0]=t; T=tl.W_(t); G=[tl.main(T,90,60)] if t<11 else [tl.part(s,T) for s in tl.parts_spec() if s[3] in('eye','wing')]; z,ox,oy=tl.sz(t)
    for P in G:
        if P is None: continue
        xy,d=tl.project(P.reshape(-1,3),T); xy=xy.reshape(*P.shape[:2],2)*z+[960+ox,540+oy]; d=d.reshape(P.shape[:2])
        a=P[:-1,:-1]; n=np.cross(P[1:,1:]-a,P[:-1,1:]-P[1:,:-1]); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9; C=tl.cam(T)[0]; f=np.sign((n*(C-a)).sum(-1,keepdims=True)); n=n*f; l=np.clip(n@(np.array([-.8,-.35,.5])),0,1)
        for i in range(a.shape[0]):
            for j in range(a.shape[1]): F.append((d[i,j],xy[[i,i+1,i+1,i],[j,j,j+1,j+1]],l[i,j]))
    for zz,q,l in sorted(F,key=lambda f:-f[0]): cv2.fillConvexPoly(im,np.round(q).astype(int),(40+210*float(l),)*3)
    o.append(cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA))
if len(o)%2: o.append(o[-1]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]))
