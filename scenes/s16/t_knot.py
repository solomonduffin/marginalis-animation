"""python scenes/s16/t_knot.py s,s,.. out.png   the third form, roughly, on the CPU (screen seconds)"""
import sys; sys.path[:0]=['scenes/s16']; import tl,numpy as np,cv2
o=[]
for s in [float(x) for x in sys.argv[1].split(',')]:
    tl.KS[0]=s; t=tl.kT(s); z,ox,oy=tl.kz(s); im=np.zeros((270,480,3),np.uint8); P=tl.main(t,100,70) if t<16.95 else tl.part(tl.parts_spec()[0],t)[::2,::2]; xy,d=tl.project(P.reshape(-1,3),t); xy=((xy*z+[ox,oy]+[960,540])/4).reshape(*P.shape[:2],2); d=d.reshape(P.shape[:2]); i,j=np.mgrid[0:P.shape[0]-1,0:P.shape[1]-1]; i=i.ravel(); j=j.ravel(); n=np.cross(P[i+1,j+1]-P[i,j],P[i,j+1]-P[i+1,j]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; n*=np.sign(-n[:,1:2]); l=np.clip(n@np.array([-.8,-.3,.5]),0,1); q=np.stack([xy[i,j],xy[i+1,j],xy[i+1,j+1],xy[i,j+1]],1)
    for a in np.argsort(-d[i,j]): cv2.fillConvexPoly(im,np.round(q[a]).astype(int),(20+225*float(l[a]),)*3)
    cv2.putText(im,f'{s:.2f}',(6,16),0,.5,(80,200,255)); o.append(im)
while len(o)%5: o.append(o[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+5]) for i in range(0,len(o),5)]))
