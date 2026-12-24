"""quick look at the great closed hand on the CPU, no Blender: python scenes/s16/t_fist.py out.jpg k1,k2,..   (fingers drawn over a red bar that lies in the palm)"""
import sys; sys.path[:0]=['scenes/s16']; import numpy as np,cv2,tl
C=tl.CB
def tris(P):
    q=tl.project(P.reshape(-1,3),122.3); xy=q[0].reshape(*P.shape[:2],2); d=q[1].reshape(P.shape[:2]); A,B,D,E=(P[:-1,:-1],P[1:,:-1],P[1:,1:],P[:-1,1:]); n=np.cross(D-A,E-B); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9; c=(A+D)/2; v=C-c; n=np.where((n*v).sum(-1,keepdims=True)<0,-n,n); L=np.array([-14.5,-3.6,7.0]); l=L-c; l/=np.linalg.norm(l,axis=-1,keepdims=True); s=.18+.82*np.clip((n*l).sum(-1),0,1)
    Q=np.stack([xy[:-1,:-1],xy[1:,:-1],xy[1:,1:],xy[:-1,1:]],2).reshape(-1,4,2); return Q,((d[:-1,:-1]+d[1:,1:])/2).ravel(),s.ravel()
def shot(k,w=800,h=560,x0=-160,y0=-20,z=1.):
    o=np.full((h,w,3),(24,22,20),np.uint8); parts=[('p',tl.hpalm(60,120))]+[(i,tl.hfinger(28,60,i,k)) for i in range(5)]; col={'p':(225,235,240),0:(200,220,255),1:(240,240,215),2:(215,240,215),3:(240,220,240),4:(215,235,250)}; F=[]
    for n,P in parts:
        Q,d,s=tris(tl.hplace(P)); F+=[(d[i],Q[i],np.array(col[n])*s[i]) for i in range(len(Q))]
    # a bar in the palm: from the knuckles, across
    for _,Q,c in sorted(F,key=lambda f:-f[0]): cv2.fillConvexPoly(o,np.round((Q-[x0,y0])*z*8).astype(np.int32),tuple(float(v) for v in c),cv2.LINE_AA,3)
    cv2.putText(o,f'{k}',(8,20),0,.6,(80,200,255)); return o
if __name__=='__main__':
    K=[float(x) for x in sys.argv[2].split(',')]; c=min(3,len(K)); I=[shot(k) for k in K]; I+=[I[0]*0]*(-len(I)%c); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]))
